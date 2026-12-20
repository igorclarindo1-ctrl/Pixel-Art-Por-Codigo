# Comparative surface forms and locomotion (V14)

Use for distinct native animal sprites, especially mammals, birds, mounts,
and invented vertebrate creatures. Based on selected Édouard Cuyer studies
and current corroborating sources (anatomy-sources.md). Use the source
illustrations to understand form, not as outlines or pixel assets to trace.

## Distinguish related structures at the chosen camera

First establish the species and relative depth/width/length of the thorax,
pelvis and skull. For many running quadrupeds the chest is deeper than wide;
do not simply turn a human torso horizontally. At low elevation, show the
shoulder girdle against the rib cage, belly contour and croup. In overhead,
use width and the narrowing/expanding trunk silhouette, not the side
silhouette rotated. In isometric/oblique view project both fore and hind
contact chains to the same ground plane; occlude distant masses rather than
changing their identity. Preserve world-space landmarks in turnarounds.

Choose a functional model before exaggerating it. These are examples, not
hard rules for every animal/breed:

| Animal | Native construction cue |
| --- | --- |
| Bear | Large shoulder/trunk mass, broad foot bearing on sole in stance. Draw the broad contact independent of the elevated wrist/ankle. |
| Feline | Flexible long trunk and mobile shoulder, compact rounded paw, often retractable claws; crouching changes spine, shoulder and hip contours. |
| Canine | Study the breed/species' muzzle/skull and paw placement; contrast forechest and tucked abdominal region only where observed. |
| Pig/boar | Fuller barrel and strong neck/shoulder, two main weight-bearing toes, smaller side digits; avoid dog legs with hooves added. |
| Cattle/sheep/deer | Paired hoof-bearing digits; distinguish croup, belly, neck, head, horn/antler attachment and distal limb length by species. |
| Horse | Shoulder and upper limb deep within body silhouette; elbow high by chest, front carpus (colloquially "knee") is wrist, narrow cannon and angled pastern below fetlock; rear stifle high, hock below. One main hoof-bearing digit per foot. Keep hooves distinct from tapering tendons and leg masses. |
| Birds | Lightweight articulated forelimb with inner/outer wing surfaces and overlapping feather groups. Study species-specific neck, body and beak before rendering. |
| Bats | Membrane follows long supporting digits plus arm/body attachment; bending creates a changing curved fabric-like surface. Retain digit rays, tension, folds and negative space rather than solid triangular plates. |
| Aquatic mammals | Limbs may become fins/flippers with proximal attachment and compressed recognizable segment structure; propulsion, flexibility and silhouette differ by species. Study the target animal; don't add paddles to a generic fish. |

Use the skull, eye socket, muzzle/jaw and cheek planes as a head blockout,
then layer ears, coat, jaw movement and species-specific teeth or beak.
Do not infer body proportions from a single outline. Study another view,
standing and action, especially before creating a turn or deformation.
For hoof or paw details spend pixels on contact shape, digit grouping,
joint silhouette and material transitions rather than drawing every nail.

## Author contact rhythms before pose drawing

Use an authored cyclic contact chart (independent of camera). It separates
which appendage supports the body, when it lifts/lands, and when the body is
unsupported. A gait with incorrect timing remains wrong even if joints move
smoothly. Build anatomy/weight transfer around this chart, then inspect the
actual movement over a moving ground. Choose reference footage appropriate
to the species, gait, speed and action, not a single walk for all creatures.

Horse examples: ordinary walk has four separate beats (left hind, left
fore, right hind, right fore, cyclic). Trot alternates opposite fore/hind
pairs, and suspension may occur. Pace pairs same-side limbs; canter has
three beats with a lead, gallop four and suspension in ordinary examples.
Actual timing, gait variation, leads and suspension differ. Do not use
equine rhythms as defaults for other animals, or claim a discrete schedule
is a veterinary simulation. Compare the real gait first. For flying,
swimming and crawling analyze propulsion/attachment rather than force a
four-foot contact chart on those movements.

### Optional contact chart compiler

Author frame count and per-limb placement and stance length as discrete
frame indices. Example *illustrative* 8-sample horse walk (not measured
durations or a claim of exact species mechanics):

```json
{
  "frames": 8,
  "limbs": {
    "LH": {"contact_start": 0, "contact_frames": 5},
    "LF": {"contact_start": 2, "contact_frames": 5},
    "RH": {"contact_start": 4, "contact_frames": 5},
    "RF": {"contact_start": 6, "contact_frames": 5}
  }
}
```

LH/RH = left/right hind, LF/RF = left/right fore, anatomical left/right
regardless of camera. Frame 0 is one arbitrary point in the cyclic loop.
Run `python3 scripts/contact_plan.py plan.json --out contact_schedule.json`.
It compiles one cyclic stance interval per labeled appendage, including
wraparound; prints an indexed contact/swing chart and reports landings,
lifts, support counts and unsupported sample frames. Adapt indices and
stance lengths to the observed motion, and label independently for other
creatures. It does not infer gaits from images, assign joint angles, draw
frames, check balance, or support multiple stance intervals per limb.
For noncyclic jumps or complex/multi-contact appendages make a custom chart.

Use the plan while authoring native key poses: retain foot identity when
occluded, load limb at contact, shift shoulder/hip and torso, bend with
lift, swing, replant and follow-through. Avoid unsupported frames unless
intentional. Add intervening native poses for smooth movement; duration and
spacing must suit the action, not simply chart sample count. Cross-check
with annotated `motion_audit.py` when world-space points and actor motion
are available, including the loop seam. Numerically correct contact targets
are not a guarantee that the drawn feet follow them.

Review silhouette/contact and near/far leg identity at game size and in a
contact sheet. For optional 3D keep continuous deforming joint loops,
test folds and skinning in key poses, and rasterize each at the final
native pixel budget. For both methods preserve proportions, camera and
ground alignment; validate animation only after seeing it at actual speed.
