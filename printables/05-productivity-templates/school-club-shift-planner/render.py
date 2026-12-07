from html import escape as e
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#141414}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11.5pt/1.4 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:25pt;line-height:1.16}h2{font-size:14pt}
header{border-bottom:.35mm solid #222;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1.5mm}.print{font-size:10pt;margin-top:2.5mm}
section{margin-top:5mm;break-inside:avoid}section h2{margin-bottom:1mm}
table{width:100%;table-layout:fixed;border-collapse:collapse;margin-top:3mm}col.role{width:24%}col.round{width:17%}
th,td{border:.25mm solid #555;text-align:start;padding:2.5mm}thead th{font-size:10.25pt}tbody th,tbody td{height:28mm}tbody th{font-weight:500}
.example{border:.25mm solid #888;padding:2.5mm;font-size:10.25pt}.example h2{font-size:11.5pt}.example p+p{margin-top:1mm}
footer{margin-top:3mm;font-size:8pt}[lang=zh] h1,[lang=zh] h2{font-weight:500}
[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
for file in sorted((root/'translations').glob('*.json')):
    l=file.stem;t=json.loads(file.read_text())
    cols=''.join(f'<th scope="col">{e(k)}</th>' for k in t['columns'])
    rows=''.join(f'<tr><th scope="row">{e(k)}</th><td></td><td></td><td></td></tr>' for k in t['rows'])
    worked=''.join(f'<p>{e(x)}</p>' for x in t['worked'])
    t={k:e(v) for k,v in t.items() if isinstance(v,str)}
    s=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p></header><p class="print">{t['instructions']}</p>
<section><h2 id="plan">{t['plan']}</h2><p>{t['how']}</p><table aria-labelledby="plan"><colgroup><col class="role"><col class="round" span="2"><col></colgroup><thead><tr>{cols}</tr></thead><tbody>{rows}</tbody></table></section>
<section><h2>{t['handoff']}</h2><p>{t['note']}</p></section><section class="example"><h2>{t['example']}</h2>{worked}</section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(s,encoding='utf-8')
