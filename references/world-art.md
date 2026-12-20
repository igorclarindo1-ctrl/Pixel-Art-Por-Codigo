# Tiles, terrain, architecture and indexed effects (V8)

These are original production procedures synthesized from the Saint11
lessons in [saint11-sources.md](saint11-sources.md). Match the game's
art direction and grid first. Side-view, top-down, axonometric, oblique and linear perspective scenes need different construction and overlap rules; choose the camera explicitly.

Use [scene and texture workflow](scene-texture-workflow.md) for scene-scale composition, original repeated motifs, tile family planning and concrete repeat/layout tests.

## Tile sets and depth

- Build one seamless full terrain tile at native size; offset/wrap the tile
  by half its dimensions to reveal seam problems, correct the new center,
  then wrap back. Assemble a 3×3 or larger patch. Keep edge pixels
  compatible between variations; vary the interior and choose deliberate
  boundary, corner, isolated and transition tiles. Define collision and
  logical adjacency separately from decoration. Test 3×3 mixed neighbors.
- For top-down buildings, start with the footprint and walls, then roof
  overhang, openings, roof and wall planes in the established camera.
  Roof mass may extend beyond the collider. Carve deliberate depth
  from the silhouette, keep consistent projected edge rhythm, then paint
  light and texture. Combine sections for more complex architecture.
  Fake perspective may work for a lone house but break when adjacent
  buildings or walls share a seam. Distinguish top-down from isometric
  (a typical pixel isometric/dimetric grid uses 2 horizontal pixels per
  vertical step for sloped axes; verticals remain vertical).
- Use a common ground-contact sorting anchor instead of the visual bottom
  of a tall object or floating item. For floating assets estimate underlying
  ground contact; split roofs/overhangs/walls into logical occlusion layers
  if one anchor cannot describe depth. Author collider footprint and
  visual extent independently. Test actor passing both behind and in
  front; don't bake foreground/background together where dynamic sorting
  is needed.
- Interiors: wall/floor fields have quieter contrast than interactive
  objects and foreground. Solve architectural edges, lighting and planned
  materials first. Add subtle repeated texture and slow environmental
  animation (lamp, aquarium, curtain) only where it improves focus.

## Terrain and materials

- Vegetation: design readable outer canopy and large volume, add a
  consistent leaf-cluster motif, shadowed lower layers and limited edge
  detail. Keep readable clear areas. Roots, vines and grasses can hang
  over a platform edge without shifting the collision boundary. Place
  sparse scattered motifs with deliberate groups, not random pixel noise.
- Rock: vary cluster shapes according to geological structure. Layered
  rock may have broad strata and eroded edges; harder or fractured rock
  can have sharp facets, while rounded or porous rock needs another
  visual rhythm. Choose directional planes and secondary breaks, not
  identical blobs. Rock types should remain distinct in grayscale.
- Wood: solve log/plank shape and lighting first. Design grain along the
  material direction, use tapered grooves, knots, deeper joints and
  restrained contrasting damage. Bark breaks into larger scales; shade
  them as part of the whole trunk instead of individually puffed bumps.
- Use color ramps compatible with light, atmosphere and nearby assets.
  Reserve brighter, higher contrast clusters for interactive/focal objects.
  Evaluate terrain under actual sprite overlays rather than in isolation.

## Native VFX and environmental animation

- Fire: animate coherent rising waves/pieces from a base at staggered
  phases; the base remains attached, silhouettes deform while retaining
  recognizable flow. Hot bright core and darker cooler tips can support
  the chosen style. Sparks detach, travel and fade. Plan temporal seam.
- Water: separate broadly moving base from small coherent surface ripples,
  changing highlights and foam. Keep the flow direction readable and
  animate curved clusters instead of randomly swapping entire frames.
  Falls may have individual falling streaks, spray and foam layers.
- Electricity/magic: use transient branching graphic shapes, brief bright
  frames and rapid dissipation. Contrast smooth curves against sharp
  jagged shapes to express different spell families; choose sequenced
  particles and hue/value according to the game's elemental art direction.
  Use restrained flashiness, including an option for reduced flashing
  if integrated in a game.
- Smoke and dust: design one expanding/drifting mass at a time; overlap
  staggered masses, gradually open the contour and fade through selected
  indexed ramps. Avoid unrelated random scattered pixels.
- Impact: use anticipation, a distinct contact/action frame, a short
  graphic smear or stylized burst, reaction/recoil and recovery. Separate
  flash, blast, particles and smoke as timed layers if helpful. Give each
  layer a distinct lifespan and allow the environment/character to react.
  For interactive effects favor immediate gameplay response over buildup
  that delays the input; dramatic anticipation is an explicit design choice.

Preview loop seam, alpha, intended blend mode and background contrast.
For spritesheets, keep the source layers and timing separate from game
collision and events; test the visual at intended game speed.

## Side-view levels and parallax (V9)

For a side-scrolling game, design tile borders/top walkable edge, fill
and transition variations, collision/slope heights and overhangs on the
side-view grid. Separate decorative grass, roots and hanging elements
from collision. Build broad scene layers: foreground silhouettes,
playable plane, midground, distant terrain/sky. Give each layer its own
scroll factor and seamless width; screen-fixed UI has zero factor.
If camera scroll is C and a layer has parallax factor f, an object at
world position P displays at P - f*C plus its layer offset. Near layers
often move faster than distant ones. Use lower distant contrast/saturation
or atmospheric hue where the scene calls for it, not as a universal
day/night palette rule. Test camera motion and layer wrapping; do not let
decorative parallax imply false walkable platforms.

For side-view city/architecture, block skyline and large building
volumes first, maintain common light, add repeated windows/structural
rhythms then sparse localized details. Keep structural/interactive forms
distinct from atmospheric layers. For isometric/oblique scenes use shared
axes and modular footprints per [camera workflow](camera-workflow.md);
for linear perspective set a horizon and plane grid before detail.
Test actual camera, actor scale, depth sorting or occlusion and seams.

## Screen-space assets and UI (V9)

Match icon view to its role, not gameplay camera by default. Preserve
native readable scale, meaningful contrast, silhouette and consistent
padding. For original scalable UI panels, nine-slice the corners,
four edges and center: corners retain native proportions, edges can
tile along one axis, center fills/tiles; ensure corners and edges
join without visible seams. Stretch untextured areas only if intentional;
avoid interpolation that smears pixel borders. Test small and large
sizes with actual text and controls; use three-slice for short bars if
appropriate. Screen-space effects/panels should not inherit world y-sort.
