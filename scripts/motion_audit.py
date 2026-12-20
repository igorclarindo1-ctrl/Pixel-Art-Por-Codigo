#!/usr/bin/env python3
"""Measure annotated persistent foot contact in projected world coordinates."""
import argparse
import json
import math
import sys
from pathlib import Path


def point(value, name, canvas=None, integer=False):
    if (not isinstance(value, list) or len(value) != 2
            or any(type(x) not in (int, float) or not math.isfinite(x) for x in value)):
        raise ValueError(f"{name}: expected two finite numbers")
    if integer and any(int(x) != x for x in value):
        raise ValueError(f"{name}: expected integer pixel coordinates")
    if canvas and not all(0 <= x < size for x, size in zip(value, canvas)):
        raise ValueError(f"{name}: point outside canvas {canvas}")
    return value


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def audit(plan, max_slip=1.0):
    if not math.isfinite(max_slip) or max_slip < 0:
        raise ValueError("max-slip must be finite and nonnegative")
    canvas = point(plan["canvas"], "canvas", integer=True)
    if min(canvas) < 1:
        raise ValueError("canvas dimensions must be positive")
    point(plan["pivot"], "pivot", canvas, integer=True)
    displacement = point(plan["loop_displacement"], "loop_displacement")
    frames = plan["frames"]
    if not isinstance(frames, list) or len(frames) < 2:
        raise ValueError("a cycle needs at least two frame records")
    names, foot_ids, duration, supports = set(), None, 0.0, []
    for i, frame in enumerate(frames):
        name = frame["name"]
        if not isinstance(name, str) or not name or name in names:
            raise ValueError(f"frame {i}: names must be nonempty and unique")
        names.add(name)
        ms = frame["duration_ms"]
        if type(ms) not in (int, float) or not math.isfinite(ms) or ms <= 0:
            raise ValueError(f"{name}: duration_ms must be positive and finite")
        duration += ms
        point(frame["actor_offset"], f"{name}.actor_offset")
        feet = frame["feet"]
        if not isinstance(feet, dict) or not feet:
            raise ValueError(f"{name}: feet must map consistent IDs to point/state")
        if foot_ids is None:
            foot_ids = sorted(feet)
        if sorted(feet) != foot_ids:
            raise ValueError(f"{name}: foot IDs differ from first frame")
        for foot_id, foot in feet.items():
            point(foot["point"], f"{name}.{foot_id}.point", canvas, integer=True)
            if foot["state"] not in ("contact", "swing"):
                raise ValueError(f"{name}.{foot_id}: state must be contact or swing")
        supports.append(sum(f["state"] == "contact" for f in feet.values()))
        for landmark in ("head", "pelvis"):
            if landmark in frame:
                point(frame[landmark], f"{name}.{landmark}", canvas, integer=True)

    contacts, violations = [], []
    for i, a in enumerate(frames):
        seam = i == len(frames) - 1
        b = frames[(i + 1) % len(frames)]
        offset_b = add(b["actor_offset"], displacement) if seam else b["actor_offset"]
        for foot_id in foot_ids:
            fa, fb = a["feet"][foot_id], b["feet"][foot_id]
            if fa["state"] != "contact" or fb["state"] != "contact":
                continue
            wa = add(fa["point"], a["actor_offset"])
            wb = add(fb["point"], offset_b)
            drift = sub(wb, wa)
            slip = math.hypot(*drift)
            record = {"from": a["name"], "to": b["name"], "foot": foot_id,
                      "seam": seam, "drift": [round(x, 6) for x in drift],
                      "slip_px": round(slip, 6)}
            contacts.append(record)
            if slip > max_slip + 1e-9:
                violations.append(record)

    tracks = {}
    for landmark in ("head", "pelvis"):
        if all(landmark in f for f in frames):
            coords = [f[landmark] for f in frames]
            tracks[landmark] = {
                "range_xy": [max(v) - min(v) for v in zip(*coords)],
                "step_distances_px": [
                    round(math.dist(a, b), 6)
                    for a, b in zip(coords, coords[1:] + coords[:1])
                ],
            }
    if all("head" in f and "pelvis" in f for f in frames):
        relative = [sub(f["head"], f["pelvis"]) for f in frames]
        tracks["head_relative_to_pelvis_range_xy"] = [
            max(v) - min(v) for v in zip(*relative)
        ]
    tested_ids = {r["foot"] for r in contacts}
    return {
        "frames": len(frames), "cycle_ms": duration, "max_slip_px": max_slip,
        "loop_displacement": displacement, "support_count_by_frame": supports,
        "contact_transitions": contacts, "violations": violations,
        "max_measured_slip_px": max((r["slip_px"] for r in contacts), default=None),
        "feet_without_persistent_contact_measurement": sorted(set(foot_ids) - tested_ids),
        "local_landmark_tracks": tracks,
        "pass": bool(contacts) and not violations and tested_ids == set(foot_ids),
        "limitations": "Checks annotated points and supplied motion only; "
                       "does not verify drawn positions, natural motion, or foot locks "
                       "between discrete observations."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--max-slip", type=float, default=1.0)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.plan.read_text(encoding="utf-8")), args.max_slip)
    except (KeyError, ValueError, TypeError, OSError, OverflowError) as exc:
        print(f"Invalid motion plan: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
