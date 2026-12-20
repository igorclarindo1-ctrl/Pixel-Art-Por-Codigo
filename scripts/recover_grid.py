#!/usr/bin/env python3
"""Recover a verified exact nearest-neighbor native grid from an aligned image crop."""
import argparse,json
from pathlib import Path
from PIL import Image

def recover(im, max_scale=16, scale=None):
    if not 1<=max_scale<=64: raise ValueError("max_scale outside 1..64")
    im=im.convert("RGBA")
    w,h=im.size
    if min(w,h)<1: raise ValueError("empty crop")
    # Zero information for a single flat-color crop; never label it a verified scale.
    if im.getextrema()==tuple((x,x) for x in im.getpixel((0,0))):
        raise ValueError("flat-color crop: insufficient pixel transitions")
    trials=[scale] if scale is not None else list(range(min(max_scale,w,h),1,-1))
    for s in trials:
        if not isinstance(s,int) or not 1<=s<=64: raise ValueError("invalid scale")
        if w%s or h%s: continue
        # center-sampling is exact iff all source blocks are uniform.
        native=im.resize((w//s,h//s),Image.Resampling.NEAREST)
        if native.resize((w,h),Image.Resampling.NEAREST).tobytes()==im.tobytes():
            return native,s
    if scale is not None: raise ValueError(f"crop does not match exact {scale}x blocks")
    return im,1

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image",type=Path)
    ap.add_argument("--box",nargs=4,type=int,metavar=("LEFT","TOP","RIGHT","BOTTOM"))
    ap.add_argument("--scale",type=int)
    ap.add_argument("--max-scale",type=int,default=16)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--report",type=Path)
    a=ap.parse_args()
    original=Image.open(a.image)
    box=a.box or [0,0,*original.size]
    l,t,r,b=box
    if not (0<=l<r<=original.width and 0<=t<b<=original.height):ap.error("invalid crop box")
    crop=original.crop(box)
    native,s=recover(crop,a.max_scale,a.scale)
    a.out.parent.mkdir(parents=True,exist_ok=True); native.save(a.out)
    report={"source_size":list(original.size),"crop_box":box,"crop_size":list(crop.size),"verified_exact_factor":s,"native_size":list(native.size),"exact_comparison":True,"note":"Factor 1 means no larger exact aligned grid found; it does not prove native pixel size. Background and sprite are not separated."}
    if a.report:a.report.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
