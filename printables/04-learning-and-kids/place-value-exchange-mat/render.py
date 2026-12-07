#!/usr/bin/env python3
"""Render a place-value mat, twenty digit cards and place-value practice.

The example, the eight build-the-number clues and the six digit-value questions
are generated from one digit table, so the printed answers cannot drift. CC0.
"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

CLUES = [(4, 0, 7, 2), (2, 3, 0, 5), (7, 0, 0, 9), (1, 9, 4, 0),
         (5, 5, 5, 5), (3, 0, 8, 0), (8, 2, 0, 1), (6, 4, 3, 7)]
DETECTIVE = [5829, 3407, 9050, 1263, 7814, 2096]
EXAMPLE = (2, 3, 0, 4)
CARDS = list(range(10)) * 2


def number_from(digits):
    return sum(d * 10 ** (3 - i) for i, d in enumerate(digits))


def place_values(digits):
    return [d * 10 ** (3 - i) for i, d in enumerate(digits)]


def verify():
    assert number_from(EXAMPLE) == 2304
    assert place_values(EXAMPLE) == [2000, 300, 0, 4]
    seen = set()
    for digits in CLUES:
        assert len(digits) == 4 and digits[0] != 0
        n = number_from(digits)
        assert 1000 <= n <= 9999
        assert [int(c) for c in str(n)] == list(digits), (digits, n)
        assert n not in seen
        assert sum(place_values(digits)) == n
        seen.add(n)
    for n in DETECTIVE:
        assert 1000 <= n <= 9999
        values = [int(c) * 10 ** (3 - i) for i, c in enumerate(str(n))]
        assert sum(values) == n
        assert len([v for v in values if v]) == len([c for c in str(n) if c != "0"])
    assert len(CARDS) == 20
    assert sorted(CARDS) == sorted(list(range(10)) * 2)
    assert 10 * 1 == 10 and 10 * 10 == 100 and 10 * 100 == 1000
    return {"clues": [number_from(d) for d in CLUES], "detective": DETECTIVE}


def group(n, lang):
    text = f"{n:,}"
    if lang == "fr":
        return text.replace(",", "\u202f")
    if lang in {"es", "pt"}:
        return text.replace(",", ".")
    return text


def expanded(digits, lang):
    return " + ".join(group(v, lang) if v else "0" for v in place_values(digits))


def digits_html(digits):
    return "".join(f"<td class=\"digit\">{d}</td>" for d in digits)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.8mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.07em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.5pt;margin:0 0 1.2mm;font-weight:700}
.note{font-size:8.3pt;color:#333;margin:1.2mm 0 0}
.mat{display:flex;flex-direction:column;flex:1;margin-bottom:2mm}
.cols{display:flex;border:1.2pt solid #111;flex:1;margin-top:1mm}
.col{flex:1;display:flex;flex-direction:column;border-inline-end:.7pt solid #111}
.col:last-child{border-inline-end:none}
.ph{font-size:8.6pt;font-weight:700;text-align:center;padding:1.4mm 1mm;border-bottom:.7pt solid #111;background:#f2f2f2}
.ph span{display:block;font-size:7.4pt;font-weight:400;color:#444;margin-top:.4mm}
.slot{height:44mm;border-bottom:.7pt solid #111;background:#f7f7f7;display:flex;align-items:center;justify-content:center;font-size:30pt;font-weight:700}
.counter{flex:1}
.lower{display:flex;gap:4mm;margin-bottom:1mm}
.lower section{flex:1;border:.7pt solid #555;padding:2mm 2.6mm}
.lower h2{margin-bottom:1mm}
.lower p{font-size:8.5pt;line-height:1.34;margin:0}
.cards{flex:1;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(5,1fr);gap:0;border-top:.7pt dashed #666;border-inline-start:.7pt dashed #666;margin-top:1mm}
.card{border-bottom:.7pt dashed #666;border-inline-end:.7pt dashed #666;display:flex;align-items:center;justify-content:center;font-size:26pt;font-weight:700}
table.pv{width:100%;border-collapse:collapse;direction:ltr;margin-top:1mm}
.pv th{font-size:7.8pt;font-weight:700;border-bottom:1pt solid #111;padding:.7mm 1mm 1mm;text-align:center}
.pv td{border:.6pt solid #999;height:8.6mm;text-align:center;font-size:12pt;font-variant-numeric:tabular-nums}
.pv td.digit{height:8.6mm;font-size:12.5pt;font-weight:700}
.pv td.num{font-weight:700;border:none;text-align:end;padding-inline-end:2mm;font-size:11.5pt}
.pv td.blank{background:#fafafa}
.pv tr.head td{border:none;height:auto;padding-bottom:1mm;font-size:8pt}
.clues{margin-bottom:2.6mm}
.detective{margin-bottom:2.6mm}
.answers{border-top:1pt solid #111;padding-top:1.6mm;margin-top:auto}
.ans2{display:grid;grid-template-columns:1.25fr 1fr;gap:1mm 5mm;direction:ltr}
.ans2 h3{font-size:7.6pt;margin:0 0 .8mm;font-weight:700}
.ans2 ol{margin:0;padding-inline-start:4mm;font-size:7.4pt;line-height:1.3;direction:ltr}
.ans2 li{margin-bottom:.35mm}
.own{border:.7pt dashed #555;padding:2mm 2.6mm;margin-top:2.4mm}
.own h2{margin-bottom:.8mm}
.own p{font-size:8.6pt;margin:0}
footer{margin-top:1.6mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    values = ("1,000", "100", "10", "1")
    cols = "".join(
        f'<div class="col"><div class="ph">{escape(t["p" + str(i)])}<span>{value}</span></div><div class="slot"></div><div class="counter"></div></div>'
        for i, value in zip(range(1, 5), values)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_mat'])}</div></header>
    <section class="mat"><h2>{escape(t['mat_heading'])}</h2><div class="cols">{cols}</div><p class="note">{escape(t['mat_note'])}</p></section>
    <div class="lower">
      <section><h2>{escape(t['exchange_heading'])}</h2><p>{escape(t['exchange_text'])}</p></section>
      <section><h2>{escape(t['example_heading'])}</h2><p>{escape(t['example_text'])}</p></section>
    </div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 3</span></footer>
  </section>"""


