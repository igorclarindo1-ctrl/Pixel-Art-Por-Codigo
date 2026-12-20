#!/usr/bin/env python3
"""Solve fixed-length two-bone 3D landmark guides; not a runtime rig."""
import argparse
import json
import math
from pathlib import Path
import re

def vec(x, name):
    if not isinstance(x,list) or len(x)!=3 or any(
        type(v) not in (float,int) or not math.isfinite(v) or abs(v)>1e6 for v in x):
        raise ValueError(f"{name}: expected finite xyz vector, magnitude component <= 1e6")
    return x

def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def mul(a,m): return [x*m for x in a]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return math.hypot(*a)

def solve(root,target,pole,lengths):
    root,target,pole=(vec(v,n) for v,n in zip((root,target,pole),("root","target","pole")))
    if not isinstance(lengths,list) or len(lengths)!=2 or any(
        type(v) not in (float,int) or not math.isfinite(v) or not 1e-5<=v<=1e5 for v in lengths):
        raise ValueError("lengths must be two positive numbers in [1e-5,1e5]")
    a,b=lengths
    delta=sub(target,root)
    raw=norm(delta)
    if raw<1e-9: raise ValueError("root and target coincide; specify an intended axis")
    axis=mul(delta,1/raw)
    low,high=abs(a-b),a+b
    d=min(high,max(low,raw))
    # The circle of feasible joints is perpendicular to the root-end axis.
    along=(d*d+(a-b)*(a+b))/(2*d)
    rise=math.sqrt(max(0,(a-along)*(a+along)))
    if d==high or (d==low and low>0):
        rise=0
        along=a if d==high or a>=b else -a
    offset=sub(pole,root)
    perpendicular=sub(offset,mul(axis,dot(offset,axis)))
    plen=norm(perpendicular)
    if rise>max(a,b)*1e-9:
        if plen<1e-9:
            raise ValueError("pole collinear with target axis; specify desired bend plane")
        bend=mul(perpendicular,rise/plen)
    else:
        bend=[0,0,0]
    joint=add(add(root,mul(axis,along)),bend)
    end=add(root,mul(axis,d))
    return {"root":root,"joint":joint,"end":end,"target":target,
            "lengths":lengths,"measured_lengths":[norm(sub(joint,root)),norm(sub(end,joint))],
            "target_error":norm(sub(end,target)),
            "reach":"too_far" if raw>high else "too_near" if raw<low else "reachable",
            "near_singular":rise<max(a,b)*.05}

def valid_id(n): return isinstance(n,str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}",n)

def generate(plan,out):
    chains=plan["chains"]
    if not isinstance(chains,dict) or not 1<=len(chains)<=64 or not all(valid_id(k) for k in chains):
        raise ValueError("chains must map 1..64 valid IDs to length pairs")
    frames=plan["frames"]
    if not isinstance(frames,list) or not 1<=len(frames)<=256:
        raise ValueError("frames must have 1..256 samples")
    projection=plan.get("projection")
    if projection is not None and (not isinstance(projection,dict)
        or not all(k in projection for k in ("canvas","pivot","pixels_per_unit","views"))):
        raise ValueError("projection requires canvas, pivot, pixels_per_unit and views")
    results, guides, names = [], {}, set()
    for f in frames:
        name=f["name"]
        if not valid_id(name) or name in names or name=="report":
            raise ValueError(f"invalid/duplicate/reserved frame name: {name}")
        names.add(name)
        ms=f["duration_ms"]
        if type(ms) is not int or ms<=0: raise ValueError("duration_ms must be a positive integer")
        if not isinstance(f["limbs"],dict) or set(f["limbs"])!=set(chains):
            raise ValueError(f"{name}: inconsistent limb IDs")
        pts,edges,limbs = {},[],{}
        for k,length in chains.items():
            p=f["limbs"][k]
            try: res=solve(p["root"],p["target"],p["pole"],length)
            except ValueError as ex: raise ValueError(f"{name}.{k}: {ex}") from ex
            limbs[k]=res
            labels=[k+"_"+part for part in ("root","joint","end")]
            pts.update(zip(labels,[res["root"],res["joint"],res["end"]]))
            edges.extend([[labels[0],labels[1]],[labels[1],labels[2]]])
        results.append({"name":name,"duration_ms":ms,"limbs":limbs})
        if projection is not None:
            cfg=dict(projection,points=pts,edges=edges)
            # Validate with the installed projector before writing any guides.
            from projection_guide import project
            project(cfg)
            guides[name]=cfg
    out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()): raise ValueError("output directory must be empty")
    report={"frames":results,"clamped_count":sum(r["reach"]!="reachable" for f in results for r in f["limbs"].values()),
            "limitations":"Landmark positions only, no joint rotations, collision, anatomy, skinning or motion quality judgement."}
    (out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    for name,cfg in guides.items():
        (out/(name+".json")).write_text(json.dumps(cfg,indent=2)+"\n")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    p.add_argument("--out",required=True,type=Path)
    args=p.parse_args()
    try:
        report=generate(json.loads(args.plan.read_text()),args.out)
    except (ValueError,TypeError,KeyError,OSError,OverflowError) as exc:
        p.error(str(exc))
    print(f"Solved {len(report['frames'])} frames; {report['clamped_count']} unreachable targets (clamped, inspect report).")

if __name__=="__main__": main()
