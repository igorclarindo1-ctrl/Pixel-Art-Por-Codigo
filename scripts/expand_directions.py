#!/usr/bin/env python3
"""Arrange authored idle views and optionally construct explicit mirrored drafts."""
import argparse
import json
import math
from pathlib import Path
from render import inside, integer, require

ORDER = ("n", "ne", "e", "se", "s", "sw", "w", "nw")
MIRRORS = {"sw": "se", "w": "e", "nw": "ne"}

def expand(source, out, confirm, axis=None):
    source, out = Path(source).resolve(), Path(out).resolve()
    require(not out.exists() or (out.is_dir() and not any(out.iterdir())), "Use a fresh output directory.")
    cfg = json.loads(source.read_text(encoding="utf-8"))
    w = integer(cfg["width"], 1, 512, "width")
    h = integer(cfg["height"], 1, 512, "height")
    frames = cfg["frames"]
    require(isinstance(frames, list) and 5 <= len(frames) <= 8, "Provide 5–8 directional idle frames.")
    by_name = {}
    for f in frames:
        name=f["name"]
        require(name in ORDER and name not in by_name, "Use unique names n, ne, e, se, s, sw, w, nw.")
        by_name[name]=f
    missing=[n for n in ORDER if n not in by_name]
    require(all(n in MIRRORS and MIRRORS[n] in by_name for n in missing),
            "Author n, ne, e, se, s before expanding their mirrors.")
    require(not missing or confirm, "Missing optional mirrored views; pass --confirm-mirror only after symmetry/lighting review.")
    axis=w/2 if axis is None else axis
    require(math.isfinite(axis) and 0 <= axis <= w and float(2*axis).is_integer(),
            "Axis must be a pixel edge or center in [0,width].")
    staged={}
    result=[]
    for direction in ORDER:
        flipped=direction not in by_name
        src=by_name[MIRRORS[direction] if flipped else direction]
        f={**src, "name":direction, "layers":[]}
        require(isinstance(src["layers"],list) and src["layers"], f"No layers in {direction}.")
        for i,layer in enumerate(src["layers"]):
            rows=inside(source.parent, layer["matrix"]).read_text(encoding="utf-8").splitlines()
            require(rows and rows[0] and all(len(r)==len(rows[0]) for r in rows), "Nonrectangular or empty matrix.")
            require(all(c=="." or c in cfg["palette"] for r in rows for c in r), "Unknown glyph in matrix.")
            lw,lh=len(rows[0]),len(rows)
            x=integer(layer.get("x",0),0,w-1,"layer x"); y=integer(layer.get("y",0),0,h-1,"layer y")
            require(x+lw <= w and y+lh <= h, "Source layer exceeds canvas.")
            if flipped:
                x=int(2*axis-x-lw)
                require(0 <= x and x+lw <= w, "Mirrored layer exceeds canvas; check axis and margins.")
                rows=[r[::-1] for r in rows]
            filename=f"{direction}_{i:02d}.txt"
            staged[filename]="\n".join(rows)+"\n"
            f["layers"].append({**layer,"matrix":filename,"x":x,"y":y})
        result.append(f)
    out.mkdir(parents=True,exist_ok=True)
    for name,rows in staged.items():
        (out/name).write_text(rows,encoding="utf-8")
    (out/"project.json").write_text(json.dumps({**cfg,"frames":result},indent=2)+"\n",encoding="utf-8")
    report={"order":list(ORDER),"axis_x_pixel_edges":axis,
            "authored":[n for n in ORDER if n in by_name],
            "mirrored_drafts":{n:MIRRORS[n] for n in missing},
            "needs_visual_review":True,
            "note":"Review body/costume asymmetry, handedness, facial orientation and world lighting before approval."}
    (out/"turnaround_review.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--confirm-mirror",action="store_true",help="Only after artistic symmetry and lighting assessment.")
    p.add_argument("--axis",type=float,help="Vertical mirror axis in pixel-edge coordinates (default width/2).")
    a=p.parse_args()
    try:
        expand(a.project,a.out,a.confirm_mirror,a.axis)
    except (ValueError,KeyError,TypeError,OSError) as e:
        p.exit(2,f"Turnaround error: {e}\n")
if __name__=="__main__":
    main()