def page2(t):
    cards = "".join(f'<div class="card">{digit}</div>' for digit in CARDS)
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['cards_heading'])}</h1><p class="lead">{escape(t['cards_note'])}</p></div><div class="tag">{escape(t['tag_cards'])}</div></header>
    <div class="cards">{cards}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 3</span></footer>
  </section>"""


def page3(t, lang):
    clue_rows = "".join(
        f'<tr><td class="digit">{digits[0]}</td><td class="digit">{digits[1]}</td><td class="digit">{digits[2]}</td><td class="digit">{digits[3]}</td><td class="blank"></td></tr>'
        for digits in CLUES
    )
    clue_head = f'<tr><th>{escape(t["p1"])}</th><th>{escape(t["p2"])}</th><th>{escape(t["p3"])}</th><th>{escape(t["p4"])}</th><th>{escape(t["number_label"])}</th></tr>'
    det_rows = "".join(
        f'<tr><td class="blank"></td><td class="blank"></td><td class="blank"></td><td class="blank"></td><td class="num">{group(n, lang)}</td></tr>'
        for n in DETECTIVE
    )
    det_head = f'<tr><th>{escape(t["p1"])}</th><th>{escape(t["p2"])}</th><th>{escape(t["p3"])}</th><th>{escape(t["p4"])}</th><th>{escape(t["number_label"])}</th></tr>'
    clue_answers = "".join(
        f'<li><bdi dir="ltr">{group(number_from(d), lang)} = {expanded(d, lang)}</bdi></li>' for d in CLUES
    )
    det_answers = "".join(
        f'<li><bdi dir="ltr">{group(n, lang)}: ' + " · ".join(group(v, lang) if v else "0" for v in [int(c) * 10 ** (3 - i) for i, c in enumerate(str(n))]) + "</bdi></li>"
        for n in DETECTIVE
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['clues_note'])}</p></div><div class="tag">{escape(t['tag_practice'])}</div></header>
    <section class="clues"><h2>{escape(t['clues_heading'])}</h2><table class="pv">{clue_head}{clue_rows}</table></section>
    <section class="detective"><h2>{escape(t['detective_heading'])}</h2><p class="note">{escape(t['detective_note'])}</p><table class="pv">{det_head}{det_rows}</table></section>
    <section class="answers"><h2>{escape(t['answers_heading'])}</h2>
      <div class="ans2"><div><h3>{escape(t['clues_heading'])}</h3><ol>{clue_answers}</ol></div><div><h3>{escape(t['detective_heading'])}</h3><ol>{det_answers}</ol></div></div>
    </section>
    <section class="own"><h2>{escape(t['own_heading'])}</h2><p>{escape(t['own'])}</p></section>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">3 / 3</span></footer>
  </section>"""


def render():
    metrics = verify()
    for path in sorted((HERE / "translations").glob("*.json")):
        lang = path.stem
        t = json.loads(path.read_text(encoding="utf-8"))
        direction = "rtl" if lang == "ar" else "ltr"
        doc = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title>
<style>{CSS}</style>
</head>
<body>
{page1(t)}
{page2(t)}
{page3(t, lang)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
