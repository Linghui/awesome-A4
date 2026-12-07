# Sources and rights

The clinometer template, scale, tangent table, worked examples, checks and translations are original material released under CC0 1.0 Universal. The tangent values come from the standard trigonometric function; no third-party template was copied.

## How it is checked

`render.py` asserts on every build that:

- the scale has 37 marks at 5° intervals from 0° to 180°, and the elevation reading (0 at the plumb line, 90 along the sighting edge) is between 0° and 90°;
- `tan 0° = 0.000`, `tan 45° = 1.000`, `tan 30° = 0.577` and `tan 60° = 1.732`;
- the worked example gives 10.0 m and the three practice answers are 10.3, 9.6 and 8.9 m.

## Safety

The sheet is a measuring tool, not climbing or working-at-height guidance. It explicitly says to measure from the ground, not to climb, and not to stand under the object.
