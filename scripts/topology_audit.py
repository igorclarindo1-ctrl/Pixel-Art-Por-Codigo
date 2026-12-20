#!/usr/bin/env python3
"""Preflight indexed mesh connectivity and pose consistency; never modifies meshes."""
import argparse
from collections import defaultdict
import json
import math
from pathlib import Path
import sys

import numpy as np


def obj_mesh(path):
    vertices, faces = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        fields = line.split("#", 1)[0].split()
        if not fields:
            continue
        if fields[0] == "v":
            if len(fields) < 4:
                raise ValueError("OBJ vertex requires xyz")
            vertices.append([float(x) for x in fields[1:4]])
        elif fields[0] == "f":
            ids = []
            for field in fields[1:]:
                idx = int(field.split("/")[0])
                if idx == 0:
                    raise ValueError("OBJ indices cannot be zero")
                ids.append(idx - 1 if idx > 0 else len(vertices) + idx)
            faces.append({"v": ids})
    return {"name":path.stem,"vertices":vertices,"faces":faces}


def components(items,neighbors):
    unseen=set(items); sizes=[]
    while unseen:
        todo=[unseen.pop()]; n=0
        while todo:
            x=todo.pop();n+=1
            for y in neighbors.get(x,()):
                if y in unseen:
                    unseen.remove(y);todo.append(y)
        sizes.append(n)
    return sorted(sizes,reverse=True)


def canonical(ids):
    # Same ordered boundary up to cyclic rotation and reversed winding.
    i=ids.index(min(ids)); values=ids[i:]+ids[:i]
    reverse=[values[0]]+list(reversed(values[1:]))
    return min(tuple(values),tuple(reverse))


def examine(mesh,closed,relative_eps=1e-4):
    v=np.asarray(mesh["vertices"],dtype=float)
    if not v.ndim==2 or v.shape[1]!=3 or len(v)==0 or not np.isfinite(v).all():
        raise ValueError("vertices must be finite xyz arrays")
    faces=mesh["faces"]
    if not isinstance(faces,list) or not faces:
        raise ValueError("mesh must have a face list")
    edges=defaultdict(list);vfaces=defaultdict(set);graph=defaultdict(set)
    seen={};duplicate=[];invalid=[];degenerate=[];nonplanar=[];concave=[]
    zero_edges=set();ordered=[]
    for fi,face in enumerate(faces):
        ids=face["v"]; material=face.get("material")
        if (not isinstance(ids,list) or len(ids)<3 or
            any(type(i)!=int or not 0<=i<len(v) for i in ids) or len(set(ids))!=len(ids)):
            invalid.append(fi);ordered.append((None,material));continue
        ordered.append((tuple(ids),material))
        key=canonical(ids)
        if key in seen:duplicate.append([seen[key],fi])
        else:seen[key]=fi
        for a,b in zip(ids,ids[1:]+ids[:1]):
            e=(min(a,b),max(a,b));edges[e].append((fi,a,b))
            graph[a].add(b);graph[b].add(a);vfaces[a].add(fi);vfaces[b].add(fi)
            if np.linalg.norm(v[a]-v[b])<=1e-12:zero_edges.add(e)
        poly=v[ids]-v[ids[0]]
        distances=np.linalg.norm(np.roll(poly,-1,axis=0)-poly,axis=1)
        scale=float(np.max(distances))
        n=np.sum(np.cross(poly,np.roll(poly,-1,axis=0)),axis=0)
        area=float(np.linalg.norm(n)*0.5)
        if scale<=1e-12 or area<=max(1e-24,scale*scale*1e-10):
            degenerate.append(fi);continue
        n=n/(2*area)
        if len(ids)>3:
            if float(np.max(np.abs(poly@n)))>relative_eps*scale:
                nonplanar.append(fi)
            direction=np.roll(poly,-1,axis=0)-poly
            turns=np.cross(direction,np.roll(direction,-1,axis=0))@n
            if float(np.min(turns)) < -scale*scale*1e-9:
                concave.append(fi)
    boundary=[];nonmanifold=[];same=[]
    fan_neighbors=defaultdict(lambda:defaultdict(set))
    for e,incident in edges.items():
        if len(incident)==1:boundary.append(e)
        elif len(incident)>2:nonmanifold.append(e)
        elif incident[0][1:]==incident[1][1:]:same.append(e)
        # Faces incident to the same edge are adjacent around both endpoints.
        if len(incident)>=2:
            first=incident[0][0]
            for face,*_ in incident[1:]:
                for vertex in e:
                    fan_neighbors[vertex][first].add(face)
                    fan_neighbors[vertex][face].add(first)
    broken_fans=[i for i,fs in vfaces.items() if len(components(fs,fan_neighbors[i]))>1]
    coords=defaultdict(list)
    for i,p in enumerate(v):coords[tuple(float(x) for x in p)].append(i)
    coincident=[ids for ids in coords.values() if len(ids)>1]
    report={"name":mesh.get("name","mesh"),"vertices":len(v),"faces":len(faces),
            "face_types":{"triangles":sum(len(f["v"])==3 for f in faces),
                          "quads":sum(len(f["v"])==4 for f in faces),
                          "ngons":sum(len(f["v"])>4 for f in faces)},
            "edges":len(edges),"estimated_fan_triangles":sum(max(0,len(f["v"])-2) for f in faces),
            "components_vertex_counts":components(vfaces.keys(),graph),
            "boundary_edges":boundary,"nonmanifold_edges":nonmanifold,
            "same_direction_edges":same,"disconnected_vertex_fans":sorted(broken_fans),
            "unused_vertices":sorted(set(range(len(v)))-set(vfaces)),
            "coincident_vertices_exact":coincident,"invalid_faces":invalid,
            "duplicate_faces":duplicate,"degenerate_faces":degenerate,
            "zero_length_edges":sorted(zero_edges),"nonplanar_faces":nonplanar,
            "concave_or_nonconvex_faces":concave}
    hard=["invalid_faces","duplicate_faces","degenerate_faces","zero_length_edges","nonmanifold_edges",
          "same_direction_edges","disconnected_vertex_fans"]
    if closed:hard.append("boundary_edges")
    warn=["unused_vertices","coincident_vertices_exact","nonplanar_faces","concave_or_nonconvex_faces"]
    if not closed:warn.append("boundary_edges")
    report["errors"]={key:len(report[key]) for key in hard if report[key]}
    report["warnings"]={key:len(report[key]) for key in warn if report[key]}
    return report,(len(v),ordered),{e:float(np.linalg.norm(v[e[0]]-v[e[1]])) for e in edges}


