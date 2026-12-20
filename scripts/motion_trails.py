#!/usr/bin/env python3
"""Review authored native landmark spacing over real frame durations, not inferred motion."""
import argparse
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw


def number(v, label):
    if type(v) not in (int, float) or not math.isfinite(v):
        raise ValueError(f"{label}: expected finite number")
    return v


def point(v, label, canvas=None):
    if not isinstance(v, list) or len(v) != 2:
        raise ValueError(f"{label}: expected two coordinates")
    x, y = [number(c, label) for c in v]
    if canvas and not (0 <= x < canvas[0] and 0 <= y < canvas[1]):
        raise ValueError(f"{label}: outside native canvas")
    if max(abs(x), abs(y)) > 100000:
        raise ValueError(f"{label}: extreme coordinates")
    return [x, y]


def add(a, b):
    return [a[0]+b[0], a[1]+b[1]]


def analyze(plan):
    canvas = point(plan["canvas"], "canvas")
    if any(type(v) is not int or not 1 <= v <= 512 for v in canvas):
        raise ValueError("canvas must be integer 1..512 per dimension")
    cyclic = plan.get("loop", False)
    if type(cyclic) is not bool:
        raise ValueError("loop must be boolean")
    displacement = point(plan.get("loop_displacement", [0, 0]), "loop_displacement")
    if not cyclic and displacement != [0, 0]:
        raise ValueError("loop_displacement is only for a loop")
    frames = plan["frames"]
    if not isinstance(frames, list) or not 2 <= len(frames) <= 128:
        raise ValueError("provide 2..128 ordered frame samples")
    seen, names, timeline, t = set(), None, [], 0
    for i, frame in enumerate(frames):
        name = frame["name"]
        if not isinstance(name, str) or not name or not name.isprintable() or len(name) > 64 or name in seen:
            raise ValueError(f"frame {i}: invalid or duplicate name")
        seen.add(name)
        duration = number(frame["duration_ms"], name + ".duration_ms")
        if not 0 < duration <= 60000:
            raise ValueError(f"{name}: duration must be positive and <=60000 ms")
        offset = point(frame.get("actor_offset", [0, 0]), name + ".actor_offset")
        pts = frame["points"]
        if not isinstance(pts, dict) or not 1 <= len(pts) <= 16 or any(
            not isinstance(k, str) or not k or not k.isprintable() or len(k)>32 for k in pts
        ):
            raise ValueError(f"{name}: expected 1..16 named landmark samples")
        if names is None:
            names = list(pts)
        if set(names) != set(pts):
            raise ValueError(f"{name}: inconsistent landmark IDs")
        local = {k: point(pts[k], f"{name}.{k}", canvas) for k in names}
        world = {k: add(v, offset) for k, v in local.items()}
        timeline.append({"index": i, "name": name, "start_ms": t, "duration_ms": duration,
                         "actor_offset": offset, "local": local, "world": world})
        t += duration
    trails = {}
    for track in names:
        transitions = []
        for i, a in enumerate(timeline):
            seam = i == len(timeline)-1
            if seam and not cyclic:
                break
            b = timeline[(i+1) % len(timeline)]
            entry = {"from_index": i, "to_index": b["index"], "duration_ms": a["duration_ms"], "seam": seam}
            for space in ("local", "world"):
                p = a[space][track]
                q = b[space][track]
                if space == "world" and seam:
                    q = add(q, displacement)
                delta = [q[j]-p[j] for j in range(2)]
                dist = math.hypot(*delta)
                entry[space] = {"delta_px": [round(c, 6) for c in delta], "distance_px": round(dist, 6),
                                "mean_speed_px_s": round(1000*dist/a["duration_ms"], 6),
                                "end_point": q}
            transitions.append(entry)
        trails[track] = transitions
    return {"canvas": canvas, "loop": cyclic, "loop_displacement": displacement,
            "total_display_ms": t, "timeline": timeline, "trails": trails,
            "limitations": "Supplied sample points only; distances are straight-line chords and mean values per interval, not continuous trajectories, acceleration estimates, or artistic scores. A non-loop final hold has no next sampled pose."}


