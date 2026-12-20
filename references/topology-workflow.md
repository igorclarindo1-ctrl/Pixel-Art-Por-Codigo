# Topology for optional 3D-assisted pixel art (V11)

Before rasterizing a coded mesh or using it as a rig/pose source, plan
topology for the asset's purpose. This is an optional complementary
3D procedure, not a requirement for native 2D art or a replacement
for a dedicated 3D-modeling/rigging skill. Based on technical concepts
studied in the community-authored [Polycount Wiki: Topology](https://wiki.polycount.com/wiki/Topology),
[ReTopologyModeling](https://wiki.polycount.com/wiki/ReTopologyModeling),
[ShoulderTopology](https://wiki.polycount.com/wiki/ShoulderTopology),
[FaceTopology](https://wiki.polycount.com/wiki/FaceTopology) and
[VertexNormal](https://wiki.polycount.com/wiki/VertexNormal).
The wiki states CC BY-SA unless otherwise marked; no example artwork,
mesh layouts, source code or tutorial illustrations are bundled here.
The following workflow and checker are independently implemented.

For organic geometry, read [figure anatomy](figure-anatomy.md) and [comparative anatomy](animal-anatomy.md) as applicable before designing topology.

## Design for the intended use

- First establish a silhouette from several angles, scale, anatomy or
  mechanical structure, and expected motion. Derive the polygon
  budget from destination (native sprite, game mesh, render, or rig),
  visible curvature and deformation, rather than a universal vertex
  count. Inspect final camera/pixel budget: a tiny bump may do nothing
  or flicker, while a well-placed vertex can define the silhouette.
- A static prop or a rigid mechanical assembly can use purpose-built
  triangles/quads, hard edges and separately moving parts. A mesh that
  will deform needs continuous surfaces and sufficient local segments
  to bend. A subdivision/sculpting base benefits from organized quads
  and controlled density. Game meshes generally triangulate on export;
  choose diagonal cuts consistently rather than relying on arbitrary
  triangulation of animated nonplanar faces.
- Use denser geometry at genuine curvature, contact or deformation
  zones. Remove edges on redundant flat areas only if normals, UV,
  silhouette, articulation and material transitions remain sound.
  A pole is a vertex where the usual edge-flow valence changes;
  place extraordinary vertices away from stressed folds when
  practical. They are not automatically an error.
- Build volume from compatible cross-sections and connected surface
  loops, rather than creating a disconnected sphere for each limb
  joint. For a character define actual ribcage, hips, limbs and head
  and their transitions. Organic skin should not split at the elbow
  merely because the upper and lower limb are separately animated.
  Separately attached teeth, eyes, hair, clothes, rigid armor and
  intended open shell surfaces may be appropriate. Keep construction
  and export geometries distinct where appropriate.
- Plan UV island boundaries/material separation and smoothing seams
  for actual 3D outputs; geometry that shares positions can still
  split into render vertices at UV, hard-normal or material boundaries.
  Vertex count in a modeling viewport need not equal the final
  renderer's vertex count. For the bundled native rasterizer,
  shading is per polygon, no UV textures or vertex interpolation.
  Normals, materials and face winding still matter for exports;
  the two-sided pixel rasterizer can mask reversed-face issues.

## Deformation-focused construction

- Identify joint center, motion axes, range and extent of compression.
  Allocate several nearby surface rings or carefully designed strips
  at high-flex shoulders/armpits, hips/groin, elbows, knees, wrists,
  ankles, neck and mouth/eye boundaries if they animate. Number and
  placement of loops depend on anatomy, stylization and range.
- The bend needs enough material on the outside to stretch and on the
  inside to compress. A long uninterrupted segment across a joint
  tends to make a sharp crease, kink or collapse. Distribute rotation
  through the local rings; preserve silhouette and volume; use
  deliberate asymmetric topology if the fold demands it. Check
  near/far views and intermediate poses, not merely extreme poses.
- For shoulders, connect upper arm into torso; test both raised arm
  and arm near the torso. Coordinate shoulder/clavicle or equivalent
  scapular motion rather than endlessly pivoting the same tube.
  For expressive faces, direct loops around mouth and eyes, with
  transitions into cheeks and nose; use fewer loops for a static tiny
  face. For quadrupeds and creatures, adapt actual limb and spine
  anatomy; do not impose human limb joints on an animal.
- Work in neutral bind pose chosen for the character and range of motion
  (not always T-pose). Use stable vertex ordering and face connectivity
  across shape keys/posed frames. For actual rigs, check weight
  normalization, influence transitions, pose limits and stretching
  with appropriate modeling/rig tools; this skill does not generate
  a complete rig or automatically skin the mesh.
- Test in multiple poses: idle, contact/passing/release, crouch,
  reach and other task-specific extremes. Look at outer contours and
  internal fold, face normals, collision and intersections; compare
  rendered native pixel clusters and actual playback. Rework the
  geometry where joint collapse or popping occurs; do not fix only
  the final matrix and pretend the same geometry animates naturally.

## Topology and shading hygiene

1. For a closed skin/solid, check that each undirected surface edge is
   incident to exactly two faces oriented opposite along that edge
   and that each vertex has a connected face neighborhood. For an
   intended open cloth/single-sided plane, boundary edges can be valid;
   explicitly record them. Closed-manifold geometry does not
   guarantee no self-intersections or correct outward normals.
2. Identify unused/coincident vertices, duplicate/reversed faces,
   repeated or invalid indices, zero-length edges and collapsed area.
   Distinguish intentionally split normals/material meshes from
   unwelded cracks. Check T junctions, overlapping or interior faces,
   global outward normals and intersections in actual 3D inspection.
3. In the bundled rasterizer, give it triangles or planar convex
   faces ordered consistently. Triangulate concave or significantly
   nonplanar polygons explicitly and consistently. Check for triangle
   flips, very long thin triangles, and shading tears around bends.
   A split quad can have different normals if it folds; use judged
   normals/flat colors and deliberate geometric planes for pixel sprites.
4. Retopology: if an original sculpt or prototype has unsuitable
   density/edge flow, build a new clean surface following its form,
   add purposeful loops, project to the source, then test its
   articulation. For a full 3D game asset, UV and bake appropriate
   detail after validating the new geometry. For native pixel output,
   redesign tiny details by palette clusters, rather than baking
   unreadable tiny geometry to a new higher-res image.
5. Choose consistent smoothing/sharp edge conventions for exported
   3D parts, especially across modular seams, and verify with the
   actual target renderer. Native matrix shading can differ from
   Blender vertex-normal/material rendering.

## Numeric preflight

`scripts/topology_audit.py` accepts the bundled mesh spec (all
`frames[].meshes[]`), a single mesh object with `vertices` and `faces`,
or a Wavefront OBJ with v/f records. It reports count/connectivity,
boundary and nonmanifold edges, same-direction shared edges, disconnected
vertex fans, exact coincident vertices, repeated/degenerate faces,
nonplanar or concave polygon fan risks, disconnected components and
unused vertices. For animated coded mesh frames, it compares named
parts, vertex count, ordered face indices and material assignment
against the first frame and reports excessive edge-length change
relative to that first pose. It does not check vertex identity
after silent permutation of coordinate values, surface intersections,
T-junction geometry, winding of an entire closed shell, skin weights,
UVs, or actual rig quality. Inspect those separately.

```bash
python3 scripts/topology_audit.py original_mesh.json --out topology.json
python3 scripts/topology_audit.py model.obj --closed --out model-topology.json
```

Use `--closed` only if all parts are expected to be closed; an open
shell otherwise produces a warning, not a hard failure. Face/material
index change across an animation is a hard error for the standard
same-topology workflow. Edge ratio is an advisory, not an automatic
judgment; intentional deformation changes length. The default alert
ratio is 2 (use `--stretch-ratio` to select another threshold).
OBJ analysis considers one global indexed mesh; UV, normals, groups
and per-object transforms are not evaluated. The input is not modified.
Passing this preflight is not proof of watertightness, proper normals,
good deformation, artistic anatomy or a game-ready mesh; inspect the
actual poses, engine import and recorded assumptions.
