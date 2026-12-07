# Sources and rights

The 2027 calendar layout, focus page and translations are original material released under CC0 1.0 Universal. The dates come from the Gregorian calendar and the Python standard library; no external calendar artwork or template was copied.

## How it is checked

`render.py` asserts on every build that:

- 1 January 2027 is a Friday and 2027 is not a leap year;
- February 2027 has 28 days and the twelve months sum to 365 days;
- every month has 28–31 days, 4–6 calendar rows, and its first weekday is between Monday and Sunday;
- the first date is placed under the correct weekday and no month overflows six rows.

AI assisted with drafting and translation. The week starts on Monday.
