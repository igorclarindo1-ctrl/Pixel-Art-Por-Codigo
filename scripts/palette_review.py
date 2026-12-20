#!/usr/bin/env python3
"""Review opaque indexed palette colors, ramps and adjacency pairs without changing art."""
import argparse
import colorsys
import itertools
import json
import math
from pathlib import Path
from PIL import Image, ImageColor, ImageDraw

def linear(c):
    c /= 255
    return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4

def srgb(c):
    return round(255*(12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055))

def color_info(value):
    rgba = ImageColor.getcolor(value,"RGBA")
    if rgba[3] != 255:
        raise ValueError("Palette review requires opaque colors; composite translucent colors separately")
    r,g,b = rgba[:3]
    rl,gl,bl = map(linear,(r,g,b))
    lum = 0.2126*rl + 0.7152*gl + 0.0722*bl
    l=(0.4122214708*rl+0.5363325363*gl+0.0514459929*bl)**(1/3)
    m=(0.2119034982*rl+0.6806995451*gl+0.1073969566*bl)**(1/3)
    s=(0.0883024619*rl+0.2817188376*gl+0.6299787005*bl)**(1/3)
    lab=(0.2104542553*l+0.7936177850*m-0.0040720468*s,
         1.9779984951*l-2.4285922050*m+0.4505937099*s,
         0.0259040371*l+0.7827717662*m-0.8086757660*s)
    h,s,v = colorsys.rgb_to_hsv(r/255,g/255,b/255)
    return {"hex":f"#{r:02X}{g:02X}{b:02X}","rgb":[r,g,b],"hsv":[h*360,s,v],
            "luminance":lum,"gray_srgb":srgb(lum),"oklab":lab}

def compare(a,b,colors):
    x,y = colors[a],colors[b]
    return {"a":a,"b":b,"distance_oklab":round(math.dist(x["oklab"],y["oklab"]),6),
            "delta_lightness":round(y["oklab"][0]-x["oklab"][0],6),
            "luminance_contrast_ratio":round((max(x["luminance"],y["luminance"])+.05)/
                                              (min(x["luminance"],y["luminance"])+.05),4)}

def review(raw,plan,near):
    if not math.isfinite(near) or near < 0:
        raise ValueError("--near must be finite and nonnegative")
    palette = raw.get("palette",raw)
    if not isinstance(palette,dict) or not 1<=len(palette)<=94:
        raise ValueError("Expected 1..94 indexed palette entries")
    if any(not isinstance(k,str) or len(k)!=1 or not 33<=ord(k)<=126 or k=="." for k in palette):
        raise ValueError("Expected printable one-character glyphs except dot")
    colors={k:color_info(v) for k,v in palette.items()}
    pairs=[compare(a,b,colors) for a,b in itertools.combinations(colors,2)]
    close=sorted([p for p in pairs if p["distance_oklab"]<=near],key=lambda p:p["distance_oklab"])
    duplicates=[p for p in pairs if colors[p["a"]]["hex"]==colors[p["b"]]["hex"]]
    ramps={}
    for name, glyphs in plan.get("ramps",{}).items():
        if not isinstance(glyphs,list) or not glyphs or len(glyphs)>94:
            raise ValueError(f"Invalid ramp: {name}")
        if any(g not in colors for g in glyphs):
            raise ValueError(f"Unknown glyph in ramp: {name}")
        steps=[compare(a,b,colors) for a,b in zip(glyphs,glyphs[1:])]
        ramps[name]={"glyphs":glyphs,"steps":steps,
                     "nonincreasing_steps":[x for x in steps if x["delta_lightness"]<=0]}
    roles=[]
    for item in plan.get("pairs",[]):
        roles.append({"name":item["name"],**compare(item["a"],item["b"],colors)})
    nearest={}
    for k in colors:
        candidates=[p for p in pairs if k in (p["a"],p["b"])]
        nearest[k]=min(candidates,key=lambda p:p["distance_oklab"]) if candidates else None
    return {"colors":colors,"ramps":ramps,"role_pairs":roles,"duplicates":duplicates,
            "near_threshold":near,"close_pairs":close,"nearest_glyph_pairs":nearest,
            "note":"Diagnostics only; no universal aesthetic contrast or OKLab-distance threshold."}

def sheet(report,out):
    colors=report["colors"]
    rows=[]
    for name,r in report["ramps"].items():
        rows.extend((name,r["glyphs"][i:i+12]) for i in range(0,len(r["glyphs"]),12))
    all_keys=list(colors)
    rows.extend(("palette",all_keys[i:i+12]) for i in range(0,len(all_keys),12))
    if len(rows)>100:
        raise ValueError("Palette sheet too large")
    width=150+60*max(len(gs) for _,gs in rows)
    im=Image.new("RGB",(width,30+len(rows)*86),(30,34,43))
    d=ImageDraw.Draw(im);d.text((8,8),"COLOR / LUMINANCE GRAY",fill="#E7E8ED")
    for i,(name,gs) in enumerate(rows):
        y=30+86*i
        d.text((8,y+12),str(name)[:21],fill="#E7E8ED")
        for j,g in enumerate(gs):
            x=150+j*60;c=colors[g];rgb=tuple(c["rgb"]); gray=c["gray_srgb"]
            d.rectangle((x,y,x+55,y+30),fill=rgb)
            d.rectangle((x,y+31,x+55,y+51),fill=(gray,)*3)
            d.text((x+2,y+54),g+" "+c["hex"],fill="#E7E8ED")
    im.save(out)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("palette",type=Path);p.add_argument("--plan",type=Path)
    p.add_argument("--out",required=True,type=Path);p.add_argument("--near",type=float,default=0.04)
    args=p.parse_args()
    try:
        raw=json.loads(args.palette.read_text(encoding="utf-8"))
        plan=json.loads(args.plan.read_text(encoding="utf-8")) if args.plan else {}
        report=review(raw,plan,args.near)
        args.out.mkdir(parents=True,exist_ok=True)
        sheet(report,args.out/"swatches.png")
        (args.out/"palette_review.json").write_text(json.dumps(report,indent=2)+"\n")
        print(f"{len(report['colors'])} colors; {len(report['duplicates'])} duplicate pairs; {len(report['close_pairs'])} close pairs; inspect swatches.png and palette_review.json.")
    except (ValueError,KeyError,TypeError,AttributeError,OSError,OverflowError) as e:
        p.exit(2,f"Palette review error: {e}\n")

if __name__=="__main__":main()
