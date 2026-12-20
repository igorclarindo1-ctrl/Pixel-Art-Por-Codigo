#!/usr/bin/env python3
"""Original deterministic periodic field or particle stream -> indexed matrices."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import re

def integer(v, lo, hi, name):
    if type(v) is not int or not lo <= v <= hi:
        raise ValueError(f"{name}: expected integer in [{lo}, {hi}]")
    return v

def real(v, lo, hi, name):
    if type(v) not in (int, float) or not math.isfinite(v) or not lo <= v <= hi:
        raise ValueError(f"{name}: expected number in [{lo}, {hi}]")
    return float(v)

def pair(c, name, lo, hi, integral=False):
    p = c[name]
    if not isinstance(p, list) or len(p) != 2:
        raise ValueError(f"{name}: expected a pair")
    fn = integer if integral else real
    return tuple(fn(x, lo, hi, name) for x in p)

def seeded(seed, *parts):
    key = ":".join(map(str, (seed,) + parts)).encode()
    return random.Random(int.from_bytes(hashlib.sha256(key).digest()[:8], "big"))

def smooth(t):
    return t*t*(3-2*t)

def mix(a, b, t):
    return a+(b-a)*t

def lattice(seed, dims):
    rng = seeded(seed, *dims)
    nx, ny, nt = dims
    return [[[rng.random() for _ in range(nx)] for _ in range(ny)] for _ in range(nt)]

def value_noise(grid, u, v, t):
    nt, ny, nx = len(grid), len(grid[0]), len(grid[0][0])
    x, y, z = u*nx, v*ny, t*nt
    i,j,k = math.floor(x),math.floor(y),math.floor(z)
    a,b,d = smooth(x-i),smooth(y-j),smooth(z-k)
    def plane(zz):
        p = grid[zz%nt]
        return mix(mix(p[j%ny][i%nx],p[j%ny][(i+1)%nx],a),
                   mix(p[(j+1)%ny][i%nx],p[(j+1)%ny][(i+1)%nx],a),b)
    return mix(plane(k),plane(k+1),d)

def field(c, w, h, n, seed, ramp):
    cells = c["cells"]
    if not isinstance(cells, list) or len(cells)!=3:
        raise ValueError("cells must be [nx, ny, nt]")
    dims = tuple(integer(v,1,32,"cells") for v in cells)
    detail = real(c.get("detail",0),0,1,"detail")
    g = lattice(seed,dims)
    fine = lattice(seed+1,tuple(2*x for x in dims)) if detail else None
    for f in range(n):
        rows = []
        for y in range(h):
            row = []
            for x in range(w):
                u,v,t = x/w,y/h,f/n
                val = value_noise(g,u,v,t)
                if fine is not None:
                    val = mix(val,value_noise(fine,u,v,t),detail)
                row.append(ramp[min(int(val*len(ramp)),len(ramp)-1)])
            rows.append("".join(row))
        yield rows

def emitter(c, w, h, n, seed, ramp, seconds):
    ox,oy = pair(c,"origin",-256,512)
    sx,sy = pair(c,"spread",0,256)
    vx,vy = pair(c,"velocity",-2000,2000)
    dx,dy = pair(c,"velocity_spread",0,2000)
    ax,ay = pair(c,"acceleration",-2000,2000)
    life0,life1 = pair(c,"lifetime_frames",1,n,True)
    rad0,rad1 = pair(c,"radius",0,2,True)
    if life0>life1 or rad0>rad1:
        raise ValueError("lifetime_frames and radius must be ordered")
    births = integer(c["births_per_frame"],1,32,"births_per_frame")
    states = []
    for b in range(n):
        cohort=[]
        for slot in range(births):
            rng=seeded(seed,b,slot)
            cohort.append((ox+rng.uniform(-sx,sx),oy+rng.uniform(-sy,sy),
                           vx+rng.uniform(-dx,dx),vy+rng.uniform(-dy,dy),
                           rng.randint(life0,life1),rng.randint(rad0,rad1)))
        states.append(cohort)
    for f in range(n):
        grid=[list("."*w) for _ in range(h)]
        for age in range(life1-1,-1,-1):
            t=age*seconds
            for x0,y0,vxi,vyi,life,rad in states[(f-age)%n]:
                if age>=life: continue
                glyph=ramp[min(age*len(ramp)//life,len(ramp)-1)]
                if glyph==".": continue
                x=math.floor(x0+vxi*t+0.5*ax*t*t+0.5)
                y=math.floor(y0+vyi*t+0.5*ay*t*t+0.5)
                # Shrink toward the end of life; at native size use a compact diamond.
                rad=rad if age*2<life else max(0,rad-1)
                for yy in range(max(0,y-rad),min(h,y+rad+1)):
                    for xx in range(max(0,x-rad),min(w,x+rad+1)):
                        if abs(xx-x)+abs(yy-y)<=rad: grid[yy][xx]=glyph
        yield ["".join(row) for row in grid]

def generate(c, out):
    w=integer(c["width"],1,256,"width")
    h=integer(c["height"],1,256,"height")
    n=integer(c["frames"],1,128,"frames")
    if w*h*n>2_000_000: raise ValueError("pixel budget exceeded")
    ms=integer(c["duration_ms"],1,10000,"duration_ms")
    seed=integer(c["seed"],-(2**63),2**63-1,"seed")
    palette=c["palette"]
    if not isinstance(palette,dict) or not palette or any(
        len(k)!=1 or not 33<=ord(k)<=126 or k=="." or
        not isinstance(v,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?",v)
        for k,v in palette.items()):
        raise ValueError("invalid renderer palette")
    ramp=c["ramp"]
    if not isinstance(ramp,str) or not ramp or any(k!="." and k not in palette for k in ramp):
        raise ValueError("ramp must contain palette glyphs or dot")
    mode=c["mode"]
    if mode=="field": frames=field(c,w,h,n,seed,ramp)
    elif mode=="emitter": frames=emitter(c,w,h,n,seed,ramp,ms/1000)
    else: raise ValueError("mode must be field or emitter")
    # Complete validation/generation before touching destination.
    frames=list(frames)
    out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()): raise ValueError("output directory must be empty")
    manifest={"width":w,"height":h,"palette":palette,"duration_ms":ms,"frames":[]}
    for i,rows in enumerate(frames):
        name=f"frame_{i:03d}"
        (out/f"{name}.txt").write_text("\n".join(rows)+"\n")
        manifest["frames"].append({"name":name,"layers":[{"matrix":f"{name}.txt","x":0,"y":0}]})
    (out/"config.json").write_text(json.dumps(c,indent=2)+"\n")
    (out/"project.json").write_text(json.dumps(manifest,indent=2)+"\n")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("config",type=Path)
    p.add_argument("--out",required=True,type=Path)
    args=p.parse_args()
    try:
        c=json.loads(args.config.read_text())
        generate(c,args.out)
    except (ValueError,KeyError,TypeError,AttributeError,OSError) as e:
        p.error(str(e))
    print(f"Wrote indexed project to {args.out/'project.json'}")

if __name__=="__main__": main()
