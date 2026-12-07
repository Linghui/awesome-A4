# Provenance and checks

Original CC0 1.0 worksheet by the AwesomeA4 editorial team (DeepSeek contribution).

- The two layouts are the classic rearrangement proof of the Pythagorean theorem, drawn here from scratch with exact metric geometry: a = 30 mm, b = 40 mm, c = 50 mm, and an outer square of 70 mm × 70 mm.
- Square A: four triangles (4 × 600 mm²) plus a tilted square of side 50 mm (2500 mm²) fill the 70 mm square.
- Square B: the same four triangles plus a 30 mm square (900 mm²) and a 40 mm square (1600 mm²) fill the same 70 mm square. Both totals are 4900 mm², so c² = a² + b².
- `render.py` checks the side lengths, triangle area and both area sums on every build before writing the HTML.
- Page 1 includes a 10 mm calibration square; the printable is black-and-white vector with no raster images, external fonts, links or scripts.
- Practice answers: 10, 13, 15, 24. The rope extension uses the 12-knot 3-4-5 construction.
- AI assistance: layout, text and translations were prepared with AI assistance and checked by the build script above. Human print testing and native-language review are still welcome before this work is considered fully verified.
