# Sources and rights

The mat, digit cards, example, eight build-the-number clues, six digit-value questions, answer key and translations are original material released under CC0 1.0 Universal. No external text or artwork was copied.

## How it is checked

`render.py` stores the digits once and asserts, on every build, that:

- the worked example is 2,304 = 2,000 + 300 + 0 + 4;
- every clue is a four-digit number whose printed digits match the number, with no leading zero and no duplicate clue;
- the place-value sum of every clue returns the number;
- for every digit-value question the four values sum to the number and match digit × place;
- there are twenty digit cards, each digit appearing exactly twice;
- the exchange rule is exact: 10 ones = 1 ten, 10 tens = 1 hundred, 10 hundreds = 1 thousand.

Thousands separators follow the locale (comma in English and Swahili, narrow space in French, point in Spanish and Portuguese). AI assisted with drafting and translation; teachers should still check the wording against their local maths curriculum.
