from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
edges=(('', '0'),('','1'),('1','10'),('1','11'),('11','110'),('11','111'))
labels={'0':'A','10':'B','110':'C','111':'D'}
assert not any(x!=y and y.startswith(x) for x in labels for y in labels)
q='';out=''
for k in '0101110110':
 q+=k
 if q in labels:out+=labels[q];q=''
assert out=='ABDAC' and q==''
def tree():
 pts={'':(56,8),'0':(24,29),'1':(86,29),'10':(61,51),'11':(113,51),'110':(89,74),'111':(140,74)}
 s=[]
 for k,h in edges:
  x,y=pts[k];a,b=pts[h];z=(x+a)/2;t=(y+b)/2
  s+=[f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="#333" stroke-width=".66"/>',f'<circle cx="{z}" cy="{t}" r="3.8" fill="white"/>',f'<text x="{z}" y="{t+1.5}">{h[-1]}</text>']
 for k,(x,y) in pts.items():
  if k in labels:s+=[f'<rect x="{x-7}" y="{y-5}" width="14" height="10" fill="#fff" stroke="#222" stroke-width=".55"/><text x="{x}" y="{y+1.8}">{labels[k]}</text>']
  else:s+=[f'<circle cx="{x}" cy="{y}" r="2.05" fill="#222"/>']
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 163 81" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="4.9" text-anchor="middle">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.3mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:88mm;margin:4mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):return re.sub(r'A4|[0-9]+(?: / [0-9]+)*|[A-D](?: [A-D])*',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{tree()}<p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
