# Environment-guided plants and native pixel art (V27)

Use selected primary papers from the University of Calgary [Algorithmic Botany publications index](https://www.algorithmicbotany.org/papers/), not the index as if it were one tutorial. This is an original art workflow informed by [Runions, Lane & Prusinkiewicz 2007](https://www.algorithmicbotany.org/papers/colonization.egwnp2007.html) on space colonization, [Palubicki et al. 2009](https://www.algorithmicbotany.org/papers/selforg.sig2009.html) on self-organizing trees, and [Runions et al. 2005](https://www.algorithmicbotany.org/papers/venation.sig2005.html) on leaf venation. Consult [plant observation](concept-art-adaptation.md) for foliage grouping and [camera workflow](camera-workflow.md) for projection.

## Grow a skeleton to fit its environment

1. Pick an observed species or a deliberately fictional growth habit. Author a large crown *envelope* and trunk base, plus obstacles, nearby plants, wind/light direction and empty space required for actors or architecture. For a side view the crown can be a profile; for overhead/isometric begin in a consistent world-space plan/volume and project it later. Avoid using one flat side silhouette for all views.
2. Place seeded attraction markers inside the available crown area. Iteratively associate each marker with a nearby branch tip or node; extend eligible branches a short step toward their assigned markers, optionally biasing by gravity or light. Consume markers reached by growth, and stop at an iteration or size budget. This captures the papers' competition-for-space idea. Define influence and removal distances so growth neither stalls nor floods the area with tiny uniform twigs.
3. Keep a parent-child branch graph. Thicken supporting branches according to the structure they carry, with deliberate species-specific taper. Add foliage masses at viable outer branches, not evenly across empty crown. A canopy may intentionally conceal most fine twigs; separate silhouette, shadowed inner mass and sparse lit clusters.
4. Vary branch survival, apical/main-axis preference, exposure and bending to produce different tree *architectures*, not merely random leaf colors. Explicitly prune or bend selected branches after comparing variants. Do not claim a simplified light heuristic is botanical simulation; use it as an art-direction control.

## Leaves and small native grids

Inside a larger leaf silhouette, attraction sources and a branching connection graph can suggest a main vein and secondary veins. The venation paper models source proximity, growth and possible open/looping structures. At sprite scale keep only veins that survive 1× inspection; a 12-pixel leaf may need just a central axis or no interior line. Use branch/vein geometry to guide clusters rather than stamping the paper's diagrams into a texture.

Before rasterization, simplify the graph: remove subpixel branches, merge segments that collide visually, preserve expressive fork angles and negative gaps, and set widths in native pixels. For dense trees, test in the full scene with actor scale, collision footprint and depth sorting. Keep trunk/branch collision distinct from foliage overhang. For repeated tiles or procedural chunks, vary envelope and major scaffold first, then detail; check seams and awkward cut branches.

## Review exercise and limits

From the same species plan, compare three deterministic contexts: open space, an obstacle on one side, and a competitor or shade on one side. Show their native 1× silhouettes and the branch graph before/after manual pruning. Check that the environment changes the *large shape*, that the trunk supports the crown, that the game route remains clear and that projected foliage matches the chosen camera. One plausible tree does not prove the generator creates an interesting forest.

The papers' models and images were studied selectively; this reference does not implement their full 3D or biological simulations. No paper PDF, illustration, algorithm source code, model or third-party asset is bundled. A new script would require its own implementation and visual test before claiming this method as a functioning generator.
