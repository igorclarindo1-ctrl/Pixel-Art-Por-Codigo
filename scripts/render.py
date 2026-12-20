#!/usr/bin/env python3
"""Render native indexed-character pixel art with deterministic optional effects."""
import argparse, json, re
from pathlib import Path
from PIL import Image, ImageColor

HEX = re.compile(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?")
NAME = re.compile(r"[A-Za-z0-9_-]+")
MAX_PREVIEW = 16_000_000

def require(ok, message):
    if not ok:
        raise ValueError(message)

def integer(v, lo, hi, label):
    require(type(v) is int and lo <= v <= hi, f"{label}: expected integer {lo}..{hi}")
    return v

def color(v):
    require(isinstance(v, str) and HEX.fullmatch(v), f"Invalid hex color: {v}")
    return ImageColor.getcolor(v, "RGBA")

def inside(root, filename):
    require(isinstance(filename, str), "matrix path must be a string")
    p = (root / filename).resolve()
    require(p.is_relative_to(root), f"Matrix must stay inside source directory: {filename}")
    return p

def render(project, destination, scale):
    project, destination = Path(project).resolve(), Path(destination)
    config = json.loads(project.read_text(encoding="utf-8"))
    w = integer(config["width"], 1, 512, "width")
    h = integer(config["height"], 1, 512, "height")
    raw = config["palette"]
    require(isinstance(raw, dict) and raw, "palette must be a nonempty object")
    palette = {".": (0, 0, 0, 0)}
    for k, v in raw.items():
        require(len(k) == 1 and 33 <= ord(k) <= 126 and k != ".", f"Invalid glyph {k!r}")
        palette[k] = color(v)
    outline = color(config["outline"]) if config.get("outline") is not None else None
    shade = config.get("shade", {})
    require(isinstance(shade, dict), "shade must be an object")
    for k, ramp in shade.items():
        require(k in raw and isinstance(ramp, dict) and set(ramp) <= {"light", "dark"}, f"Invalid shade entry {k}")
        require(all(v in raw for v in ramp.values()), f"Invalid shade target for {k}")
    frames = config["frames"]
    require(isinstance(frames, list) and 1 <= len(frames) <= 128, "Expected 1..128 frames")
    integer(scale, 1, 16, "preview-scale")
    require(w*h*len(frames)*scale*scale <= MAX_PREVIEW, "Preview too large; lower preview scale")
    require(w * len(frames) <= 32768, "Sheet too wide")
    default_ms = integer(config.get("duration_ms", 120), 20, 60000, "duration_ms")
    results, durations, names = [], [], set()
    for i, frame in enumerate(frames):
        name = frame.get("name", f"frame_{i:03}")
        require(isinstance(name, str) and NAME.fullmatch(name) and name.lower() not in names and name.lower() not in {"sheet","preview","animation"}, f"Invalid or duplicate frame name: {name}")
        names.add(name.lower())
        layers = frame["layers"]
        require(isinstance(layers, list) and layers, f"{name}: no layers")
        img = Image.new("RGBA", (w,h))
        for layer in layers:
            path = inside(project.parent, layer["matrix"])
            rows = path.read_text(encoding="utf-8").splitlines()
            require(rows and rows[0], f"{path.name}: empty matrix")
            lw, lh = len(rows[0]), len(rows)
            for y, row in enumerate(rows):
                require(len(row) == lw, f"{path.name}: row {y+1} has {len(row)} chars, expected {lw}")
                for x, glyph in enumerate(row):
                    require(glyph in palette, f"{path.name}: unknown glyph {glyph!r} at row {y+1}, col {x+1}")
            ox = integer(layer.get("x",0), 0, w-1, "layer x")
            oy = integer(layer.get("y",0), 0, h-1, "layer y")
            require(ox + lw <= w and oy + lh <= h, f"{path.name}: layer exceeds canvas")
            def transparent(x,y):
                return not (0<=x<lw and 0<=y<lh) or palette[rows[y][x]][3]==0
            data = []
            for y, row in enumerate(rows):
                for x, glyph in enumerate(row):
                    ramp = shade.get(glyph,{})
                    if ramp:
                        if transparent(x-1,y) or transparent(x,y-1):
                            glyph = ramp.get("light",glyph)
                        elif transparent(x+1,y) or transparent(x,y+1):
                            glyph = ramp.get("dark",glyph)
                    data.append(palette[glyph])
            tile = Image.new("RGBA",(lw,lh))
            tile.putdata(data)
            img.alpha_composite(tile,(ox,oy))
        if outline:
            base = img.copy()
            for y in range(h):
                for x in range(w):
                    if base.getpixel((x,y))[3] == 0 and any(0<=a<w and 0<=b<h and base.getpixel((a,b))[3]>0 for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1))):
                        img.putpixel((x,y),outline)
        results.append((name,img))
        durations.append(integer(frame.get("duration_ms",default_ms),20,60000,"frame duration_ms"))
    # All sources validated before any file is emitted.
    destination.mkdir(parents=True,exist_ok=True)
    sheet = Image.new("RGBA",(w*len(results),h))
    for i,(name,img) in enumerate(results):
        img.save(destination / (name+".png"))
        sheet.paste(img,(i*w,0))
    sheet.save(destination / "sheet.png")
    def preview(im):
        width,height=im.size
        bg=Image.new("RGBA",im.size)
        bg.putdata([(49,54,65,255) if (x//4+y//4)%2 else (67,73,86,255) for y in range(height) for x in range(width)])
        bg.alpha_composite(im)
        return bg.convert("RGB").resize((width*scale,height*scale),Image.Resampling.NEAREST)
    preview(sheet).save(destination/"preview.png")
    if len(results)>1:
        anim=[preview(im) for _,im in results]
        anim[0].save(destination/"animation.gif",save_all=True,append_images=anim[1:],duration=durations,loop=0,disposal=2)
    print(f"Rendered {len(results)} frame(s), {w}x{h} native, to {destination}")
    return results

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--preview-scale",type=int,default=6)
    args=parser.parse_args()
    try:
        render(args.project,args.out,args.preview_scale)
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(2,f"Render error: {error}\n")

if __name__=="__main__":
    main()
