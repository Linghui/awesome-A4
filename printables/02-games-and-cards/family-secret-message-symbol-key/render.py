from html import escape as e
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#141414}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11.5pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:25pt;line-height:1.2}h2{font-size:14pt}
header{border-bottom:.35mm solid #222;padding-bottom:2.8mm}.details{font-size:10pt;margin-block:1mm}.sub{font-size:12pt}.print{font-size:10pt;margin-top:2mm}.rules p{margin-top:1.35mm}
section.task{margin-top:6mm;break-inside:avoid}.task h2{margin-bottom:2mm}.key{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-block-start:.25mm solid #888;border-inline-start:.25mm solid #888}.key>div{min-height:22mm;border-block-end:.25mm solid #888;border-inline-end:.25mm solid #888;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.5mm;padding:1.2mm}
svg{width:10mm;height:10mm;display:block}.arrow{width:24mm;height:5mm;margin-block:0 1.5mm}[dir=rtl] .arrow{transform:scaleX(-1)}
.row{display:flex;gap:2mm}.tile{border:.3mm solid #333;display:grid;place-items:center;width:20mm;height:18mm;border-radius:1.4mm}
.line{border-bottom:.3mm dashed #888;height:9mm}.check{margin-top:7mm;transform:rotate(180deg);border:.25mm solid #aaa;padding:2mm;text-align:center;font-size:10pt}.check h2{font-size:10.5pt}
footer{margin-top:3mm;font-size:8pt} [lang=zh] h1,[lang=zh] h2{font-weight:500}
[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
shapes=['<circle cx="12" cy="12" r="8"/>','<rect x="4" y="4" width="16" height="16"/>','<path d="M12 3 22 20H2Z"/>','<path d="m12 2 10 10-10 10L2 12Z"/>','<path d="M12 4v16M4 12h16"/>','<path d="M2 14q5-10 10 0t10 0"/>','<path d="M12 20C2 15 2 7 7 6q3 0 5 3 2-3 5-3c5 1 5 9-5 14Z"/>','<path d="m6 6 12 12M18 6 6 18"/>']
ids=['circle','square','triangle','diamond','plus','wave','heart','cross']
def shape(i):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" data-shape="{ids[i]}" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{shapes[i]}</svg>'
for file in sorted((root/'translations').glob('*.json')):
    l=file.stem;t=json.loads(file.read_text()); H=list(map(e,t['headings']))
    for codes,expected in ((t['example'],t['answer']),(t['replay'],t['replay_answer'])):
        assert (' ' if l!='zh' else '').join(t['key'][i] for i in codes)+('。' if l=='zh' else '.')==expected
    key=''.join(f'<div>{shape(i)}<span>{e(word)}</span></div>' for i,word in enumerate(t['key']))
    rules=''.join(f'<p>{e(line)}</p>' for line in t['rules'])
    row=''.join(f'<div class="tile">{shape(i)}</div>' for i in t['example'])
    blank='<div class="tile"></div>'*8
    arrow='<svg viewBox="0 0 80 16" class="arrow" aria-hidden="true"><path d="M3 8h70m-7-5 8 5-8 5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
    s=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(t['title'])}</title><style>{css}</style></head>
<body><main><header><h1>{e(t['title'])}</h1><p class="details">{e(t['details'])}</p><p class="sub">{e(t['summary'])}</p></header>
<p class="print">{e(t['instructions'])}</p><div class="rules">{rules}</div>
<section class="task"><h2>{H[0]}</h2><div class="key">{key}</div></section>
<section class="task"><h2>{H[1]}</h2>{arrow}<div class="row">{row}</div><div class="line" aria-hidden="true"></div></section>
<section class="task"><h2>{H[2]}</h2>{arrow}<div class="row">{blank}</div><div class="line" aria-hidden="true"></div></section>
<section class="check"><h2>{H[3]}</h2><p>{e(t['answer'])}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(s,encoding='utf-8')
