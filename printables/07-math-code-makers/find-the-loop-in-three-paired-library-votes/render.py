from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
BALLOTS=("ABC","BCA","CAB")
def tally(a,b,rows): return sum(r.index(a)<r.index(b) for r in rows)
assert [tally(a,b,BALLOTS) for a,b in ("AB","BC","CA")]==[2,2,2]
assert [tally(a,b,("ABC","BCA","ACB")) for a,b in ("AB","AC")]==[2,2]
def art(heading):
 header='<tr><th scope="col">'+escape(heading)+'</th>'+''.join(f'<th scope="col"><bdi>{i}</bdi></th>' for i in (1,2,3))+'</tr>'
 body=''.join(f'<tr><th scope="row"><bdi>{i}</bdi></th>'+''.join(f'<td><bdi>{c}</bdi></td>' for c in row)+'</tr>' for i,row in enumerate(BALLOTS,1))
 return '<table><thead>'+header+'</thead><tbody>'+body+'</tbody></table>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.45 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.18}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}table{border-collapse:collapse;width:100%;margin:5mm 0;text-align:center}th,td{border:.35mm solid #555;font-size:17pt;height:14mm;padding:2mm}th{font-size:12pt}td{font-weight:bold}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.55}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==8
 def e(i):
  s=escape(v[i]);return re.sub(r'\b(?:A4|[ABC]|[0-9]+)\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art(v[7])}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
