# Advanced motion: block, time, space, polish (V16)

Use for human and creature animation, props, effects, facial acting and
gameplay actions in any camera/style. This extends the anatomy, pose and
ground-contact workflows. The original animation design remains the
artist's responsibility; no tutorial character, image, rig or book is
bundled. See animation-sources.md.

## 1. Design the action and readable phases

- Establish purpose, character build/personality, view, game input and
  transitions: what starts the action, what must respond right away, when
  contact or impact happens, and when control returns. For narrative scenes,
  include character attention, intention and pauses; for interactive
  actions prioritize gameplay response and readable silhouettes. Anticipation
  should communicate the action, not introduce gratuitous input latency.
- Observe an original or permitted motion reference. Take notes at changes
  in support, direction, weight, gaze and effort. Use thumbnails or native
  silhouette drafts. Do not copy the reference's design or assume footage
  has the right pacing; adjust deliberately for character and gameplay.
- Define keys (essential extremes, decisions and support changes), then
  intentional **breakdowns** controlling how a pose turns into the next:
  leading joint/part, arc, lag and supporting foot. Intermediate drawings
  subdivide that movement; a linear average of two poses cannot determine
  a convincing breakdown.
- Block at the intended pixel grid with a few clear value/part clusters and
  record phases and display durations. Test native size, ground-supported
  translation and silhouette in a stepped preview before clothing/detail.
  Compare a strong contrasting pose vs a neutral variant; avoid synchronized
  symmetry or repetitive metronomic movement unless purposeful.
- For weight, show preparation, support and visible effort: shift/body lean
  over support when appropriate, flex at load, push/release, decelerate or
  recover. Heavy/fast/slow characters require different effort and response,
  not one exaggerated bob; for carried items coordinate hand contact and
  body movement. Scale actual poses to intended style without resizing a
  polished image.

## 2. Separate timing, spacing and paths

Timing is pose/event schedule and display duration. Spacing is the
displacement of a feature between observations. A path describes where
it travels. Two actions with the same total time can have noticeably
different spacing and performance. Use longer holds where readability
needs one, tighter position changes around a gradual start/stop, broader
displacement in energetic phases, a sharp stop, impact compression or
deliberate overshoot when justified. Not all motion should ease in/out.
Choose speed changes in the game view; do not demand smooth editor curves
or equal displacement at all times. At low pixel budgets, an intentionally
held pixel cluster can be preferable to jitter or antialiasing.

Before polish, compare trajectories of head/torso/pelvis, end effectors
(wrists, toe, prop tip, tail), and any visually important secondary part.
Map hand/feet to actual contact points when planted, not the bounding-box
center. Review local spacing (sprite relative to actor) and projected
world spacing (including actual actor movement) separately. Draw new
indexed poses rather than software-blending or warping existing art.
Examine arcs and changing separation in the rendered frames, then use
the timing review helper if annotations help expose a missed breakdown.

## 3. Overlap, expression and finish

1. First solve the primary motion (body and weight-support); test at
   target speed with the ground or interactive environment.
2. Keep parts attached: shoulder/hip shift does not mean separately
   rotating limb sprites. Add secondary motion with purposeful delay:
   scarf, hair, tails, ears, cloth and carried props follow main force
   and settle after it. Root, midsection and tips may reach extremes
   at different moments; vary delay/amplitude by stiffness and weight.
   Avoid all parts changing on the same sample or arbitrary time offsets
   that create detached accessories, floatiness or collision.
3. Add secondary acting that supports the main action. On faces or
   portraits block eye direction, blinking, brows and jaw before detail.
   Avoid forcing the entire head toward the camera or generic expression
   for every actor. In tiny sprites prioritize gaze, silhouette and a
   small cluster over a barely visible facial animation.
4. Polish in passes: first mechanics/contact, then readable path and
   timing, then secondary effects and small value/texture clusters.
   Maintain the intended articulation and volumes through direction
   and deformation. Play at full speed, slower, and in reverse to reveal
   surprising jumps, discontinuities and missing preparation/recovery.
   For loops review the seam on actual moving ground, not only in place.
   For non-loop actions verify start/end poses and return to gameplay.
5. Verify palette, alpha and alignment, inspect each camera requested,
   and adjust timing before adding still more frames. A technically valid
   sequence is not automatically a fluid animation. Report what was
   actually rendered, tested and what still requires iteration.

## Optional motion trail diagnostics

Author exactly one record per **observed rendered sample** (can also be
used for blockout planning, clearly labeled planned, not measured).
Use a shared native coordinate canvas; local x right/y down. Choose
matching IDs across samples. Actor offset is cumulative projected motion
in pixels; if the actor is stationary use zeros. For a loop pass the
cycle's total world displacement, including the seam. Fractions may
describe an actor offset or an estimated cluster center; no subpixel
rendering is implied. Example three-sample illustration, not a full
walk or validated action:

```json
{
  "canvas": [48, 64],
  "loop": false,
  "frames": [
    {"name": "ready", "duration_ms": 120, "points": {"wrist":[14,30], "hip":[24,42]}},
    {"name": "load", "duration_ms": 70, "points": {"wrist":[12,34], "hip":[24,44]}},
    {"name": "reach", "duration_ms": 110, "points": {"wrist":[30,22], "hip":[25,41]}}
  ]
}
```

Run `python3 scripts/motion_trails.py plan.json --out timing --space local`,
or use `--space world` to review world-space traces. The JSON report
includes both spaces, start times, per-transition distance and mean
sample-to-sample speed calculated using the preceding sample's display
time, and the wraparound interval for a loop. The PNG displays separate
labeled motion trails at identical scales; the line segments join observed
samples, not interpolated arcs. Overlapping labels may need a larger zoom
or a shorter segment. The final hold of a non-loop has no following pose.
The helper cannot infer actual feature locations, solve dynamics, certify
weight, or score fluidity. With contact annotations use motion_audit.py for
foot drift and contact_plan.py for species-specific planned support cycles.

## Practice

First test a small motion with 1–3 landmarks (e.g. an original bouncing
shape or swinging and settling accessory): compare an even spacing pass
and a deliberate spacing/lag pass with matching total display time. Render
actual native frames and inspect the loop/finish; identical duration does
not imply identical feel. Move to human/creature full body only once the
primary anatomy, support and paths read; retain source and explicit timing.
