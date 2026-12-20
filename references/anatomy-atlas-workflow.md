# Optional 3D anatomy atlas and landmark transfer (V15)

Use as a study workflow, not as game-ready bodies. Z-Anatomy is an external
anatomy atlas implemented with a Blender application template, including
BodyParts3D-derived structures. Its supplied human model is described as
male. It is useful for inspecting relationships between bones, muscles,
surface landmarks and joint axes in 3D; it is not a generic humanoid rig,
all-body-type dataset or verified animation library. Never assume a
medical anatomy mesh has production deformation topology.

## Separate reference, authorized hybrid and original asset

- Prefer **study only**: observe selected structures in the original
  atlas, then design independent proportions, pose, volumes, stylization,
  clothing and native indexed shapes; do not transfer actual model geometry,
  texture, contours or pixel renders into an original-from-scratch asset.
- For commercial redistribution or explicit model-derived output, verify
  current component-specific licenses/provenance, attribution and
  share-alike or other terms first. Do not infer commercial rights for
  all included assets from the top-level CC BY-SA statement. Some
  third-party pieces are identified as noncommercial in the repository;
  the current Z-LICENSE and author clarification require review. Keep
  unverified items out of distributed game/skill packages. Do not claim
  commercial clearance, apply an incompatible license or bundle the atlas.
- Use the user's independently created/authorized scene for exports.
  Do not download huge archives unasked or enable unknown embedded scripts.
  If the atlas is explicitly obtained, preserve source/licensing metadata,
  inspect archives in a separate workspace, keep the original read-only,
  open a study copy with auto-run disabled and use the official template
  instructions only when the user wants installation and trusts the code.
  See source map for current access and license pages.

## Study setup by region and camera

1. Choose the subject and final native sprite dimensions before studying.
   Isolate relevant skeletal and surface structures (e.g. shoulder girdle,
   thorax and pelvis, elbow and wrist, knee and foot, skull and neck).
   Compare front, profile, rear and needed oblique/overhead/three-quarter
   views in a consistent scale. Study muscle attachments and bone
   landmarks rather than copying an anatomical database's proportions.
2. Use regions as an observation checklist: mark the true joint center
   and nearby visible landmark separately; record which structures are
   visible, hidden or overlapped from the chosen camera; distinguish hard
   bony cues from mutable soft surface and clothing.
3. Create an independent simplified original figure/creature in Blender
   if useful, or draw the native silhouette from the observed principles.
   Keep reference pose, intended stylized body and clothing separate.
   Change proportions independently for diverse characters, and use
   appropriate species-specific references rather than a human atlas for
   animals. Only if requested, move the original mesh into the optional
   direct native mesh-rasterization route after topology review.
4. For an original/authorized rig already posed, mark only chosen joint
   centers and visible landmarks. Prefer explicit Empty markers (named
   and positioned intentionally) or evaluated pose-bone heads/tails;
   mesh object origins are not automatically useful joints, and bone
   endpoints may not be anatomical landmarks in nonanatomical rigs.
   Parent markers deliberately if they should track moving parts. Do not
   infer joints by matching ambiguous anatomical object names.
5. Export coordinates if multiple poses/views warrant it. Preserve one
   facing convention and fixed world origin/scale across animation, or
   explicitly choose a moving translation origin for in-place motion.
   Inspect off-canvas points, correct projection, occlusion and contact.
   Native guides are not sprite silhouettes: author actual regions,
   clusters, lighting and details independently at the final grid.

## Optional Blender landmark export

For original/authorized .blend files, create a separate Empty
(e.g. `guide_origin`) at the agreed ground pivot. Orient its local
+X/+Y/+Z to the projection guide's screen-right at yaw 0/toward frontal
camera/up convention. The first sampled origin rotation defines the fixed
axes; its scale is deliberately ignored. Scene unit scaling is not applied;
choose pixels_per_unit in Blender coordinate units. Use parent/evaluated
bone transforms for motion, not rest pose endpoints.

Example input (adapt object and bone names to the actual scene):

```json
{
  "canvas": [48, 68],
  "pivot": [24, 65],
  "pixels_per_unit": 32,
  "frames": [1, 12],
  "origin_empty": "guide_origin",
  "track_origin": false,
  "landmarks": {
    "skull": {"empty": "mark_skull"},
    "neck": {"empty": "mark_neck"},
    "elbow.L": {"armature": "Rig", "bone": "forearm.L", "endpoint": "head"},
    "wrist.L": {"armature": "Rig", "bone": "forearm.L", "endpoint": "tail"}
  },
  "edges": [["skull", "neck"], ["neck", "elbow.L"], ["elbow.L", "wrist.L"]],
  "views": [
    {"name": "front", "preset": "front"},
    {"name": "side", "preset": "side"},
    {"name": "iso", "preset": "isometric", "pivot": [24, 60]},
    {"name": "overhead", "preset": "overhead", "pivot": [24, 34]}
  ],
  "pose_camera": {"yaw_degrees": 90, "elevation_degrees": 0}
}
```

Run with Blender available (tested locally with Blender 4.3.2 on a
self-created animated test scene, not the external atlas):

```bash
blender --background --disable-autoexec original.blend --python-exit-code 2 \
  --python scripts/blender_landmarks.py -- landmarks_spec.json --out guides
python3 scripts/projection_guide.py guides/frame_000001.json --out front_study
python3 scripts/pose_guide.py guides/pose.json --out pose_study
```

Choose per-view pivot/canvas margins deliberately: a ground pivot near the bottom
for a frontal sprite may clip projected feet in isometric and overhead views.
Set view-specific pivot overrides and inspect off_canvas in the projection
report for every sample; do not silently clip or resize sprites. The
pose_camera uses the shared top-level pivot.

Each sampled JSON works with the multi-camera projection guide; pose.json
works with the orthographic multi-frame pose guide. No meshes exported or
modified. The script restores the prior frame, uses evaluated Empty or
armature-bone transforms, rejects missing names, and requires explicit
edges. With track_origin=true, translation follows the origin Empty each
frame while orientation stays fixed to the first sample; this changes
actor displacement and must be reflected separately in motion audits.
Use this only when appropriate, not to hide walking drift.

The helper does not detect anatomical points, infer anatomy, solve inverse
kinematics, retarget animation, derive skin weights, render the body, or
validate the model's license. Guides do not resolve hidden surfaces; use
visual judgment, correct camera and native silhouette review.
