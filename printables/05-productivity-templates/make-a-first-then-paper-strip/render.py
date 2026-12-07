from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:11.5pt/1.4 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.3}h2{font-size:13pt}header{border-block-end:.4mm solid #333;padding-bottom:2.4mm;margin-bottom:3.5mm}.print{font-size:9pt}.plan{margin:4mm 0}.panel{border:.5mm solid #333;height:54mm;border-radius:1.5mm}.panel h2{padding:1.7mm 3mm;border-block-end:.3mm solid #777;font-size:17pt}.down{text-align:center;height:9mm;display:flex;justify-content:center;align-items:center}.down svg{width:7mm;height:7mm}.sample{border:.28mm dashed #777;padding:2.1mm 3mm;margin:3mm 0}.example{display:grid;grid-template-columns:1fr 1fr;gap:3.3mm;margin-top:1.4mm}.example p{display:flex;align-items:center;gap:2.5mm;font-size:10pt}.example svg{width:11mm;height:11mm;flex-shrink:0}footer{font-size:8.5pt;margin-top:2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
cup='<path d="M7 18h21l-2 14H9Z M12 18L8 5l2-1 5 14 M17 18L18 3h2l-1 15 M23 18l4-12 2 1-4 11"/>'
book='<path d="M18 9C14 6 8 5 3 7v18c5-2 11-1 15 2 4-3 10-4 15-2V7c-5-2-11-1-15 2v18m-11-15c2-1 5-1 7 1m8 0c2-2 5-2 7-1"/>'
arrow='<path d="M18 5v25m-9-9 9 9 9-9"/>'
def icon(s):
 return f'<svg viewBox="0 0 36 36" fill="none" stroke="#333" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s}</svg>'
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text());e=lambda k:escape(d[k])
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{e('instructions')}</bdi></p></header><section><h2>{e('makehead')}</h2><p>{e('make')}</p></section><div class="plan"><section class="panel"><h2>{e('first')}</h2></section><div class="down">{icon(arrow)}</div><section class="panel"><h2>{e('then')}</h2></section></div><section class="sample"><h2>{e('examplehead')}</h2><div class="example"><p>{icon(cup)}<span><strong>{e('first')}</strong> · {e('eg1')}</span></p><p>{icon(book)}<span><strong>{e('then')}</strong> · {e('eg2')}</span></p></div></section><section><h2>{e('usehead')}</h2><p>{e('use')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
