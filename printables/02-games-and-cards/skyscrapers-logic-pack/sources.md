# Sources and rights

The four solution grids, clue sets, answer key, design grid, checks and translations are original material released under CC0 1.0 Universal. Skyscrapers is a public-domain pencil-puzzle genre; no puzzle from another book was copied.

## How it is checked

`render.py` contains a backtracking skyscraper solver and asserts on every build that:

- each solution is a valid Latin square (every row and column uses 1…n once);
- every printed border clue matches the number of visible buildings in that solution;
- the solver finds exactly one solution for each puzzle, and that solution is the printed one;
- there are four puzzles: two 4 × 4 and two 5 × 5.

AI assisted with drafting and translation.
