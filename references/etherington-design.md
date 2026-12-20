# Visual design from the Etherington Brothers (V20)

Use this guide when a sprite, prop, creature or scene is technically correct but visually generic, overly rounded, cluttered or unclear. Adapt drawing concepts to native pixels and the chosen camera; author an original design. These are art direction decisions, not a rendering filter.

## Design options before details

1. State the role, movement, material and intended feeling in concrete terms. Record what must read at the game's actual display scale: face, tool, outline, entrance, terrain edge or landmark.
2. At the **final native grid**, draw three distinct filled silhouettes. For people, independently vary the relative height and width of head, ribcage/shoulders and pelvis/legs; join the masses with curves or angles according to anatomy and gesture. For animals use species-specific masses; for props and buildings vary body, top, base and supports. Do not force the same three boxes or proportions on every subject.
3. Compare the silhouettes at 1× in the actual scene. Mark a specific distinguishing feature and the surrounding negative space in each option. Reject variants whose identity depends solely on color, a floating accessory or hair pixels that disappear at native scale. Choose one to develop, then make a local *one-variable* comparison if needed: change only the jaw/hair, coat hem, tool shape or roofline while preserving the underlying grid and camera. Keep alternatives in separate files, not hidden in the final matrix.
4. Use material and clothing to show the subject's life, job, wear or behavior. Ask what the character carries and why, how cloth hangs from anchors, whether clothing fits or restricts movement, and which object is read first. Preserve believable layers and overlaps. Choose one or two storytelling details that survive at native size; avoid symbolic clutter or applying identical belts and pouches to every character.
5. Head and hair: first draw a distinct head/jaw profile and the *whole* hairstyle mass. On a rough three-dimensional head, map brow/eye/nose/mouth orientation with a curved facial centerline and horizontal guide appropriate to the view, then place small clusters. A profile's nose projects; a frontal face has different overlap. Avoid a pasted front-facing face on a side or three-quarter sprite. Only indicate individual hair strands when they follow the large mass.
6. For creatures, align feature shapes with behavior and locomotion (ears, snout, feet, horns, wings). Check the pose and visible planes in front/profile/top/isometric views as requested. Preserve the original design's proportions across views, without literally rotating a flat head or mirroring asymmetrical features.

## Construct objects and worlds as volumes

- Begin with a gesture or centerline and a few larger solids; draw cross-contour guides **around** cylinders, trunks, limbs, cloth and irregular rocks to reveal planes and taper. Use these as planning marks, then translate plane changes into intentionally shaped indexed color clusters. Cross-contours are guides, not mandatory dark stripe patterns.
- For buildings and hard-surface props, decide footprint, height, vanishing geometry or axonometric axes first. Maintain consistent through-lines across connected panels and decorative seams, including unseen continuation behind overlaps. For architectural scenes, draw an occupancy and depth plan before adding brick, wood grain, signage or damage.
- In a scene thumbnail, arrange one major mass, several medium masses and sparse small accents. Use foreground/middle/far depth only where the chosen camera supports it. Value contrast, negative space and scale differences should lead the viewer to the playable route or intended focal point. Inspect the layout with a representative moving actor at game size; an illustrated scene may still need clear collision silhouettes.
- Rocks, trees, roots, caves and clouds should differ in scale and grouping, with structural clusters that continue behind overlaps. For tiles, define transition families and collision shapes first, then place detail where adjoining pieces retain natural visual flow. Test isolated, connected and repeated layouts at native size; beautiful isolated tiles can form visibly repetitive or impossible maps.
- Distance usually reduces distinct details and contrast for legibility, but choose it relative to atmosphere, lighting and game style. A small crop or portrait may make a different choice. Match project palette and light direction.

## Apply to animation

Keep the shape identity across contact, passing, anticipation and action extremes; redraw folds, hair and perspective-specific occlusion. Test black silhouettes of key poses together. The same arm position copied between frames or a permanently rigid coat undermines the intended gesture. Use the motion and contact workflow to verify grounding; visual storytelling remains a separate review.

## Native-scale exercise and decision log

For an original 64-pixel-tall courier: make three 64×72 *new* silhouettes with contrasting shoulder/head/leg proportions and carry equipment in a different position, render at 1× and nearest-neighbor zoom, then choose one using role recognition, negative space and motion clearance. Make three small head-jaw-hair studies on that chosen body; place eye/nose clusters using the same camera. Build one native color/material pass and test the identity in the contact and passing poses. This is a procedure to execute, not a claim that an existing courier has been redrawn. If an old sprite is used as a baseline, label that clearly; for a genuine fresh-design test, start with new geometry.

At review, record: what is the focus, which option reads at 1×, what changed between alternatives, what remains inconsistent, and which frame/view reveals the problem. Existing `scripts/review_sheet.py` and `scripts/projection_guide.py` can compare alternatives and views; they do not make the visual choice.

## Source map and limits

- [The Etherington Brothers: index of 300 free *How to Think When You Draw* tutorials](https://theetheringtonbrothers.blogspot.com/p/every-how-to-think-when-you-draw.html), including composition, negative space, silhouette thumbnails, cross-contours, perspective, head angles, character shapes, terrain, buildings and effects. The list/index was accessible; many linked posts convey their instruction in images that were not fully parsed in this study. Do not claim to have completed all 300 lessons.
- [How to draw heads](https://community.wacom.com/en-us/etherington-bros-comics-crash-course-1-how-to-draw-heads/) and [hair and head shapes](https://community.wacom.com/en-us/etherington-bros-comics-crash-course-2-hair-and-head-shapes/), Etherington Brothers material published by Wacom: feature placement over a turned head and designing whole hair shapes first.
- [Character design and costumes](https://community.wacom.com/en-gb/etherington-bros-comics-crash-course-3-character-design-and-costumes/): independent proportions of body masses, hanging cloth and layered character information.
- [Storytelling through character design](https://community.wacom.com/en-gb/how-to-tell-story-through-character-design/) and [Concept art](https://community.wacom.com/en-gb/etherington-bros-comics-crash-course-5-concept-art/): visual narrative through belongings and presentation, and comparing deliberate design variations.

The descriptions and pixel procedures above are independent adaptations. Public tutorial access does not grant permission to redistribute tutorial panels, illustrations, book PDFs or the authors' character designs. Link to the tutorials; do not package their artwork with the skill.
