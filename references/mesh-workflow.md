# Original 3D mesh to native pixel art (optional V6)

Use only when explicitly requested, especially for creatures or repeated
perspectives/poses. Direct 2D on the target grid remains the default.
The reusable tool is an independently implemented orthographic, CPU
NumPy rasterizer; it does not reproduce any studio's private pipeline.

Read [topology and deformation workflow](topology-workflow.md) before designing original 3D geometry or rig/pose sources. Use its mesh preflight before rasterization.

## Design before geometry

- Fix canvas, visible dimensions, silhouette, direction, pixel budget, palette
  and camera first. A 64×64 frame need not contain a 64-pixel-tall quadruped.
- Make one clear body mass with cross-sections and tapering shapes; attach
  real joints and purposeful secondary shapes. Avoid disconnected spheres,
  generic cylinders, toy-like volumes, and excessive tiny bevels.
- Use flat, thoughtfully clustered materials with 2–4 tones, usually in
  darkest-to-lightest order. Avoid gradients and anti-aliasing.
- Compare at least two 3D viewpoints; inspect at actual native size as well
  as enlarged nearest-neighbor preview. Refine geometry and palette if
  the intended anatomy or silhouette is not legible.
- For motion: keep vertex order, names and faces identical across poses;
  plan grounded contacts, staggered limb phases, passing and recovery.
  Keep a stable orthographic camera and common pivot. Check silhouette
  consistency and flickering small clusters. Correct the resulting text
  matrices selectively after rasterization; don't conflate generated
  frames with a polished production animation.

## Input format

JSON document with:
- `width`, `height`: native canvas, 1–512 pixels each.
- `palette`: one printable ASCII glyph (except dot) → hex color.
- `materials`: material ID → ordered nonempty array of palette glyphs
  (dark to light).
- `camera`: `direction` = vector from target toward viewer; `target` =
  3D coordinates in world units; `pixels_per_unit` = orthographic scale;
  optional `center` = normalized xy in canvas, default [0.5,0.5].
  Z is up; use a direction not parallel to the Z axis.
- `light`: directional vector toward light, fixed across frames.
- Optional `outline`: palette glyph for a one-pixel external edge.
- `frames`: array of named frames (up to 128), each with optional
  `duration_ms`, and `meshes`. Each mesh contains `name`, `vertices`
  (arrays of xyz triples), and `faces`: objects with `v` (ordered
  zero-based vertex indices), `material`, and optional `flat` glyph.
  Use triangles or convex, consistently ordered planar polygons.
  Concave/nonplanar polygons can rasterize inaccurately.

```bash
python3 scripts/topology_audit.py original_mesh.json --out topology.json
python3 scripts/mesh_to_sprite.py original_mesh.json --out indexed
python3 scripts/render.py indexed/project.json --out rendered --preview-scale 6
python3 scripts/audit.py rendered/FRAME_NAME.png --manifest indexed/project.json --out audit
```

Install NumPy and Pillow if missing. The rasterizer uses pixel-center
sampling, an orthographic depth buffer, a polygon normal and discrete
material ramps. It deliberately has no interpolation, supersampling,
anti-aliasing, shadows cast by other objects, or automatic texture
painting. Optional `--frame NAME` selects one frame; `--no-outline`
omits the external contour. It produces the same editable matrices and
manifest as the native workflow. For reproducibility, include mesh
generation code and geometry, palette, matrix manifest and any explicit
pixel finishing patches; verify final PNGs match the delivered matrices.

If Blender is installed, construct meshes with `from_pydata`, use flat
faces and named materials, export a .blend with orthographic camera and
animation (e.g. shape keys with shared topology). A .blend preview may
differ from the pixel rasterizer’s exact indexed shading. Verify it
opens. Do not claim a full rig, production-quality animation, or
equivalence to a different artist's proprietary work.
