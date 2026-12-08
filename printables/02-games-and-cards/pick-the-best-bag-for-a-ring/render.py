from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
bags=[(2,1),(3,3),(4,4)]
assert [F(a,a+b) for a,b in bags]==[F(2,3),F(1,2),F(1,2)]
assert F(4,7)>F(5,9) and F(4,7)<F(2,3)
def card(ch,x,y):
 shape='<circle cx="0" cy="0" r="4.3"/>' if ch=='R' else '<rect x="-3.9" y="-3.9" width="7.8" height="7.8"/>'
 return f'<g transform="translate({x} {y})" fill="none" stroke="#1a1a1a"><rect x="-10" y="-11" width="20" height="22" rx="2" stroke="#8a8a8a"/>{shape}</g>'
def bag(name,a,b):
 rows=['R']*a+['S']*b
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 105" dir="ltr"><text x="70" y="19" font-size="18" text-anchor="middle">'+name+'</text>'+''.join(card(x,25+i%4*29,47+i//4*31) for i,x in enumerate(rows))+'</svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#161616;font:12.5pt/1.43 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 4mm}h2{font-size:13pt;margin:1mm 0}.sub{font-size:11pt}.bags{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;direction:ltr;margin:4mm 0}.bags svg{width:100%;display:block;border:1px solid #888;border-radius:2mm}footer{border-top:1px dashed #777;padding-top:3mm;margin-top:5mm}'

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,h1,r1,h2,r2,key,ans,replay=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="bags">{''.join(bag(n,*c) for n,c in zip('ABC',bags))}</div><h2>{h1}</h2><p>{r1}</p><h2>{h2}</h2><p>{r2}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''')
