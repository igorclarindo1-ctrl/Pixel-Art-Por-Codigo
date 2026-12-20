# Visual review

For an expanded visual construction checklist, use [pixel craftsmanship](pixel-craft.md). For palette/role contrast, see [palette workflow](palette-workflow.md). For texture grammar, scene hierarchy and tile tests, see [scene and texture workflow](scene-texture-workflow.md). For camera conventions and view-specific validation, see [camera workflow](camera-workflow.md). For motion and ground contact, see [motion design](motion-workflow.md); for scenery and effects, see [world art](world-art.md).

- Composition: identify subject instantly at 1×; silhouette should be readable on light and dark backgrounds. Avoid tiny noise pixels that add visual clutter.
- Palette: create distinct ramps for skin, cloth, metal, wood or magic, with harmonious hue shifts and meaningful values. Limit colors based on art direction, not an arbitrary cap. Contrast focal details from adjacent materials.
- Native pixels: use clean clusters, intentional corners and stepped diagonals. Keep single pixels for intentional highlights, not indiscriminate dithering. Never blur or resample by bilinear interpolation.
- Lighting: pick one direction and maintain it across the piece. Use selective outlines, not indiscriminate black borders where the style uses light-facing edges. Use automated outline and shading only when visually appropriate.
- Characters: follow the specified view, head-to-body ratio, limb lengths, feet plane and pose; match requested visible height and projection. Inspect body base and all equipment combinations separately. Use approved character references; distinguish top-down front from isometric and side view.
- Animation: plan each foot's contact, weight shift, knee bend, arm counter-swing and head stability. Inspect the actual loop without relying on frame count as evidence of quality. Maintain the travel direction, no unintended camera or head rotation. Preserve footplant/anchor behavior as appropriate.
- Tiles: test a 3x3 tiling to detect seams and repetitive motifs. Use variations only if visually consistent.
- Finish: produce actual native transparent PNG plus enlarged preview, test bounds, dimensions, transparent background and layer alignment. If style needs refinement, state it; ask for user approval only after showing a concrete result.
