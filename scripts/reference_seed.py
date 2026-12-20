#!/usr/bin/env python3
"""Prepare a user-owned concept or original 3D render as an editable indexed draft.
This is a hybrid source conversion, not art authored from scratch."""
import argparse,json,math,string
from pathlib import Path
from PIL import Image,ImageColor
SYMBOLS=string.ascii_letters+string.digits+"!#$%&()*+,-/:;<=>?@[]^_{}~"

def pixels_of(image):
    return image.get_flattened_data() if hasattr(image,"get_flattened_data") else image.getdata()

def oklab(rgb):
    def lin(v):
        v=v/255
        return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    r,g,b=map(lin,rgb[:3])
    l=(.4122214708*r+.5363325363*g+.0514459929*b)**(1/3)
    m=(.2119034982*r+.6806995451*g+.1073969566*b)**(1/3)
    s=(.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    return (.2104542553*l+.793617785*m-.0040720468*s,1.9779984951*l-2.428592205*m+.4505937099*s,.0259040371*l+.7827717662*m-.808675766*s)
def parse_palette(path):
    raw=json.loads(path.read_text())
    if "palette" in raw: raw=raw["palette"]
    if not isinstance(raw,dict) or not raw: raise ValueError("Palette must be a nonempty glyph-to-hex mapping.")
    out={}
    for k,v in raw.items():
        if len(k)!=1 or k=="." or not k.isascii() or not k.isprintable() or k.isspace(): raise ValueError(f"Invalid glyph: {k!r}")
        rgb=ImageColor.getcolor(v,"RGBA")
        if rgb[3]!=255: raise ValueError("Reference palette colors must be opaque.")
        out[k]=rgb[:3]
    return out

def derive_palette(pixels,count):
    # Adaptive, opaque-only median cut. No dithering. Treat this as a proposed palette.
    sample=Image.new("RGB",(len(pixels),1));sample.putdata(pixels)
    q=sample.quantize(colors=count,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    pal=q.getpalette()
    used=sorted(set(pixels_of(q)))
    rgb=[tuple(pal[3*i:3*i+3]) for i in used]
    rgb=sorted(set(rgb),key=lambda v:oklab(v))
    return dict(zip(SYMBOLS,rgb))

def seed(args):
    if not args.owned_source: raise ValueError("Use only authorized own source art; pass --owned-source to confirm.")
    w,h=args.width,args.canvas_height
    if not (1<=w<=512 and 1<=h<=512 and 1<=args.height<=h and 1<=args.alpha<=254 and 2<=args.colors<=len(SYMBOLS)):
        raise ValueError("Invalid dimensions, alpha or color count.")
    im=Image.open(args.image).convert("RGBA")
    mask=im.getchannel("A").point(lambda a:255 if a>=args.alpha else 0)
    box=mask.getbbox()
    if not box: raise ValueError("No opaque subject at requested threshold.")
    if box==(0,0,im.width,im.height) and mask.getextrema()==(255,255):
        raise ValueError("Source has no transparent background. Use an authorized transparent cutout; no automatic background guessing.")
    im=im.crop(box)
    # Normalize height and preserve source aspect. Use BOX area sampling for reduction,
    # then exact binary alpha; any missing edge rows are cropped and resampled to requested height.
    target_w=max(1,round(im.width*args.height/im.height))
    if target_w>w: raise ValueError("Subject is too wide for canvas at requested height.")
    def resample(src,tw,th):
        return src.resize((tw,th),Image.Resampling.BOX if tw<=src.width and th<=src.height else Image.Resampling.NEAREST)
    thumb=resample(im,target_w,args.height)
    tmask=thumb.getchannel("A").point(lambda a:255 if a>=args.alpha else 0)
    bounds=tmask.getbbox()
    if not bounds: raise ValueError("Subject vanished after reduction; reduce threshold.")
    thumb=thumb.crop(bounds)
    # If AA caused boundary loss, normalize only this low-resolution draft, by nearest.
    # Preserve intended width/height ratio as closely as integer pixels allow.
    if thumb.height!=args.height:
        thumb=thumb.resize((max(1,round(thumb.width*args.height/thumb.height)),args.height),Image.Resampling.NEAREST)
    if thumb.width>w: raise ValueError("Normalized subject exceeds canvas.")
    alpha=thumb.getchannel("A")
    if alpha.point(lambda a:255 if a>=args.alpha else 0).getbbox()[1::2]!=(0,args.height):
        raise ValueError("Unable to preserve visible height; adjust threshold.")
    pixels=[p[:3] for p in pixels_of(thumb) if p[3]>=args.alpha]
    pal=parse_palette(args.palette) if args.palette else derive_palette(pixels,args.colors)
    labs={k:oklab(rgb) for k,rgb in pal.items()}
    cache={}
    def glyph(rgb):
        if rgb not in cache:
            lab=oklab(rgb)
            cache[rgb]=min(labs,key=lambda k:sum((x-y)**2 for x,y in zip(lab,labs[k])))
        return cache[rgb]
    rows=[["."]*w for _ in range(h)]
    x0=(w-thumb.width)//2
    bottom=args.bottom if args.bottom is not None else (h+args.height)//2
    y0=bottom-args.height
    if y0<0 or bottom>h: raise ValueError("Bottom is exclusive and must keep subject inside canvas.")
    for y in range(thumb.height):
        for x in range(thumb.width):
            p=thumb.getpixel((x,y))
            if p[3]>=args.alpha:rows[y+y0][x+x0]=glyph(p[:3])
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    if any((out/f).exists() for f in ["draft.txt","project.json","seed_metadata.json"]): raise ValueError("Use a fresh output directory to avoid overwriting edited matrices.")
    (out/"draft.txt").write_text("\n".join("".join(row) for row in rows)+"\n")
    manifest={"width":w,"height":h,"palette":{k:"#%02x%02x%02x"%v for k,v in pal.items()},"frames":[{"name":"draft","layers":[{"matrix":"draft.txt"}]}]}
    (out/"project.json").write_text(json.dumps(manifest,indent=2)+"\n")
    (out/"seed_metadata.json").write_text(json.dumps({"origin":"authorized-reference-derived draft; needs hand cleanup and modular separation","source_name":args.image.name,"source_bbox":box,"visible_height":args.height,"exclusive_bottom":bottom,"alpha_threshold":args.alpha,"palette_mode":"fixed" if args.palette else "adaptive"},indent=2)+"\n")
    print(f"Indexed draft: {w}×{h}, {args.height} visible pixels, {len(pal)} colors; revise matrix before production.")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image",type=Path);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--owned-source",action="store_true");p.add_argument("--width",type=int,default=48)
    p.add_argument("--canvas-height",type=int,default=68);p.add_argument("--height",type=int,required=True)
    p.add_argument("--bottom",type=int);p.add_argument("--alpha",type=int,default=128)
    p.add_argument("--colors",type=int,default=32);p.add_argument("--palette",type=Path)
    try:seed(p.parse_args())
    except (ValueError,OSError,TypeError,KeyError) as e:p.exit(2,f"Seed error: {e}\n")
if __name__=="__main__":main()
