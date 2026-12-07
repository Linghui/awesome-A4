from html import escape as e
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#181818}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:14pt}
header{border-bottom:.35mm solid #222;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:9.75pt;margin-top:2.5mm}
section{margin-top:5mm;break-inside:avoid}section h2{margin-bottom:1.3mm}
.grid{display:grid;grid-template-columns:1fr 1fr;border-top:.25mm solid #555;border-inline-start:.25mm solid #555}
.cell{min-height:22mm;border-bottom:.25mm solid #555;border-inline-end:.25mm solid #555;padding:2.5mm;font-size:10.25pt}
.lines{margin-top:1.5mm}.line{height:7.5mm;border-bottom:.2mm solid #888}
.example{border:.25mm solid #777;padding:2.8mm;font-size:10.25pt}.example h2{font-size:12pt}
footer{margin-top:4mm;font-size:8pt}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem
    t=json.loads(f.read_text())
    g=''.join(f'<div class="cell">{e(z)}</div>' for z in t['prompts'])
    t={k:e(v) for k,v in t.items() if isinstance(v,str)}
    lines='<div class="line"></div>'*6
    lang='pt-BR' if l=='pt' else l
    s=f"""<!doctype html><html lang="{lang}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p></header><p class="print">{t['instructions']}</p>
<section><h2>{t['plan']}</h2><div class="grid">{g}</div></section>
<section><h2>{t['write']}</h2><p>{t['guidance']}</p><div class="lines" aria-hidden="true">{lines}</div></section>
<section class="example"><h2>{t['example']}</h2><p>{t['worked']}</p></section>
<section><h2>{t['check']}</h2><p>{t['checklist']}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l
    out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(s,encoding='utf-8')
