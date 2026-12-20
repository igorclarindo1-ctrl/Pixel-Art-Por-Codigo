# Shader fields on a native pixel grid (V26)

Read the public chapters of Patricio Gonzalez Vivo and Jen Lowe's [*The Book of Shaders*](https://thebookofshaders.com/) for the mathematical idea, then write original code for the chosen renderer or game engine. This reference is for both baked indexed art and optional live VFX. It does not replace hand-authored silhouettes, cluster review, sprite animation or the [procedural motion workflow](nature-of-code.md).

## Choose output and coordinate space

| Output | Coordinate and time choice | Pixel-art review |
| --- | --- | --- |
| Baked sprite or tile | Evaluate an authored field at the center of each **final-grid** cell: `u=(x+0.5)/width`, `v=(y+0.5)/height`. Use a fixed seed/frame time. Convert the result to named palette indices and editable matrix rows. | Inspect 1× silhouette, clusters, alpha, tile seams and the source matrix; avoid a high-res image later shrunk to the grid. |
| Runtime effect on a sprite | Define whether coordinates follow the sprite's local UV, a world position or the screen. Decide if time flows continuously or changes at fixed steps matching the game's pixel/animation cadence. | Preserve alpha, readable outline, palette/material identity and layer sorting through movement and camera scroll. Inspect under nearest-neighbor display at actual game scale. |
| Screen/scene effect | Use a camera-space domain only when the effect should stay attached to the screen; otherwise anchor it in world space or the intended object. | Compare moving camera, different viewports, adjacent tiles, day/night backgrounds and performance on the target device. |

## Translate field ideas to indexed art

1. Use threshold and shaped interpolation to turn a scalar field into a deliberate mask or band. A distance to an original center/curve/shape can control a ring, halo, ripple or contour; boolean combinations of fields can cut openings. In native art, choose pixel-width bands and explicit indexed colors. Continuous `smoothstep` edges are useful for certain live glows but can blur a crisp sprite if applied indiscriminately.
2. Repeat an original motif in a local coordinate cell, then vary orientation/scale/occupancy by a seeded rule. Check that the motif stays coherent across neighbor cells and tile boundaries. Repetition alone can look stamped; place quiet regions and avoid cutting prominent features at the seam.
3. Choose random hashes for discrete events, coherent value/gradient noise for broad modulation, nearest-feature (cellular/Worley-style) distances for spots or cells, and a *few* weighted noise octaves for different scales. Stop adding octaves once features fall below the native pixel or become visual noise. Quantize after composing the form, then manually refine high-value clusters.
4. Animate a parameter of the field (radius, phase, offset or material band) with controlled frame times. Compare first/last frames, temporal flicker and whether the effect communicates its game action. A formula producing a plausible glow does not create contact, anticipation or a complete character animation.

## Procedural material studies from the gallery

The [Procedural Textures gallery](https://thebookofshaders.com/examples/?chapter=proceduralTexture), curated by kynd and Patricio Gonzalez Vivo, visually compares random, noise, fBM, cellular noise, striped/anisotropic fields, turbulence, coordinate displacement, repetition, stone, and height/normal/terrain maps. Its thumbnails show full-resolution shader materials; the recipes below are **our independent adaptation to native pixel art**, not ports of individual donated shaders.

| Material objective | Useful field construction at native resolution | Artistic check |
| --- | --- | --- |
| Wood or directional fibers | Stretch or sample a coherent field along the grain, bend broad bands gently with a slower displacement field, then quantize a few bands into an indexed ramp. | Align grain to the object's surface plane and silhouette; avoid identical straight stripes or cross-plane continuity where the grain changes direction. |
| Marble, stone veins, mottled rock | Warp a low-frequency field, isolate selective thresholds/veins, and reserve a separate broad light/value plane. Use cellular distances for cracks or stone divisions only when the geology/design calls for them. | Keep cracks connected but irregular, and allow quiet areas. A full-frame marble/noise pattern pasted onto every tile makes the world look stamped. |
| Textile, mosaic and manufactured repeats | Define an original motif with a periodic cell; vary its phase, color or subtle warp without breaking repeat seams. | Check woven/printed orientation, tile joins and readability under costumes, props or UI. |
| Terrain relief | Use a height field for form and, if needed, derived surface directions to guide light. Choose palette bands and native pixel clusters after the structural terrain is defined. | A normal/lighting field gives an *appearance* of relief; it does not create caves, collision, navigable slopes or side-view overhangs. Use [terrain fields](terrain-fields.md) and [cave masks](cave-masks.md) for world geometry. |

Build a material study in three passes: (1) unlit scalar/feature field at the final pixel grid, (2) quantized shape and palette, (3) deliberate lighting on the actual plane. Compare the three at 1× and in a repeated tile layout; reject subpixel noise, random color flicker, broken joins and details that disappear on a moving camera. For runtime shaders, sample at an explicit virtual pixel grid or quantize coordinates/values deliberately, then profile on the target device. The gallery's terrain samples use normal maps and lighting, which its text says are beyond the chapters introduced there. The gallery contains contributed shaders with individual provenance; the book repository's license is restrictive, so study concepts and make original code/pixels instead of copying an example or assuming a gallery-wide reuse grant.

The book explains [space/time uniforms](https://thebookofshaders.com/03/), [threshold functions](https://thebookofshaders.com/05/), [colors](https://thebookofshaders.com/06/), [distance-based shapes](https://thebookofshaders.com/07/), [patterns](https://thebookofshaders.com/09/), [value and gradient noise](https://thebookofshaders.com/11/), [cellular noise](https://thebookofshaders.com/12/) and [fBM](https://thebookofshaders.com/13/). The existing `scripts/procedural_seed.py` implements periodic **value noise** and particles; it does not implement these shader shapes, a GPU pipeline or all noise families.

## Engine port and limits

The book's interactive examples use fragment-shader GLSL/WebGL conventions (`main`, `gl_FragCoord`, `gl_FragColor`, `u_resolution`, `u_time`). Consult the selected engine's current shader reference rather than pasting these into it. For Godot, the official [GLSL conversion guide](https://docs.godotengine.org/en/stable/tutorials/shaders/converting_glsl_to_godot_shaders.html) explains `fragment()`, `FRAGCOORD`/`UV`, `COLOR` and engine uniforms; texture UV and screen coordinates have different meanings. Verify the project's Godot version, shader type, filter and canvas resolution before delivering runnable code. The same caution applies to other engines.

The book's home page lists further image-processing, simulation and 3D topics without linked chapters in the consulted index. Do not claim those sections were studied or implemented. No tutorial code, images or gallery patterns are bundled. The sampling, palette and review procedure here is an independent adaptation to original native pixel art, not a guarantee of aesthetically good automatic output.
