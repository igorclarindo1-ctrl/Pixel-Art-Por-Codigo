# Native motion design and review (V8)

Use after choosing the perspective and grounding convention in
[turnaround-workflow.md](turnaround-workflow.md). Adapted from Saint11's
public animation lessons; see [sources](saint11-sources.md). Do not borrow
the artist's sprite designs. Author new poses and pixel clusters at native
size. Motion reference or projected anatomy guides can help without
becoming the finished art.

For human and animal motion, establish species-specific anatomy from [figure anatomy](figure-anatomy.md) or [comparative anatomy](animal-anatomy.md) first.

For changing anatomy during action, see [functional anatomy](functional-anatomy.md)
for shoulder girdle, forearm/grip, joint folds, foot articulation, neck and
facial expression. Redraw native silhouettes where the body changes shape.

Use [advanced animation polish](animation-polish.md) for intentional breakdowns,
contrast in timing, trajectory review and independent secondary motion passes.

## Design an action before rendering it

- Write the intended action, direction, speed, cycle duration, camera,
  logical ground pivot, body style and what should communicate weight.
  Keep camera/world heading constant during a straight walk.
- Start from an original idle with clear proportions; plan the key poses
  with rough, contrasting body-part colors. Test timing and silhouette
  before drawing clothing or interpolating. An in-between frame may look
  strange alone if it reads well in motion.
- Assign body-part landmark tracks and frame durations. Pose first, refine
  internal pixel clusters second. Preserve material volumes and redraw
  occluded surfaces instead of rotating/flipping the entire still.
- For each view, inspect the whole loop, a contact sheet with phase/time,
  native size and enlarged nearest-neighbor preview. Test movement of
  the actor on a ground/background reference at the intended speed.
  A static GIF can conceal foot sliding. Review mirrored views for
  handedness, directional light, hair, accessories and clothing.
- Use deliberate spacing and durations, not just more frames. Positions
  closer together slow the action; farther apart accelerate it. For
  anticipation or overshoot, use a hold or a brief opposing movement
  followed by a decisive action and controlled recovery.

## Biped walk and run

For natural biped walks, use [walk refinement](walk-refinement.md) to plan foot roll, hip/chest counter-rotation, arm articulation, personality and start/stop transitions. Check separate heel and toe contact anchors where possible.

For a walk, a full stride contains both left and right steps. A 6-frame
total cycle can convey a compact sprite walk (three drawings per step).
For larger native characters begin with 8 or 12 distinct poses when the
art benefits from it. Allocate phases by timing rather than forcing four
separate drawings into a three-frame half-cycle.

| Phase of one step | Ground and body | Arms and secondary motion |
| --- | --- | --- |
| Contact | Leading foot meets ground; trailing foot completes stance | Opposite arm leads; torso turns subtly |
| Down / load | Weight transfers onto leading bent leg, pelvis lowers | Shoulder follows, head settles slightly later |
| Passing | Stance leg supports, free foot passes it with knee bent | Arms pass beside body, hip and shoulder counter-shift |
| Up / release | Pelvis rises as stance leg pushes; free leg extends for next contact | Hair/cloth follow prior pose with delay |

Repeat with the opposite leg. An ordinary walk retains support; a run
has deliberate airborne intervals, stronger extension, a pronounced
landing/recovery and larger arm motion. For runs, start with 4–8 distinct
poses for small sprites, adding frames where readability requires them.
Do not create a run by merely accelerating a walk.

- Keep arm swing opposite the corresponding leg (except special gaits,
  carrying, injury or stylistic intent). Avoid arms floating rigidly,
  both legs swinging together, exaggerated body wobble or an unchanging
  pelvis. Do not impose literal screen mirroring when occlusion differs.
- A grounded forward step is a world-space event. In an in-place loop the
  planted contact point moves backward relative to the advancing actor.
  When the actor advances over the ground, the same planted point should
  approximately stay fixed in world space until release. The projected
  feet can differ in screen y because of world depth; their change should
  follow the heading, not a horizontal slide.
- North/south/side views differ: in frontal and rear views emphasize depth,
  leg overlap and weight transfer; the rear view may need less head bob.
  Side view reveals the stride and clear hand/foot movement. For diagonals
  project each foot/hip and near/far limb in the actual heading and keep
  the face/body oriented consistently; don't produce a sideways-looking
  character when motion is straight toward the camera.
- Maintain head orientation and crown/face volume. Allow controlled
  vertical bob and lag from the body; don't pivot the entire head to face
  the viewer mid-loop. Avoid a rigid doll or penguin by drawing real
  changing knee, ankle, pelvis and shoulder silhouettes.

## Secondary action and other motions

- Idle: a small 2–3-pose breathing study can bend knees or redistribute
  torso width while preserving volume. A longer loop can stagger hair,
  sleeves and head, with an occasional blink independent of breathing.
  Do not move the ground pivot.
- Subpixel illusion: shift an interior color boundary or small cluster
  before changing an outer contour; stagger onset across separate masses.
  This is indexed pixel placement, not fractional sampling/blur.
- Fast moves: draw a short intentional smear as a new indexed shape along
  the trajectory, not a software blur. Use anticipation and impact
  according to gameplay responsiveness; choose a grounded lunge or
  deliberately airborne action and distinct recovery/recoil.
- Squash/stretch: for soft creatures and energetic poses, compensate one
  axis when compressing the other to retain apparent mass. Rigid armor
  should not stretch; joint angles and overlapping soft parts convey motion.
