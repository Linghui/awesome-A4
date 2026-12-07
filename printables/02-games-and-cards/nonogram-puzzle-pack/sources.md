# Sources and rights

The six picture grids, clues, answer key, checks and translations are original material released under CC0 1.0 Universal. Nonogram rules are a public-domain pencil puzzle genre; no puzzle from another book was copied.

## How it is checked

`render.py` contains a complete nonogram line-solver and, on every build, asserts that:

- there are six puzzles: four of size 5 × 5 and two of size 8 × 8;
- every row and column clue is computed from the printed picture itself;
- the solver finds exactly one solution for each puzzle, and that solution is the printed picture;
- the answer key is generated from the same tested grids.

AI assisted with drafting and translation; the puzzles are suitable for pencil-and-paper use.
