# Reviewing external sprite generators (V28)

Use this for a specific repository offered as a possible improvement to pixel art by code. Keep the current native editable matrix workflow unless the alternative demonstrates a concrete advantage at the requested grid, view, art quality and license. Inspect source before executing it; do not install a package from a README claim alone.

## Minimum independent checks

1. Compare the documented invocation to the actual exported function and expected argument types. Check the repository's package/entry files and whether browser, Node and headless routes truly work. Distinguish a grid-data generator from canvas rendering or PNG export.
2. Run the *same* input twice and compare every native index; vary only the seed and check whether at least a generator that promises seed variation responds. Do the same for each advertised pose, facing and material option. A fixed template returning identical output for every seed is repeatable but not seeded variation.
3. Check output dimensions, index range, alpha and palette entries for every advertised family/variant at multiple grid sizes. Render invalid index colors as an obvious diagnostic rather than silently treating them as transparency. Test tile joins, modular offsets and animation contact/loop at game scale.
4. Inspect actual 1× output and a few independent variants against the brief: silhouette, species anatomy, camera, palette hierarchy and motion. A successful function call or a 16×16 sample does not establish a polished, original 64-pixel character. Record the exact commit, test configuration and what was and was not tested.

## Case study: KodoRe/pixel-forge

The [repository](https://github.com/KodoRe/pixel-forge) at commit `de85a88806c396484264f57e66c9bc0956b39982` advertises JSON-driven sprites, deterministic seeds, several generator families, animation and compositing. In a read-only checkout, its root contained `README.md`, `SKILL.md`, `demo.html` and `pixel-forge.js` (no package manifest or separate license file). The README and code header describe an MIT license; this inspection did not establish the provenance or license of the claimed PixelSprite predecessor. Do not bundle or copy its code into this skill.

The source and a small Node smoke check found:

| Check | Observed result |
| --- | --- |
| README `generate({type:'humanoid',seed:42,res:32})` | Throws `TypeError: gen[genName] is not a function`. The exported `generate` actually takes `(genName, res, palette, params)` and returns `{grid,palette}`. |
| Same input twice / changed `seed` | Humanoid and tree outputs were unchanged when `seed` changed. Particle `explosion` differed between repeated calls with the *same* seed because it uses `Math.random()`. |
| Palette bounds | Bird and fox outputs at 32×32 included index `9` with only eight palette entries; the canvas rasterizer treats an absent entry as transparent. |
| Direction | Humanoid `facing:'left'` produced the same grid as `facing:'front'` at 32×32. `back` did change the grid. |

These checks refute the general README guarantees for the examined commit; they do not rate every generator, test the browser demo visually or establish that later revisions have the same problems. Useful design *ideas* such as declarative specs, stable asset identities and palette-indexed layers are already present in this skill. Do not adopt this engine as the default or claim it improves polished character/animal animation without repair and a separate native visual test.
