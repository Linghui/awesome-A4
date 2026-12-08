from pathlib import Path
from itertools import product
p=Path(__file__).parent
W=(3,1,3,1)
def total(code):return sum(int(d)*w for d,w in zip(code,W))
choices=('2478','2579','2479')
assert total('1205')==10
assert [total(k) for k in choices]==[39,41,40]
assert total('1601')==10 and total('6101')==20
assert all((w*d)%10 for w,d in product(W,range(1,10)))
def label(code):
 z=['<svg viewBox="0 0 176 58" dir="ltr" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" rx="6" width="172" height="53" fill="white" stroke="#999"/><rect x="130" y="7" rx="4" width="34" height="42" fill="none" stroke="#444" stroke-dasharray="4 3"/>']
 for i,(d,w) in enumerate(zip(code,W)):
  x=26+40*i
  z.append(f'<text x="{x}" y="26" font-size="18" text-anchor="middle">{d}</text><text x="{x}" y="43" font-size="10" text-anchor="middle">×{w}</text>')
 return ''.join(z)+'</svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#161616;font:12.4pt/1.43 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 4mm}.sub{font-size:10.8pt}.labels{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;direction:ltr;margin:4mm 0}.example{width:55mm;margin:2mm 0}svg{display:block;width:100%}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:6mm}footer p{margin:0 0 3mm}'

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,ex,play,key,ans,replay=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="example">{label('1205')}</div><p>{ex}</p><div class="labels">{''.join(map(label,choices))}</div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''')
