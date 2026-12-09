from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
data=json.loads((p/'words.json').read_text())
grids=["1100101001100000","1100100001100000","1100101001101000","0000011001100000"]
base=grids[0]
def parity(g):return [sum(map(int,g[i:i+4]))%2 for i in range(0,16,4)],[sum(map(int,g[i::4]))%2 for i in range(4)]
assert [parity(g) for g in grids]==[([0]*4,[0]*4),([0,1,0,0],[0,0,1,0]),([0,0,0,1],[1,0,0,0]),([0]*4,[0]*4)]
assert [[i for i,v in enumerate(g) if v!=base[i]] for g in grids]==[[],[6],[12],[0,1,4,5]]
def svg(g):
 labels=''.join(f'<text x="{18+11*i}" y="10">{x}</text><text x="9" y="{19.2+10*i}">{i+1}</text>' for i,x in enumerate('ABCD'))
 dots=''.join(f'<circle cx="{18+11*(i%4)}" cy="{17.7+10*(i//4)}" r="2.3" stroke="#222" stroke-width=".7" fill="{("#222" if v=="1" else "white")}"/>' for i,v in enumerate(g))
 return f'<svg viewBox="3 4 55 51" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g font-family="sans-serif" font-size="4.1" text-anchor="middle">{labels}</g>{dots}</svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#1c1c1c;font:11pt/1.34 'Noto Sans',sans-serif}main{padding:14mm 14mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.17}h2{font-size:12pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.2mm}p+p,h1+p{margin-top:1.5mm}.boards{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.card{border:.28mm solid #555;padding:2mm}.card svg{width:100%;height:38mm;display:block}.lower{border-top:.3mm dashed #555;padding-top:3mm;display:grid;grid-template-columns:1.8fr 1fr;gap:4mm;align-items:start}.lower p{margin-top:1.4mm}footer{font-size:9pt;margin-top:3mm}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.47}"""
i18n={}
for l,v in data.items():
 assert len(v)==13
 o=p/'translations';o.mkdir(exist_ok=True);(o/f'{l}.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-D][1-4]|(?<![A-Za-z])[AC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def card(i,j):return f'<div class="card"><h2>{e(i)}</h2><div dir="ltr">{svg(grids[j])}</div></div>'
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><p>{e(3)}</p><p>{e(4)}</p></section><section class="boards">{card(5,0)}{card(6,1)}{card(7,2)}</section><section class="lower"><div><h2>{e(8)}</h2><p>{e(9)}</p><p>{e(10)}</p><p>{e(12)}</p></div>{card(11,3)}</section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category="02-games-and-cards",license="CC0-1.0",pages=1,orientation="portrait",print_mode="single-sided",tools_needed=[],ink_friendly=True,tags=["logical reasoning","error detection","family puzzle","reusable"],created_at="2026-12-09",languages=list(data),i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
