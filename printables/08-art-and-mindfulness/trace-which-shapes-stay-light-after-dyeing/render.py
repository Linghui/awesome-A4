from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='08-art-and-mindfulness',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['textile-history','visual reasoning','very-low-ink','reusable'],created_at='2026-12-09',languages=L,i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.5 "Noto Sans",sans-serif}main{width:210mm;padding:15mm 16mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:3mm}section{margin-top:4mm}.diagram svg{width:100%;height:29mm;display:block}.examples{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;text-align:center;margin-top:2mm}.examples svg{height:24mm}.examples strong{font-size:13pt}.strip{display:flex;justify-content:center;gap:4mm;margin:4mm 0;direction:ltr}.strip svg{width:17mm;height:17mm;flex:none}.options{border-top:.25mm dashed #555;padding-top:3mm}.box{border:.3mm solid #555;padding:4mm;margin-top:5mm}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] main{padding-top:19mm}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
shapes=('circle','wave','diamond'); protected={'circle','wave'}
dark=set(shapes)-protected
guesses={'A':protected,'B':dark}
assert [k for k,v in guesses.items() if v==dark]==['B']
parts=('<circle cx="29" cy="14" r="7" F/>','<path d="M49 17Q54 4 61 14T75 11L74 19Q68 25 61 18T49 21Z" F/>','<path d="M88 14l9-8 9 8-9 8z" F/>')
def fig(dark_shapes,dark_ground):
 fid='g'+str(int(dark_ground))+str(len(dark_shapes))
 ground='<rect x="2" y="1" width="122" height="26" rx="2" F/>'
 args=[(ground,dark_ground)]+[(a,n in dark_shapes) for n,a in zip(shapes,parts)]
 path=' '.join(f'M{k} 27 l26 -26' for k in range(-24,125,5))
 b=['<div class="diagram"><svg viewBox="0 0 126 28" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">']
 for i,(a,dark) in enumerate(args):
  b.append(a.replace('F','fill="#fff" stroke="none"'))
  if dark:
   clip=f'{fid}-{i}'
   b.append(f'<defs><clipPath id="{clip}">{a.replace(" F","")}</clipPath></defs><path d="{path}" clip-path="url(#{clip})" fill="none" stroke="#333" stroke-width=".7"/>')
  b.append(a.replace('F','fill="none" stroke="#222" stroke-width=".8"'))
 return ''.join(b)+'</svg></div>'
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==13
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 e=lambda i:escape(v[i])
 examples='<div class="examples">'+''.join(f'<div><strong>{k}</strong>{fig(d,k=="B")}</div>' for k,d in guesses.items())+'</div>'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p>{fig(set(),False)}</section><section><h2>{e(5)}</h2><p>{e(6)}</p>{examples}</section><section class="answer"><h2>{e(7)}</h2><p>{e(8)}</p></section><section><h2>{e(9)}</h2><p>{e(10)}</p></section><section><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · The Met 42.91.225</bdi></footer></main></html>')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
