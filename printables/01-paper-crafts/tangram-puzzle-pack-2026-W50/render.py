import json
from html import escape as h
from pathlib import Path
p=Path(__file__).resolve().parent
sets=json.loads((p/'translations/en.json').read_text())['placements']
pieces=[[(0,0),(4,0),(2,2)],[(0,0),(0,4),(2,2)],[(4,2),(4,4),(2,4)],[(4,0),(4,2),(3,1)],[(2,2),(3,1),(4,2),(3,3)],[(2,2),(3,3),(1,3)],[(0,4),(2,4),(3,3),(1,3)]]
def poly(q,fill,sw):
 return '<polygon points="'+' '.join(f'{x},{y}' for x,y in q)+f'" fill="{fill}" stroke="#222" stroke-width="{sw}" stroke-linejoin="round"/>'
def panel(i,kind,val):
 w,e=val['grid']
 inside=''.join(poly(pa,'#fff' if n%2 else '#eee',.045) for n,pa in val['pieces']) if kind=='solutions' else poly(val['outline'],'#ddd',.045)
 return f'<figure><svg width="48mm" height="25mm" viewBox="-0.13 -0.13 {w+.26} {e+.26}" aria-hidden="true">{inside}</svg><figcaption><bdi>{"ABC"[i]}</bdi></figcaption></figure>'
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text(encoding="utf-8"))
 live={k:''.join(panel(i,k,v) for i,v in enumerate(sets.values())) for k in ('targets','solutions')}
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{h(t['title'])}</title>
<style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#111}}main{{position:relative;width:210mm;height:297mm;padding:10mm 12mm;font:11pt/1.42 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}h1{{font-size:21pt;margin:0 0 2mm}}p{{margin:1mm 0}}.pieces{{width:140mm;height:140mm;display:block;margin:4mm auto}}.group{{margin-block:4mm 0}}.row{{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}}figure{{text-align:center;margin:0}}figure svg{{max-inline-size:100%;display:block;margin:auto}}footer{{position:absolute;inset-inline:12mm;bottom:10mm;font-size:8pt}}</style>
<main><h1>{h(t['title'])}</h1><p>{h(t['print'])}</p><p>{h(t['play'])}</p>
<svg class="pieces" viewBox="-.012 -.012 4.024 4.024" aria-hidden="true">{''.join(poly(q,'#fff',.015) for q in pieces)}</svg>
<div class="group"><b>{h(t['targets'])}</b><div class="row">{live['targets']}</div></div>
<div class="group"><b>{h(t['solutions'])}</b><div class="row">{live['solutions']}</div></div>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
