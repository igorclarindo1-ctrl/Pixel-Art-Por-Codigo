# Anatomical construction for original characters (V12)

The goal is credible, expressive surface form at the chosen native pixel
budget, not an anatomy textbook rendered in pixels. Use this for any
view and stylization (and as a model/pose blueprint for optional 3D).
Based on selected publicly readable Anatomy for Sculptors articles;
see [source map](anatomy-sources.md). The artist's models and illustrations
are not templates. Build original anatomy for the actual brief.

## Gesture → structure → surface → pixels

1. Define original concept, personality/role, age category, broad build,
   viewpoint, gesture/action and native size. Decide the style's degree
   of abstraction and exaggeration explicitly. Don't assume one game,
   one gendered silhouette, a fixed number of head units, or a
   particular face. For multiple characters use contrasting proportions,
   silhouettes, postures and features, not palette swaps alone.
2. Begin with one flowing action line and the support condition.
   Identify where weight is supported, the direction of movement,
   negative space and the pose's main angle. A neutral stance can be
   natural and asymmetrical without losing a shared game pivot.
   A relaxed person is not a rigid symmetric doll unless required.
3. Construct three large volumes with local axes: head (cranium and
   jaw), thorax (front/back/top planes) and pelvis (bowl/wedge).
   Sketch the flexible spine connecting them; record their tilts,
   orientation and overlap. Thorax and pelvis can counter-rotate.
   Stretch the side of the torso away from the bend and compress the
   other. Do not split them into independent spheres floating in space.
4. Place bony landmarks and joint centers: neck base, clavicle and
   acromion, shoulder joint, sternum/rib-cage edge, spine, iliac crest,
   front pelvic points (ASIS), side of upper femur, elbows, wrists,
   knees, ankles and contact point. Check their relation in the
   chosen projection. Bony cues are generally more reliable anchors
   than clothing hems or soft-tissue contours. They are construction
   guides, not always lines or details to draw.
5. Attach limb masses as tapered, continuous sections. Start from the
   skeleton and the role of the muscle, then group nearby anatomical
   forms into flowing value clusters. The widest parts of neighboring
   masses usually occur at different levels. Avoid uniformly inflated
   capsules, stacked circles, deep black lines separating every muscle,
   identical limb widths or symmetry of each limb's two contours.
6. Add soft tissues, clothing and hair as overlapping volumes which
   conform to the underlying structure. Preserve broad plane groups
   and one light direction. Define body shape even where clothing
   obscures details, but do not draw hidden anatomy through clothing.
7. Build native silhouette and value-block draft before fine features.
   Check silhouette, action, proportions, and the head/hand budget at
   1×. If weak, correct anatomy/pose first instead of adding highlights.
   Add only meaningful texture or feature clusters. Review enlarged
   and at intended game size on light and dark backgrounds.

Use [camera workflow](camera-workflow.md) and
[turnaround](turnaround-workflow.md) for projection. Use
`pose_guide.py` or `projection_guide.py` with explicitly authored
original landmarks if helpful. They project coordinates, not anatomy.
If comparing poses in 3D, preserve chosen bone-segment lengths unless
stylized deformation is intentional. Projected 2D lengths naturally
change with foreshortening; do not demand equal apparent lengths in
different views. Check the actual rendered pose and silhouette.

## Human proportions as design controls

Treat familiar adult head-unit studies (roughly 7–8 for a naturalistic
adult standing upright) as rough starting measurements only. A stylized
game character may deliberately use 3–6 head units, or other ratios.
In a foreshortened/projected view, measured pixel height is not the
unprojected ratio. Set head scale, neck length, rib-cage shape/depth,
pelvic width/depth, upper/lower limb lengths, hand and foot scale
independently for the intended build. Human variation is continuous:
age, musculature, fat distribution and skeletal differences interact.
Do not prescribe attractiveness or infer identity/sex/ethnicity from
body landmarks. Observational references and the character's actual
design override averages.

For same-height NPC variation, choose distinct original silhouettes
with different shoulders, waist transition, chest/pelvis relationship,
limb mass and posture. Preserve a compatible ground pivot and equipment
interfaces if needed, not identical contours. Record desired silhouette
differences before drawing. Never resize a larger picture to obtain an
apparently native sprite. A new size receives new native construction.

## Surface forms that survive a small grid

- Shoulder: clavicle/scapula establish the shoulder girdle; the arm is
  connected below/around the shoulder cap, not an external ball. Draw
  deltoid volume flowing into upper arm, connected chest/back/armpit
  transitions. When raising the arm, account for shoulder-blade and
  clavicle movement in the upper torso.
