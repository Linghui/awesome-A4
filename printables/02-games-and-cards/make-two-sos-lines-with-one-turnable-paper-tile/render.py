from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
steps=((1,0),(0,1),(1,1),(1,-1))
def scores(g):
 n=0
 for x,y in g:
  for a,b in steps:n+=''.join(g.get((x+i*a,y+i*b),'.') for i in range(3))=='SOS'
 return n
ex={(1,0):'S',(0,1):'S',(2,1):'S',(1,2):'S'}
assert scores(ex)==0 and scores(ex|{(1,1):'O'})==2
def board(l,r):
 p=[f'<text x="43" y="7">{l}</text><text x="127" y="7">{r}</text>']
 for y in range(4):
  for x in range(4):
   a,b=11+16*x,11+16*y
   p.append(f'<rect x="{a}" y="{b}" width="16" height="16" fill="none" stroke="#333" stroke-width=".45"/>')
   a,b=79+24*x,19+12*y
   p.append(f'<rect x="{a}" y="{b}" width="24" height="12" fill="none" stroke="#555" stroke-width=".27"/><path d="M{a+12} {b}v12" stroke="#555" stroke-width=".32" stroke-dasharray="1 .8"/><text x="{a+6}" y="{b+7.6}">S</text><text x="{a+18}" y="{b+7.6}">O</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 179 77" direction="ltr"><g font-family="Noto Sans, Noto Sans CJK SC, Noto Sans Arabic, sans-serif" font-size="3.55" text-anchor="middle">'+''.join(p)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:11.7pt/1.39 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:3mm}header p,p+p{margin-top:1.5mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:79mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.49}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==9
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|S–O–S|[SO]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{board(escape(v[7]),escape(v[8]))}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