def draw_report(report, space, zoom):
    timeline = report["timeline"]
    names = list(report["trails"])
    w, h = report["canvas"]
    points = [f[space][k] for f in timeline for k in names]
    if report["loop"]:
        points += [ts[-1][space]["end_point"] for ts in report["trails"].values()]
    xmin = math.floor(min(0, min(p[0] for p in points)))
    ymin = math.floor(min(0, min(p[1] for p in points)))
    xmax = math.ceil(max(w-1, max(p[0] for p in points)))
    ymax = math.ceil(max(h-1, max(p[1] for p in points)))
    if xmax-xmin > 1024 or ymax-ymin > 1024:
        raise ValueError("review extent exceeds 1024 pixels; use shorter segment or local space")
    padx = 22
    # Keep identical spatial scale/origin across the separate track panels.
    pw, ph = (xmax-xmin+1)*zoom+2*padx, (ymax-ymin+1)*zoom+72
    cols = min(3, len(names)); rows = math.ceil(len(names)/cols)
    if cols*pw*(rows*ph+34) > 25_000_000:
        raise ValueError("report too large; use a smaller zoom or fewer tracks")
    im = Image.new("RGB",(cols*pw, rows*ph+34),(21,28,37)); d = ImageDraw.Draw(im)
    d.text((10,10),f"{space.upper()} | sampled path, {report['total_display_ms']:g} ms display | labels = frame index",fill=(229,233,228))
    for idx, name in enumerate(names):
        ox=(idx%cols)*pw; oy=34+(idx//cols)*ph
        d.rectangle((ox+2,oy+2,ox+pw-3,oy+ph-3),outline=(57,76,86))
        d.text((ox+9,oy+9),name,fill=(233,229,207))
        def xy(v):
            return (round(ox+padx+(v[0]-xmin)*zoom),round(oy+38+(v[1]-ymin)*zoom))
        # Native sprite's local canvas, shown in both spaces for orientation.
        d.rectangle((*xy([0,0]),*xy([w-1,h-1])),outline=(48,67,78))
        for tr in report["trails"][name]:
            i=tr["from_index"]; a=timeline[i][space][name]; b=tr[space]["end_point"]
            d.line((xy(a),xy(b)),fill=(123,98,86) if tr["seam"] else (100,154,167),width=max(1,zoom//2))
        for i, frame in enumerate(timeline):
            x,y=xy(frame[space][name]); u=i/(len(timeline)-1)
            color=(int(97+140*u),int(207-70*u),int(203-90*u)); r=max(2,zoom//2)
            d.ellipse((x-r,y-r,x+r,y+r),fill=color)
            if len(timeline)<=20 or i==0 or i==len(timeline)-1 or i%max(1,len(timeline)//12)==0:
                d.text((x+3,y-10),str(i),fill=(235,239,232))
    return im


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan",type=Path)
    ap.add_argument("--out",required=True,type=Path)
    ap.add_argument("--space",choices=("local","world"),default="local")
    ap.add_argument("--zoom",type=int,default=5)
    args=ap.parse_args()
    try:
        if not 1 <= args.zoom <= 10:
            raise ValueError("zoom must be 1..10")
        report=analyze(json.loads(args.plan.read_text(encoding="utf-8")))
        pic=draw_report(report,args.space,args.zoom)
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/"motion_trails.json").write_text(json.dumps(report,indent=2)+"\n")
        pic.save(args.out/"motion_trails.png")
        print(f"Reviewed {len(report['timeline'])} samples and {len(report['trails'])} tracks; {report['total_display_ms']:g} ms display.")
    except (ValueError, TypeError, KeyError, OSError, AttributeError, OverflowError) as exc:
        ap.error(str(exc))


if __name__=="__main__":
    main()
