#!/usr/bin/env python3
"""Project original or authorized 3D joint coordinates into fixed pixel-space pose guides.
These are drafting aids, not rendered sprites or motion-capture animations."""
import argparse,json,math
from pathlib import Path
from PIL import Image,ImageDraw

def project(config):
    w,h=config["canvas"];px,py=config["pivot"];scale=config["pixels_per_unit"]
    yaw=math.radians(config.get("yaw_degrees",0));elev=math.radians(config.get("elevation_degrees",25))
    if type(w)!=int or type(h)!=int or not (1<=w<=512 and 1<=h<=512 and scale>0 and 0<=px<w and 0<=py<h):
        raise ValueError("Invalid canvas, pivot or scale.")
    def point(v):
        x,y,z=v
        cx=math.cos(yaw)*x+math.sin(yaw)*y
        depth=-math.sin(yaw)*x+math.cos(yaw)*y
        sy=z*math.cos(elev)-depth*math.sin(elev)
        return [round(px+cx*scale),round(py-sy*scale)]
    results={}
    for frame in config["poses"]:
        name=frame["name"]
        if name in results:raise ValueError("Duplicate pose name.")
        joints={k:point(v) for k,v in frame["joints"].items()}
        for a,b in config["bones"]:
            if a not in joints or b not in joints:raise ValueError(f"Missing joint in {name}: {a}/{b}")
        results[name]=joints
    if not results:raise ValueError("No poses.")
    return results

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("source",type=Path);a.add_argument("--out",type=Path,required=True);a.add_argument("--zoom",type=int,default=6);p=a.parse_args()
    try:
        cfg=json.loads(p.source.read_text());w,h=cfg["canvas"];px,py=cfg["pivot"];poses=project(cfg)
        if not 1<=p.zoom<=12 or w*h*len(poses)*p.zoom**2>16_000_000:raise ValueError("Guide preview too large.")
        p.out.mkdir(parents=True,exist_ok=True)
        result={"canvas":[w,h],"pivot":[px,py],"yaw":cfg.get("yaw_degrees",0),"elevation":cfg.get("elevation_degrees",25),"poses":poses,"off_canvas":{n:[j for j,(x,y) in joints.items() if not(0<=x<w and 0<=y<h)] for n,joints in poses.items()}}
        (p.out/"landmarks.json").write_text(json.dumps(result,indent=2)+"\n")
        sheet=Image.new("RGB",(w*len(poses),h),(26,30,39))
        for i,(name,joints) in enumerate(poses.items()):
            guide=Image.new("RGB",(w,h),(26,30,39));d=ImageDraw.Draw(guide)
            d.line((0,py,w-1,py),fill=(63,79,82));d.line((px,0,px,h-1),fill=(63,79,82))
            for j,k in cfg["bones"]:
                d.line((tuple(joints[j]),tuple(joints[k])),fill=(146,181,183))
            for key,(x,y) in joints.items():
                d.point((x,y),fill=(255,202,104))
            sheet.paste(guide,(i*w,0))
        sheet.resize((sheet.width*p.zoom,sheet.height*p.zoom),Image.Resampling.NEAREST).save(p.out/"pose_guides.png")
        print(json.dumps(result,indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:a.exit(2,f"Pose guide error: {e}\n")
if __name__=="__main__":main()
