# Sources and rights

The card set, conversion guide, practice items, checks and translations are original material released under CC0 1.0 Universal. No external text or artwork was copied.

## How it is checked

`render.py` stores the eight triples once and asserts, on every build, that:

- each fraction, its decimal and its percent are exactly equal (checked with Python `fractions.Fraction` and `decimal.Decimal`);
- the printed decimal and percent strings are the exact terminating expansions (0.125, 37.5%, …), not rounded;
- there are 24 cards, eight of each form, no duplicate card text, and each triple appears exactly once as a fraction, once as a decimal and once as a percent;
- the four practice answers are exact: 5/8 = 0.625 = 62.5%, 0.9 = 9/10 = 90%, 45% = 9/20, and 3/5 (60%) is larger than 55%.

Decimals use a comma in the French, Spanish and Portuguese editions. AI assisted with drafting and translation; teachers should still check that the notation matches their local convention.
