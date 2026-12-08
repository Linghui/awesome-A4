from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
icons=(
 'M4 13l2-5 4-3 5 1 3 4-1 5-5 3-6-2zM7 11l3-2',
 'M12 3c-1 4-6 8-6 12a6 6 0 0 0 12 0c0-4-5-8-6-12z',
 'M8 9l7-1c3 3 0 7-4 10l-6 4 1-8zM12 8l0-5m2 4l4-4m-2 6l5-2',
 'M5 7c-4 2-3 7 0 8s7-2 5-6c-2-2-3 3-5 0zM15 12c-4 2-3 7 0 8s7-2 5-6c-2-2-3 3-5 0z',
 'M4 15c-1-5 3-10 8-10s9 4 8 9c-1 4-4 6-8 6s-7-1-8-5zM8 10h1m7 6h1m-5-2h1',
 'M3 10h18c-1 6-4 8-9 8s-8-2-9-8zM8 19h8M5 8c3-2 11-2 14 0')
assert len(icons)==6
def art(v):
 s=[]
 for j,p in enumerate(icons):
  x=3+(j%3)*58;y=3+(j//3)*43
  s.append(f'<rect x="{x}" y="{y}" width="54" height="39" fill="none" stroke="#555" stroke-width=".38" stroke-dasharray="1 .8"/><path transform="translate({x+15},{y+3})" d="{p}" fill="none" stroke="#222" stroke-width=".86" stroke-linejoin="round" stroke-linecap="round"/><text x="{x+27}" y="{y+33}" text-anchor="middle" font-size="4.8">{escape(v[j])}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 87" direction="ltr"><g font-family="Noto Sans,Noto Sans Arabic,Noto Sans CJK SC,sans-serif">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.4mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:91mm;margin:3mm 0;direction:ltr}.story{border-left:.7mm solid #666;padding-inline-start:3mm}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}html[lang=ar] .story{border-left:0;border-right:.7mm solid #666}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==12
 def e(i):return escape(v[i]).replace('A4','<bdi dir="ltr">A4</bdi>') if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p class="story">{e(3)}</p>{art(v[6:])}<p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
