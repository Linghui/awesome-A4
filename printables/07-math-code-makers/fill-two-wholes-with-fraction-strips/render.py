from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
W=144
layout=[(2,2),(3,3,3),(3,6,6),(4,4,4,4)]
assert sorted(n for row in layout for n in row)==[2,2,3,3,3,3,4,4,4,4,6,6]
def lane(y,label):
 return f'<text x="5" y="{y+11}" font-size="5">{label}</text><rect x="20" y="{y}" width="{W}" height="16" fill="none" stroke="#222" stroke-width=".7"/>'
def pieces():
 out=[]
 for i,row in enumerate(layout):
  x=12;y=4+i*16
  for n in row:
   q=W//n
   out.append(f'<g data-denominator="{n}" data-width="{q}"><rect x="{x}" y="{y}" width="{q}" height="13" fill="none" stroke="#444" stroke-width=".6" stroke-dasharray="1.4 1.1"/><text x="{x+q/2}" y="{y+8.2}" text-anchor="middle" font-size="5">1/{n}</text></g>')
   x+=q+3
  assert x<=184
 return ''.join(out)
def svg(s,h):return f'<svg viewBox="0 0 184 {h}" class="art" direction="ltr" font-family="sans-serif" aria-hidden="true">{s}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:10pt/1.37 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.19}h2{font-size:11pt}header{border-bottom:.35mm solid #222;padding-bottom:1.9mm;margin-bottom:2.2mm}.print,footer{font-size:8.5pt}section{margin:1.5mm 0}.art{width:184mm;height:auto;display:block}.cut{border-top:.25mm solid #777;padding-top:1.15mm}.key{font-size:9.2pt;margin-top:1mm}footer{margin-top:1.2mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.47}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 r=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('instructions')}</p></header>{r}{svg(lane(2,"A")+lane(22,"B"),42)}<p class="cut">{e('cut')}</p>{svg(pieces(),68)}<p class="key">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
