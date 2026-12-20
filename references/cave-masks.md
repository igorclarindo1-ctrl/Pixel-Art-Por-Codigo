# Cellular caves, regions and passages

Source: Sebastian Lague, [Procedural-Cave-Generation](https://github.com/SebLague/Procedural-Cave-Generation), inspected at commit `5eced18a2b74a844ab6152ad4130e03d56d57210`, especially `Episode 09/MapGenerator.cs` and `MeshGenerator.cs`. The repository is MIT licensed. Its tutorial generates a 2D solid/open floor plan, then triangulates it using marching squares for a Unity mesh, with optional walls/2D outlines. A side-view cavern is an **adaptation** of this occupancy method, not the camera demonstrated by its extruded mesh. Do not bundle its source or Unity assets here.

## Reusable construction procedure

1. Choose world-space region bounds, camera and actor dimensions. Represent `1=solid`, `0=open` separately from biome art, tiles and collision details. Pin entrances, required chambers, traversal corridors and any intentionally sealed pockets. For side view, confine candidate caves under the surface and reserve solid support/ceiling thickness; for overhead rooms, plan door and path clearances.
2. Fill free cells with seeded solid/open values inside an explicit boundary policy. Smooth by counting neighbors in a 3×3 neighborhood excluding the center: choose solid above a threshold, open below it, and retain ties. For a fresh implementation, read from a snapshot and write to a second grid each iteration for order-independent behavior. Reapply pinned cells, inspect the mask at the intended tile scale and tune fill ratio, iterations and boundary policy rather than assuming the source's `5` passes fit every map.
3. Flood-fill open and solid connected components using an explicitly chosen 4- or 8-neighbor rule. Remove/merge tiny components by *world-space* area and purpose, not a fixed `50` tiles in every resolution. Keep deliberately isolated secrets if the brief calls for them. Check for an empty survivor list; regenerate, widen a pinned chamber or report a failure instead of indexing a nonexistent main room.
4. If passage is required, select a main room or anchored entrance, find suitable wall-edge pairs between currently disconnected components and carve a corridor with a line/path and a brush radius sized for the actor. Recompute true open-cell connectivity after carving; graph edges claimed before digging are not proof of collision clearance. Protect landmarks and surface boundaries. A nearest straight corridor may cut through forbidden zones; route around them deliberately when necessary.
5. Build native tile families from the resulting binary mask: floors, ceilings, concave/convex corners, overhangs, isolated solids, slopes and transitional materials as appropriate. Marching squares is an optional *mesh/outline representation* for a suitable game; a native 2D tilemap requires deliberate adjacency sprites and collision geometry instead of blindly importing the Unity mesh. Keep decorative contours independent of solid/open physics.

## Across views and game scales

| View | Interpret empty cells | Required extra check |
| --- | --- | --- |
| Side-view/platformer | Air pockets, tunnels, chambers, vents under/through terrain | Support and gravity, jump arc, character clearance, water/dig affordances, unintended surface breaches. Connected air cells alone may still be impassable. |
| Top-down | Walkable floor, caverns or rooms among walls | Door width, obstacle collision, loops, line of sight and navigation to objectives. |
| Isometric/3D | World-space walkable floor plan or horizontal slice | Correct projection/occlusion, elevation changes, stairs/ramps, vertical connectivity and navigation volumes. |

For streamed worlds, generate with global coordinates and a halo for smoothing/region detection; use stable world seeds, align edge conditions across chunks and connect routes at an abstract chunk/region graph before rendering. A closed solid border is useful for a bounded cave, but repeating it around every streamed chunk produces artificial walls. Preserve optional isolated rooms when designed; connecting all components is a design choice, not a universal law.

## Checks on the inspected implementation

- `RandomFillMap` seeds `System.Random` with `seed.GetHashCode()`. For a portable saved world, prefer an explicit stable integer seed/hash and document the PRNG; a string hash is not a cross-runtime serialization contract.
- `SmoothMap` updates `map` in place while scanning `x` then `y`. A small independent 48×32, 45% fill probe with five passes differed in 290 cells from snapshot-based updates. This demonstrates order dependence, not that one aesthetic result is always wrong.
- `ProcessMap` uses fixed room/wall thresholds of `50`, sorts rooms and accesses `survivingRooms[0]` without handling zero survivors. At 100% solid fill there is no open room. Fixed corridor brush radius `5` also needs retuning to map and actor scale.
- Room flood fill checks cardinal neighbors; the code's room edge selection and subsequent corridor carving connect map components, but the project does not establish side-view jump/reach, clearance, intentional isolation, large-world chunk seams or production Godot integration. Verify those separately over multiple seeds.
