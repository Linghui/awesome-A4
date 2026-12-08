from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def diagram():
 def panel(x,a):
  box=f'<rect x="{x}" y="12" width="55" height="55" fill="none" stroke="#333" stroke-width=".55"/><circle cx="{x+5}" cy="17" r="1.65"/><text x="{x+27.5}" y="8">{a}</text>'
  if a=='A':
   dot=f'<circle cx="{x+27.5}" cy="66.4" r="1.35"/><path d="M{x+27.5} 64V28m-3 3l3-3 3 3" fill="none" stroke="#111" stroke-width=".62" stroke-dasharray="2 1"/>'
  else:
   dot=f'<circle cx="{x+.6}" cy="39.5" r="1.35"/><path d="M{x+3} 39.5h36m-3-3l3 3-3 3" fill="none" stroke="#111" stroke-width=".62" stroke-dasharray="2 1"/>'
  return box+dot
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 70" direction="ltr" preserveAspectRatio="xMidYMid meet"><g font-family="Noto Sans,sans-serif" font-size="5" text-anchor="middle">'+panel(21,'A')+panel(100,'B')+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:22pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.4mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:74mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{diagram()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
