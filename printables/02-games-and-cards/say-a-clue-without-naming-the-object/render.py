from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:11pt/1.44 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,figure,ol{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}
header{padding-bottom:2.5mm;border-bottom:.35mm solid #333}.sub{font-size:11.6pt;margin-top:1mm}.print{font-size:9.9pt;margin-top:2mm}
section{margin-top:4.5mm;break-inside:avoid}.board{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2mm;margin-top:1.5mm}
figure{border:.27mm solid #333;border-radius:1mm;padding:2mm .8mm;text-align:center}
figure svg{display:block;width:24mm;height:24mm;margin:0 auto 1mm;max-width:100%}
figcaption{font-size:11pt;font-weight:650}.rules p{margin-top:1.4mm}
ol{padding-inline-start:6mm;margin-top:1mm}li+li{margin-top:2mm}
.examples{border:.27mm solid #666;padding:2.6mm}
.recap{border-inline-start:.42mm solid #555;padding-inline-start:2mm;margin-top:3.1mm}footer{font-size:8pt;margin-top:2.1mm}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] figcaption{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
# The cup's external loop is the decisive visual clue when combined with holding water.
icons={
    'cup':'<path d="M14 16h29v27c0 5-3 9-8 9H22c-5 0-8-4-8-9zM43 22h5c8 0 11 13 2 16l-7 2"/>',
    'bowl':'<path d="M8 25h48c-2 15-11 24-24 24S11 40 8 25zm0 0c5-8 43-8 48 0M24 49h16"/>',
    'sock':'<path d="M25 10h19v32c0 7-5 10-12 10H17c-7 0-8-9-3-13l11-7zm0 8h19M13 44c4-2 8-2 11 1l1 7"/>',
    'key':'<path d="M35 17a12 12 0 1 0-13 16l13 17h8v-7l7-1v-6l-13-16a12 12 0 0 0-2-3zm-14 9a4 4 0 1 0 0-8 4 4 0 0 0 0 8Z"/>',
}
def icon(s):
   return f'<svg data-object="{s}" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#222" stroke-width="2.6" fill="none" stroke-linejoin="round" stroke-linecap="round">{icons[s]}</g></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    figs=''.join(f'<figure>{icon(i)}<figcaption>{escape(z)}</figcaption></figure>' for i,z in zip(icons,t['objects']))
    ex=''.join(f'<li>{escape(z)}</li>' for z in t['examples'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['board']}</h2><div class="board">{figs}</div></section>
<section class="rules"><h2>{t['play']}</h2><p>{t['rule_one']}</p><p>{t['rule_two']}</p></section>
<section class="examples"><h2>{t['example_title']}</h2><ol>{ex}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
