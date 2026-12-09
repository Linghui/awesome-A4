from pathlib import Path
from html import escape
from itertools import product
import json,re
p=Path(__file__).resolve().parent
V=set(product(range(5),repeat=2));axes=((1,0),(0,1),(1,-1))
def pos(s):return ord(s[0])-65,int(s[1])-1
o=set(map(pos,'A1 B1 D1 C4 C5'.split()));x=set(map(pos,'A3 B3 E5 E2 D4'.split()))
def outcome(S,z):
 counts=[]
 for dx,dy in axes:
  k=1
  for sign in (-1,1):
   i=1
   while (z[0]+sign*i*dx,z[1]+sign*i*dy) in S:k+=1;i+=1
  counts.append(k)
 return 4 if max(counts)>=4 else 3 if 3 in counts else 0
assert not o&x and all(outcome(o,q)==0 for q in o) and all(outcome(x,q)==0 for q in x)
assert {q for q in V-o-x if outcome(o|{q},q)==4}=={pos('C1')}
assert outcome(o|{pos('C3')},pos('C3'))==3
def pt(q):return 16+17*q[0]+8.5*q[1],17+14.7*q[1]
def svg(O=set(),X=set()):
 r='<svg viewBox="0 0 126 85" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g text-anchor="middle" font-size="5" font-family="sans-serif">'
 for i,l in enumerate('ABCDE'):
  bx,_=pt((i,0));rx,ry=pt((0,i));r+=f'<text x="{bx}" y="9">{l}</text><text x="{rx-9}" y="{ry+1.7}">{i+1}</text>'
 r+='</g><g fill="none" stroke="#777" stroke-width=".4">'
 for q in sorted(V):
  px,py=pt(q)
  for a,b in axes:
   e=(q[0]+a,q[1]+b)
   if e in V:
    ex,ey=pt(e);r+=f'<path d="M{px} {py}L{ex} {ey}"/>'
 r+='</g>'
 for q in sorted(V):
  px,py=pt(q)
  r+=f'<circle cx="{px}" cy="{py}" r="{5.25 if q in O|X else 2}" fill="#fff" stroke="#282828" stroke-width="{.45 if q in O|X else .65}"/>'
  if q in O:r+=f'<circle cx="{px}" cy="{py}" r="3.7" fill="#fff" stroke="#111" stroke-width="1.35"/>'
  if q in X:r+=f'<path d="M{px-2.7} {py-2.7}l5.4 5.4m0-5.4-5.4 5.4" stroke="#111" stroke-width="1.5" stroke-linecap="round"/>'
 return r+'</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.38 'Noto Sans',sans-serif}main{padding:14mm 14mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.17}h2{font-size:12pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.5mm}h1+p,p+p{margin-top:1.6mm}.panels{display:grid;grid-template-columns:1.13fr 1fr;gap:4mm;margin:4mm 0}.card{border:.28mm solid #555;padding:2mm}.card svg{display:block;width:100%;height:59mm}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:3mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.48}"""
languages=('en','zh','es','fr','sw','pt','ar');i18n={}
for l in languages:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==9 and 'C1' in v[7] and 'C3' in v[7]
 def e(i):
  s=escape(v[i]);return re.sub(r'C[13]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def card(i,g):return f'<div class="card"><h2>{e(i)}</h2><div dir="ltr">{g}</div></div>'
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><div class="panels">{card(5,svg())}{card(6,svg(o,x))}</div><section class="answer"><p>{e(7)}</p><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['two kinds of small markers, or pencil and scrap'],ink_friendly=True,tags=['family strategy','paper board games','reusable'],created_at='2026-12-09',languages=languages,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
