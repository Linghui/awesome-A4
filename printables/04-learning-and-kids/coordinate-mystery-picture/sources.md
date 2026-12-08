# Sources and rights

The worksheet, points, vector artwork, checks and translations are original material released under CC0 1.0 Universal. No external assets, stories or illustrations were copied.

## How it is checked

`render.py` stores the picture as seven ordered parts and asserts, on every build, that:

- all 29 points are on the half-unit grid and inside the printed −10…10 plane;
- each part is a simple polyline (no self-crossing) and different parts never cross through each other;
- the two sails are exact mirror images, the mast foot lies on the hull edge and rises above the sails, and the waves stay below the hull;
- the printed answer areas match a shoelace-area calculation (hull 28, cabin 4, sails 16.5 each);
- the quadrant and axis counts printed in the checks match the data (I: 3, II: 6, III: 9, IV: 7, on an axis: 4).

The hull area used in check 3 is (16 + 12) ÷ 2 × 2 = 28 square units. AI assisted with drafting and translation; a subject teacher is still the best final check for classroom use.
