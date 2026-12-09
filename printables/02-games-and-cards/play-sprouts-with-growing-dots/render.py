from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
def sprout(edges, a, b, n):
 assert len(edges[a])+(a==b)<3 and len(edges[b])+(a==b)<3
 edges[a].append(n);edges[b].append(n);edges[n]=[a,b]
 return edges
# Also walk a full two-spot example; loops can stay to outside of initial segment.
edges={'A':[],'B':[]}
for a,b,n in [('A','B','C'),('A','A','D'),('B','B','E'),('C','E','F'),('D','F','G')]:
 sprout(edges,a,b,n)
assert sum(3-len(v) for v in edges.values())==1 and len(edges['G'])==2
def draw(view,positions,example=False):
 points=''.join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#151515"/>' for x,y in positions)
 line='<path d="M18 13 Q 34 4 50 13 Q 66 22 82 13" stroke="#151515" stroke-width=".58" fill="none"/>' if example else ''
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" dir="ltr">{line}{points}</svg>'
example=draw('0 0 100 23',[(18,13),(50,13),(82,13)],True)
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.8pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:15mm 14mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.13}h2{font-size:12pt}header{padding-bottom:3mm;border-bottom:.3mm solid #444;margin-bottom:3.5mm}p+p,h1+p,h2+p{margin-top:1.5mm}.example{margin-top:3mm;border-bottom:.3mm dashed #555;padding-bottom:2.5mm}.example svg{display:block;width:105mm;height:21mm}.boards{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}.boards section{padding:2.5mm;border:.26mm solid #555}.boards svg{display:block;width:100%;height:48mm}.boards section:last-child{grid-column:span 2}.boards section:last-child svg{height:31mm}footer{margin-top:3mm;font-size:9pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main,html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic',sans-serif;line-height:1.45}"""
langs=('en','zh','es','fr','sw','pt','ar');i18n={}
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):return escape(v[i])
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True)
 boxes=''.join(f'<section><h2>{e(i)}</h2>{draw(view,pos)}</section>' for i,view,pos in [(8,'0 0 80 48',[(29,18),(51,30)]),(9,'0 0 80 48',[(29,30),(51,18)]),(10,'0 0 158 31',[(59,18),(79,9),(99,18)])])
 direction='rtl' if l=='ar' else 'ltr'
 (d/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{e(0)}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><p>{e(5)}</p><section class="example"><h2>{e(6)}</h2>{example}<p>{e(7)}</p></section><div class="boards">{boxes}</div><p>{e(11)}</p><footer><bdi dir="ltr">Sprouts · Conway &amp; Paterson · AwesomeA4 CC0 1.0</bdi></footer></main></html>'+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil'],ink_friendly=True,tags=['two players','planar game','classic game','replay on scrap paper'],created_at='2026-12-09',languages=langs,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
