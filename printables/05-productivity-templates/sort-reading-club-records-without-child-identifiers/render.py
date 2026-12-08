from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.48 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.18}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:5mm}header p,p+p{margin-top:3mm}section{display:grid;gap:3mm;margin:5mm 0}.card{border:.35mm solid #555;border-radius:2mm;padding:3mm;display:grid;grid-template-columns:10mm 1fr;align-items:start;min-height:16mm}.id{width:7mm;height:7mm;border:.25mm solid #555;border-radius:50%;display:grid;place-content:center;font-weight:bold;line-height:1}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:3mm}header p.small,footer{font-size:9.5pt}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.55}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==9
 def e(s):
  s=escape(s);return re.sub(r'A4|\b[ABCD]\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 cards=[]
 for k,s in zip('ABCD',v[3:7]):
  assert s.startswith(k+'. ')
  cards.append(f'<div class="card"><bdi class="id" dir="ltr">{k}</bdi><p>{e(s[3:])}</p></div>')
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(v[0])}</title><style>{css}</style><main><header><h1>{e(v[0])}</h1><p>{e(v[1])}</p><p class="small">{e(v[8])}</p></header><p>{e(v[2])}</p><section>{''.join(cards)}</section><p class="key">{e(v[7])}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''')
