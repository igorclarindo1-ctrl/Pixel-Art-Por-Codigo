# Composition, texture families and tile production (V10)

Use for portraits, illustrations, game maps, background layers, pixel UI,
platform tiles, top-down, isometric and other views. Technical principles
are independently adapted from selected [Lospec study sources](lospec-sources.md).
Choose the [camera workflow](camera-workflow.md) first; don't mix unrelated
projections accidentally.

## Composition at actual gameplay scale

- Define the subject, visual hierarchy and where actors/UI will appear
  before drafting. Use small native thumbnails with 2–4 value groups:
  foreground silhouettes, playable/subject area, middle and far planes,
  or equivalent groups for a portrait, icon, interface or illustration.
  Reserve readable negative space where actors and information overlap.
- Establish horizon or other camera/depth reference if relevant. Design
  large shape rhythm, light/dark grouping, directional edges and focal
  contrasts before textures. A vivid, high-contrast background may
  compete with sprites; a deliberate exception can serve the scene.
  Depth through muted values, reduced detail and shifted color is useful
  outdoors, but tune it for game style, weather, mood and projection.
- Use representative native sprite silhouettes at real projected size to
  test movement through the scene; check daylight/night variants if needed.
  Keep actual collision surfaces legible; layer art separately when
  sorting/occlusion or parallax will be dynamic.
- For perspective-specific props, build shared geometry and visible
  plane transitions. Simplified projection is valid when it is a
  declared convention and used consistently. Use local casts, highlights
  and seams to articulate structural depth instead of unnecessary outlines.
- Inspect 1× on intended background as well as the nearest-neighbor preview.
  Remove or cluster details that distract, strengthen the focal shape if
  needed. Increase detail density near meaningful edges and points of
  interest, not by uniform per-pixel decoration.

## Material texture grammar and reuse

Create original reusable native motifs per material as small indexed
matrices. Record each motif's orientation, size, light direction and
where it belongs. Construct a broad base plane with light/shadow first;
place texture clusters within the plane, adapting their shade and
foreshortening. Use variation in spacing, grouping, density and shape,
with quiet intervals so the eye sees the large structure.

- Leaves: silhouette from layered irregular canopy masses, individual
  clusters for lit and dark leaf groups. For dense foliage build original
  reusable cluster sprites, layer them at offset positions, avoid visible
  repeated stamps, optionally animate independently around branch
  attachment points. Compare free-form and modular approaches.
- Masonry: recognizable blocks and grout/erosion, only selected
  blocks have relief; sparse highlights at structurally credible
  edges. Avoid outlining every brick equally. Distinguish rock surfaces
  from smoothly cut stone.
- Grain, fabric and scales: texture direction follows material geometry
  and deforming surface; distinguish surface pattern from cast shadows.
- Water/sky/clouds/sand: sweeping connected shapes, quiet intervals,
  occasional smaller motifs and different contrast for near/far planes.
  For animation, move coherent clusters and preserve phase/flow at seams.
- Intentional dense texture can work (grass, screens, heavy foliage)
  if the overall value grouping and neighboring quiet regions protect
  readability. Dithering/isolated highlights are choices, not default noise.

## Tiles as a family rather than isolated images

1. Define native tile dimensions and cell/anchor convention; distinguish
   visual overhang, ground coverage, collision shapes and autotile rules.
   Select the tile map's required terrain adjacency model (4-way,
   gated diagonals, full custom transition, slopes etc.) instead of
   assuming a specific engine or number of tiles.
2. Block an interior fill, major straight borders, both convex and
   concave corners, isolated pieces and narrow connections where the
   map supports them. For sided/corner materials, establish top/face
   value planes so tiling communicates depth. Use mirrors only when
   lighting and asymmetry permit them.
3. Author seamless repeat motifs via toroidal offset/edit; clusters
   crossing an edge should resume on the other. For a transition tile,
   match the intended neighbor's boundary signature/shape, not every
   color along the border. Preserve modular join locations and directional
   light across variations. Avoid a prominent repeated focal mark.
4. Test interior repetition in 3×3 or larger patches, then mixed
   adjacency samples including inside/outside corners, narrow corridors,
   isolated islands and slopes as relevant. Inspect at native scale and
   actual camera/game speed. For dimetric/isometric use exact shared
   footprint/grid vectors; render raised visual layers separately
   and check sorting; a square matrix repeat is not an isometric test.
5. Export individual native textures/tiles plus atlas with explicit
   stable names/indices, cell size, margin/spacing, collision masks
   and neighbor metadata as appropriate. Keep decorative overhangs
   separate. Preserve sources and check atlas import options in the
   target engine when requested.

Use `scripts/tile_review.py` for a rectangular pixel-grid native preview
of a single repeated tile or a named layout of multiple tiles. It can
show an unmarked patch, nearest-neighbor zoom, marked grid separately,
and report mean RGB step at shared edges. A large discontinuity may be
intentional; a seam can be visually obvious even with a small average.
Adjacent edge pixels do not have to be identical. The tool doesn't
generate terrain, validate collision, infer transitions, or understand
isometric overhangs. It supports equivalent-sized rectangular image
cells only, not general world-space rendering.

```bash
python3 scripts/tile_review.py --tile grass.png --repeat 4 3 --out test_repeat
python3 scripts/tile_review.py --layout tiles-layout.json --out test_joins
```

Layout JSON (tile paths relative to the layout file; all same native size):
```json
{"tiles":{"A":"fill.png","B":"edge.png"},"grid":[["A","B","A"],["B","A","B"]]}
```

Empty cells may be null. Test the actual native projected scene before delivery.
