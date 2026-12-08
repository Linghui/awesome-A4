from pathlib import Path
from itertools import permutations
p=Path(__file__).parent
R=('ABC','BCA','CAB');S=('ABC','BCA','ACB')
def count(profile,a,b):return sum(row.index(a)<row.index(b) for row in profile)
assert [count(R,*q) for q in ('AB','BC','CA')]==[2,2,2]
assert [count(S,*q) for q in ('AB','AC','BC')]==[2,2,2]
glyph={'A':'<circle cx="0" cy="0" r="5.6"/>','B':'<path d="M0 -6L6 5H-6Z"/>','C':'<rect x="-5.2" y="-5.2" width="10.4" height="10.4"/>'}
def figure(profile,order):
 out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 208 111" dir="ltr" fill="none" stroke="#1a1a1a">']
 for i,row in enumerate(profile):
    y=36+27*i
    out.append(f'<rect x="29" y="{y-12}" width="167" height="24" rx="3" stroke="#999"/>')
    out.append(f'<text x="15" y="{y+4}" fill="#181818" stroke="none" font-size="11" text-anchor="middle">{i+1}</text>')
    for j,m in enumerate(row):
        x=53+60*j
        out.append(f'<g transform="translate({x} {y})" stroke-width="1.5">{glyph[m]}</g>')
        if j<2:out.append(f'<path d="M{x+15} {y}h29m-4 -3 4 3-4 3" stroke="#555" stroke-width="1.1"/>')
 out.append(f'<text x="53" y="16" fill="#111" stroke="none" text-anchor="middle" font-size="10">{order}</text></svg>')
 return ''.join(out)
css='@page{size:A4;margin:15mm}body{margin:0;color:#161616;font:12.5pt/1.4 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 4mm}.small{font-size:10.8pt}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;margin:5mm 0}.pair section{border:1px solid #888;border-radius:2mm;padding:3mm}.pair h2{font-size:12pt;margin:0}svg{width:100%;display:block}footer{border-top:1px dashed #777;margin-top:6mm;padding-top:4mm}'

import json
from html import escape
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,h1,h2,fav,play,key,ans,replay=map(escape,v)
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}.pair h2{{direction:{dr}}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro}</p><div class="pair"><section><h2>{h1}</h2>{figure(R,fav)}</section><section><h2>{h2}</h2>{figure(S,fav)}</section></div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="small">{replay}</p></footer></html>''')
