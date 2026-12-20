# Native pixel craftsmanship (V8)

For advanced palette roles, manual indexed AA and dithering, see [palette workflow](palette-workflow.md); for texture density and scene-scale composition, see [scene and texture workflow](scene-texture-workflow.md).

Apply these methods during construction and review, not as effects over a
finished raster. They adapt the public lessons in [Saint11Tutorials](https://github.com/saint11/Saint11Tutorials)
to the indexed matrix/region workflow; see [attribution and lesson map](saint11-sources.md).

## Silhouette, value and pixel topology

1. Define the subject's role and personality in a few words. Draft two or
   three genuinely distinct silhouettes at the final grid, with visible
   negative spaces and recognizable large shapes. Read them at 1× with
   no internal details. Select a silhouette based on function and character,
   then solve projected volume and proportions.
2. Block major planes in midtone, then light and shadow. View the sprite
   in grayscale: head, hands, garment edges, equipment and focal areas
   should separate intentionally; avoid equal contrast everywhere.
3. Inspect connected clusters of pixels of the same color. Prefer deliberate,
   contiguous shaped masses over scattered singleton pixels. Diagonal
   contact alone often reads weaker than a connected block. An isolated
   pixel is fine for a selected eye glint, spark, tiny buckle or other focal
   point; do not automatically erase one. Keep broad resting areas.
4. On contours, inspect successive staircase runs: a straight line uses
   a consistent rhythm; a curved edge generally changes run length smoothly.
   Remove accidental doubled corners and jagged interruptions. A planned
   point or corner is not an error. Keep color bands from repeating an
   identical parallel staircase (banding), especially around rounded forms.
5. Draw internal contour only where one part occludes another or contrast is
   necessary. Darken the shadow-side outer edge and lighten/break outlines
   on illuminated surfaces as needed. Test against both dark and light
   terrain. Use dark creases to separate actual overlaps, not every joint.
6. Choose a few deliberate texture motifs with size and orientation suited to
   the material. Restrained dithering can suggest a surface, but should not
   act as a default gradient or mask bad shape design. Add concentrated
   detail at focal edges, folds, contact areas; preserve clear interiors.

## Paint planes, not inflated shapes

- Establish one key light and the light-to-shadow boundary across the entire
  body. An extended flat plane can remain one value. A cylindrical form
  curves across one or two coherent clusters; contact/cast shadows can be
  deeper and have a different edge than a turning form.
- Make the shadow ramp harmonious using deliberate value and hue shifts,
  not a constant automatic darkening operation. Cooler shadows and warmer
  light are a reasonable daylight study, not a universal rule. Reflected
  light is usually weaker than main illumination; limit highlights.
- Avoid pillow shading (successive concentric bands following every edge).
  Avoid round glossy shading on skin, fabric, limbs and every anatomical
  part; that creates a molded doll. Use plane changes, asymmetric
  taper and occlusion instead. Contrast should follow material and light.
- For metal, design the overall form first, then localized sharp reflections,
  brighter edge changes and darker reflected regions; rigid plates move as
  units. Glossy steel, dull iron and painted armor need different ramps.
- For fabric, construct folds from anchor points, tension, compression and
  gravity. Preserve broad diffuse areas; texture and garment markings bend
  with folds. A cloak's silhouette and moving highlights should lag the body.
- For faces, begin with proportions, plane separations and focal expression.
  At small native sizes, a carefully grouped eyebrow/eye/shadow cluster is
  more useful than a literal outline of each facial feature. Do not transplant
  a high-resolution portrait into a tiny sprite.

## Native budget and iteration

The intended grid dictates the design: remove secondary details that cannot
read at 1× and allocate pixels intentionally to the face, gesture, equipment
or material most important to the asset. For a second resolution, reconstruct
the concept with its own native geometry. Never shrink a bigger sprite to
claim native authorship. Use nearest neighbor only for preview enlargement.

In a style-sensitive study, preview the silhouette, then blocked values,
then a selectively detailed version. Compare native and enlarged views on
both backgrounds, and alter geometry before spending time on decoration.
Inspect each material under the same light. Color count is chosen for
the asset and shared art direction, not a universal quality score.
