from pathlib import Path
from html import escape
from itertools import permutations
import json,re
D=Path(__file__).resolve().parent
labels=("circle","triangle","square")
valid=[p for p in permutations(labels) if all(a!=b for a,b in zip(p,labels))]
assert len(valid)==2
assert [p for p in valid if p[1]=="square"]==[("triangle","square","circle")]
assert [p for p in valid if p[1]=="circle"]==[("square","circle","triangle")]
def art():
 imgs=('<circle cx="23" cy="35" r="6"/>','<path d="M23 28l7 12H16Z"/>','<rect x="17" y="29" width="12" height="12"/>')
 frame='<path d="M3 16H43V53H3Z M3 21H43 M11 16L14 8H33L37 16" stroke-width="1.15"/>'
 group=''.join(f'<g transform="translate({7+i*61},0)">{frame}{s}</g>' for i,s in enumerate(imgs))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 182 60" direction="ltr" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="1.6">'+group+'</g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:65mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 clues=re.split(r"\s*(?=(?:Clue|线索|Pista|Indice|Dokezo|القرينة) (?:<bdi dir=\"ltr\">)?2)",e(4),maxsplit=1)
 assert len(clues)==2,(l,clues)
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p>{clues[0]}</p><p>{clues[1]}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
