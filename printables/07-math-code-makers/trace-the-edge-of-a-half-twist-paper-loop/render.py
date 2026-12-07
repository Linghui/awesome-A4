from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
joints={'A':(0,1),'B':(1,0)}
assert joints['A'][0]==0 and joints['B'][0]!=0 and joints['B'][joints['B'][0]]==0
def mark(x,y,style):
 return f'<circle cx="{x}" cy="{y}" r="2.4" fill="none" stroke="#333" stroke-width=".65"/>' if style=='o' else f'<path d="M{x-2.6} {y+2}l2.6 -4.4 2.6 4.4Z" fill="none" stroke="#333" stroke-width=".65"/>'
def strip(y,label):
 return f'<g data-strip="{label}" data-width="27" data-length="160"><rect x="12" y="{y}" width="160" height="27" fill="none" stroke="#444" stroke-width=".65" stroke-dasharray="1.8 1.25"/><path d="M21 {y+1}v25m142 -25v25" stroke="#999" stroke-width=".38"/>{mark(16,y+4,"o")}{mark(168,y+4,"o")}{mark(16,y+23,"t")}{mark(168,y+23,"t")}<text x="92" y="{y+16}" text-anchor="middle" font-size="6">{label}</text></g>'
def join(y,label,twist):
 x=35;l=26;r=82
 a,b=(y+5,y+15)
 out=f'<g data-seam="{label}"><text x="9" y="{y+12}" font-size="5">{label}</text>{mark(l,a,"o")}{mark(l,b,"t")}{mark(r,a,"o")}{mark(r,b,"t")}'
 for u,v in ((a,b if twist else a),(b,a if twist else b)):
  out+=f'<path d="M{l+5} {u}L{r-5} {v}" stroke="#333" stroke-width=".6" stroke-dasharray="2 1.2"/>'
 return out+'</g>'
art=join(4,'A',False)+join(25,'B',True)
pieces=strip(3,'A')+strip(34,'B')
def svg(body,height):return f'<svg viewBox="0 0 184 {height}" class="art" direction="ltr" font-family="sans-serif" aria-hidden="true">{body}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:10.0pt/1.35 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.18}h2{font-size:10.8pt}header{border-bottom:.35mm solid #333;padding-bottom:1.8mm;margin-bottom:2mm}section{margin:1.45mm 0}.small,footer{font-size:8.5pt}.art{width:184mm;height:auto;display:block}.cut{border-top:.24mm solid #555;padding-top:1.3mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.42}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>{rules}<p class="small">{e('join')}</p>{svg(art,46)}<p class="cut">{e('cut')}</p>{svg(pieces,64)}<p class="small">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
