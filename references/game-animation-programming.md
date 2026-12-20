# Skeletal animation and environment-aware posing (V19)

Adapt selected concepts from Gabor Szauer's *Hands-On C++ Game Animation Programming* to native pixel art, original rig guides and game animation. Use the existing motion planning, anatomy, topology and camera workflows. Do not turn a sprite into a generic bone puppet by default; native pixel authorship is still the default. The book's C++/OpenGL sample engine is not needed to use this skill.

## Choose the representation

- Indexed 2D sprites: author key silhouettes and breakdowns directly at native size. Track real anatomical landmarks and redraw skin, cloth, occluded surfaces and clusters. Do not interpolate RGBA frames.
- 2D or 3D skeletal sources: describe a rest pose with stable joint IDs, parent tree (acyclic), local translations/rotations and bind transforms. Preserve segment lengths and limb handedness. Separate fixed skeleton from animated motion and visible geometry.
- Use FK (forward kinematics) when a pose or rotation is the artistic driver. Use IK (inverse kinematics) when a specified world target must be reached, such as a planted foot, hand on a climbing hold, grasp or articulated prop. A solved end point is not a good pose by itself. Choose bend plane/pole, joint limits, contact orientation and a natural base pose.
- For a literal mesh asset, retain topology and normalized weights; combine global joint transforms with matching inverse bind transforms. Check elbows, knees and twisting joints in extreme poses; linear blend skinning may collapse volume in twists. Dual quaternion skinning can help with rotational deformation but does not fix poor topology or weights; respect scaling limitations and engine support. Do not claim both methods are implemented by the pixel rasterizer.

## Pose pipeline and sampling

1. Set a camera-independent skeleton and world axes; record each joint's rest transform and named parent. Evaluate locals in parent-before-child order to obtain world transforms. Keep world, model, bone local and screen units explicit; avoid applying root motion twice.
2. Author independent channels per joint: position, rotation, scale as appropriate. At missing channels use the rest/reference pose, not uninitialized data. Define clip time range, loop/clamp policy, named events (contacts, lift, hit, cancel), and transition rules. Author poses and sample at deliberate times using duration_ms in the native manifest.
3. Select held/stepped tracks for deliberate silhouette holds, linear motion for constant-speed translation or locked contact trajectories, and smooth cubic/Hermite/Bezier curves when acceleration/settling is needed. Check derivative scaling by actual segment duration; don't ease a planted foot's local translation independently of root speed. For 3D rotations use quaternions with consistent sign/shortest arc and normalized output. Use angle-aware interpolation for planar rotations, not raw Euler wrap across ±180°. Guard duplicate timestamps, zero-duration or one-key clips and extra duplicate loop-end samples.
4. Blend matching skeleton poses in joint-local space when transitioning between compatible actions: e.g. idle/walk/run. Align gait phase (contact or lift markers), synchronize times or normalized phase as appropriate, and check root movement separately. A numeric half-way pose can violate contacts; blend first, solve constraints afterward. Layer different body regions with masks (e.g. upper-body aim plus locomotion) and additive offsets relative to a chosen reference pose (not arbitrary absolute rotations). Avoid redundant blend stacks and ensure state transitions remain responsive.
5. Apply environment-aware IK after primary pose generation/modification. Determine contact from intended phase, not from the nearest floor alone; ground or handhold target is selected once per plant, stays fixed until release, and is transformed into the correct space before solving. Smooth weight of IK at engage/release. Correct pelvis/root and stride when target exceeds reach; never stretch silently. Solve ankle/hand orientation and heel/toe roll separately. Use joint bend limits, pole direction and collision avoidance in actual rigs. Multi-link CCD rotates chain joints toward the end goal; FABRIK alternately constrains points from the tip and the root. For a two-segment limb, an analytic triangle solution provides a useful guide, not a general solver.
6. Skin/deform geometry or project landmarks after posing. Verify original mesh weights/topology and manual silhouette; for native art redraw on the final indexed grid. Audit root motion, foot contacts, trajectories and silhouette against the rendered frame. Do not interpolate entire images or expect skeletal blending to solve pixel clusters.
7. Optimize only after profiling. Cache hierarchy and inverse bind matrices, precompute sampled poses when beneficial, share animation clips among compatible instances, use appropriate level of detail and budget for crowds. Baked clips are a legitimate option, particularly for native pixel sprites. Runtime shaders, texture baking and instancing are advanced alternatives, not assumptions for every game.

