# Designing and auditing a project palette (V10)

Study a palette as a system of visual roles rather than a set of isolated
attractive RGB values. Adapted from public articles by Slynyrd, cure and Derek
Yu, discovered through [Lospec](https://lospec.com/pixel-art-tutorials);
see [study sources](lospec-sources.md). No tutorial palette is copied here.

## Build a visual system before detail

1. Establish the project's lighting, mood, display scale, background and
   asset families. Select a few anchor colors: darkest useful separation
   tone, main light tone, everyday midtones, quiet environmental hues,
   energetic accents. For a deliberately limited hardware/retro style,
   record the actual color constraint. Otherwise avoid arbitrary caps.
2. Define color paths from shadow through base to light for important
   materials. HSV hue, saturation and value are useful controls but HSV
   value is not perceptual lightness: yellow and blue at the same value
   do not look equally bright. Compare actual grayscale appearances.
3. Vary hue and saturation through the ramp to express illumination and
   material. Inspect the spacing visually; equal H/S/V increments are
   not necessarily equal perceptual steps. A slightly less saturated
   highlight or shared tinted shadow may harmonize many ramps. Bright
   emissive accents can intentionally be saturated. Warm lights/cool shadows
   are one option, not a universal rule.
4. Reuse useful intermediate/neutral colors across several ramps when
   they support the same role. A game can have a curated master palette
   and subject-specific subsets. Reuse does not mean all materials
   must share one highlight or every image must use all colors. Make
   foreground interactions and silhouettes distinct from background.
5. Test the palette in original native mini-studies of multiple materials,
   skin/clothing/foliage, props/terrain, and a UI icon if relevant. A ramp
   that works as swatches may fail when clusters touch at real scale.
   Use the approved project palette when available; add/change colors
   only for a reason and preserve versioned compatibility.
6. Recolor through stable glyphs, keeping original geometry, with explicit
   old/new palettes. When art direction changes, also repaint form where
   necessary; hue swaps alone do not fix weak anatomy or shading.

## Native manual transitions

- Manual anti-aliasing is an optional deliberate opaque indexed color
  cluster at an awkward transition between two existing masses. Fix
  contour geometry first; choose a bridge from the local ramp and place
  only where it improves the edge. Avoid halos, repeated parallel bands,
  and mapping the outline to an unknown external background. On transparent
  game sprites, prefer **internal** opaque bridges; inspect on multiple
  backgrounds. Do not introduce intermediate alpha or blur. Pixel-perfect
  styling can intentionally omit AA altogether.
- Ordered dithering can represent texture or a transition using only two
  palette entries. In a deliberately restricted ramp, 2×2 checker-like
  patterns at 25%, 50%, 75% coverage are possible; place within the actual
  surface/transition mask and choose phase consistently across adjacent
  tiles. Examine at 1×; large, high-contrast dither fields can become a
  distracting texture. For soft untextured forms, choosing another
  palette entry is often better. Do not dither a full sprite by default,
  especially near facial features or moving cluster edges.
- 1-bit/limited-color art: plan light and dark shapes as structural
  negative/positive space, not grayscale quantization of a larger painting.
  Choose silhouette, hatch directions, focal contrast and readable
  gaps directly on the destination grid. Test inversion/background
  only if the intended design supports it.

## Optional diagnostic tool

`scripts/palette_review.py` accepts an original glyph-to-hex palette or an
existing renderer project manifest, and optional named ramps/pairs described
in a separate plan. It writes a visual swatch/grayscale sheet and JSON:
relative linear luminance, HSV and OKLab lightness, approximate color
distances, exact duplicate entries, closest distinct glyphs and per-ramp
lightness steps. Pair checks compare colors expected to touch (e.g. actor
outline vs terrain, text/icon vs panel, shadow vs base). Metrics are
diagnostic; there is no universal pass/fail for art contrast or beauty.

```json
{
  "ramps": {"stone":["a","b","c"], "moss":["d","e","c"]},
  "pairs": [{"name":"icon edge against panel","a":"a","b":"e"}]
}
```

```bash
python3 scripts/palette_review.py project.json --plan palette-plan.json --out palette_check
```

Order declared ramps dark-to-light; shared glyphs are allowed and reported.
An optional `--near 0.04` flags close pairs by Euclidean OKLab distance
(unscaled 0–1 lightness units). Flagged combinations may be deliberate,
especially hue-only or low-contrast effects. Grayscale swatches use
relative luminance encoded back to display sRGB; OKLab L is a second
diagnostic, and neither is a complete predictor of contextual perception.
Opaque colors only: transparent dot is not a palette color. For translucent
effects judge the actual composited colors against their expected background.
Review actual assets against the palette using audit.py as well; the tool
does not recolor, optimize, auto-select or alter art.
