from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
W,M=210,12
f=M+(W-2*M)*.6
assert 0 < 2*f-W < f < W and W-f < f and 3*4==12
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}header,p,h1{margin:0}h1{font-size:24pt;line-height:1.24}header{margin-bottom:4mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.5pt}.sheet{border:.38mm solid #333;margin-top:5mm;position:relative;break-inside:avoid}.sheet::after{content:"";position:absolute;inset-block:-1.8mm;inset-inline-start:60%;border-inline-start:.42mm dashed #222}.row{display:grid;grid-template-columns:60% 40%;min-height:17mm;border-top:.27mm solid #808080}.row:first-child{min-height:10mm;border-top:none;font-weight:700}.row:nth-child(2){min-height:12mm}.row>*{padding:2mm 4mm;align-self:center}.row:nth-child(n+3)>:first-child{align-self:start;font-size:9pt;color:#333}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=[escape(t) for t in json.loads(f.read_text())];assert len(v)==8
 rows=''.join(f'<div class="row"><div><bdi>{j}</bdi></div><div></div></div>' for j in range(1,7))
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{v[0]}</title><style>{css}</style><main><header><h1>{v[0]}</h1><p>{v[1]}</p><p class="small">{v[2].replace('A4','<bdi>A4</bdi>')}</p></header><p>{v[3]}</p><p>{v[4]}</p><p>{v[7]}</p><section class="sheet"><div class="row"><div>{v[5]}</div><div>{v[6]}</div></div><div class="row"><div><bdi dir="ltr">3 × 4 = ?</bdi></div><div><bdi dir="ltr">12</bdi></div></div>{rows}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
