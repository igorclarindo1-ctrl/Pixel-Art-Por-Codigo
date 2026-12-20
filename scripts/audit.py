#!/usr/bin/env python3
"""Inspect a native sprite: geometry, alpha, connectivity, palette and grid review."""
import argparse,json,collections
from pathlib import Path
from PIL import Image,ImageDraw,ImageColor,ImageFont

def pixels_of(image):
    return image.get_flattened_data() if hasattr(image,"get_flattened_data") else image.getdata()

def inspect(args):
    im=Image.open(args.image).convert("RGBA");w,h=im.size
    if w*h>1_000_000:raise ValueError("Expected native sprite, not a large preview.")
    data=list(pixels_of(im));opaque={(x,y) for y in range(h) for x in range(w) if data[y*w+x][3]>0}
    if not opaque:raise ValueError("Fully transparent image.")
    counts=collections.Counter(data[y*w+x] for x,y in opaque)
    colors={k:v for k,v in counts.items()}
    def n4(x,y):return [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]
    def n8(x,y):return [(x+dx,y+dy) for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy]
    remaining=set(opaque);parts=[]
    while remaining:
        seed=min(remaining);remaining.remove(seed);stack=[seed];count=1
        while stack:
            x,y=stack.pop()
            for point in n8(x,y):
                if point in remaining:
                    remaining.remove(point);stack.append(point);count+=1
        parts.append(count)
    singleton=[]
    for x,y in sorted(opaque):
        c=data[y*w+x]
        if not any((a,b) in opaque and data[b*w+a]==c for a,b in n8(x,y)):
            singleton.append([x,y])
    bbox=im.getchannel("A").getbbox()
    full_alpha=not any(0<px[3]<255 for px in data)
    palette={}
    if args.manifest:
        cfg=json.loads(args.manifest.read_text());palette={k:ImageColor.getcolor(v,"RGBA") for k,v in cfg["palette"].items()}
        if cfg.get("outline"):palette["*"]=ImageColor.getcolor(cfg["outline"],"RGBA")
    reverse={v:k for k,v in palette.items()}
    extras=sorted([list(c) for c in colors if palette and c not in reverse])
    errors=[]
    if args.expected_height is not None and bbox[3]-bbox[1]!=args.expected_height:errors.append("Visible height differs.")
    if args.expected_size and f"{w}x{h}"!=args.expected_size.lower():errors.append("Canvas differs.")
    if not full_alpha:errors.append("Non-binary alpha present.")
    if extras:errors.append("Colors outside supplied palette.")
    reports={"size":[w,h],"bounds_exclusive":bbox,"visible_size":[bbox[2]-bbox[0],bbox[3]-bbox[1]],"binary_alpha":full_alpha,"opaque_colors":len(colors),"visible_pixels":len(opaque),"component_sizes_8_connected":sorted(parts,reverse=True),"isolated_same_color_pixels":singleton,"edge_clipped_or_touching":bbox[0]==0 or bbox[1]==0 or bbox[2]==w or bbox[3]==h,"off_palette":extras,"errors":errors,"note":"Connectivity and single-pixel flags are review prompts, not artistic defects; do not auto-delete accents."}
    if args.compare:
        other=Image.open(args.compare).convert("RGBA")
        if other.size!=im.size:raise ValueError("Comparison must have same canvas.")
        od=list(pixels_of(other))
        reports["compare_changed_pixels"]=sum(bool(a!=b and (a[3] or b[3])) for a,b in zip(data,od))
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/"audit.json").write_text(json.dumps(reports,indent=2)+"\n")
    # Dual-background actual-size and enlarged inspection; no game asset modification.
    z=8 if max(w,h)<=100 else 2
    if w*h*z*z>16_000_000:raise ValueError("Preview too large.")
    panel=Image.new("RGB",(w*z*2,h*z))
    for i,bg in enumerate([(36,39,48),(225,218,198)]):
        base=Image.new("RGB",(w,h),bg);base.paste(im,mask=im.getchannel("A"))
        panel.paste(base.resize((w*z,h*z),Image.Resampling.NEAREST),(i*w*z,0))
    panel.save(args.out/"dual_background.png")
    if max(w,h)<=128:
        # coordinate index overlay for targeted matrix editing
        cell=16; margin=20
        grid=Image.new("RGB",(w*cell+margin,h*cell+margin),(25,28,34));d=ImageDraw.Draw(grid)
        font=ImageFont.load_default()
        for y in range(h):
            if y%4==0:d.text((0,margin+y*cell+2),str(y),fill="white",font=font)
            for x in range(w):
                if y==0 and x%4==0:d.text((margin+x*cell+1,3),str(x),fill="white",font=font)
                px=data[y*w+x];xx=margin+x*cell;yy=margin+y*cell
                rgb=px[:3] if px[3] else (53,57,64)
                d.rectangle((xx,yy,xx+cell-1,yy+cell-1),fill=rgb,outline=(78,80,85))
                if px[3] and px in reverse:
                    bright=sum(rgb)/3>140
                    d.text((xx+4,yy+2),reverse[px],fill="black" if bright else "white",font=font)
        grid.save(args.out/"indexed_grid.png")
    print(json.dumps({k:v for k,v in reports.items() if k!="isolated_same_color_pixels"},indent=2))
    return 1 if errors else 0
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image",type=Path);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path);p.add_argument("--expected-height",type=int)
    p.add_argument("--expected-size");p.add_argument("--compare",type=Path)
    try:raise SystemExit(inspect(p.parse_args()))
    except (ValueError,OSError,KeyError,TypeError) as e:p.exit(2,f"Audit error: {e}\n")
if __name__=="__main__":main()
