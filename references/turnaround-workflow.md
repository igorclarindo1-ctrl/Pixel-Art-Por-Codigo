# Native character design and perspective turnaround (V7)

Use for anatomy and requested character turnarounds of any genre; choose the projection from [camera workflow](camera-workflow.md). The three-quarter example and 4/8-direction method below apply only to suitable views. Do not use them as universal defaults. A convincing view is a deliberately designed projection, not just
a vertically compressed front image or a rotated flat sprite.

For structure, gesture, faces/hands/feet and original proportion studies, read [figure anatomy](figure-anatomy.md). For animal or fictional creature anatomy use [comparative anatomy](animal-anatomy.md).

## 1. Build the body before costume

- Specify age, stylization, intended visible height (including hair/hat),
  empty canvas margins, body build, camera elevation, and ground pivot.
  Draw a simple naked mannequin in neutral, non-explicit clothing first
  when making a modular character; distinguish the construction study
  from the final asset.
- Create a native silhouette blueprint. Mark crown, chin, neck, shoulder
  plane, rib cage, waist, pelvis, elbow, wrist, knee, ankle and sole.
  Design widths and tapers with purpose: head oval, tapered rib cage,
  waist transition, pelvis as an angled mass, arm and leg segments.
  Use simple polygon/arc clusters instead of independent rounded balls.
  Keep enough space for clothing, face and pose to read.
- For body variation, tune chest width/depth/length, pelvic width,
  torso-to-leg ratio, shoulder width, waist taper and posture independently.
  Broader shoulders or wider hips are optional stylized cues, not biological
  rules or rigid gender templates. Distinct builds can share joint/pivot
  conventions without sharing the same silhouette.
- Check bare shape first, then hair, facial features, clothing and folds.
  Strong silhouettes beat tiny features added to weak proportions.

## 2. Change perspective by reconstructing volumes

For orthographic sprites use a consistent selected angle; for perspective or oblique see the camera workflow. Do not confuse camera elevation
(look down) with character heading (which direction the character faces).
Consider 25–40 degrees elevation a starting study, not a required style.

For each major region, sketch its plane facing the camera, visible upper
surface and curved/tapered lower edge. In a three-quarter top-down view:
- **Head:** visible crown, face positioned lower on the volume;
  side of the face revealed toward the direction of rotation.
- **Torso:** show shoulder tops, a curved collar/front lower edge, and
  slightly foreshortened vertical height. Screen-space width varies with turn.
- **Pelvis/waist:** shape the top waistband and lower contour as arcs
  on a volume, not parallel horizontal bars.
- **Limbs:** show the upper surfaces of sleeves and shoes;
  near and far limbs overlap differently. Render the far limb first.
  Establish foot contacts in world space and retain the common pivot.
  Far feet may appear higher on screen because of ground depth; do not
  force both feet onto a horizontal row in every view.
- **Lighting:** use top-plane highlights and cast/contact shadows from
  head, hair, belt and cuffs. Curvature comes from cluster shapes, not
  soft gradients or dark outlines on every joint.

Use three distinct native drafts (front/side/top-down) of an original
simplified body when diagnosing perspective. Use `pose_guide.py` to
project the same 3D joint landmarks if useful, but hand-design the
native silhouette and surface clusters. No requirement to build a 3D
mesh. A direct 2D blueprint is often preferable for humanoid sprites.

## 3. Redesign for the available pixel budget

The target grid controls which anatomical divisions are legible:
- ~16 visible px: prioritize head/body/legs, compact hands, one facial
  focal cue; no tiny decoration.
- ~32 visible px: distinguish upper arms from hands, torso and pelvis
  from one another, tapered hips and recognizable shoes/clothing.
- ~48–64 visible px: give deliberate separate limb segments, shoulder
  and waist transitions, molded garment folds, meaningful eye/face
  clusters and hair masses. Preserve the selected proportional style.
- Larger: use additional form/detail only where it improves readability.

These are heuristics, not mandatory head proportions or fixed colors.
Never resize an existing drawing to satisfy a prescribed native height;
redraw the underlying volumes and pixel clusters for that height.
Use nearest-neighbor only for viewing enlargements. If the user asks for
multiple native sizes, create independent drawings with a common design
language, then compare at their actual sizes.

## 4. Design a turnaround when a directional set is required

For a fixed-profile game a single orientation (plus optional valid mirror) may suffice. For axonometric or other ground views define headings against the chosen world and screen axes before using this workflow.

1. Agree on cardinal camera views (N = away/back; S = toward camera/front;
   E/W = screen right/left), fixed world camera elevation, projected ground
   pivot, consistent pixel scale and character dimensions.
2. Draw north/back, south/front, east/side and west/side as ground-contact
   idle views. Transfer landmarks, clothing seams, hair volumes and props.
   As heading changes, reproject the front and side planes; expect
   occlusion changes instead of flattening or rotating the screen image.
3. Inspect and approve the cardinal views before adding NE, SE, SW and NW.
   Build the diagonal as a true turn, showing both planes in balance;
   foreshortening/overlap must reflect the heading, especially eyes,
   nose, shoulder, arms, hips and feet.
4. For a bilaterally symmetric design with compatible lighting, five views
   (n, ne, e, se, s) may support three horizontally mirrored drafts (sw, w,
   nw). Do not assume the rule holds for scars, side-parted hair,
   mismatched gloves, text, shields, handedness or directional lighting.
   Repaint or draw independent views as needed. A flipped directional
   light must be corrected, not treated as a valid final asset.
5. Review as an ordered eight-view contact sheet at 1x and enlarged scale.
   Check ID consistency, fixed pivot, true changes of facing, proportion,
   face orientation, visibility of accessories and light direction.
   Compare to native pose guides where available; do not force equal
   visible bounding boxes across orientations.

For explicitly approved mirroring, use `scripts/expand_directions.py` with
one named idle frame per direction and existing indexed manifests. It
copies the original layers into a new project, mirrors only missing
directions about an explicit vertical axis, preserves layer order and
positions, and records which directions are drafts. You can provide all
eight to reorder without mirroring. The default axis is width/2 in
pixel-edge coordinates; set `--axis` to the actual common pivot if needed.
It refuses to generate missing mirrored views without
`--confirm-mirror`; checking symmetry remains the artist's job.

```bash
python scripts/expand_directions.py five_views/project.json --out turnaround --confirm-mirror
python scripts/render.py turnaround/project.json --out turnaround_render --preview-scale 5
```

Use separate manifests for animated walks and idle direction sheets.
A turnaround GIF is a view review, **not** a walking animation.
Review each direction's real contact/passing/up/down poses separately.
Keep head and movement facing consistent. Verify modular layers and
handedness across every animation, not just in the idle pose.

## General technique sources

Principles were informed by public Hanapix demonstrations, paraphrased
and independently adapted to code-authored native matrices:
- [Turning a character into top-down](https://www.instagram.com/reel/DgSa7G7T7lI/)
- [Side-scroller to top-down, start with four views](https://www.instagram.com/hanapix_/reel/DgcgwmtNM9_/)
- [From 16 to 32 px, redesign rather than resize](https://www.instagram.com/hanapix_/reel/DgSa75nv2vG/)
- [Body-type variation](https://www.instagram.com/hanapix_/reel/DgX3V0oBHBj/)
- [Character blueprint and rotation of planes](https://www.instagram.com/hanapix_/reel/DdRYX-kDrw2/)

No proprietary course materials, illustrations, sprites, layouts or
artwork are bundled. Apply the ideas to a genuinely original design.
