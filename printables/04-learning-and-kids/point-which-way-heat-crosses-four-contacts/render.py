from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent;data={l:json.loads((p/'translations'/f'{l}.json').read_text()) for l in ('en','zh','es','fr','sw','pt','ar')}
base=dict(A=20,B=40,C=35,D=35);other={**base,'B':25}
edges=('AB','AC','BD','CD')
def score(t):
 return [a+'→'+b if t[a]>t[b] else b+'→'+a if t[b]>t[a] else '=' for a,b in edges]
assert score(base)==['B→A','C→A','B→D','=']
assert score(other)==['B→A','C→A','D→B','=']
assert score({**other,'A':25})==['=','C→A','D→B','=']
def board(q):
 s='<svg viewBox="0 0 105 74" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M40 19H64 M40 54H64 M24 29V44 M80 29V44" fill="none" stroke="#222" stroke-width=".9"/>'
 for (x,y),(lab,num) in zip([(8,8),(64,8),(8,43),(64,43)],q.items()):
  s+=f'<rect x="{x}" y="{y}" width="32" height="22" rx="1.6" fill="white" stroke="#222" stroke-width=".9"/><text x="{x+16}" y="{y+8.3}" font-size="5.9" font-weight="bold">{lab}</text><text x="{x+16}" y="{y+16.9}" font-size="6.3">{num} °C</text>'
 return s.replace('aria-hidden="true"','aria-hidden="true" text-anchor="middle" font-family="sans-serif"')+'</svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11.5pt/1.4 'Noto Sans',sans-serif}main{padding:14mm 15mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:12.5pt;margin-bottom:1.5mm}header{border-bottom:.3mm solid #444;padding-bottom:3mm;margin-bottom:4mm}h1+p,p+p{margin-top:1.8mm}.row{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4.5mm 0}.card{border:.3mm solid #555;padding:3mm}.card svg{display:block;width:100%;height:62mm}.answer{border-top:.3mm dashed #555;padding-top:4mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.47}"""
i18n={}
for l,v in data.items():
 assert len(v)==11
 for ans,degrees in [(v[8],base),(v[9],other)]:
  assert re.findall(r'[A-D]→[A-D]',ans)==score(degrees)[:3]
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-D]→[A-D]|[A-D]|25 °C',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def card(i,q):return f'<div class="card"><h2>{e(i)}</h2><div dir="ltr">{board(q)}</div></div>'
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (d/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><div class="row">{card(5,base)}{card(6,other)}</div><div class="answer"><h2>{e(7)}</h2><p>{e(8)}</p><p>{e(9)}</p><p>{e(10)}</p></div><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category="04-learning-and-kids",license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['thermal conduction','physics','classroom','reusable'],created_at='2026-12-09',languages=list(data),i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
