# Sources and rights

The six shapes, answer tilings, checks and translations are original material released under CC0 1.0 Universal. Domino tiling is a public-domain puzzle genre; no puzzle from another book was copied.

## How it is checked

`render.py` contains an exact-cover tiling solver and asserts on every build that:

- every shape has an even number of cells and an equal number of chessboard-dark and chessboard-light cells (a necessary condition);
- at least one domino tiling exists for every shape, and the printed answer is checked cell by cell: every cell is covered once and every pair is edge-adjacent;
- the T-shaped puzzle has exactly one tiling (marked “unique”); the others show one possible tiling.
AI assisted with drafting and translation.
