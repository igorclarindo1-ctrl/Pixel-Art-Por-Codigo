#!/usr/bin/env python3
"""Project original wireframes onto native pixel grids. Geometry guide, not final art."""
import argparse
import json
import math
import re
from pathlib import Path
from PIL import Image, ImageDraw

PRESETS = {
    "front": (0, 0), "rear": (180, 0), "side": (90, 0),
    "overhead": (0, 90), "top_down": (0, 35),
    "isometric": (45, math.degrees(math.asin(1 / math.sqrt(3)))),
    "dimetric": (45, 30), "orthographic": (0, 0),
    "perspective": (30, 0), "oblique": (0, 0),
}


def number(x, name):
    if type(x) not in (float, int) or not math.isfinite(x):
        raise ValueError(f"{name}: expected a finite number")
    return x


def vector(x, n, name):
    if not isinstance(x, list) or len(x) != n:
        raise ValueError(f"{name}: expected {n} components")
    return [number(v, name) for v in x]


def project(config):
    w, h = vector(config["canvas"], 2, "canvas")
    if any(type(v) != int or not 1 <= v <= 1024 for v in (w, h)):
        raise ValueError("canvas dimensions must be integers in 1..1024")
    points = config["points"]
    if not isinstance(points, dict) or not 1 <= len(points) <= 4096:
        raise ValueError("expected 1..4096 named points")
    points = {k: vector(v, 3, k) for k, v in points.items()}
    edges = config["edges"]
    if not isinstance(edges, list) or len(edges) > 8192:
        raise ValueError("expected a list of up to 8192 edges")
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2 or any(k not in points for k in edge):
            raise ValueError(f"invalid edge {edge}")
    views = config["views"]
    if not isinstance(views, list) or not 1 <= len(views) <= 24:
        raise ValueError("expected 1..24 views")
    results = {}
    for view in views:
        name = view["name"]
        if not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", name) or name in results:
            raise ValueError(f"invalid or duplicate view name: {name}")
        preset = view["preset"]
        if preset not in PRESETS:
            raise ValueError(f"{name}: unknown preset {preset}")
        px, py = vector(view.get("pivot", config["pivot"]), 2, "pivot")
        scale = number(view.get("pixels_per_unit", config["pixels_per_unit"]), "pixels_per_unit")
        if not (scale > 0 and 0 <= px < w and 0 <= py < h):
            raise ValueError("positive scale and on-canvas pivot required")
        yaw_d, elev_d = PRESETS[preset]
        yaw_d = number(view.get("yaw_degrees", yaw_d), "yaw_degrees")
        elev_d = number(view.get("elevation_degrees", elev_d), "elevation_degrees")
        if not -90 <= elev_d <= 90:
            raise ValueError("elevation_degrees must be in -90..90")
        yaw, elev = map(math.radians, (yaw_d, elev_d))
        cy, sy, ce, se = math.cos(yaw), math.sin(yaw), math.cos(elev), math.sin(elev)
        if preset == "oblique":
            if "yaw_degrees" in view or "elevation_degrees" in view:
                raise ValueError("oblique uses depth_vector, not yaw/elevation")
            dx, dy = vector(view.get("depth_vector", [0.5, -0.5]), 2, "depth_vector")
        if preset == "perspective":
            distance = number(view["distance"], "distance")
            if distance <= 0:
                raise ValueError("perspective distance must be positive")
        precise, rounded = {}, {}
        for key, (x, y, z) in points.items():
            if preset == "oblique":
                u, v = x + dx * y, -z + dy * y
            else:
                u = cy*x + sy*y
                depth = -sy*x + cy*y
                v = depth*se - z*ce
                if preset == "perspective":
                    camera_depth = depth*ce + z*se
                    remaining = distance - camera_depth
                    if remaining <= distance * 1e-6:
                        raise ValueError(f"{name}.{key}: point at/behind camera or too close; near clipping unsupported")
                    factor = distance / remaining
                    u, v = u*factor, v*factor
            screen = [px + scale*u, py + scale*v]
            if any(not math.isfinite(t) or abs(t) > 100_000 for t in screen):
                raise ValueError(f"{name}.{key}: extreme projected coordinate")
            precise[key] = [round(t, 8) for t in screen]
            rounded[key] = [round(t) for t in screen]
        camera = {"preset": preset, "pivot": [px, py], "pixels_per_unit": scale}
        if preset == "oblique":
            camera["depth_vector"] = [dx, dy]
        else:
            camera.update(yaw_degrees=yaw_d, elevation_degrees=elev_d)
        if preset == "perspective":
            camera["distance"] = distance
        results[name] = {"camera": camera, "screen_precise": precise, "screen_pixels": rounded,
                         "off_canvas": [k for k,(x,y) in rounded.items() if not (0<=x<w and 0<=y<h)]}
    return {"canvas": [w,h], "edges": edges, "views": results,
            "limitations": "Wireframe guide only; all edges visible. No near-plane clipping, occlusion, shading or art generation."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--zoom", type=int, default=4)
    args = parser.parse_args()
    try:
        result = project(json.loads(args.source.read_text(encoding="utf-8")))
        w,h = result["canvas"]
        if not 1 <= args.zoom <= 12 or w*h*args.zoom**2 > 16_000_000:
            raise ValueError("preview too large")
        args.out.mkdir(parents=True, exist_ok=True)
        previews = args.out / "previews"
        previews.mkdir(exist_ok=True)
        (args.out / "projections.json").write_text(json.dumps(result, indent=2) + "\n")
        for name, view in result["views"].items():
            image = Image.new("RGB", (w,h), (25,30,40))
            draw = ImageDraw.Draw(image)
            pts = view["screen_pixels"]
            px,py = map(round, view["camera"]["pivot"])
            draw.line((0,py,w-1,py), fill=(54,65,74))
            draw.line((px,0,px,h-1), fill=(54,65,74))
            for a,b in result["edges"]:
                draw.line((tuple(pts[a]),tuple(pts[b])), fill=(135,196,214))
            for pt in pts.values():
                draw.point(tuple(pt),fill=(255,202,104))
            image.save(args.out / f"{name}.png")
            image.resize((w*args.zoom,h*args.zoom),Image.Resampling.NEAREST).save(previews / f"{name}.png")
        print(f"Created {len(result['views'])} native wireframe guides and projections.json")
    except (TypeError, ValueError, KeyError, OSError, OverflowError) as e:
        parser.exit(2, f"Projection guide error: {e}\n")


if __name__ == "__main__":
    main()
