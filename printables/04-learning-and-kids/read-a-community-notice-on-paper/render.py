from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#181818}
main{width:210mm;max-width:100%;padding:11mm 13mm;font:11pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
p,h1,h2,ol{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}
header{border-bottom:.35mm solid #333;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:10pt;margin-top:2mm}
section{margin-top:4mm;break-inside:avoid}.notice{border:.35mm solid #555;padding:3mm}.notice strong{font-size:10pt;font-weight:600}
.board{display:flex;align-items:center;justify-content:space-between;gap:3mm;padding-block:1.1mm}.board svg{width:14mm;height:13mm;min-width:14mm}.notice p+p{margin-top:1.2mm}
ol{padding-inline-start:6mm;margin-top:1mm}li+li{margin-top:1.4mm}.try li{border-bottom:.2mm solid #999;padding-bottom:2.2mm}
.key{border-top:.3mm dashed #555;padding-top:1.8mm}.recap{margin-top:3mm;border-inline-start:.45mm solid #555;padding-inline-start:2mm}
footer{margin-top:2.3mm;font-size:8pt}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] strong{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
book='<svg viewBox="0 0 50 45" aria-hidden="true"><path d="M25 12C18 7 11 7 4 9v25c7-2 14-2 21 3 7-5 14-5 21-3V9c-7-2-14-2-21 3Zm0 0v25m-16-20c4-1 7-1 11 1m-11 5c4-1 7-1 11 1m21-7c-4-1-7-1-11 1m11 5c-4-1-7-1-11 1" fill="none" stroke="#222" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert len(t['questions'])==len(t['answers'])==4
    trylist=''.join(f'<li>{escape(z)}</li>' for z in t['questions'])
    keylist=''.join(f'<li>{escape(z)}</li>' for z in t['answers'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    html=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section class="notice" aria-labelledby="notice-title"><strong>{t['sample']}</strong><div class="board"><h2 id="notice-title">{t['notice']}</h2>{book}</div>
<p>{t['bring']}</p><p>{t['room']}</p><p>{t['late']}</p></section>
<section class="try"><h2>{t['try']}</h2><ol>{trylist}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{keylist}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(html,encoding='utf-8')
