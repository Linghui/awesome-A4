from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;background:#fff;font:10.05pt/1.35 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.19}h2{font-size:11pt}header{border-bottom:.38mm solid #222;padding-bottom:2mm;margin-bottom:2.3mm}.small,footer{font-size:8.6pt}.rules section+section{margin-top:1.45mm}.cut{margin:2mm 0 .7mm}.tiles{display:grid;grid-template-columns:repeat(3,1fr);direction:ltr;border-inline-start:.23mm dashed #555;border-block-start:.23mm dashed #555}.card{height:27mm;border-inline-end:.23mm dashed #555;border-block-end:.23mm dashed #555;display:flex;align-items:center;justify-content:center;gap:3mm}.letter{font:bold 13pt "Noto Sans",sans-serif;border:.28mm solid #222;padding:.6mm 1.7mm;line-height:1.25}.value{font:bold 22pt "Noto Sans",sans-serif}.key{font-size:9pt;margin-top:1.1mm}footer{margin-top:1.6mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.47}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 cards=''.join(f'<div class="card" data-pile="{pile}" data-rank="{n}"><span class="letter">{pile}</span><span class="value">{n}</span></div>' for pile,ranks in [('T',range(1,7)),('A',range(1,4)),('B',range(1,4))] for n in ranks)
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header><div class="rules">{rules}</div><p class="cut">{e('cut')}</p><div class="tiles">{cards}</div><p class="key">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
