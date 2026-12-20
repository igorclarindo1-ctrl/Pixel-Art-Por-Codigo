#!/usr/bin/env python3
"""Compile an authored cyclic limb-contact schedule (not animation frames)."""
import argparse
import json
from pathlib import Path


def compile_schedule(plan):
    count = plan.get("frames")
    if type(count) is not int or not 2 <= count <= 256:
        raise ValueError("frames must be an integer 2..256")
    limbs = plan.get("limbs")
    if not isinstance(limbs, dict) or not limbs or len(limbs) > 32:
        raise ValueError("limbs must be a mapping of 1..32 labels")
    rows = {}
    for name, spec in limbs.items():
        if not isinstance(name, str) or not name or not name.isprintable() or len(name) > 32:
            raise ValueError("limb labels must be printable, 1..32 characters")
        if not isinstance(spec, dict):
            raise ValueError(f"{name}: expected contact_start/contact_frames mapping")
        start, length = spec.get("contact_start"), spec.get("contact_frames")
        if type(start) is not int or not 0 <= start < count:
            raise ValueError(f"{name}: contact_start outside cycle")
        if type(length) is not int or not 1 <= length < count:
            raise ValueError(f"{name}: contact_frames must be 1..frames-1")
        rows[name] = [(i - start) % count < length for i in range(count)]
    frames = []
    for i in range(count):
        states = {name: "contact" if seq[i] else "swing" for name, seq in rows.items()}
        land = [name for name, seq in rows.items() if seq[i] and not seq[(i - 1) % count]]
        lift = [name for name, seq in rows.items() if not seq[i] and seq[(i - 1) % count]]
        frames.append({"frame": i, "states": states, "land": land, "lift": lift,
                       "support_count": sum(v == "contact" for v in states.values())})
    width = max(len(name) for name in rows)
    chart = [f"{name:>{width}}  " + "".join("#" if x else "." for x in seq)
             for name, seq in rows.items()]
    return {"frames": frames,
            "landing_beats": [{"frame": f["frame"], "limbs": f["land"]} for f in frames if f["land"]],
            "unsupported_frames": [f["frame"] for f in frames if not f["support_count"]],
            "support_counts": [f["support_count"] for f in frames],
            "chart": chart,
            "legend": "# planned contact; . planned swing (frame 0 at left; cyclic)",
            "limitations": "Authored discrete contact targets only; not a physically validated gait, pose generator, contact detector or motion quality score."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", type=Path, help="JSON with frames and limbs mappings")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    try:
        result = compile_schedule(json.loads(args.plan.read_text()))
    except (ValueError, TypeError, AttributeError, OSError) as exc:
        ap.error(str(exc))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print("\n".join(result["chart"]))
    print(result["legend"])


if __name__ == "__main__":
    main()
