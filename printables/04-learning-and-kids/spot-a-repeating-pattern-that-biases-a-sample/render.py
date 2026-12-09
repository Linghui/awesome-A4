from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
lang=['en','zh','es','fr','sw','pt','ar']
marked={n for n in range(1,21) if (n-1)%5 in (1,4)}
samples=[list(range(i,21,5)) for i in range(1,6)]
assert len(marked)==8 and all(len(s)==4 for s in samples) and [len(set(s)&marked) for s in samples]==[0,4,0,0,4]
assert [1,7,13,19]==list(range(1,21,6)) and len(set(range(1,21,6))&marked)==1
blocks=[]
for n in range(1,21):
 x=12+(n-1)%5*25;y=7+(n-1)//5*15
 band=''
 if n in marked:
  path=' '.join(f'M{x+i} {y+j+2}l2 -2' for i in range(1,21,3) for j in (0.6,10.1))
  band=f'<path d="{path}" stroke="#555" stroke-width=".5" fill="none"/>'
 blocks.append(f'<rect x="{x}" y="{y}" width="23" height="13" rx="1.5" stroke="#333" stroke-width=".55" fill="white"/>{band}<text x="{x+11.5}" y="{y+8.5}" font-family="Noto Sans,sans-serif" font-size="5" text-anchor="middle">{n}</text>')
board='<svg dir="ltr" viewBox="0 0 147 73" xmlns="http://www.w3.org/2000/svg">'+''.join(blocks)+'</svg>' 
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11.3pt/1.5 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.18}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2.3mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}svg{display:block;width:100%;height:85mm;margin:1mm 0}.key{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.57}'''
V={l:json.loads((p/'translations'/f'{l}.json').read_text()) for l in lang}
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['sampling','data literacy','classroom','reusable'],created_at='2026-12-09',languages=lang,i18n={})
for l in lang:
 v=V[l]
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 def e(i):return escape(v[i])
 direction='rtl' if l=='ar' else 'ltr'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p>{board}<p>{e(4)}</p><p>{e(5)}</p><section class="key"><h2>{e(6)}</h2><p>{e(7)}</p><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
