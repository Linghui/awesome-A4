# Sources and rights

The plan layout, prompts, checklist, checks and translations are original material released under CC0 1.0 Universal. The preparedness points are drawn from public guidance and are cited below; no third-party text or artwork was copied.

## Sources

- Ready.gov (US Federal Emergency Management Agency), *Make a Plan*: https://www.ready.gov/plan — household meeting places, an out-of-area contact, and practising the plan.
- IFRC, household preparedness guidance: https://www.ifrc.org/ — general preparedness for households.

Accessed 8 December 2026.

## Scope and safety

This is a planning sheet, **not first-aid, medical or rescue guidance**. It gives no instructions for fires, floods or injuries and tells the reader to follow local emergency services. It also carries a privacy warning because a completed sheet holds names and phone numbers.

## How it is checked

`render.py` asserts on every build that all seven translations contain every section and prompt, that page 1 has sixteen fill-in lines (six people, three meeting places, three contacts, two document lines and two practice dates), that page 2 has five checklist items, that the source and disclaimer are present, and that the page contains no external `href` links (offline-safe).
