from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def next_(a):return [v for pair in zip(a[:4],a[4:]) for v in pair]
origin=list(range(1,9));row1=next_(origin);row2=next_(row1);row3=next_(row2)
assert row1==[1,5,2,6,3,7,4,8] and row2==[1,3,5,7,2,4,6,8] and row3==origin
assert [row.index(2)+1 for row in (origin,row1,row2,row3)]==[2,3,5,2]
assert [card for i,card in enumerate(origin) if row1[i]==row2[i]==card]==[1,8]
def art(a,b):
 def row(title,nums):
  return '<p class="row-title">'+escape(title)+'</p><div class="row" dir="ltr">'+''.join(f'<span>{v}</span>' for v in nums)+'</div>'
 return '<section>'+row(a,origin)+row(b,row1)+'</section>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}section{margin:4mm 0 6mm}.row-title{font-weight:bold;margin:3mm 0 2mm}.row{display:grid;grid-template-columns:repeat(8,1fr);gap:1.2mm}.row span{border:.4mm solid #555;border-radius:2mm;display:grid;place-content:center;height:16mm;font-size:18pt}.row span:nth-child(4){margin-inline-end:3mm}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==9
 def e(i):
  s=escape(v[i]);return re.sub(r'[0-9]+(?:،\s*[0-9]+)+|A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art(v[7],v[8])}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
