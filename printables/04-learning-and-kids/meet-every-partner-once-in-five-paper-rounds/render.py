from itertools import combinations
from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
line=list('ABCDEF')
rounds=[]
for i in range(5):
 rounds.append(list(zip(line[:3],line[3:][::-1])))
 line=[line[0],line[-1],*line[1:-1]]
assert rounds[0]==[('A','F'),('B','E'),('C','D')]
pairs=[tuple(sorted(ab)) for row in rounds for ab in row]
assert sorted(pairs)==list(combinations('ABCDEF',2))
assert all(sorted(a for ab in row for a in ab)==list('ABCDEF') for row in rounds)
assert sorted(a for row in rounds for ab in row if 'F' in ab for a in ab if a!='F')==list("ABCDE")
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#1e1e1e;font:12pt/1.40 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.20}header{padding-bottom:3mm;border-bottom:.35mm solid #444;margin-bottom:4mm}header p,p+p{margin-top:2.4mm}.small,footer{font-size:9.4pt}table{border-collapse:collapse;width:100%;margin:5mm 0;font-size:15pt;table-layout:fixed}th,td{text-align:center;border:.30mm solid #444;padding:2.5mm 1mm}th{width:22%;font-size:11pt}td bdi{letter-spacing:.04em}.key{border-top:.3mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] th{font-weight:400}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text()); assert len(v)==9
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[A-F]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 table=''.join(f'<tr><th scope="row">{e(7)} <bdi>{i}</bdi></th>'+''.join(f'<td><bdi dir="ltr">{a} + {b}</bdi></td>' for a,b in row)+'</tr>' for i,row in enumerate(rounds,1))
 o=p/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(8)}</p></header><p>{e(2)}</p><table>{table}</table><p>{e(3)}</p><p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
