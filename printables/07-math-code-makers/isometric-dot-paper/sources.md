# Sources and rights

The dot lattice, cube guide, practice boxes, answer key, checks and translations are original material released under CC0 1.0 Universal. No external artwork or text was copied.

## How it is checked

`render.py` computes the isometric lattice from one set of constants and asserts, on every build, that:

- the three screen axes (down-right, down-left, up) all have length 1 cm, meet at 120°, and sum to zero;
- every projected box vertex lies exactly on a lattice dot;
- each of the four boxes has 12 edges, exactly 3 hidden edges, and edge lengths equal to 1 cm times the step count;
- the unit cube's near and far corners project to the same point (the body diagonal is along the view direction), giving 7 distinct projected vertices and 9 visible edges;
- page 2 diagrams and the page 3 answer strip are generated from the same edge lists as the checks.

The dot spacing is exactly 10 mm along each axis in the page geometry, so a 100 % print is a true 1 cm isometric grid. AI assisted with drafting and translation; teachers should still check the convention against their drawing syllabus.
