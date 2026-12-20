# Functional anatomy: pose-dependent form and expression (V13)

Read when a character changes pose, handles an object, reaches, crouches,
speaks, or changes expression. Combine with figure-anatomy.md and the
motion workflow. Apply to every camera and degree of stylization, including
native portraits, game-size sprites and the optional 3D route. This extends
the structural construction method; it is not a medical or rigging manual.

## From structure to changing silhouette

For a new action, establish the neutral model, bones/joint landmarks, joint
orientation, weight/contact and camera. Plan the next key pose in world/body
space, then project it to the target native grid. Preserve identity and
segment lengths in body space; apparent lengths change with projection.
Before coloring, redraw the silhouette and negative spaces as a response to
the pose. Don't simply swing the exact same rigid limb bitmap on a pivot.

Use this pose worksheet (only relevant parts need detailed study):

| Action | Construct the changing shape | Inspect in the rendered image |
| --- | --- | --- |
| Reach sideways or overhead | Move the shoulder girdle with the upper arm. Tilt clavicle, turn scapula upward, re-form chest/back and armpit transitions. | Does reaching create a continuous torso-to-arm contour? Is the shoulder stranded at its resting location? |
| Bend/extend the elbow | Rotate at elbow, compress the inside, adjust the biceps/triceps envelope and taper to wrist. | Identify elbow point; maintain upper- and lower-arm mass instead of stretching a single tube. |
| Turn palm up/down, hold or turn a tool | Rotate around the long forearm axis, redraw wrist/thumb orientation, sleeve and grip together. | Does the same hand still grasp the handle? Is handedness preserved? |
| Crouch, land, kneel | Coordinate hip, knee, ankle and torso; establish front of knee, folding behind it, thigh-calf overlap and supported foot. | No reverse-bent or laterally hinged human knees; avoid identical capsule outlines across the bend. |
| Push off, balance on forefoot | Lift the heel around forefoot contact, shape calf/Achilles transition and shoe bend. | Compare planted and released contacts; no sliding flat shoe or toe teleport. |
| Turn or tilt the head | Reorient the cranium and jaw; adjust neck diagonals, trapezius and clavicle connections. | Neck joins base of skull and torso; no rotating detached head. |

Use these as qualitative anatomical prompts, not exact clinical joint limits.
Pose restrictions vary with people, clothing, style and species. At very
small sizes express the change via silhouette or one clustered value shift
rather than tracing individual muscles. For loose clothing, set tension and
compression from contact/pose before choosing folds. In 3D re-pose the
connected mesh, scrutinize deformed joint loops and rerasterize at native
resolution; don't replace the whole mesh with independently rounded parts.

## Expression and dialogue sprites

Make one original neutral face *directly* at the requested head/portrait grid.
Keep cranium, hairline, ear locations, light direction and eye position stable
in face coordinates as intended; turn the whole head separately if requested.
For each expression choose visible feature motions, not a fixed formula for
emotion. Plan two or three correlated edits rather than replacing only a mouth
glyph. These are possible acted/stylized designs, never evidence of someone's
actual feelings or universal emotional signatures:

- Brighter or amused: corners of mouth move outward/up; cheeks may rise and
  lower lids narrow. Avoid a huge disconnected black grin.
- Alert or surprised: brows rise and apertures may open; if the jaw drops,
  adjust chin/mouth volume instead of painting a larger hole on a fixed jaw.
- Intent/focus: vary brow angle and lid opening; a quieter mouth may support
  the look. Use asymmetry when it strengthens that character's acting.
- Tension or sadness: experiment with inner brow shape and lip corners.
  Characterize the expression through context, other features and posture,
  not a universal set of facial lines.
- Blink: keep orbit and cranial volume; replace visible eye aperture with
  a closed lid cluster, then reopen. Add no permanent thick black eye line.
- Speech: plan closed, open and rounded mouth shapes and jaw movement when
  appropriate. Don't claim accurate lip sync from a few generic shapes.

At 8–12 px head size, prioritize one or two legible clusters and body acting.
At larger native portrait grids, redraw eyelids, cheek and mouth planes,
not every wrinkle. Keep pupils/gaze and occlusion consistent as eyes open or
narrow; don't mirror accidental asymmetry or change skin hue merely to signal
emotion. Test original neutral vs expression variants against light/dark
backgrounds at 1× and enlarged. In an actual animation, check intermediate
poses, timing and return to rest; a set of expression stills is not animation.

## Focused practice and review

- Before a full sprite sheet, make paired native key poses of a chosen
  action (e.g. reach down/overhead or planted foot/toe-off). In the draft,
  identify the shoulder/hip/knee/ankle or wrist/thumb and the contact points.
  Compare the rendered poses in the same view, at native scale, not solely
  guide coordinates. For another camera, project and redraw the visible
  planes rather than resizing the first frames.
- For a portrait study, compare neutral and two acted variants. Ask whether
  the same original character is recognizable and acting reads with minimal
  meaningful feature changes. Preserve editable palette/indexed source.
- Review body mechanics, mass, folds, silhouette, gaze and continuity
  independently of palette and file integrity; use the motion audit only for
  its measured geometry checks. See anatomy-sources.md for the book and
  contemporary anatomy references. Reject outdated racial typologies,
  rigid sex/body canons, judgments of character from physical traits, and
  deterministic facial-emotion interpretations in older anatomy literature.
