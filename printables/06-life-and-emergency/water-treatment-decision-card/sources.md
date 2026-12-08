# Sources and rights

The card layout, icons, checks and translations are original material released under CC0 1.0 Universal. The treatment facts are drawn from public health guidance and are cited below; no third-party text or artwork was copied.

## Sources

- CDC, *Household Water Treatment* (22 April 2024): https://www.cdc.gov/global-water-sanitation-hygiene/about/about-household-water-treatment.html
  - boiling: rolling boil 1 minute, 3 minutes above 6,500 ft (2,000 m), cool and store covered;
  - chlorination limits (does not remove dirt; may not kill all parasites);
  - solar disinfection: 6–8 hours in strong sun, 2 days if cloudy;
  - chemical, fuel or radioactive contamination cannot be removed by these methods.
- WHO, *Household water treatment and safe storage*: https://www.who.int/teams/environment-climate-change-and-health/water-sanitation-and-health/water-safety-and-quality/household-water-treatment-and-safe-storage

Accessed 8 December 2026.

## Safety note

This card is educational and is **not a substitute for professional medical advice** or for the instructions of the local health authority. It deliberately gives no chlorine dose: doses differ by product, so the label or the local health service must be followed. Boiling is presented as the most reliable method, and uncertain or chemically contaminated water is referred to another source.

## How it is checked

\`render.py\` asserts on every build that all seven translations contain every heading and step, that the boil and solar times are present, that each language points chemically suspect water to bottled/another source, and that both source URLs appear. AI assisted with drafting and translation; the source review above is the editorial safety check.
