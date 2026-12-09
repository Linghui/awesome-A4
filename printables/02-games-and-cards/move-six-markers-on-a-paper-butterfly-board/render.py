from pathlib import Path
import json
from html import escape
from itertools import combinations
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
nodes={(x,y) for x in (-2,-1,0,1,2) for y in {-abs(x),0,abs(x)}}
edges={frozenset((u,v)) for u,v in combinations(sorted(nodes),2) if (abs(u[0]-v[0])==1 and (u[1]==v[1]==0 or u[1] in (u[0],-u[0]) and v[1] in (v[0],-v[0]) and abs(u[1]-v[1])==1)) or (u[0]==v[0] and abs(u[1]-v[1])==abs(u[0]))}
assert len(nodes)==13 and len(edges)==20
def moves(a,b):
 for u in a:
  for v in nodes-a-b:
   if frozenset((u,v)) in edges:yield (u,v,None)
   if (u[0]+v[0])%2 or (u[1]+v[1])%2:continue
   m=((u[0]+v[0])//2,(u[1]+v[1])//2)
   if m in b and frozenset((u,m)) in edges and frozenset((m,v)) in edges:yield (u,v,m)
a={u for u in nodes if u[0]<0};b={u for u in nodes if u[0]>0}
assert ((-1,0),(0,0),None) in set(moves(a,b))
a1=a-{(-1,0)}|{(0,0)}
assert ((1,0),(-1,0),(0,0)) in set(moves(b,a1))
def xy(v):return 81+35*v[0],39+15*v[1]
def board():
 s='<svg viewBox="0 0 162 78" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
 for e in sorted((sorted(e) for e in edges)):
  (x1,y1),(x2,y2)=map(xy,e)
  s+=f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#333" stroke-width=".8"/>'
 for v in sorted(nodes):
  x,y=xy(v);s+=f'<circle cx="{x}" cy="{y}" r="4.2" fill="#fff" stroke="#222" stroke-width=".75"/>'
  if v[0]<0:s+=f'<circle cx="{x}" cy="{y}" r="1.8" fill="none" stroke="#444" stroke-width=".55"/>'
  if v[0]>0:s+=f'<path d="M{x-1.5} {y-1.5}l3 3m0 -3l-3 3" stroke="#444" stroke-width=".55"/>'
 return s+'</svg>'
def tokens():
 return '<div class="tokens">'+''.join('<span>'+u+'</span>' for u in ('○',)*6+('×',)*6)+'</div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.6pt/1.34 'Noto Sans',sans-serif}main{width:210mm;padding:17mm 15mm}h1,h2,p{margin:0}h1{font-size:20pt;line-height:1.26}h2{font-size:12.2pt}p+p,h1+p,h2+p{margin-top:1mm}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:3mm}section{margin-top:3.2mm}svg{display:block;width:100%;height:73mm;margin:2mm auto}.tokens{direction:ltr;display:grid;grid-template-columns:repeat(12,1fr);gap:1mm;margin-top:4mm}.tokens span{height:13mm;display:grid;place-items:center;border:.25mm dashed #777;font-size:16pt}footer{margin-top:3mm;font-size:8.4pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.38}html[lang=ar] main{padding-top:20mm}"""
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['12 small flat markers or scissors'],ink_friendly=True,tags=['two-player','paper board game','low-ink','reusable'],created_at='2026-12-09',languages=L,i18n={})
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 e=lambda i:escape(v[i])
 s=f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p>{board()}</section>'
 for i in (5,7,9):s+=f'<section><h2>{e(i)}</h2><p>{e(i+1)}</p></section>'
 s+=tokens()+f'<footer>{e(11)} <bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'
 (q/'source.html').write_text(s)
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
