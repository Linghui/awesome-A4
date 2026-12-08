from pathlib import Path
from collections import Counter
from html import escape
import json,re
D=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.48 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:5mm}header p,p+p{margin-top:3mm}.boxes{display:grid;grid-template-columns:repeat(2,1fr);gap:4mm;margin:6mm 0}.box{min-height:24mm;border:.4mm solid #444;display:flex;align-items:center;padding:3mm;gap:5mm;border-radius:2mm}.badge{border:.25mm solid #555;border-radius:50%;width:8mm;height:8mm;display:grid;place-content:center;font-size:12pt;flex:none}.word{font-size:22pt;font-weight:bold;line-height:1.3}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:2mm}header p.small,footer{font-size:9.5pt}footer{margin-top:5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.55}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==8
 title,sub,how,example,check,words,beats,guide=v
 assert len(words)==len(set(words))==len(beats)==6 and sorted(Counter(beats).values())==[2,2,2]
 assert beats[0]==beats[5] and beats[1]==beats[3] and beats[2]==beats[4]
 def e(s):
  s=escape(s)
  return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 boxes=''.join(f'<div class="box"><span class="badge"><bdi>{i}</bdi></span><span class="word">{e(w)}</span></div>' for i,w in enumerate(words,1))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(title)}</title><style>{css}</style><main><header><h1>{e(title)}</h1><p>{e(sub)}</p><p class="small">{e(guide)}</p></header><p>{e(how)}</p><p>{e(example)}</p><div class="boxes">{boxes}</div><p class="key">{e(check)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''')
