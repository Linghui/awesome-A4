from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
icons=[
'<path d="M5 6h6a2 2 0 1 1 4 0h6v5a2 2 0 1 0 0 4v6h-6a2 2 0 1 0-4 0H5v-6a2 2 0 1 0 0-4z"/>',
'<rect x="4" y="5" width="19" height="4" rx="1"/><rect x="2" y="11" width="19" height="4" rx="1"/><rect x="4" y="17" width="19" height="4" rx="1"/>',
'<circle cx="13" cy="13" r="10"/><path d="M9.7 10.3a3.3 3.3 0 1 1 5.5 2.5c-1.3 1.1-2.2 1.6-2.2 3.2m0 3h.1"/>',
]
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.22}header{border-bottom:.34mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:2.2mm}.small,footer{font-size:9.5pt}.panels{display:grid;gap:3mm;margin:6mm 0}.card{border:.35mm solid #333;border-radius:2mm;min-height:27mm;display:grid;grid-template-columns:18mm 1fr;align-items:center;gap:4mm;padding:3mm 4mm;break-inside:avoid}.card svg{width:14mm;height:14mm}.reply{border-top:.35mm dashed #333;border-bottom:.35mm dashed #333;padding:3mm 0;margin:3mm 0;font-weight:600}.reply span{display:inline-block;margin:.8mm 2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==9 and len(v[7].split(' · '))==3
 a=[escape(t) for t in v]
 panels=''.join(f'<section class="card"><svg viewBox="0 0 26 26" aria-hidden="true" fill="none" stroke="#222" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">{ico}</svg><p>{s}</p></section>' for ico,s in zip(icons,a[4:7]))
 reply=' / '.join(f'<span>{t}</span>' for t in a[7].split(' · '))
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{a[0]}</title><style>{css}</style><main><header><h1>{a[0]}</h1><p>{a[1]}</p><p class="small">{a[2].replace('A4','<bdi>A4</bdi>')}</p></header><p>{a[3]}</p><div class="panels">{panels}</div><p class="reply">{reply}</p><p>{a[8]}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
