# Procedural game spaces and visual output (V25)

Study source: Noor Shaker, Julian Togelius and Mark J. Nelson (eds.), [*Procedural Content Generation in Games*](https://www.pcgbook.com/) (2016), especially author-version chapters [3](https://www.pcgbook.com/chapter03.pdf), [4](https://www.pcgbook.com/chapter04.pdf), [5](https://www.pcgbook.com/chapter05.pdf), [11](https://www.pcgbook.com/chapter11.pdf) and [12](https://www.pcgbook.com/chapter12.pdf). The authors host their final author-version PDFs. The procedure below is an independent adaptation for original native pixel art, not a port of the book's code or examples.

## Model, generate, decorate

1. Write the gameplay contract: camera, actor dimensions and traversal (jump/reach, walkable surfaces, entrances, doors, water, occlusion), world/room size, landmarks, required route and optional branches. A side-scroller needs support and jump arcs; an overhead or isometric map has different movement and sorting rules. Keep these rules outside the palette or decorative texture layer.
2. Represent the *structure* first: room/region graph, solid/empty mask, height/biome field, transitions and player path. Identify which parts are authored and pinned. Generate geometry from this abstraction, then choose native tile families, silhouettes, depth layers and material motifs for its regions. Preserve collision masks independently of grass, roots, shadows and overhangs.
3. Pick methods by what they control: partitioning for deliberate room separation (often boxy), digging agents for paths, cellular automata for cave-like masks, coherent noise/fields for broad terrain or material variation, and bounded grammars for branching vegetation or modular structures. Combine only when a layer has a clear job. A natural cavern can use a coarse route/anchor graph, an organic mask and a connectivity repair pass; pure cellular smoothing does not guarantee a specified route. Noise alone does not decide a playable map or a well-composed sprite.
   For a concrete cellular room/passage procedure and its source-specific failure cases, see [cave mask construction](cave-masks.md).
4. Use a reproducible seed. For streamed chunks, sample shared fields in world coordinates, give local smoothing a neighbor margin, and inspect both sides of each boundary. Keep authored overrides and placed landmarks separate from regeneration. At the final native grid apply visual variation after collision/topology is fixed; test visual transitions across tile and chunk seams.

## Evaluate the *generator*, not a favorite sample

- Run a reproducible batch of distinct seeds, including edge-case sizes and biome transitions. Record failures, not only attractive screenshots. Check graph connectivity, entry-to-goal route, room/air-pocket size, jump/reach constraints, collisions and spawn safety appropriate to the camera and game. Repair or reject invalid results by an explicit rule.
- Compare the generated batch for repeated silhouettes, region proportions, path lengths, empty/solid balance and landmark distribution. These are illustrative measures, not universal quality scores. If every world looks alike, vary high-level structure before adding small random decorations. If constraints are too weak, control the abstract plan more explicitly.
- Inspect a contact sheet at actual display scale and play through representative seeds. Judge focal readability, foreground/background contrast, organic shape rhythm, cultural/biome identity and whether the environment supports the intended actions. Automated metrics cannot certify beauty or fun; visual review of one cherry-picked seed cannot establish generator reliability.
- Preserve designer edits: lock or mark selected routes, landmarks or silhouettes, then regenerate only unlocked regions and recheck constraints. Keep the human's explicit choices visible in the generated result. This is an adaptation of the book's mixed-initiative design discussion, not a claim that the bundled scripts provide a live level editor.

## Scope and source map

- Ch. 3 distinguishes representation, construction and geometry, and covers partitions, agents and cellular caves; its discussion explicitly notes that some organic methods are hard to control for exact room connectivity.
- Ch. 4 discusses stochastic terrain, gradient noise, scale and gameplay demands. Do not confuse the skill's periodic **value-noise** texture helper with Perlin/gradient noise or with a validated terrain engine.
- Ch. 5 uses grammars and bracketed L-systems for branching structures; growth needs limits, species-specific silhouettes and native-grid simplification before final art.
- Ch. 11 describes human-guided creation and pinned geometry; Ch. 12 explains evaluating an expressive range of outputs, constraints and player experience rather than trusting a few selected examples.

No full book PDF, diagrams, code or third-party game assets are bundled. The chapters were inspected selectively; no claim is made to have implemented or tested a production world generator from them.
