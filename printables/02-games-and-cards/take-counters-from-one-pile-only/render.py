from pathlib import Path
from html import escape
from functools import lru_cache
from itertools import product
import json
root=Path(__file__).resolve().parent
@lru_cache(None)
def win(p):return any(not win(p[:i]+(k,)+p[i+1:]) for i,n in enumerate(p) for k in range(n))
assert all(win(p)==bool(p[0]^p[1]^p[2]) for p in product(range(6),repeat=3))
assert win((1,3,5)) and not win((1,3,2)) and not win((2,2,0))
piles=''
for i,n in enumerate((1,3,5)):
 y=4+25*i
 piles+=f'<text x="10" y="{y+12}" font-size="5">{chr(65+i)}</text><rect x="24" y="{y}" width="129" height="20" fill="none" stroke="#444" stroke-width=".45"/>'
 for j in range(n):piles+=f'<circle data-start="{chr(65+i)}" cx="{40+22*j}" cy="{y+10}" r="7.6" fill="none" stroke="#999" stroke-width=".48"/>'
pieces=''
for i in range(9):
 x=24+15*i
 pieces+=f'<rect data-counter="{i+1}" x="{x}" y="4" width="13" height="13" fill="none" stroke="#444" stroke-width=".5" stroke-dasharray="1.4 1.05"/><circle cx="{x+6.5}" cy="10.5" r="3.4" fill="none" stroke="#222" stroke-width=".55"/>'
def svg(s,h):return f'<svg viewBox="0 0 184 {h}" class="art" direction="ltr" font-family="sans-serif" aria-hidden="true">{s}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:10.0pt/1.35 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.18}h2{font-size:10.8pt}header{border-bottom:.35mm solid #333;padding-bottom:1.8mm;margin-bottom:2mm}section{margin:1.55mm 0}.small,footer{font-size:8.5pt}.art{width:184mm;height:auto;display:block}.cut{border-top:.24mm solid #555;padding-top:1.3mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.42}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>{rules}{svg(piles,77)}<p class="cut">{e('cut')}</p>{svg(pieces,23)}<p class="small">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
