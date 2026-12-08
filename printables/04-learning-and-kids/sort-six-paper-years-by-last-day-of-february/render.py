from pathlib import Path
from html import escape
from calendar import monthrange
import json,re
D=Path(__file__).resolve().parent
years=(2200,1996,2100,2028,2400,2023)
assert tuple(monthrange(y,2)[1] for y in years)==(28,29,28,29,29,28)
def diagram():
 s=[]
 for i,n in enumerate((28,29)):
  x=4+88*i;s.append(f'<rect x="{x}" y="3" width="81" height="35" fill="none" stroke="#333" stroke-width=".45"/><text x="{x+40.5}" y="13" font-size="6.2">{n}</text>')
 for i,y in enumerate(years):
  x=4+((i%3)*28)+(88 if i>=3 else 0)
  s.append(f'<rect x="{x}" y="46" width="24" height="14" fill="none" stroke="#444" stroke-width=".42" stroke-dasharray="1.1 .75"/><text x="{x+12}" y="55.6" font-size="5.15">{y}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 178 63" direction="ltr"><g font-family="Noto Sans,sans-serif" text-anchor="middle">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.44 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.25}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.6mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:68mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.52}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p>{diagram()}<p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