- Arm: upper arm tapers toward the bony elbow; forearm has a fuller
  portion away from the wrist and tapers into its narrow end. Locate
  outer point of elbow and wrist before muscle highlights. Forearm
  rotates for palm-up/palm-down; hand/sleeve orientation follows it.
  On bend, outside length and inner compression change the silhouette,
  not just colors. Check front/back/profile differences.
- Pelvis and legs: define pelvis tilt, actual hip joints and femur
  trajectory before designing the thigh envelope. The prominent upper
  thigh/side hip landmark is not the hip joint center. Thigh groups
  converge toward a smaller bony knee; calf form sits above its tapered
  Achilles/ankle zone. Offsetting medial/lateral masses and their
  heights can look more organic than a symmetric tube. During stepping
  identify planted foot and flexible free leg; coordinate hip/shoulder
  counter-movement. Do not draw thigh and calf as disconnected spheres.
- Feet: construct heel, ankle, instep and forefoot as connected wedge
  with different profiles in side/front/back and top views. Toe direction
  and ground contact must be intentional. A flat planted shoe, toe-off
  and airborne pose differ; do not force flat feet on all frames.
- Hands: plan gesture first: palm has depth and an arch across the
  knuckles, which therefore do not form a straight row. The thumb has a
  separate angled base; its pad and the outer palm pad shape grip.
  Fingers vary in lengths and bend in segments; the surface of finger
  webbing is not a sharp V all the way to the knuckle. At tiny resolution
  group fingers into one mass plus thumb/negative space; redraw grip
  at a larger native size only if required. Avoid rigid equal prongs
  or a round blob detached from a wrist. Test both hands with equipment
  and the actual equipment handle.

## Head and facial plane workflow

At the final native head grid:
1. Establish **cranium** (skull mass, including the back of the head)
   plus jaw/chin volume; decide face width relative to cranium. Mark
   head axis, brow, cheekbone plane, eye sockets, base of nose, mouth
   plane, chin, ear placement, neck attachment. A profile is not
   merely a half-width frontal drawing; a three-quarter face must
   curve around the volume with far-eye/cheek foreshortening.
2. Block the forehead plane, temples, orbital region, cheekbone,
   projecting nose and muzzle/mouth volume, jaw/neck connection.
   In front, the brow-to-nose and nose-to-chin distances can be
   helpful checks; a roughly midpoint adult eye line is only a
   starting cue, not a pixel formula. Hairline varies and hairstyle
   changes the apparent crown. For stylization move features carefully
   while maintaining the underlying volumes.
3. Draw pose and expression through clustered changes of eyelid,
   brow, cheek and mouth corners; mouth and eye apertures are not
   the entire expression. Keep eyelids wrapped around eye volume,
   form the nose with a plane break, and group facial features
   with shadows. Avoid two detached black dots on a blank circle;
   an intentionally simple chibi face may use a few pixels if the
   head silhouette and spacing still carry expression and view.
4. Use 3–4 value groups for an initial face study. Preserve lit planes,
   quiet midtones, deep occlusion under the brow/nose/hair and one
   purposeful focal point. In small sprites, a subtle 1–3 pixel
   difference can change perceived expression and age. No arbitrary
   facial feature outline or uniform glossy cheek shading. Test
   apparent eye size and facial shape with a few deliberate options.
5. Hair: solve head volume first, then place hair as a coherent cap
   with distinct growth/flow, parting, locks and silhouette. Do not
   draw a helmet of isolated bubbles; group light/shadow by volume
   and retain the cranium visible in the implied outline. Hair
   movement lags head/neck motion according to weight and attachment.
6. For multiple directions, plan one original head in each required
   projection, keeping recognizable landmarks, hair part and asymmetry.
   For a portrait with room, refine eyelids, cheek transition, lips,
   nose wings and ear shape; for a tiny sprite remove details that
   cannot read. Never downsample a polished portrait to claim native
   sprite construction.

For pose-dependent surface reconstruction and coordinated expression variants,
use [functional anatomy](functional-anatomy.md).

## Practice and review

- For a new concept, compare silhouette/plane draft/final details at
  actual native size. A practical study can start with two native head
  variants (front/profile or three-quarter), a standing figure and an
  action pose, keeping art direction independent of a game genre.
- Review by describing visible shapes first: role/gesture, silhouette,
  convincing mass relationships, support, hand/face readability and
  lighting. Identify any doll-like inflation or overly mechanical
  symmetry, unresolved negative space, or loss of identity across
  views. Use `review_sheet.py`, `audit.py` and native matrix edits.
  Passing numeric checks does not mean correct or pleasing anatomy.
- For complex deformation in 3D, follow
  [topology workflow](topology-workflow.md), preserving meaningful
  joint loops and pose/weight checks. For frame-by-frame 2D motion,
  follow [motion workflow](motion-workflow.md). Evaluate actual
  animation, not merely the anatomy of idle stance.
