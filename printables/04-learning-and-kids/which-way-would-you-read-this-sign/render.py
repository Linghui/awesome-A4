from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#161616}
main{width:210mm;max-width:100%;padding:11mm 13mm;font:10.7pt/1.45 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,h3,p,ol{margin:0}h1{font-size:24pt;line-height:1.18}h2{font-size:13pt}h3{font-size:10.5pt;line-height:1.37}
header{padding-bottom:2.6mm;border-bottom:.35mm solid #333}.sub{font-size:11.4pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.8mm}
section{margin-top:4.7mm;break-inside:avoid}.cases{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2.4mm}
.case{border:.3mm solid #444;padding:2mm;display:flex;flex-direction:column}.case h3{min-height:14mm}
.case svg{display:block;width:32mm;height:27mm;max-width:100%;margin:1mm auto 3mm}.label{margin-top:auto;min-height:14mm;padding:1.5mm;border-top:.42mm solid #333;font-size:10.4pt}.label.empty{border-top:.22mm dashed #777;font-size:9.7pt;font-style:italic}
ol{margin-top:1.2mm;padding-inline-start:6mm}li+li{margin-top:1.6mm}.key{border-top:.33mm dashed #555;padding-top:1.9mm}
.recap{margin-top:3.4mm;border-inline-start:.45mm solid #555;padding-inline-start:2mm}footer{margin-top:2.6mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] h3{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
# Same artwork in every context. There is deliberately no motion arrow,
# hand, direction marker, caption, or glyph inside the icon.
tray='<svg viewBox="0 0 80 61" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 32h54l-4 19H17zm-3 0h60M26 31V8h27v23M32 15h14m-14 6h14m-14 6h14"/></g></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    case=''.join(f'<article class="case"><h3>{escape(t["context_"+i])}</h3>{tray}<p class="label{" empty" if i=="c" else ""}">{escape(t["label_"+i])}</p></article>' for i in 'abc')
    task=''.join(f'<li>{escape(z)}</li>' for z in t['tasks'])
    ans=''.join(f'<li>{escape(z)}</li>' for z in t['answers'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section class="cases">{case}</section>
<section><h2>{t['try']}</h2><ol>{task}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{ans}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
