from html import escape as e
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#161616}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11.5pt/1.4 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:25pt;line-height:1.15}header{border-bottom:.35mm solid #222;padding-bottom:2mm}
.sub{font-size:12pt;margin-top:1mm}.print{font-size:9.5pt;margin-top:2mm}.rules p{margin-top:1.4mm}
.example{margin-block:3mm 4mm;padding:2.5mm;border:.25mm solid #777;font-size:10pt}.example h2{font-size:10.75pt}
.deck{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-block-start:.3mm dashed #777;border-inline-start:.3mm dashed #777}
.card{min-height:36mm;break-inside:avoid;border-block-end:.3mm dashed #777;border-inline-end:.3mm dashed #777;padding:2.5mm 3.5mm 3mm;display:grid;grid-template-rows:auto 1fr}
.label{font-size:9pt;color:#454545;justify-self:start;border-bottom:.22mm solid #777}
.prompt{font-size:15pt;line-height:1.27;text-align:center;align-self:center;overflow-wrap:anywhere}
footer{padding-top:2mm;font-size:8pt} [lang=zh] h1,[lang=zh] h2{font-weight:500}
[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
for file in sorted((root/'translations').glob('*.json')):
    l=file.stem;t=json.loads(file.read_text())
    cards=''.join(f'<div class="card"><span class="label">{e(label)}</span><span class="prompt">{e(prompt)}</span></div>' for label,row in zip(t['labels'],t['cards']) for prompt in row)
    rules=''.join(f'<p>{e(line)}</p>' for line in t['rules'])
    html=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(t['title'])}</title><style>{css}</style></head>
<body><main><header><h1>{e(t['title'])}</h1><p class="sub">{e(t['summary'])}</p></header>
<p class="print">{e(t['instructions'])}</p><section class="rules">{rules}</section>
<section class="example"><h2>{e(t['example'])}</h2><p>{e(t['worked'])}</p></section><div class="deck">{cards}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(html,encoding='utf-8')
