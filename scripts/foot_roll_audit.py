#!/usr/bin/env python3
"""Audit manually annotated heel/forefoot contacts in projected coordinates."""
import argparse
import json
import math
from pathlib import Path
import sys
from motion_audit import point, add

ANCHORS = ("heel", "toe")

def audit(plan, max_slip=1.0):
    if not math.isfinite(max_slip) or max_slip < 0:
        raise ValueError("max-slip must be nonnegative and finite")
    canvas = point(plan["canvas"], "canvas", integer=True)
    if min(canvas) < 1:
        raise ValueError("canvas dimensions must be positive")
    displacement = point(plan["loop_displacement"], "loop_displacement")
    gait = plan.get("gait", "walk")
    if gait not in ("walk", "other"):
        raise ValueError("gait must be walk or other")
    frames = plan["frames"]
    if not isinstance(frames, list) or len(frames)<2:
        raise ValueError("need at least two frames")
    names, ids, duration, support = set(), None, 0, []
    for i, f in enumerate(frames):
        name = f["name"]
        if not isinstance(name, str) or not name or name in names:
            raise ValueError(f"invalid or repeated frame name: {i}")
        names.add(name)
        ms = f["duration_ms"]
        if type(ms) not in (int,float) or not math.isfinite(ms) or ms<=0:
            raise ValueError(f"{name}: invalid duration_ms")
        duration+=ms
        point(f["actor_offset"], f"{name}.actor_offset")
        feet = f["feet"]
        if not isinstance(feet,dict) or not feet:
            raise ValueError(f"{name}: feet must map IDs to records")
        if ids is None: ids=sorted(feet)
        if sorted(feet)!=ids:
            raise ValueError(f"{name}: inconsistent feet IDs")
        modes={}
        for k, f0 in feet.items():
            for anchor in ANCHORS:
                point(f0[anchor], f"{name}.{k}.{anchor}",canvas,integer=True)
            p=f0["planted"]
            if not isinstance(p,list) or any(v not in ANCHORS for v in p) or len(set(p))!=len(p):
                raise ValueError(f"{name}.{k}: planted must be a unique subset of heel/toe")
            modes[k]="flat" if len(p)==2 else p[0] if p else "swing"
        support.append({"name":name,"modes":modes,"support_count":sum(v!="swing" for v in modes.values())})
    checks, switches, violations = [], [], []
    for i, a in enumerate(frames):
        seam=i==len(frames)-1
        b=frames[(i+1)%len(frames)]
        bo=add(b["actor_offset"],displacement) if seam else b["actor_offset"]
        for k in ids:
            fa,fb=a["feet"][k],b["feet"][k]
            pa,pb=set(fa["planted"]),set(fb["planted"])
            common=pa&pb
            if pa and pb and not common:
                switches.append({"from":a["name"],"to":b["name"],"foot":k,
                                 "seam":seam,"note":"no common planted anchor to measure"})
            for anchor in sorted(common):
                world_a=add(fa[anchor],a["actor_offset"])
                world_b=add(fb[anchor],bo)
                slip=math.dist(world_a,world_b)
                rec={"from":a["name"],"to":b["name"],"foot":k,"anchor":anchor,
                     "seam":seam,"slip_px":round(slip,6)}
                checks.append(rec)
                if slip>max_slip+1e-9: violations.append(rec)
    unsupported=[r["name"] for r in support if r["support_count"]==0]
    missing=sorted({(k,p) for f in frames for k in ids for p in f["feet"][k]["planted"]}
                   - {(r["foot"],r["anchor"]) for r in checks})
    unmeasured_feet=sorted(set(ids)-{r["foot"] for r in checks})
    return {"cycle_ms":duration,"frames":len(frames),"max_slip_px":max_slip,
            "support_by_frame":support,"unsupported_frames":unsupported,
            "contact_transitions":checks,"violations":violations,
            "anchor_switches_without_shared_sample":switches,
            "unmeasured_planted_anchors":[list(m) for m in missing],
            "unmeasured_feet":unmeasured_feet,
            "pass":bool(checks) and not violations and not unmeasured_feet and not missing
                   and not (gait=="walk" and unsupported) and not switches,
            "limitations":"Only discrete annotated projected contacts. No inference of pose, balance, hidden depth or continuous contact. Unmeasured contacts/switches are inconclusive, not physical violations."}

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("plan",type=Path)
    cli.add_argument("--max-slip",type=float,default=1)
    args=cli.parse_args()
    try:
        result=audit(json.loads(args.plan.read_text()),args.max_slip)
    except (KeyError,ValueError,TypeError,OSError,OverflowError) as ex:
        print(f"Invalid foot plan: {ex}",file=sys.stderr)
        return 1
    print(json.dumps(result,indent=2))
    return 0 if result["pass"] else 2

if __name__=="__main__": sys.exit(main())
