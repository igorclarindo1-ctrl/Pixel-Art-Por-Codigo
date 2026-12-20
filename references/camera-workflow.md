# Camera-independent native pixel art (V9)

The skill is general purpose, not a project-specific RPG tool. **No view,
genre, body proportion, pixel size, palette, or directional sprite count
is the universal default.** Fresh authoring at the destination grid is
the default technique, not a default art style. Determine the intended
projection from the request and approved art direction. If it is unclear,
ask only if the decision materially affects the asset; otherwise choose
and disclose a suitable convention before drawing.

## Select the view and screen constraints

| View / application | Construction priority |
| --- | --- |
| Side/profile, platformer, fighting, metroidvania, side-scrolling sandbox | Leg/arm silhouette, ground baseline, readable jumps and reach, layered scenery |
| Frontal/rear, portrait, dialogue, fighting opponent | Face and body plane, asymmetry, framing, expression/gesture, changing depth through overlap |
| Strict overhead / map / shoot-em-up | Footprint, crown/top planes, direction markers, object rotation and occlusion |
| Three-quarter overhead / action RPG | Top and front planes, depth foreshortening, projected ground contact and sorting |
| Isometric / dimetric axonometric / tactics / city-builder | Shared orthographic axes, tile diamond, height, modular seams and sorting |
| Oblique / cabinet / intentionally skewed projection | Fixed front plane and chosen receding axis; consistent skew and depth scale |
| Linear perspective / first person / cinematic environments | Horizon, vanishing directions, near/far scale, occlusion, camera-specific geometry |
| Non-world-space icons, inventory, UI, abstract effects | Clear silhouette, legibility at display scale and layout; no obligatory game-camera view |

Specify asset role, world units or intended native bounding box, canvas,
origin/pivot, camera orientation and projection, screen/world axes,
lighting, allowed views, animation constraints, tile shape/spacing if
relevant, background and display scale. Separate elevation (look down),
camera yaw (which side is visible), and character heading. A UI sprite
or portrait need not inherit world camera projection.

## Projection methods

- **Side/profile:** orthographic elevation 0°, precisely side-facing
  rather than a default three-quarter pose. Sketch near and far limbs,
  shoulders, chest, hips and foot baseline. Far limbs overlap or separate
  by action and depth cues; profile does not mean invisible anatomy.
  In a strict side-view platformer, the horizontal ground baseline
  stays fixed across in-place frames; height changes follow knee flex,
  airborne trajectory, crouch and landing. Draw front-facing or
  three-quarter variants only when design asks for them.
- **Frontal/rear and portraits:** start from the camera-facing planes.
  Plan eyes, nose and chin on the volume and choose an expression and
  focal value grouping; for back view, use hair, shoulder blade,
  waist/clothing and heel geometry instead of a mirrored front face.
  Keep front and side proportions consistent without flattening.
- **Strict overhead:** camera looks vertically down (90°); height projects
  into occlusion, not screen y displacement. Show mainly roof/crown and
  top surfaces. Direction can come from nose/peak/prop geometry,
  asymmetric outline and movement. Do not force visible front walls
  or a full frontal face. For three-quarter overhead instead, choose
  elevation explicitly; establish projected height, visible wall planes,
  layered limbs, ground contact point, and view-dependent overlap.
- **Axonometric:** parallel world directions remain parallel on screen.
  True isometric has equal projected axis lengths (elevation about
  35.264°, yaw 45° for a level world); the familiar 2:1 pixel diamond
  is a dimetric convention (30° elevation at that yaw), not exactly
  true isometric. For a 2:1 tile choose explicit integer half extents:
  e.g. a 32×16 *footprint* uses horizontal half-span 16, vertical
  half-span 8. From its center, a cell along either ground axis moves
  (+16,+8) or (-16,+8) for the chosen ground convention; choose a
  separate vertical rise in pixels per level. Adjacent centers share
  full edges. Use a fixed shared origin and exact integer vectors for
  tiles rather than rounding each face or object separately. Construct
  floor, walls and roofs as simple solids first, then carve, texture,
  light, and test adjacency with tall objects and actor occlusion.
  Other axonometric ratios are valid if used consistently. For seamless
  raster tile fills, use a half-open lattice cell: for each pixel center,
  define dx = x+0.5-cx and dy = y+0.5-cy relative to the tile center
  (cx,cy) in pixel-edge coordinates. For a 32×16, 2:1 diamond, compute
  u = (dx/16 + dy/8)/2 and v = (-dx/16 + dy/8)/2. Include the pixel if
  both u and v are in [-0.5,0.5). This assigns boundary samples once
  instead of double painting. At an integer center it fills 256 pixels
  with row widths 2,6,...,30,30,...,6,2 inside the 32×16 tile canvas;
  a 32-pixel-wide solid object may intentionally overhang rather than
  define its collision footprint. Verify adjacent ground tiles touch
  without duplicating or omitting pixels. Decorative raised walls,
  borders and occluding objects need their own layering rules.
