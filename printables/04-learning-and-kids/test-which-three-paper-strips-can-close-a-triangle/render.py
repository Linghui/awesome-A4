from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
assert [a+b-c for a,b,c in ((3,5,7),(2,4,6),(2,3,6))]==[1,0,-1]
def strips():
 svg=[]
 for i,n in enumerate(range(2,8)):
  x=3+(i%2)*87;y=3+(i//2)*25; end=x+5+10*n;cy=y+8
  svg.append(f'<rect x="{x}" y="{y}" width="{10*n+10}" height="16" fill="none" stroke="#444" stroke-width=".36" stroke-dasharray="1.4 1"/><path d="M{x+5} {cy}H{end}" stroke="#555" stroke-width=".42"/><circle cx="{x+5}" cy="{cy}" r="1.35"/><circle cx="{end}" cy="{cy}" r="1.35"/><text x="{(x+5+end)/2}" y="{cy-1.3}">{n}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 72" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="5.1" text-anchor="middle">'+''.join(svg)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.26}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:77mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[0-9]+(?:(?:، | [+=] | &lt; | &gt; )[0-9]+)*',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{strips()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
