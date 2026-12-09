from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
start=1
def end(t):return start+2*t
assert tuple(map(end,(1,2,3)))==(3,5,7)
def axis(t):
 x=lambda n:12+16*n
 ticks=''.join(f'<path d="M{x(i)} 10v9" stroke="#555" stroke-width=".55"/><text x="{x(i)}" y="29" text-anchor="middle" font-size="5" font-family="Noto Sans,sans-serif">{i}</text>' for i in range(9))
 return f'<svg viewBox="0 0 152 32" dir="ltr" xmlns="http://www.w3.org/2000/svg"><path d="M{x(0)} 16H{x(8)}" stroke="#666" stroke-width=".7"/>{ticks}<path d="M{x(start)} 9H{x(end(t))}" stroke="#171717" stroke-width="2" stroke-linecap="round"/><circle cx="{x(start)}" cy="9" r="2.5" fill="white" stroke="#171717" stroke-width=".65"/><circle cx="{x(end(t))}" cy="9" r="2.8" fill="#171717"/></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.48 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}.axis{padding-top:4mm;border-bottom:.25mm solid #666;margin-bottom:3mm}.axis svg{display:block;width:100%;height:34mm}.key{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.59}'''
langs=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['camera science','motion blur','media literacy','reusable'],created_at='2026-12-09',languages=langs,i18n={})
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==10
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 def e(i):
  s=escape(v[i]);return re.sub(r'[AB]',lambda w:f'<bdi dir="ltr">{w[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><section class="axis"><h2>{e(4)}</h2>{axis(1)}</section><section class="axis"><h2>{e(5)}</h2>{axis(3)}</section><p>{e(6)}</p><section class="key"><h2>{e(7)}</h2><p>{e(8)}</p><p>{e(9)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
