from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
r=''.join(f'<g data-slot="{i+1}"><rect x="{1+i*26}" y="5" width="25.4" height="27.4" fill="none" stroke="#444" stroke-width=".48"/><text x="{13.7+i*26}" y="37.5" text-anchor="middle" font-size="4">{i+1}</text></g>' for i in range(7))
cards=''
for i,n in enumerate([1,1,2,3,4,5,5,19]):
 x=34+(i%4)*31;y=4+(i//4)*30
 cards+=f'<g data-number="{n}"><rect x="{x}" y="{y}" width="24" height="24" fill="none" stroke="#444" stroke-width=".6" stroke-dasharray="1.4 1.1"/><text x="{x+12}" y="{y+15}" text-anchor="middle" font-size="9">{n}</text></g>'
def svg(s,h):return f'<svg class="art" viewBox="0 0 184 {h}" aria-hidden="true" direction="ltr" font-family="sans-serif">{s}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:10pt/1.36 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.19}h2{font-size:11pt}header{border-bottom:.35mm solid #222;padding-bottom:2mm;margin-bottom:2.4mm}.small,footer{font-size:8.5pt}section{margin:1.6mm 0}.art{width:184mm;height:auto;display:block}.cut{border-top:.25mm solid #777;padding-top:1.2mm}.answer{font-size:9pt;margin-top:1.4mm}footer{margin-top:1.2mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.46}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>{rules}{svg(r,40)}<p class="cut">{e('cut')}</p>{svg(cards,61)}<p class="answer">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
