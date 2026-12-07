from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
cards=[(a,b) for b in range(1,7) for a in ('circle','diamond')]
assert len(cards)==len(set(cards))==12
shape={'circle':'<circle cx="12" cy="12" r="8"/>','diamond':'<path d="M12 3L21 12L12 21L3 12Z"/>'}
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:10.1pt/1.37 "Noto Sans","Noto Sans CJK SC",sans-serif}main{padding:11.5mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.22}h2{font-size:11pt}header{border-bottom:.38mm solid #222;padding-bottom:2.1mm;margin-bottom:2.3mm}.print,footer{font-size:8.6pt}.rules section+section{margin-top:1.6mm}.cut{margin:3mm 0 .85mm}.deck{display:grid;grid-template-columns:repeat(3,1fr);direction:ltr;border-inline-start:.22mm dashed #555;border-block-start:.22mm dashed #555}.card{height:33mm;border-inline-end:.22mm dashed #555;border-block-end:.22mm dashed #555;display:flex;align-items:center;justify-content:center;gap:4mm}.card svg{width:12mm;height:12mm;stroke:#191919;stroke-width:1.5;fill:none}.value{font:bold 25pt/1 "Noto Sans",sans-serif}.symbol{font-size:8.2pt;margin-top:1.2mm;text-align:center}.word{min-width:8mm;text-align:center}footer{margin-top:1.6mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.52}'''
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 grid=''.join(f'<div class="card" data-suit="{a}" data-rank="{b}"><svg viewBox="0 0 24 24" aria-hidden="true">{shape[a]}</svg><div class="word"><p class="value">{b}</p><p class="symbol" dir="auto">{e(a)}</p></div></div>' for a,b in cards)
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 out=p/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('instructions')}</p></header><div class="rules">{rules}</div><p class="cut">{e('cut')}</p><div class="deck">{grid}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
