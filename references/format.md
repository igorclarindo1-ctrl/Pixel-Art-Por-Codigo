# Source format

Use a UTF-8 JSON manifest with these keys:

```json
{
  "width": 32,
  "height": 32,
  "palette": {"A":"#304058","B":"#7194A4","C":"#C5DBD7"},
  "outline": "#19232C",
  "shade": {"A":{"light":"B","dark":"A"}},
  "duration_ms": 120,
  "frames": [
    {"name":"idle","layers":[{"matrix":"body.txt","x":0,"y":0}]}
  ]
}
```

- width/height: positive integers, each 1–512. Frames use the same canvas. No automatic cropping.
- palette: single visible printable ASCII character other than dot maps to 6- or 8-digit hex color. Dot is reserved for transparent. Alpha zero is allowed.
- Matrix files: one row per line, equal length, no whitespace, no separators. Each character is one native pixel; dot represents transparent. A trailing newline is fine. File paths are relative to the manifest and must stay inside its directory.
- Layers composite back-to-front; x and y are nonnegative integers, default 0. A smaller layer can occupy its designated offset; no layer can overflow the canvas.
- Frame names: unique letters/digits/underscore/hyphen. Optional per-frame duration_ms (positive integer). Default duration 120 ms. Optional frame name defaults to frame_000 etc.
- outline: optional hex color; add 1-pixel outline in cardinal neighboring transparent cells **inside the existing canvas** from the combined silhouette. Reserve at least one transparent margin around shapes if full outline needed.
- shade: optional mapping from existing glyph to alternative glyphs for light/dark. Apply once to each layer independently: if a pixel contacts a transparent cell above/left, select light; otherwise if it contacts transparency below/right, select dark. Explicit manually authored shade pixels remain unchanged unless included in this map. This is a simple edge heuristic; no global physical lighting. Omit this feature for precise art.
- To compare alternate palettes, copy manifest and change palette hex colors, not matrix data.
- For modular characters, keep separate matrices for body, hair, clothes, etc. Use same frame names, canvas and anchor across layers; edit individual source assets.

## Render

```bash
python3 scripts/render.py assets/lantern/project.json --out /path/to/output --preview-scale 8
```

The output directory contains frame name + `.png` (native RGBA), `sheet.png` (horizontal frame strip), `preview.png` (nearest-neighbor on checkerboard), and, for more than one frame, `animation.gif` (upscaled checkerboard preview). PNG is the actual game asset, GIF only a visual check. Use a fresh output directory per render to avoid stale files. No antialiasing or interpolation. Default preview zoom 6×; limit 1–16. Maximum 128 frames and a 16-megapixel preview for safe rendering.

For frame timing, use duration_ms; preview GIF timing rounds to 10 ms and may differ slightly. Game runtime should use the original manifest.
