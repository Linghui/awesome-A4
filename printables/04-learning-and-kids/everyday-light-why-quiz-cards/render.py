import json
from html import escape as h
from pathlib import Path

ROOT=Path(__file__).resolve().parent
for file in sorted((ROOT/'translations').glob('*.json')):
    lang=file.stem
    t=json.loads(file.read_text(encoding='utf-8'))
    cards=[]
    key=[]
    for i,c in enumerate(t['cards'],1):
        options=''.join(f'<li><bdi>{j}</bdi><span>{h(option)}</span></li>' for j,option in enumerate(c['choices'],1))
        cards.append(f'<section><h2><bdi>{i:02}</bdi> {h(c["question"])}</h2><ol>{options}</ol></section>')
        key.append(f'<li><bdi>{i:02} / {c["answer"]+1}</bdi><span>{h(c["why"])}</span></li>')
    html=f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{h(t['title'])}</title>
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0;color:#202020;background:#fff}}
main{{position:relative;width:210mm;height:296.5mm;padding:11mm 12mm;font:10.5pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
p,h1,h2,ol{{margin:0}}ol{{padding:0;list-style:none}}
.kicker{{font-size:8pt;color:#474747}}
h1{{font-size:21pt;line-height:1.2;margin:1.5mm 0 1mm}}
.rules{{margin:2mm 0 4mm}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;grid-auto-rows:38mm}}
section{{border:1px solid #565656;border-radius:1.6mm;padding:2.5mm 3mm}}
h2{{font-size:10.5pt;line-height:1.28;margin-bottom:1mm}}
h2 bdi{{color:#414141;font-weight:400;margin-inline-end:1.5mm}}
li{{display:flex;align-items:baseline;gap:1mm;line-height:1.3}}
section li{{font-size:9.2pt;margin-top:.65mm}}li bdi{{flex-shrink:0;color:#3d3d3d}}
.fold{{margin:5mm 0 2.5mm;border-top:1px dashed #565656;padding-top:1mm;font-size:8pt;color:#3c3c3c}}
aside h2{{font-size:12pt}}aside li{{font-size:9.1pt;margin-bottom:1.05mm}}
aside li bdi{{font-weight:700;min-width:11mm}}
html:lang(zh) h1,html:lang(zh) h2,html:lang(zh) strong{{font-weight:400}}
footer{{position:absolute;inset-inline:12mm;bottom:11mm;font-size:8pt;color:#3c3c3c}}
</style>
<main><p class="kicker"><bdi>AwesomeA4</bdi> · {h(t['instructions'])}</p><h1>{h(t['title'])}</h1>
<p><strong>{h(t['summary'])}</strong></p><p class="rules">{h(t['play'])}</p>
<div class="cards">{''.join(cards)}</div>
<p class="fold">{h(t['fold'])}</p><aside><h2>{h(t['key'])}</h2><ol>{''.join(key)}</ol></aside>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
    dest=ROOT/'editions'/lang/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html, encoding='utf-8')