- **Oblique:** preserve the frontal x/z plane, choose one screen vector
  for the receding y axis. For example, a shallow cabinet-like view
  uses half-depth at a chosen angle. Reuse the same depth ratio and
  direction across required assets; do not confuse skew with perspective
  convergence. Show front-facing portraits or UI independently as needed.
- **Linear perspective:** define horizon, eye level, camera/target and
  vanishing axes. One-point scenes keep two world axes parallel and the
  third converges; two-point scenes converge along both ground axes
  (vertical remains parallel for level camera); three-point scenes
  also converge vertically with camera tilt. Set a dominant grid and
  place large masses before local detail. Near shapes are larger;
  distant detail, contrast and texture can simplify according to
  atmosphere and atmosphere-independent art style. In first-person
  scenes, plan eye-height, floor convergence, field of view, near-wall
  scale, weapon/hand/UI overlays separately. Perspective lines should
  converge geometrically, not merely be arbitrary pixel diagonals.
  For curved/lensed effects, explicitly design and check the distortion.
- **Screen-space:** icons, UI, pixel lettering, cursors, portraits and
  VFX should favor recognizability, value hierarchy, readability at
  final scale, reusable borders and intentional animation. Choose a
  local object view rather than blindly inheriting any world viewpoint.

## Optional projection aids (not sprite generators)

Use `scripts/projection_guide.py` to compare a wireframe blockout or
original joint landmarks across camera views. It can return both
continuous and rounded native coordinates; use the geometrical guides
to hand-author silhouettes and projected plane clusters. It uses
parallel, oblique or pinhole projection, but has no face occlusion,
texture, shading, clipping of near-plane geometry or perspective mesh
rasterization. Hidden edges appear in the guide; do not paint all of them
in the final sprite. It is not an automatic perspective conversion of a
finished sprite.

Example input:
```json
{
  "canvas": [96, 96], "pivot": [48, 55], "pixels_per_unit": 16,
  "points": {"o":[0,0,0], "x":[1,0,0], "y":[0,1,0], "z":[0,0,1]},
  "edges": [["o","x"],["o","y"],["o","z"]],
  "views": [
    {"name":"side","preset":"side"},
    {"name":"flat_overhead","preset":"overhead"},
    {"name":"tile","preset":"dimetric"},
    {"name":"upper","preset":"top_down","elevation_degrees":40},
    {"name":"cabinet","preset":"oblique","depth_vector":[0.5,-0.25]},
    {"name":"street","preset":"perspective","yaw_degrees":30,
     "elevation_degrees":5,"distance":5}
  ]
}
```

```bash
python3 scripts/projection_guide.py layout.json --out layout_guides --zoom 4
```

World x/y are ground axes; z is up. The shared origin projects to pivot.
For orthographic/perspective, yaw=0 views the scene from positive y,
and positive yaw rotates screen axes as in pose_guide.py. The `side`
preset yaw=90 shows the y/z plane, the `front` preset yaw=0 shows x/z;
these are camera conventions, not inferred character heading. Perspective
uses a camera at distance in world units from the origin; the scale is
pixels per world unit at the origin. For oblique, depth_vector is
the projected contribution of +1 y relative to the scale, with positive
screen y down. Override camera presets explicitly when necessary.
A separate `pixels_per_unit` and `pivot` can be set per view. Comparing
views of the same world model without automatic resizing exposes the
actual projected size differences. For discrete tile positions, use the
integer basis instead of independent per-vertex rounding.

For rig-derived orthographic joint guides, the original pose_guide.py
remains available. The existing mesh_to_sprite.py rasterizer is
orthographic only (see mesh workflow); it does not implement linear
perspective or oblique rasterization. Author native matrices for those
views using the guide and hand-resolved overlaps.

## Camera-specific final checks

- Place assets in a representative scene with neighbors, player,
  collision/anchor convention and background. Check exactly native
  size and enlarged nearest-neighbor. Test differing sizes, poses,
  occlusion conditions and silhouettes as appropriate.
- Do not require four or eight directions for side-only, first-person
  screen effects, portraits, etc. For top-down/axonometric directional
  sets agree on which headings correspond to screen/world axes, keep
  one camera, design each needed view; use mirrors only when valid.
- A camera change is not an animation frame sequence or a rescale.
  Reproject the blueprint, then reconstruct and refine native clusters.
- Separate base drawing from camera/game-specific art direction and
  record what was assumed. Support original work for any project or
  creator without carrying another project's aesthetic into it.
