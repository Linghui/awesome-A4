# Sources and rights

*The Last Leaf* by O. Henry was first published in 1907 and is in the public domain. This pocket book is an original six-chapter retelling: no sentence is copied from the story, and the cover drawing is original vector art. The retelling and design are released under CC0 1.0.

The seven language versions are translations of this retelling, not of the original text. AI assisted with drafting and translation; a native-speaker review is welcome.

## How it is checked

`render.py` asserts on every build that:

- there are exactly seven translations, one per required language;
- every version has six story pages numbered 2–7, each with a kicker, title and two paragraphs;
- every cover field and the six fold labels are present, and the rendered one-sheet HTML contains exactly eight panels (cover + six story pages + back cover);
- the automatic `zine_maker` imposition places those eight panels on one landscape A4 sheet.

The fold guide is the shared AwesomeA4 one-sheet zine imposition; cut only the centre slit.
