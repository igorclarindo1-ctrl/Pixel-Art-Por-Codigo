# Hybrid pixel-art workflow (V2)

## Select a method, do not confuse them

A. **Pure authored pixel art:** design original silhouettes and clusters at native scale using matrices, integer polygons, span fills and pixel-by-pixel decisions. This remains the default for original code-art requests, independent of perspective or project. Avoid declaring that vector rasterization or edge shaders alone are artistic quality.
B. **Reference-guided authored art:** use approved own concept references only for shape, style, palette, anatomical landmarks and pose. Re-author the image in matrices without copying source pixels; excellent for modular characters.
C. **Reference-derived draft:** if mixing techniques is desired and the source is original/user-owned or explicitly authorized, use `reference_seed.py` for a low-resolution editable draft. Disclose that pixels originate from the reference (not purely authored by code). Do not use to reproduce others' proprietary artwork. Never claim the source is a finished sprite, or fabricate body layers hidden by clothing. Treat this as a distinct workflow.
D. **3D pose/animation guide:** use original or authorized 3D models/rigs and Blender for camera, poses and motion reference; redraw the native pixels using methods A/B. Render with a consistent orthographic camera, no changing scale or framing across frames. If a source is a 3D render, method C can create a guide but disclose it. Do not rely on a Blender install on the user's computer being accessible here; verify the execution environment.

## Art direction first

For any established project use current approved art direction plus authorized character reference files, if available. Do not turn a new experiment into the canonical style or size. Determine view, height, anchor and modular intersections; distinguish visible height from canvas size. For a 64px character, reserve detail budget for expression, hair silhouette, hands and shoes. Use a visible head-to-body ratio appropriate to the game's style, not arbitrary realism. Compare native-size silhouettes before adding accessories.

1. Sketch pose anchors and silhouette using groups of pixels, not point noise.
2. Separate material masks and values. Use ramps: e.g. warm hue shift for hair highlights, cooler/darker fabric shadows. Choose a single light direction and shape actual planes, not concentric boundary bands. Check grayscale readability and bright/dark backgrounds.
3. Construct contours with deliberate stair-step lengths, break dark lines in lit areas when style permits. Avoid nearly parallel nested strips (banding), thick double outlines, excessive single-color noise or heavy dithering. Independent pixels are allowed for deliberate eyes, glints, small fasteners.
4. Build local contrast: select focal features first. Manually redraw eye whites/pupils, brows, mouth, clothing edge and accessories if imported draft is muddy. Preserve clusters; do not confuse extra colors with detail.
5. Use coordinate grid and guarded patch tool to change individual glyphs safely. Keep previous version; check revision differences.
6. Once approved silhouette exists, split real body parts into semantic matrices: back hair, skin, face, garments, equipment, front hair. Keep same canvas and anchors. A flattened imported reference does not automatically have editable underlying anatomy.
7. Check visually at 1×, 4–10× and against scene/background. The tool flags geometry and color errors, not beauty. If quality is still weak, say so and revise instead of signing off.

## Commands

Create a reference-derived draft from a transparent own source image (Pillow, no image-generation credits):
```bash
python scripts/reference_seed.py own_concept.png --owned-source --height 64 --width 48 --canvas-height 68 --bottom 66 --colors 32 --out source_v1
python scripts/render.py source_v1/project.json --out rendered_v1 --preview-scale 8
python scripts/audit.py rendered_v1/draft.png --manifest source_v1/project.json --expected-height 64 --expected-size 48x68 --out audit_v1
```
Use an existing palette with `--palette project.json` (or a glyph-to-hex JSON). Default derives an adaptive palette as a proposal; explicit palette uses nearest Oklab color. The importer uses area reduction, strict thresholded alpha, nearest-only boundary normalization, no dithering. Source must have a transparent background. Inspect alpha and crop; do not remove backgrounds by guessing. Keep draft metadata and original reference identity separate. The output is one flat matrix requiring artistic cleanup.

Use audit output: `audit.json`, `dual_background.png`, and `indexed_grid.png` for sprites <=128×128. Inspect `off_palette`, exclusive bounding box, alpha type, disconnected components and same-color singleton positions. Do not automatically delete intentional details. Use `--compare previous.png` for changed pixel count on equal canvases. Palette audit may flag alpha-blended layers intentionally; for native binary-alpha art require no such colors.

For guarded edit, write a JSON list of zero-based coordinate edits:
```json
[{"x":21,"y":13,"from":"a","to":"H"}]
```
```bash
python scripts/matrix_patch.py source_v1/draft.txt --manifest source_v1/project.json --edits edits.json --out source_v2/face.txt
```
Copy manifest and relevant matrices into fresh version, change layer filename, render and audit. Add glyph colors to a copied manifest before patching. The patch fails for incorrect previous glyph, invalid coordinate, duplicate edit or destination overwrite.

## Perspective and pose guide

Use `pose_guide.py` with original anatomical landmarks or projected joint coordinates exported from a licensed/own rig. Inputs are world x (character right), y (depth), z (height); `yaw_degrees` around vertical and `elevation_degrees` above ground; all poses share identical scale and pivot. Use guide as underdrawing, not final art.
```json
{
 "canvas":[48,68],"pivot":[24,65],"pixels_per_unit":30,
 "yaw_degrees":0,"elevation_degrees":25,
 "bones":[["head","neck"],["neck","hip"],["hip","ankle"]],
 "poses":[{"name":"idle","joints":{"head":[0,0,1.8],"neck":[0,0,1.45],"hip":[0,0,0.9],"ankle":[0,0,0.1]}}]
}
```
```bash
python scripts/pose_guide.py poses.json --out guides
```
Improve the example skeleton for a character: include shoulder, elbows, wrists, hips, knees, ankles, toe/heel, head center and top. Evaluate orientation and foot contacts. A fixed camera preserves direction; do not turn the head toward the viewer between frames. Use 3D pose guides only when source and transforms are available. For walk cycles, plan contact/weight-receive/passing/push-off for both sides; arm swing opposite leg; stable center/pivot and coherent feet. Motion is a separate problem from sprite creation; no claim of fluid animation before visual playback on the target view.
 
## Study sources

- Aseprite official docs, indexed palette model: https://aseprite.org/docs/color-mode/
- Cure, Pixel Joint tutorial, clusters, banding, volume, purposeful individual pixels: https://pixeljoint.com/forum/forum_posts.asp?PD=0&TID=11299
- Lospec Blender Toolkit, free low-spec rendering aid: https://lospec.com/blender-toolkit/
- Saultoons, walk-cycle key pose breakdown: https://www.youtube.com/watch?v=7T6yOk5n-zk
- Imersa Studios, walk-cycle timing and practical pose guidance: https://imersastudios.com/pt/blog/tutorials/how-to-animate-a-pixel-art-walk-cycle/

Techniques are independently implemented; no third-party assets or code were copied. The visual system is not the private pipeline of Avalonia.
