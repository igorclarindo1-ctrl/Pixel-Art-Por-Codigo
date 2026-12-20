#!/usr/bin/env python3
"""Compile original native-pixel region shapes + local glyph windows to a renderer manifest."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw

def compile_figure(spec):
    w,h=spec["width"],spec["height"]
    if not (isinstance(w,int) and isinstance(h,int) and 1<=w<=512 and 1<=h<=512):
        raise ValueError("invalid canvas size")
    palette=spec["palette"]
    keys=list(palette)
    if any(len(k)!=1 or k in "._" or not 33<=ord(k)<=126 for k in keys):
        raise ValueError("glyphs must be unique printable ASCII, excluding . and _")
    ids={k:i+1 for i,k in enumerate(keys)}
    glyphs=["."]+keys
    im=Image.new("L",(w,h),0)
    def points(raw):
        p=[tuple(q) for q in raw]
        if not p or any(len(q)!=2 or not all(isinstance(i,int) for i in q) or not(0<=q[0]<w and 0<=q[1]<h) for q in p):
            raise ValueError(f"point outside native canvas: {raw}")
        return p
    def draw(op):
        typ=op["op"]
        if typ=="window":
            x,y=op["at"]; rows=op["rows"]
            if not rows or not rows[0] or any(len(r)!=len(rows[0]) for r in rows) or x<0 or y<0 or x+len(rows[0])>w or y+len(rows)>h:
                raise ValueError("window shape or bounds invalid")
            if len(rows)>16 or len(rows[0])>16:
                raise ValueError("detail window exceeds 16x16; split it into smaller windows")
            for dy,row in enumerate(rows):
                for dx,k in enumerate(row):
                    if k!="_": im.putpixel((x+dx,y+dy),0 if k=="." else ids[k])
            return
        color=0 if op["color"]=="." else ids[op["color"]]
        d=ImageDraw.Draw(im)
        p=points(op["points"])
        if typ=="polygon":
            if len(p)<3: raise ValueError("polygon needs >=3 points")
            d.polygon(p,fill=color)
        elif typ=="line": d.line(p,fill=color,width=op.get("width",1))
        elif typ=="pixel": d.point(p,fill=color)
        elif typ in ("rect","ellipse"):
            if len(p)!=2: raise ValueError("need 2 points for box")
            (d.rectangle if typ=="rect" else d.ellipse)(p,fill=color)
        else: raise ValueError(f"unknown operation {typ}")
    # Regions form one merged shape. No outline around every body part.
    for region in spec["regions"]:
        for op in region["ops"]: draw(op)
    for op in spec.get("details",[]): draw(op)
    if spec.get("outer_ink"):
        ink=ids[spec["outer_ink"]]
        mask=im.point(lambda p:255 if p else 0)
        # Four-connected, one-cell outside ink. Do not thicken internal joints.
        base=im.copy()
        for y in range(h):
            for x in range(w):
                if base.getpixel((x,y))==0 and any(0<=a<w and 0<=b<h and mask.getpixel((a,b)) for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1))):
                    im.putpixel((x,y),ink)
    for op in spec.get("finish",[]): draw(op)
    rows=["".join(glyphs[im.getpixel((x,y))] for x in range(w)) for y in range(h)]
    return rows

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec",type=Path); ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--window",nargs=4,type=int,metavar=("X","Y","W","H"))
    a=ap.parse_args(); spec=json.loads(a.spec.read_text()); rows=compile_figure(spec)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"figure.txt").write_text("\n".join(rows)+"\n")
    manifest={"width":spec["width"],"height":spec["height"],"palette":spec["palette"],"frames":[{"name":"figure","layers":[{"matrix":"figure.txt","x":0,"y":0}]}]}
    (a.out/"project.json").write_text(json.dumps(manifest,indent=2)+"\n")
    if a.window:
        x,y,w,h=a.window
        if w<1 or h<1 or w>16 or h>16 or x<0 or y<0 or x+w>spec["width"] or y+h>spec["height"]: raise ValueError("window out of range or >16×16")
        print("    "+"".join(str(i%10) for i in range(x,x+w)))
        for j in range(y,y+h): print(f"{j:02d}: "+rows[j][x:x+w])
    print(f"Compiled {len(rows[0])}×{len(rows)} native matrix: {a.out/'project.json'}")
if __name__=="__main__": main()
