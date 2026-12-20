# Procedural art, natural motion and generative forms

Adapt mathematical and simulation concepts from Daniel Shiffman's *The Nature of Code* to native indexed pixel art. Use them to design original material behavior, not to reproduce textbook sketches. Procedural art supplements authored silhouettes, anatomy, clusters and key poses.

## Choose a method for the artistic objective

| Method | Useful applications | Control and review |
|---|---|---|
| Seeded random sampling, weighted distributions | Variation of foliage, spores, stones, spark accents | Set a stable seed, give uncommon details lower probability, avoid scattering noise uniformly over the focal area |
| Spatially/temporally coherent noise | Clouds, water, smoke, wind, erosion, mottled stone | Tune correlation scale and threshold bands, group colors into readable clusters; use periodic sampling for repeatable tile edges and animation cycles |
| Vector velocity, acceleration and forces | Falling leaves, debris, water droplets, dust | Work in continuous coordinates with a fixed step, project to pixels only when drawing; bound forces and speed, preserve collision/contact intent |
| Oscillation and damped springs | Grass, hanging cloth, rope, ribbons, tails, antennae, ear motion | Phase offsets create traveling waves; preserve attachment and lengths, control damping and amplitude; avoid identical sine motions across every limb |
| Particle emission and lifetime | Spell motes, fire, weather, bubbles, impact dust | Compose anticipation/core/trail and age-based material ramps; give each particle stable birth properties; set density, draw order, finite lifetime and budgets |
| Steering, flow fields and flocking | Fish, birds, insects, drifting seeds | Desired motion and velocity may differ; limit steering, speed and separation, set orientation from smoothed heading, choose sprite pose from behavior |
| Physics constraints / engine simulation | Chains, deformable foliage, articulated props | Pin roots and contacts, solve length constraints iteratively, preview fast actions with substeps; use established engine physics for actual collision/rig systems |
| Cellular automata | Crystal or fungal growth, cave masks, erosion-like transitions | Update from a snapshot, define boundary behavior, clean connected regions and enforce intentional gameplay access |
| Recursive branching and L-systems | Trees, roots, coral, cracks, lightning | Taper and limit recursion, bias branches to environment, reserve negative space, solidify silhouette and leaf clusters before pixel highlights |
| Evolutionary search, neural controllers | Exploratory procedural variants or adaptive motion | Optional research only; specify measurable constraints and preserve human selection. Do not equate a numerical score with visual quality or add ML dependencies by default |

## From simulation to native art

1. Pick camera, native canvas, focal silhouette, timing, palette and intended motion. Keep world coordinates independent of projection. Simulate in world/local units or directly in screen space for intentional 2D effects.
2. Specify the state and update rule, deterministic seed, boundary behavior and time step. Separate simulation from rasterization; do not round coordinates during updates. Use fixed-time simulation steps even if the displayed frame durations differ. A loop must return to compatible state including velocity, not simply have the last frame resemble the first.
3. Quantize at the final grid; use authored symbolic ink ramps for age, depth, heat or material rather than indiscriminately blending colors. Use larger coherent masses for form, isolated pixels for intentional sparks/speculars, and negative space for readability. Mount layered effects to stable anchors or use world-space origins as needed.
4. For a moving actor, preserve authored primary poses, foot contacts, center-of-mass transfer and facing. Add controlled, delayed motions to hair, hems, tails, whiskers or gear; never replace a designed walk with independent sinusoidal joints. Compare the motion with animation-polish and motion-workflow; use motion_trails and contact audits as appropriate.
5. For swarms, calculate steering from an unchanged snapshot of neighbor positions and velocities before integration. Prioritize avoidance and constraints; seek/arrive can drive desired speed, separation prevents crowding, alignment and cohesion give group character. Do not treat flocking alone as navigation or collision handling.
6. For organic scenery, plan silhouette and composition first; noise/recursion/automata may supply background masks and variants. For tiles explicitly test repeat seams and cross-tile adjacency; for procedural maps separately test traversability. For creatures, start with environmental role, locomotion, sensory structures, silhouette and heading cues. Independent traits (appendages, body masses, fins) should change behavior and match the camera, rather than simply decorate a generic blob.
7. Inspect at native scale and nearest-neighbor preview, on light and dark backgrounds and with neighboring tiles/actors. Review the time sequence, first/last transition, silhouette stability, visual hierarchy and distinct seeds. Refine rules and edit matrices. Export source configuration, seed, palette, generated matrices and native PNGs. Preserve manual corrections separately so regeneration does not erase them.

