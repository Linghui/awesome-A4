# Sources and rights

The four puzzles, answers, solver and translations are original material released under CC0 1.0 Universal. Hidato is a public-domain number-path puzzle genre; no puzzle from another book was copied.

## How it is checked

`render.py` contains a backtracking solver and asserts on every build that:

- each of the four grids has exactly one solution (the solver is cut off after two);
- the solution uses every number from 1 to N exactly once;
- consecutive numbers are king-adjacent (sideways, up-down or diagonal);
- every printed clue matches the solution;
- all seven translations contain the rules, answer label and tip.
