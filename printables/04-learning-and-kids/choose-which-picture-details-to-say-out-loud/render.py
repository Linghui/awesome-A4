from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['communication','family game','accessibility','very-low-ink','reusable'],created_at='2026-12-09',languages=L,i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.5 "Noto Sans",sans-serif}main{width:210mm;padding:15mm 16mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:3mm}section{margin-top:4mm}.diagram svg{width:100%;height:54mm;display:block}.examples{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;text-align:center;margin-top:2mm}.examples svg{height:24mm}.examples strong{font-size:13pt}.strip{display:flex;justify-content:center;gap:4mm;margin:4mm 0;direction:ltr}.strip svg{width:17mm;height:17mm;flex:none}.options{border-top:.25mm dashed #555;padding-top:3mm}.box{border:.3mm solid #555;padding:4mm;margin-top:5mm}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] main{padding-top:19mm}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
def board():
 return """<div class="diagram"><svg viewBox="0 0 150 78" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path d="M55 33Q51 10 69 7Q92 5 100 33M61 33Q58 14 73 12Q89 12 94 33M52 34H102L108 71H46Z" fill="#fff" stroke="#222" stroke-width="1.3"/><path d="M55 24l5-3m-6-3 5-2m-1-4 4 1m1-4 3 4m4-6 1 5m5-6-1 6m7-5-2 6m7-4-2 5m7-2-4 4m7-1-5 4m8 0-5 4m7 1-5 2" fill="none" stroke="#222" stroke-width=".7"/><path d="M91 58l13-1 3 13H93Z" fill="#fff" stroke="#222" stroke-width=".9" stroke-dasharray="1.8 1"/><path d="M94 66l7-7m-5 10 8-8" fill="none" stroke="#222" stroke-width=".65"/></svg></div>"""
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==15
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 e=lambda i:escape(v[i])
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p>{board()}</section><section><h2>{e(5)}</h2><p>{e(6)}</p><p>{e(7)}</p><p>{e(8)}</p></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p></section><section><h2>{e(11)}</h2><p>{e(12)}</p></section><section><h2>{e(13)}</h2><p>{e(14)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · W3C WAI</bdi></footer></main></html>')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
