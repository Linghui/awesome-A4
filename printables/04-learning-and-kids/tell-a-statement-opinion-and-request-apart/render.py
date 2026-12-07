from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:10.6pt/1.44 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:23pt;line-height:1.2}h2{font-size:13pt}
header{padding-bottom:2.5mm;border-bottom:.34mm solid #333}.sub{font-size:11.6pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.9mm}
section{margin-top:4.3mm;break-inside:avoid}
.scene{display:grid;grid-template-columns:70mm minmax(0,1fr);align-items:center;gap:2.8mm;margin-top:1mm}
.scene svg{display:block;width:70mm;height:43mm}
.speech{list-style:none;margin:0;padding:0}.speech li{display:flex;gap:1.5mm;align-items:baseline;border:.25mm solid #555;padding:1.25mm}.speech b{border:.25mm solid #444;min-inline-size:3.8mm;text-align:center;font-weight:650}
ol{padding-inline-start:6mm;margin-top:1mm}li+li{margin-top:1.2mm}.key{border-top:.3mm dashed #555;padding-top:1.7mm}.key p{margin-top:.95mm}
.counter{border-inline-start:.4mm solid #555;padding-inline-start:2mm}footer{margin-top:2.1mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def brush(x,angle,width):
   return f'<g data-object="brush" transform="translate({x},44) rotate({angle})"><path d="M-1 27V-3H1v30z M-{width} -3H{width}v-12c0-4-2-8-{width}-10-{width} 2-{width} 6-{width} 10z"/></g>'
def sheet(x,y):
   return f'<rect data-object="blank-sheet" x="{x}" y="{y}" width="41" height="30" rx="1.1"/>'
def picture():
   brushes=''.join(brush(*z) for z in [(27,-12,5),(53,2,8),(77,14,5)])
   sheets=''.join(sheet(*z) for z in [(98,18),(143,57)])
   return f'<svg viewBox="0 0 196 116" aria-hidden="true"><g stroke="#222" fill="none" stroke-linejoin="round" stroke-width="1.9"><rect x="3" y="3" width="190" height="105" rx="3"/>{brushes}{sheets}</g></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    rows=''.join(f'<li><b>{escape(i)}</b><span>{escape(z)}</span></li>' for i,z in zip(t['markers'],t['sentences']))
    defs=''.join(f'<li>{escape(z)}</li>' for z in t['definitions'])
    tasks=''.join(f'<li>{escape(z)}</li>' for z in t['tasks'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['scene']}</h2><div class="scene">{picture()}<ul class="speech">{rows}</ul></div></section>
<section><h2>{t['define']}</h2><ol>{defs}</ol></section>
<section><h2>{t['try']}</h2><ol>{tasks}</ol></section>
<section class="key"><h2>{t['key']}</h2><p>{t['answer']}</p><p class="counter">{t['counter']}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