## Two-bone IK guide: original independent implementation

Use `scripts/two_bone_ik.py plan.json --out EMPTY_DIRECTORY` to calculate 3D joint positions for authored root, target and pole point per frame. Continuous positions are preserved; the tool also writes a projection_guide-compatible JSON config per sample if a projection setup is supplied. It constructs a triangle whose side lengths are fixed, clamps unreachable targets to the attainable spherical shell and reports the resulting target error. The bend point is selected toward the pole, enabling different elbows/knees in world space. It is **not** FABRIK/CCD, a rig installer, a collision or foot-contact solver, a skinning tool, or a general humanoid animation generator. It does not export rotation tracks, enforce biomechanical angles, solve pelvis movement, or resolve joint twists. A pole collinear with a non-straight chain is ambiguous: supply a meaningful pole rather than permit arbitrary knee flips. Coincident root and target is ambiguous and must be disambiguated in the plan.

Example (world z up; x/y world horizontal; length units chosen by artist):
```json
{
  "chains":{"leg_L":[0.48,0.45]},
  "projection":{
    "canvas":[64,64],"pivot":[32,58],"pixels_per_unit":44,
    "views":[{"name":"front","preset":"front"},{"name":"side","preset":"side"},{"name":"iso","preset":"isometric"}]
  },
  "frames":[
    {"name":"contact","duration_ms":85,
     "limbs":{"leg_L":{"root":[0.15,0,0.86],"target":[0.15,0.16,0.08],"pole":[0.15,1,0.45]}}}
  ]
}
```
The root is the hip, target is the ankle (not heel/toe contact); pole describes intended knee direction. To build an arm, use shoulder, wrist and elbow direction instead. Planted ankle targets must be designed from the foot orientation/contact and actor world motion. Provide the same chains in every sample. Projection is optional; with it, run `scripts/projection_guide.py OUT/contact.json --out REVIEW/contact` (separate directory per frame) for native guides. Review any reach clamp or nearly straight/folded limb, maintain pole consistency and anatomical proportions. The guide is supplementary to original authored poses and is not a final asset. When using perspective, do not perform IK in projected pixels since that would distort physical lengths.

## Source map and scope

- User-provided repository, Packt, MIT root license: <https://github.com/PacktPublishing/Hands-On-Game-Animation-Programming> (2020). README and selected implementation files inspected; no compiled executables, binary models, animations, textures or original C++ source bundled. See repository license and separate dependencies/assets terms if reuse beyond concepts is requested.
- Official publisher's chapter synopsis: <https://subscription.packtpub.com/book/business-and-other/9781800208087/pref/preflvl1sec03/what-this-book-covers> and <https://www.packtpub.com/en-gb/product/hands-on-c-game-animation-programming-9781800208087>. Chapters 2–5 math/hierarchy; 7–11 glTF/curves/clips/skinning/optimization; 12–15 blending/IK/deformation/crowds. The full book was not accessed.
- Author's public explanatory README: <https://github.com/gszauer/GameAnimationProgramming> — sampling, local pose hierarchy, curve types, pose modification, deformation.
- Selected code paths under `AllChapters/Code/`: `Pose.cpp`, `Track.cpp`, `TransformTrack.cpp`, `Clip.cpp`, `CCDSolver.cpp`, `FABRIKSolver.cpp`, `IKLeg.cpp`. Observed hierarchy, per-track timing/interpolation, update of a local chain to approach a target and conversion of world ankle target back to local pose. Some blending .cpp paths were unavailable; use publisher/author summaries for blending, skinning, optimization.
- The Python triangle solver and native review workflow are independent, not a translation or official implementation. No claim of compiling the sample engine or using it in Godot/Blender.
