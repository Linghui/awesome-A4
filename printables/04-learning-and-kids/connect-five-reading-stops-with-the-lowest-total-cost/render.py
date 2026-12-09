from pathlib import Path
from html import escape
from itertools import combinations
import json,re
p=Path(__file__).resolve().parent
E={'AB':2,'BC':3,'AC':4,'CD':5,'BD':6,'DE':7,'CE':8,'BE':9,'AE':11}
P={'A':(55,12),'B':(10,84),'C':(100,84),'D':(55,69),'E':(55,39)}
def connected(paths):
 s={'A'}
 while True:
  n=s|{a for a,b in paths if b in s}|{b for a,b in paths if a in s}
  if n==s:return n==set(P)
  s=n
def solve(exc=''):
 all=[(sum(E[x] for x in g),g) for g in combinations([e for e in E if e!=exc],4) if connected(g)]
 return [g for g in all if g[0]==min(all)[0]]
assert solve()==[(17,('AB','BC','CD','DE'))] and solve('CD')==[(18,('AB','BC','BD','DE'))]
assert not connected(tuple(E)[:4]) and sum(list(E.values())[:4])==14
draw='<svg viewBox="0 0 110 96" xmlns="http://www.w3.org/2000/svg"><g stroke="#222" stroke-width=".7" fill="none">'
for a,b in E:
 x,y=P[a];u,v=P[b];draw+=f'<path d="M{x} {y}L{u} {v}"/>'
draw+='</g>'
for n,(x,y) in P.items():draw+=f'<circle cx="{x}" cy="{y}" r="5" fill="white" stroke="#222" stroke-width=".6"/><text x="{x}" y="{y+1.8}" font-family="sans-serif" font-size="5.4" text-anchor="middle">{n}</text>'
draw+='</svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.39 'Noto Sans',sans-serif}main{padding:14mm 14mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.17}h2{font-size:12pt;margin-bottom:1.4mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.5mm}h1+p,p+p{margin-top:1.8mm}.panels{display:grid;grid-template-columns:1.4fr .9fr;gap:4mm;margin:4mm 0;align-items:start}.map{border:.28mm solid #555;padding:2mm}.map svg{display:block;width:100%;height:75mm}table{width:100%;border-collapse:collapse}th,td{border:.25mm solid #777;text-align:center;padding:1mm}.answer{border-top:.3mm dashed #555;padding-top:3.5mm}footer{margin-top:3.5mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.49}"""
languages=('en','zh','es','fr','sw','pt','ar');i18n={}
for l in languages:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-E]{2}(?: \+ [A-E]{2})+|[A-E]{1,2}',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 rows=''.join(f'<tr><td><bdi dir="ltr">{k}</bdi></td><td>{w}</td></tr>' for k,w in E.items())
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><div class="panels"><div class="map" dir="ltr">{draw}</div><section><h2>{e(5)}</h2><table><thead><tr><th scope="col">{e(6)}</th><th scope="col">{e(7)}</th></tr></thead><tbody>{rows}</tbody></table></section></div><section class="answer"><h2>{e(8)}</h2><p>{e(9)}</p><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['graph reasoning','family puzzle','algorithms','reusable'],created_at='2026-12-09',languages=languages,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
