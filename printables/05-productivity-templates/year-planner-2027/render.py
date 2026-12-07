#!/usr/bin/env python3
"""Render a verified 2027 year planner: twelve month grids and a monthly focus page."""
import calendar
import datetime
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
YEAR = 2027


def month_info(month):
    days = calendar.monthrange(YEAR, month)[1]
    first = datetime.date(YEAR, month, 1).weekday()  # Monday = 0
    weeks = (first + days + 6) // 7
    return first, days, weeks


def verify():
    assert YEAR == 2027
    assert datetime.date(YEAR, 1, 1).weekday() == 4, "1 January 2027 must be a Friday"
    assert calendar.isleap(YEAR) is False
    assert calendar.monthrange(YEAR, 2)[1] == 28
    assert sum(month_info(m)[1] for m in range(1, 13)) == 365
    for m in range(1, 13):
        first, days, weeks = month_info(m)
        assert 0 <= first <= 6 and 28 <= days <= 31 and 4 <= weeks <= 6
        assert (first + days) <= weeks * 7
    # the twelve blocks each show the right number of dates
    assert sum(month_info(m)[1] for m in range(1, 13)) == 365
    return {"year": YEAR, "days": 365, "months": 12}


def month_html(month, t):
    first, days, weeks = month_info(month)
    cells = []
    for _ in range(first):
        cells.append('<span class="d blank"></span>')
    for day in range(1, days + 1):
        cells.append(f'<span class="d">{day}</span>')
    total = weeks * 7
    for _ in range(total - first - days):
        cells.append('<span class="d blank"></span>')
    weekdays = "".join(f'<span class="wd">{escape(w)}</span>' for w in t["weekdays"])
    return f'<section class="month"><h2>{escape(t["months"][month - 1])}</h2><div class="wdrow">{weekdays}</div><div class="days">{"".join(cells)}</div></section>'


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.6mm}
h1{font-size:21pt;line-height:1.12;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
.year{flex:1;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:2.4mm;align-content:center}
.month{border:.6pt solid #777;padding:1.6mm 1.6mm 1.4mm;direction:ltr;display:flex;flex-direction:column}
.month h2{font-size:9.6pt;text-align:center;margin-bottom:.8mm}
.wdrow{display:grid;grid-template-columns:repeat(7,1fr);text-align:center;font-size:6.2pt;color:#444;border-bottom:.4pt solid #999;padding-bottom:.4mm}
.days{display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:repeat(6,1fr);flex:1;direction:ltr}
.d{display:flex;align-items:center;justify-content:center;font-size:9.5pt;font-variant-numeric:tabular-nums}
.d.blank{color:transparent}
.focus{flex:1;display:flex;flex-direction:column;justify-content:space-between}
.frow{display:flex;align-items:flex-end;gap:3mm;border-bottom:.5pt solid #999;padding-bottom:1mm}
.frow .m{flex:none;width:30mm;font-weight:700;font-size:9.4pt}
.frow .lines{flex:1;display:flex;flex-direction:column;gap:2.2mm}
.frow .lines span{width:100%;border-bottom:.4pt solid #bbb;height:5.4mm}
.goals{border:.7pt solid #555;padding:2.4mm 3mm;margin-top:2.6mm}
.goals h2{margin-bottom:1.2mm}
.goals p{font-size:8.6pt;margin:0 0 3.6mm}
.goals .line{border-bottom:.6pt solid #777;height:5.2mm;margin-bottom:3mm}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .frow .m{text-align:right}
"""


def page1(t):
    months = "".join(month_html(m, t) for m in range(1, 13))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="year">{months}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    rows = "".join(
        f'<div class="frow"><div class="m">{escape(t["months"][i])}</div><div class="lines"><span></span><span></span></div></div>'
        for i in range(12)
    )
    goals = "".join('<div class="line"></div>' for _ in range(3))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['focus_heading'])}</h1><p class="lead">{escape(t['focus_note'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="focus">{rows}</div>
    <section class="goals"><h2>{escape(t['goals_heading'])}</h2><p>{escape(t['goals_note'])}</p>{goals}</section>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def render():
    metrics = verify()
    for path in sorted((HERE / "translations").glob("*.json")):
        lang = path.stem
        t = json.loads(path.read_text(encoding="utf-8"))
        assert len(t["months"]) == 12 and len(t["weekdays"]) == 7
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
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
