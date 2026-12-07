# Sources and rights

The tile construction, diagrams, tiling grid, checks and translations are original material released under CC0 1.0 Universal. The cut-and-move idea is a classical paper-tessellation technique; no third-party text, pattern or artwork was copied.

## How it is checked

`render.py` builds the tile from the square and asserts, on every build, that:

- the 4 × 4 square minus the left and top notches plus the same shapes on the opposite edges is exactly the printed 16-cell tile;
- the tile is a single connected piece, and the two cut-and-move steps preserve the cell count;
- translating copies by (4, 0) and (0, 4) never overlaps and leaves no gap in the 16 × 20 practice grid;
- 320 grid squares ÷ 16 squares per tile = 20 tiles, matching the printed answer.

The printed 1 cm grid is exactly 10 mm in the page geometry, so the template and the tiling grid share one scale. AI assisted with drafting and translation; teachers should check the cutting steps with younger classes.
