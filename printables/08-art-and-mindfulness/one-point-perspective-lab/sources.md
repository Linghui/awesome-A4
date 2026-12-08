# Sources and rights

The room template, geometry, steps, rules, checks and translations are original material released under CC0 1.0 Universal. One-point perspective is a public-domain drawing method; no third-party diagram or text was copied.

## How it is checked

`render.py` asserts on every build that:

- the outer frame is 140 × 70 mm and the vanishing point is exactly at its centre horizontally (80, 52);
- the back wall is a 0.4-scale copy of the frame about the vanishing point, so its corners are (52, 35.2), (108, 35.2), (108, 63.2) and (52, 63.2);
- each of the four outer corners is collinear with its matching back-wall corner and the vanishing point (cross product zero);
- the horizon line passes through the vanishing point;
- all seven translations contain every step, rule and check, and no page contains an external link.
