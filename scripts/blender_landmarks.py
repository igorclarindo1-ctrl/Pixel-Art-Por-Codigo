#!/usr/bin/env python3
"""Export explicitly authored Blender empties or evaluated pose-bone endpoints as guides."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

import bpy


def require_int(x, lower, upper, label):
    if type(x) is not int or not lower <= x <= upper:
        raise ValueError(f"{label} must be integer {lower}..{upper}")
    return x


def finite(x, label):
    if type(x) not in (float, int) or not math.isfinite(x):
        raise ValueError(f"{label} must be finite")
    return x


def evaluated(name, dg):
    if not isinstance(name, str) or not name:
        raise ValueError("object name required")
    obj = bpy.context.scene.objects.get(name)
    if obj is None:
        raise ValueError(f"object not found in scene: {name}")
    return obj.evaluated_get(dg)


def sample(spec, dg):
    if not isinstance(spec, dict):
        raise ValueError("landmark must be a mapping")
    if set(spec) == {"empty"}:
        obj = evaluated(spec["empty"], dg)
        if obj.type != "EMPTY":
            raise ValueError(f"{obj.name}: use explicitly placed Empty, not a mesh origin")
        return obj.matrix_world.translation.copy()
    if set(spec) == {"armature", "bone", "endpoint"}:
        obj = evaluated(spec["armature"], dg)
        if obj.type != "ARMATURE":
            raise ValueError(f"{obj.name}: must be an armature")
        b = obj.pose.bones.get(spec["bone"])
        end = spec["endpoint"]
        if b is None or end not in ("head", "tail"):
            raise ValueError(f"invalid pose bone or endpoint: {spec}")
        return obj.matrix_world @ getattr(b, end)
    raise ValueError("use either empty or armature/bone/endpoint")


def export(cfg):
    w, h = cfg["canvas"]
    require_int(w, 1, 512, "canvas width")
    require_int(h, 1, 512, "canvas height")
    px, py = cfg["pivot"]
    if not (0 <= finite(px, "pivot x") < w and 0 <= finite(py, "pivot y") < h):
        raise ValueError("pivot must lie within canvas")
    scale = finite(cfg["pixels_per_unit"], "pixels_per_unit")
    if scale <= 0:
        raise ValueError("pixels_per_unit must be positive")
    frames = cfg["frames"]
    if not isinstance(frames, list) or not 1 <= len(frames) <= 128:
        raise ValueError("frames must give 1..128 sample frame numbers")
    for f in frames:
        require_int(f, 0, 100000, "frame")
    if sorted(set(frames)) != frames:
        raise ValueError("frames must be unique and increasing")
    points = cfg["landmarks"]
    if not isinstance(points, dict) or not 1 <= len(points) <= 256:
        raise ValueError("landmarks must contain 1..256 explicit names")
    for name in points:
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,64}", name):
            raise ValueError(f"invalid landmark name: {name}")
    edges = cfg["edges"]
    if not isinstance(edges, list) or len(edges) > 1024:
        raise ValueError("edges must be a list of at most 1024 pairs")
    if any(not isinstance(e, list) or len(e) != 2 or e[0] == e[1] or
           any(not isinstance(p, str) or p not in points for p in e) for e in edges):
        raise ValueError("edges must connect distinct declared landmarks")
    views = cfg["views"]
    if not isinstance(views, list) or not 1 <= len(views) <= 24:
        raise ValueError("provide 1..24 projection_guide views")
    origin = cfg["origin_empty"]
    track = cfg.get("track_origin", False)
    if type(track) != bool:
        raise ValueError("track_origin must be true or false")
    scene = bpy.context.scene
    old_frame, old_subframe = scene.frame_current, scene.frame_subframe
    poses = []
    try:
        scene.frame_set(frames[0])
        dg = bpy.context.evaluated_depsgraph_get()
        # The origin Empty defines translation and orientation at the first
        # requested frame. Only its rotation is used; scale is not applied.
        obj = evaluated(origin, dg)
        if obj.type != "EMPTY":
            raise ValueError("origin_empty must be an explicitly placed Empty")
        base = obj.matrix_world.translation.copy()
        inverse_rotation = obj.matrix_world.to_quaternion().inverted()
        for f in frames:
            scene.frame_set(f)
            dg = bpy.context.evaluated_depsgraph_get()
            offset = sample({"empty": origin}, dg) if track else base
            local = {}
            for name, definition in points.items():
                v = inverse_rotation @ (sample(definition, dg) - offset)
                local[name] = [round(finite(float(c), name), 8) for c in v]
            poses.append({"name": f"frame_{f:06d}", "joints": local})
    finally:
        scene.frame_set(old_frame, subframe=old_subframe)
    return poses


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    args = ap.parse_args(argv)
    cfg = json.loads(args.spec.read_text(encoding="utf-8"))
    poses = export(cfg)
    shared = {k: cfg[k] for k in ("canvas", "pivot", "pixels_per_unit")}
    pose_camera = cfg.get("pose_camera", {})
    yaw = finite(pose_camera.get("yaw_degrees", 0), "yaw")
    elevation = finite(pose_camera.get("elevation_degrees", 0), "elevation")
    if not -90 <= elevation <= 90:
        raise ValueError("elevation must be between -90 and 90")
    args.out.mkdir(parents=True, exist_ok=True)
    for p in poses:
        data = {**shared, "points": p["joints"], "edges": cfg["edges"], "views": cfg["views"]}
        (args.out / (p["name"] + ".json")).write_text(json.dumps(data, indent=2) + "\n")
    data = {**shared, "bones": cfg["edges"], "yaw_degrees": yaw, "elevation_degrees": elevation,
            "poses": poses}
    (args.out / "pose.json").write_text(json.dumps(data, indent=2) + "\n")
    print(f"Exported {len(poses)} samples with {len(cfg['landmarks'])} explicitly mapped landmarks.")
    print("No meshes, textures, body surface or anatomical correctness inferred.")


if __name__ == "__main__":
    # Blender's --python-exit-code reports failures from invalid configuration.
    main()
