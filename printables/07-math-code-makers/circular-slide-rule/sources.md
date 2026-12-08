# Sources and rights

The disk artwork, logarithmic scales, instructions, checks and translations are original material released under CC0 1.0 Universal. The slide rule is a public-domain calculating instrument; no third-party artwork or text was copied.

## How it is checked

`render.py` asserts on every build that:

- each scale has 91 marks from 1.0 to 10.0, at 3.6° intervals (360° per decade);
- the angle of 1 is 0°, the angle of 10 is 360°;
- log-angle addition reproduces the printed examples: 2 × 3 = 6, 4 × 5 = 20 (read 2.0), 9 × 9 = 81 (read 8.1);
- all seven translations contain every step and example.

## Note

The rule shows leading digits only. The sheet explains how to place the decimal point by counting zeros.