- Quadrupeds: sketch the animal's actual limb anatomy, shoulder/hip
  position and paw contacts. Treat front and back limb pairs as offset
  cycles, selecting a species-appropriate walk, trot or other gait.
  Each contact sequence must be intentional. For a cyclic gait, see
  [animal locomotion](animal-locomotion.md) and optionally compile
  an explicitly authored support sequence with `scripts/contact_plan.py`. The spine/head follow
  weight transfer, with delayed head/ear/tail response. Far limbs are
  obscured appropriately. A boar, deer and cat need different knee/hock,
  paw, trunk and head motion; do not paste a biped walk onto four legs.
- Modular animation: sketch full silhouette first, separate visible and
  hidden surfaces into native layers, and redraw as required for each
  pose. Place shared landmarks and foreshortened overlap; conceal seams
  naturally with clothing/armor. Verify the neutral base plus each layer
  combination at all key poses. Do not simply rotate rigid rectangles or
  count a still as an animation.

## Optional numeric contact audit

For a walking/running study, author a motion-plan JSON alongside the
matrices. Coordinates are projected screen pixels (x right, y down), local
to the common frame; actor offsets are accumulated projected displacement
in the same units. Mark the **same physical contact point** on each planted
foot (e.g., a toe during toe support), not the foot bounding-box center.
Do not mark rolling or changing contact points as continuously planted.
Use the rendered frames to verify the landmarks. Example schema:

```json
{
  "canvas": [48, 72],
  "pivot": [24, 66],
  "loop_displacement": [0, 12],
  "frames": [
    {"name":"L contact","duration_ms":100,"actor_offset":[0,0],
     "head":[24,12],"pelvis":[24,42],
     "feet":{"L":{"point":[21,66],"state":"contact"},
             "R":{"point":[27,61],"state":"swing"}}},
    {"name":"L load","duration_ms":100,"actor_offset":[0,2],
     "head":[24,13],"pelvis":[24,43],
     "feet":{"L":{"point":[21,64],"state":"contact"},
             "R":{"point":[27,63],"state":"swing"}}}
  ]
}
```

This two-frame snippet illustrates coordinates, not a complete valid
walking motion design. Use one record per rendered frame. Optional
`head`, `pelvis` coordinates report body/head tracks (not aesthetic scores).
Use `contact` only for a persistent contact; `swing` includes airborne
feet. All frames use the same foot IDs. Include one cycle's total actor
displacement (including the last-to-first timing interval). Offset may
be fractional to represent actual engine motion while pixels stay integer.
For constant speed, derive offsets from accumulated durations and projected
actor velocity. The seam comparison advances the first frame by the loop
displacement. For a stationary idle, use zero offsets and displacement.

Run `python3 <skill-dir>/scripts/motion_audit.py motion-plan.json --max-slip 1`.
It prints frame-to-frame planted-point drift including seam, duration,
head/pelvis movement and support counts; exit 2 indicates contact drift
beyond tolerance or insufficient consecutive contact observations for any
foot. It does not establish a foot lock without measurements. For special rolling/turning contacts use
appropriate labeled contact points and interpret separately. Review joints,
arm timing, projected heading, visual silhouettes and motion reference
yourself. Passing checks does not establish natural animation or confirm
that provided landmarks match the rendered sprite.

## View-specific and platform motion (V9)

Choose the camera and projected axes from [camera workflow](camera-workflow.md).
The biped contact principles are not a top-down requirement.

- Profile running: design extended flight, forward-leg contact, load and
  recovery, and reverse limb roles. Produce a clear distinction from
  walking through airborne poses, stronger lean and changed rhythm;
  exaggeration depends on character style. Use optional in-betweens for
  larger sprites. Keep front leg/arm and far leg/arm separately readable.
- Jump: distinguish stationary rise and forward leap when both exist in
  gameplay. Plan push-off, ascent, apex/transition, descent and landing.
  Animate silhouette, eye/hand/foot cues, secondary hair/clothing and
  dust deliberately. Synchronize pose transitions to actual physics/events,
  rather than imposing a visual trajectory that fights gameplay. For an
  in-place jump, the engine moves the ground pivot; do not double-apply
  height. Use no or brief anticipation for immediate player controls.
- Wall slide/climb/wall kick: establish hand/sole contact on wall, change
  torso/limb shapes as weight transfers, and use small movements during
  sustained slide. On release or kick, separate from wall directionally
  and follow into airborne pose. Contact audit is only useful for persistent
  points on the same reference surface; do not demand planted feet in air.
- Dash, roll, crouch and slide: plan initiating posture, readable motion
  body/smear, optional motion hold, then recovery. Draw curved/rotating
  volume, not the original flat sprite spun on a canvas; preserve volume
  as silhouette compresses. Ensure actual collision/action timing matches
  frame events. Animation may be canceled according to game's controls.
- Strict overhead movement: orientation/heading cues and travel path are
  primary; don't imitate a side-view gait silhouette where only the top
  is visible. For axonometric movement project contacts onto the selected
  world axes/camera before checking slip, and test each direction used.
- First-person or portrait: hands/weapon, garment, mouth, hair, blinking,
  gaze or body gesture may be separate tracks; use their own view-space
  pivots and occlusion. A walk-cycle foot audit is not required for them.

For state transitions (idle, walk, run, jump, fall, land, climb, etc.),
keep readable entry/exit poses and anchor conventions so switching states
does not pop. Distinguish non-looping actions from looped states. Native
timeline durations and the actual player's movement determine spacing.
