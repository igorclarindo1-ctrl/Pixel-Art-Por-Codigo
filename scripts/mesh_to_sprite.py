#!/usr/bin/env python3
"""Rasterize original coded 3D meshes directly on a native indexed-pixel grid."""
import argparse,json,math
from pathlib import Path
import numpy as np

def unit(v):
    a=np.asarray(v,dtype=float); n=np.linalg.norm(a)
    if n<=1e-9:raise ValueError("zero-length camera/light vector")
    return a/n

def rasterize(spec,frame,width=None,height=None,ppu=None,outline=True):
    w=width or spec["width"];h=height or spec["height"]
    if not(1<=w<=512 and 1<=h<=512):raise ValueError("canvas must be 1..512")
    palette=spec["palette"];glyphs=["."]+list(palette)
    if len(glyphs)>127 or any(len(k)!=1 or k=="." or not 33<=ord(k)<=126 for k in palette):
        raise ValueError("invalid palette glyph")
    idx={k:i for i,k in enumerate(glyphs)}
    ramps=spec["materials"]
    cam=spec["camera"];d=unit(cam["direction"])
    right=unit(np.cross(-d,[0,0,1]));up=unit(np.cross(d,right))
    light=unit(spec.get("light",[-0.8,-1.0,2.0]));target=np.asarray(cam["target"],float)
    px=ppu or cam["pixels_per_unit"]
    if px<=0:raise ValueError("pixels_per_unit must be positive")
    cx,cy=cam.get("center",[.5,.5])
    zbuf=np.full((h,w),-np.inf);out=np.zeros((h,w),np.uint8)
    # Pixel centers at x+.5,y+.5. No oversampling/AA, no image resampling.
    # Face normals are evaluated once per polygon; triangles share the ramp.
    for part in frame["meshes"]:
        v=np.asarray(part["vertices"],float)
        if v.ndim!=2 or v.shape[1]!=3 or not np.isfinite(v).all():raise ValueError("invalid vertices")
        rel=v-target
        xy=np.stack((cx*w+rel@right*px,cy*h-rel@up*px),axis=1)
        depth=rel@d
        for face in part["faces"]:
            ids=face["v"]
            if len(ids)<3 or any(i<0 or i>=len(v) for i in ids):raise ValueError("invalid face indices")
            # Newell normal supports non-triangle planar/quasi-planar panels.
            poly=v[ids];n=np.sum(np.cross(poly,np.roll(poly,-1,axis=0)),axis=0)
            norm=np.linalg.norm(n)
            if norm<1e-10:continue
            n=n/norm
            # The closest surface normally faces camera; support two-sided details.
            if np.dot(n,d)<0:n=-n
            ramp=ramps[face["material"]]
            if not ramp:raise ValueError("empty material ramp")
            if face.get("flat") is not None:
                glyph=face["flat"]
            else:
                val=max(0.,float(np.dot(n,light)))
                # Discrete shadow/midtone/light clusters. Author ramps in darkest-to-lightest order.
                shade=min(len(ramp)-1,int((0.12+0.88*val)*len(ramp)))
                glyph=ramp[shade]
            color=idx[glyph]
            for j in range(1,len(ids)-1):
                tri=[ids[0],ids[j],ids[j+1]]
                a,b,c=xy[tri]; za,zb,zc=depth[tri]
                lo=np.floor(np.min([a,b,c],axis=0)).astype(int)
                hi=np.ceil(np.max([a,b,c],axis=0)).astype(int)
                x0=max(0,lo[0]);x1=min(w,hi[0]);y0=max(0,lo[1]);y1=min(h,hi[1])
                if x1<=x0 or y1<=y0:continue
                den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
                if abs(den)<1e-10:continue
                xx,yy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
                u=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/den
                vv=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/den
                ww=1-u-vv
                zz=u*za+vv*zb+ww*zc
                dst=zbuf[y0:y1,x0:x1]; target_out=out[y0:y1,x0:x1]
                hit=(u>=-1e-8)&(vv>=-1e-8)&(ww>=-1e-8)&(zz>dst+1e-8)
                dst[hit]=zz[hit];target_out[hit]=color
    if outline and spec.get("outline"):
        ink=idx[spec["outline"]];m=out!=0
        # Cardinal external silhouette only, never each individual mesh.
        adj=np.zeros_like(m);adj[1:,:]|=m[:-1,:];adj[:-1,:]|=m[1:,:];adj[:,1:]|=m[:,:-1];adj[:,:-1]|=m[:,1:]
        out[adj&~m]=ink
    rows=["".join(glyphs[i] for i in row) for row in out]
    return rows

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mesh",type=Path);ap.add_argument("--out",required=True,type=Path)
    ap.add_argument("--frame",help="single exact frame name");ap.add_argument("--no-outline",action="store_true")
    a=ap.parse_args();spec=json.loads(a.mesh.read_text());frames=spec["frames"]
    if a.frame:frames=[f for f in frames if f["name"]==a.frame]
    if not frames or len(frames)>128:ap.error("no matching frames, or frame count >128")
    a.out.mkdir(parents=True,exist_ok=True)
    out=[]
    for f in frames:
        name=f["name"]
        if not name or any(not(ch.isalnum() or ch in "_-") for ch in name):raise ValueError("unsafe frame name")
        rows=rasterize(spec,f,outline=not a.no_outline)
        fn=name+".txt";(a.out/fn).write_text("\n".join(rows)+"\n")
        out.append({"name":name,"duration_ms":f.get("duration_ms",spec.get("duration_ms",120)),"layers":[{"matrix":fn,"x":0,"y":0}]})
    manifest={"width":spec["width"],"height":spec["height"],"palette":spec["palette"],"frames":out}
    (a.out/"project.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(f"Rasterized {len(out)} original 3D mesh frame(s), {spec['width']}x{spec['height']}, palette indexed.")

if __name__=="__main__":main()
