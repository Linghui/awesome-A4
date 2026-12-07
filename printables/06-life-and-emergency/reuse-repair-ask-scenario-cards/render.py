from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:white;color:#151515}
main{width:210mm;padding:11mm 13mm;font:10.2pt/1.32 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.12}h2{font-size:11pt}
header{border-bottom:.3mm solid #444;margin-bottom:3mm;padding-bottom:2.5mm}header p{margin-top:1mm}
.options{font-weight:bold;margin-top:1.5mm}
.example{border:.22mm solid #555;padding:2mm;margin:2.5mm 0}.example p{margin-top:.5mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-top:3mm}
.card{border:.25mm dashed #575757;padding:2.5mm;min-height:47mm;display:flex;flex-direction:column}
.card p{margin-top:1mm}.card .answer{margin-top:auto;padding-top:2mm}
.write{display:block;border-bottom:.25mm solid #666;min-height:6.5mm}
footer{font-size:8pt;margin-top:3mm}bdi{unicode-bidi:isolate}
"""
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 cards=''.join(f'<article class="card"><h2><bdi>{i+1}</bdi> · {t[f"t{i}"]}</h2><p>{t[f"p{i}"]}</p><p class="answer">{t["choose"]}:　<bdi>1　2　3</bdi></p><p>{t["because"]}:<span class="write"></span><span class="write"></span></p></article>' for i in range(6))
 out=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style>
<main><header><h1>{t['title']}</h1><p>{t['summary']}</p><p>{t['instructions']}</p></header>
<section><h2>{t['heading']}</h2><p>{t['directions']}</p><p class="options">{t['options']}</p></section>
<section class="example"><h2>{t['worked']}</h2><p>{t['example']}</p></section><section class="grid">{cards}</section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
 dst=root/'editions'/l/'source.html';dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(out)
