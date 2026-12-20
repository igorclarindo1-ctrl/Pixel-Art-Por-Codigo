# Grid snapping study: off-grid source images

Use this only for an explicitly requested reference-derived cleanup of an original, user-owned or authorized source. Keep the main fresh-native workflow for original sprite requests. A snapped result inherits the source image's design and pixel information; label it hybrid and retain the source identity. Never silently replace an authored matrix or claim the snapper generated an original drawing.

## What Sprite Fusion Pixel Snapper actually does

The open-source Rust implementation first quantizes nontransparent image colors with seeded k-means (16 colors by default). It then sums grayscale edge gradients by image column and row, estimates a recurring grid step from peaks, walks the edge profiles for cell boundaries, stabilizes both axes, and chooses the most frequent RGBA color in each cell. A supplied palette remaps the snapped output. The output is a smaller PNG with one pixel per recovered cell, not the original large canvas with a nearest-neighbor visual scale. A user-provided pixel-size override bypasses automatic step estimation but the algorithm still seeks local boundaries.

This method is valuable when an image *already suggests* pixel cells but has inconsistent cell widths, color noise, soft edges or mixels. It does not invent better anatomy, silhouette, expression, perspective, useful clusters or hidden modular layers. The resulting grid and palette can lose thin features or change proportions. Repeatedly processing independent animation frames can also change the grid, palette and apparent pivot. None of those are guaranteed fixes from the code.

## Conditional evaluation

1. Save the source and identify its rights. Record its original dimensions, transparency, approximate cell size, target native dimensions, and camera. Use `scripts/recover_grid.py` for a clean uniformly scaled source with an exact recoverable grid; use a snapper only when grid inconsistency is the actual problem.
2. If the external CLI is available in the environment, compare automatic detection to a fixed `--pixel-size` and a fixed palette. Example: `spritefusion-pixel-snapper source.png snapped.png 16 --pixel-size 8`. The CLI also accepts `--palette "0d2b45,203c56,..."`. Do not install or invoke it without checking the current environment and the user's requested workflow.
3. Read the resulting **native** PNG dimensions and inspect at 1× and enlarged with nearest-neighbor scaling. Compare a silhouette, focal detail and any tile seams to a manually authored candidate at the same native resolution; do not compare an enlarged generated illustration against a much smaller sprite as if they had equal detail budgets.
4. If continuing with a source-derived draft, convert its colors and pixels into editable indexed matrices, retain a clear provenance note, and manually redraw poor clusters and anatomy. For animation, use the same fixed target grid, palette, canvas and pivot across frames; audit the contact points and loop at actual speed.
5. Reject the snapped output when its dimensions or characteristic details miss the brief. Re-author at the correct native size or ask for a higher-resolution authorized source, rather than using rescaling or larger canvases to hide the mismatch.

## Source and use boundary

- Hugo Duprez, [Sprite Fusion Pixel Snapper repository](https://github.com/Hugo-Dz/spritefusion-pixel-snapper), `README.md` and `src/lib.rs`, inspected 2026-12-20. [Web tool](https://www.spritefusion.com/pixel-snapper). Its code is MIT licensed; preserve its copyright and license notice if copying substantial implementation. This skill records the technique and commands but bundles no upstream code or images.
- The existing `scripts/reference_seed.py` uses a separate area-reduction and palette workflow for reference drafts; it is not a port of Pixel Snapper. `scripts/recover_grid.py` is for a uniformly scaled source. Neither tool automatically repairs off-grid art with the same algorithm.
