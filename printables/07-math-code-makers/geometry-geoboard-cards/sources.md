# Sources and rights

The dot paper, twelve shapes, checks and translations are original material released under CC0 1.0 Universal. No external artwork or text was copied.

## How it is checked

`render.py` stores the twelve shapes as lattice polygons and asserts, on every build, that:

- every vertex is on a dot of a 4 × 4 grid and every polygon is simple (no self-crossing or touching);
- shoelace area and edge-length perimeter are both exact integers, matching the printed answer strip;
- Pick's theorem holds for every shape: A = I + B ÷ 2 − 1, with I and B counted by enumerating the lattice points;
- the twelve shapes are distinct even after translation, and all are at least 2 × 2 units so they stay legible.

The dot spacing is exactly 10 mm in the page geometry, so a 100 % print has a true 1 cm geoboard grid. AI assisted with drafting and translation; classroom teachers should still decide whether Pick's theorem suits their year group.