## Bundled native procedural seed generator

Use `scripts/procedural_seed.py CONFIG.json --out NEW_DIRECTORY` to generate editable matrices and a standard renderer manifest. No extra dependencies for generation. This is a small original implementation of two techniques, **not** a port of the book or full physics engine.

- `field`: periodic interpolated **value noise** in x/y/time, not gradient Perlin noise. Choose lattice resolution `cells: [nx, ny, nt]`, `ramp` ordered low to high (dot allowed), optional extra octave with `detail` mixing weight (0–1). Spatial wrap and cyclic time are inherent; first and last frames are adjacent samples, not duplicate endpoints. Tile samples need not have identical first and last columns. Good for terrain/texture masks or ambient textures; review clusters and seams.
- `emitter`: periodic stream of integer birth slots and stable seeded particle parameters. Each frame gathers active births from current and prior cycles (lifetime at most one period). A particle has continuous initial position, velocity, constant acceleration and age-based glyph/size. Draw older particles first, clip at canvas boundary. Good for repeatable ambient glow, sprays and drifting particles. Not an interactive game emitter, collision solver, burst sequencer or sprite rig.

Common JSON keys: `mode`, `width`, `height` (1–256), `frames` (1–128), `duration_ms` per frame (integer), `seed` integer, `palette` standard glyph-to-hex mapping, `ramp` nonempty glyph string (each letter or dot is a band). Keep canvas × frames at or below 2 million pixels.

Field example:
```json
{"mode":"field","width":48,"height":32,"frames":12,"duration_ms":100,"seed":42,
 "palette":{"a":"#193653","b":"#275c70","c":"#449b94","d":"#9bd0bb"},
 "ramp":"aabcd","cells":[3,2,2],"detail":0.23}
```

Emitter example (units: pixels, seconds, pixels/second and pixels/second²; y positive down):
```json
{"mode":"emitter","width":64,"height":48,"frames":24,"duration_ms":80,"seed":12,
 "palette":{"a":"#436b91","b":"#81e0db","c":"#fff3ba"},
 "ramp":"ccbbba.","origin":[32,38],"spread":[5,2],"velocity":[0,-21],
 "velocity_spread":[11,5],"acceleration":[0,8],"births_per_frame":2,
 "lifetime_frames":[10,19],"radius":[0,1]}
```

Render the generated `project.json` with `scripts/render.py` as usual. Keep the copied `config.json` alongside the matrices. Use an empty or new output directory; never overwrite a hand-edited generation. For gameplay-driven simulations, implement engine-specific state/physics separately; bake only suitable aesthetic loops.

## Source map

Author: Daniel Shiffman, *The Nature of Code*, online edition, <https://natureofcode.com/>. The author makes the book accessible online under Creative Commons; use original notes and independent implementation, not redistributed chapters, illustrations or copied example code. Check each resource's terms before incorporating its actual assets/code.

- Introduction: <https://natureofcode.com/introduction/> — scope: nature-inspired mathematical models for creative software, not scientific realism.
- 0: <https://natureofcode.com/random/> — weighted chance and coherent noise; value noise versus gradient noise.
- 1: <https://natureofcode.com/vectors/> and 2: <https://natureofcode.com/forces/> — vectors, accumulated acceleration, gravity, resistance.
- 3: <https://natureofcode.com/oscillation/> — angular motion, periodic behavior and spring attachments.
- 4: <https://natureofcode.com/particles/> — emitter lifecycle, systems of particles, forces.
- 5: <https://natureofcode.com/autonomous-agents/> — steering, flocking, spatially local rules (Craig Reynolds).
- 6: <https://natureofcode.com/physics-libraries/> — physics libraries and constraints.
- 7: <https://natureofcode.com/cellular-automata/> — grid state, neighborhood updates, emergent patterns.
- 8: <https://natureofcode.com/fractals/> — recursive geometry, trees and L-systems.
- 9: <https://natureofcode.com/genetic-algorithms/>, 10: <https://natureofcode.com/neural-networks/>, 11: <https://natureofcode.com/neuroevolution/> — exploratory optimization and controllers; conceptual reference only, not integrated runtime ML.
- Appendix: <https://natureofcode.com/appendix-creature/> — visual exploration of creature forms, orientation, environment, shape-behavior correspondence.