def audit(spec,closed=False,stretch_ratio=2.0):
    if not math.isfinite(stretch_ratio) or stretch_ratio<=1:
        raise ValueError("stretch ratio must be finite and >1")
    frames=spec.get("frames",[{"name":"single","meshes":[spec]}])
    if not isinstance(frames,list) or not frames:
        raise ValueError("no frames")
    baseline={};reports=[];consistency=[];stretch=[];names=set()
    for i,frame in enumerate(frames):
        fname=frame["name"];parts={}
        if fname in names:raise ValueError("duplicate frame name")
        names.add(fname)
        for mesh in frame["meshes"]:
            name=mesh.get("name","mesh")
            if name in parts:raise ValueError(f"{fname}: duplicate mesh name {name}")
            rep,signature,lengths=examine(mesh,closed)
            parts[name]=rep
            if i==0:baseline[name]=(signature,lengths)
            elif name in baseline:
                first,before=baseline[name]
                if signature!=first:
                    consistency.append({"frame":fname,"mesh":name,"issue":"vertex count or ordered face/material assignment changed"})
                else:
                    changed=[]
                    for e,l0 in before.items():
                        l1=lengths[e]
                        if l0<=1e-12:continue
                        ratio=l1/l0
                        if ratio>stretch_ratio or ratio<1/stretch_ratio:
                            changed.append({"edge":e,"ratio":round(ratio,6)})
                    if changed:stretch.append({"frame":fname,"mesh":name,"edges":changed})
            else:
                consistency.append({"frame":fname,"mesh":name,"issue":"new mesh name"})
        if not parts:raise ValueError(f"{fname}: no meshes")
        if i:
            for name in baseline.keys()-parts.keys():
                consistency.append({"frame":fname,"mesh":name,"issue":"missing mesh"})
        reports.append({"name":fname,"meshes":list(parts.values())})
    failures=sum(bool(m["errors"]) for f in reports for m in f["meshes"])
    return {"frames":reports,"closed_required":closed,"meshes_with_errors":failures,
            "topology_changes":consistency,"stretch_ratio_threshold":stretch_ratio,
            "edge_length_change_warnings":stretch,"pass":not failures and not consistency,
            "limitations":"Index/geometry preflight only. Does not prove intersection-free or outward closed shells, skinning, UVs, material quality, correct vertex identity, or smooth animation."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mesh",type=Path);p.add_argument("--out",required=True,type=Path)
    p.add_argument("--closed",action="store_true");p.add_argument("--stretch-ratio",type=float,default=2.0)
    a=p.parse_args()
    try:
        spec=obj_mesh(a.mesh) if a.mesh.suffix.lower()==".obj" else json.loads(a.mesh.read_text())
        result=audit(spec,a.closed,a.stretch_ratio)
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(result,indent=2)+"\n")
        print(f"{len(result['frames'])} frame(s); {result['meshes_with_errors']} mesh/pose records with errors; "
              f"{len(result['topology_changes'])} topology changes; {len(result['edge_length_change_warnings'])} deformation warnings.")
        return 0 if result["pass"] else 2
    except (KeyError,ValueError,TypeError,OSError,AttributeError,OverflowError) as exc:
        print(f"Topology audit error: {exc}",file=sys.stderr);return 1

if __name__=="__main__":sys.exit(main())
