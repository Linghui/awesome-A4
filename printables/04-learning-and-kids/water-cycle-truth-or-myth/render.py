"""Generate offline HTML. The repository build handles PDF and PNG."""
import json
from html import escape as e
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSS = """
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{color:#172934;font:11pt 'Noto Sans',sans-serif}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif;font-weight:400}
html[lang=zh] strong{color:#09212d}
html[lang=zh] h1{letter-spacing:.03em}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body{margin:0}
header{border-block:2px solid #172934;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.24;margin:0 0 2mm}
p{margin:0}
p.intro{font-size:11pt;line-height:1.42;margin-bottom:5mm}
main{max-width:200mm;margin:auto}
.cards,.answers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm}
.card{border:1px solid #607781;border-radius:3mm;padding:3.1mm;min-height:29mm;display:flex;flex-direction:column;justify-content:space-between}
.claim,.explanation{display:flex;align-items:baseline;gap:2.5mm;line-height:1.48}
.n{font-size:9pt;min-width:7mm;text-align:center;font-weight:bold;border:1px solid #607781;border-radius:2mm;line-height:1.5;padding-inline:1mm}
.choices{display:flex;flex-wrap:wrap;gap:5mm;margin-top:2mm;font-size:10pt}
label{display:inline-flex;align-items:center;gap:1.2mm;white-space:nowrap}
input{appearance:none;inline-size:4mm;block-size:4mm;border:1px solid #172934;border-radius:0.7mm;margin:0;display:inline-grid;place-content:center}
input:checked:before{content:'';inline-size:2.2mm;block-size:2.2mm;background:#172934}
.fold{border-top:1.5px dashed #4e646e;margin-block:6mm 3mm;padding-top:2mm;font-size:9pt;text-align:center}
h2{font-size:15pt;line-height:1.35;margin:0 0 3mm}
.explanation{border-top:1px solid #9eaab0;padding:2.3mm 1mm 0;font-size:10pt;min-height:19mm}
footer{border-top:1px solid #607781;margin-top:4mm;padding-top:2mm;font-size:8.5pt}
@media screen{body{padding:4vw}header{margin-top:2mm}}
@media screen and (max-width:460px){h1{font-size:20pt}.cards,.answers{gap:2mm}.card{padding:2mm}.claim,.explanation{gap:1mm}.n{min-width:5mm}}
"""
def html(d, locale):
    direction = 'rtl' if locale == 'ar' else 'ltr'
    cards, answers = [], []
    for n, c in enumerate(d['cards'], 1):
        num=f'<span class="n">{n:02}</span>'
        label=lambda key: f'<label><input type="radio" name="q{n}">{e(d[key])}</label>'
        cards.append(f'<article class="card"><p class="claim">{num}<strong>{e(c["claim"])}</strong></p><div class="choices">{label("true")}{label("false")}</div></article>')
        key='true' if c['answer'] else 'false'
        answers.append(f'<div class="explanation">{num}<p><strong>{e(d[key])}</strong> · {e(c["why"])}</p></div>')
    return f"""<!doctype html><html lang="{locale}" dir="{direction}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(d['title'])}</title>
<style>{CSS}</style><main><header><h1>{e(d['title'])}</h1><p>{e(d['summary'])}</p></header><p class="intro">{e(d['play'])}</p>
<div class="cards">{''.join(cards)}</div><p class="fold">{e(d['fold'])}</p><h2>{e(d['answers'])}</h2><div class="answers">{''.join(answers)}</div>
<footer>{e(d['instructions'])} · CC0 1.0</footer></main></html>"""
def build():
    for src in sorted((BASE/'translations').glob('*.json')):
        folder=BASE/'editions'/src.stem
        folder.mkdir(parents=True,exist_ok=True)
        (folder/'source.html').write_text(html(json.loads(src.read_text()),src.stem), encoding='utf-8')
if __name__=='__main__':
    build()
