#!/usr/bin/env python3
"""Compare native sprites without resampling their pixel content."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("sprites",nargs="+",type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--scale",type=int,default=5)
    p.add_argument("--head-rows",type=int,default=24)
    a=p.parse_args()
    if not(1<=a.scale<=12 and 1<=len(a.sprites)<=10 and 1<=a.head_rows<=128):
        p.error("invalid scale, count or head rows")
    images=[Image.open(f).convert("RGBA") for f in a.sprites]
    if any(im.width>128 or im.height>128 for im in images): p.error("use native sprites <=128×128")
    w=max(im.width for im in images); h=max(im.height for im in images)
    s=a.scale; gap=14; label=24; col=max(128,w*s+2*gap+8)
    # Native size at the top; same zoom for every sprite and silhouette; face crop.
    heights=[h+18,h*s+18,h*s+18,a.head_rows*s+18]
    out=Image.new("RGB",(len(images)*col,sum(heights)+label+gap*5),(239,237,227))
    d=ImageDraw.Draw(out)
    for idx,(f,im) in enumerate(zip(a.sprites,images)):
        x=idx*col
        d.text((x+gap,6),f.stem[:22],fill=(52,45,52))
        def place(pic,y,scale=1,background=(214,210,200)):
            sz=(pic.width*scale,pic.height*scale)
            panel=Image.new("RGBA",(col-2*gap,(h if pic.height==im.height else a.head_rows)*scale),background+(255,))
            pic=pic.resize(sz,Image.Resampling.NEAREST)
            panel.alpha_composite(pic,((panel.width-pic.width)//2,(panel.height-pic.height)//2))
            out.paste(panel.convert("RGB"),(x+gap,y))
        y=label+gap
        d.text((x+gap,y),"1x native",fill=(52,45,52)); place(im,y+18); y+=heights[0]+gap
        d.text((x+gap,y),f"{s}x native grid",fill=(52,45,52)); place(im,y+18,s,(185,177,166)); y+=heights[1]+gap
        d.text((x+gap,y),"Silhouette",fill=(52,45,52))
        sil=Image.new("RGBA",im.size,(42,38,47,255)); sil.putalpha(im.getchannel("A")); place(sil,y+18,s,(237,231,220)); y+=heights[2]+gap
        d.text((x+gap,y),"Head crop",fill=(52,45,52))
        box=im.getbbox(); top=box[1] if box else 0
        crop=im.crop((0,top,im.width,min(top+a.head_rows,im.height)))
        # use padding for consistent row heights
        face=Image.new("RGBA",(im.width,a.head_rows)); face.alpha_composite(crop,(0,0)); place(face,y+18,s,(185,177,166))
    a.out.parent.mkdir(parents=True,exist_ok=True); out.save(a.out)
if __name__=="__main__": main()
