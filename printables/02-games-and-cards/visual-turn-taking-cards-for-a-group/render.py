from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:25pt;line-height:1.22}h2{font-size:13pt}
header{border-bottom:.35mm solid #333;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:10pt;margin-top:2mm}
section{margin-top:4.5mm;break-inside:avoid}.how p+p{margin-top:1.7mm}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
.card{border:.45mm solid #333;border-radius:2.2mm;min-height:47mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:2mm;font-size:10.5pt}
svg{width:16mm;height:16mm;margin-bottom:1mm}.card h2{font-size:15pt}.example{border:.25mm solid #666;padding:2.5mm}
.note{margin-top:3mm;font-size:10pt}.footer{font-size:8pt;margin-top:2mm}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def icon(i,rtl):
    bubble='<path d="M8 9h32v22H24l-8 8v-8H8z"/>'
    shapes=(
     '<circle cx="24" cy="24" r="15"/><path d="m16 24 6 6 11-13"/>',
     bubble+'<circle cx="16" cy="20" r="1.15"/><circle cx="24" cy="20" r="1.15"/><circle cx="32" cy="20" r="1.15"/>',
     '<path d="m13 14 9 10-9 10m12-20 9 10-9 10"/>' if not rtl else '<path d="m35 14-9 10 9 10m-12-20-9 10 9 10"/>',
     bubble+'<path d="M24 15v10m-5-5h10m-8.5-3.5 7 7m0-7-7 7"/>',
    )
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="#171717" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'+shapes[i]+'</g></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text());rtl=l=='ar'
    cards=''.join(f'<div class="card">{icon(i,rtl)}<h2>{escape(n)}</h2><p>{escape(d)}</p></div>' for i,(n,d) in enumerate(zip(t['choices'],t['descriptions'])))
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if rtl else 'ltr'
    s=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section class="how"><h2>{t['how']}</h2><p>{t['rules']}</p><p>{t['follow']}</p></section>
<section class="cards">{cards}</section>
<section class="example"><h2>{t['example_title']}</h2><p>{t['example']}</p></section>
<p class="note">{t['note']}</p><p class="footer"><bdi>AwesomeA4 · CC0 1.0</bdi></p></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(s,encoding='utf-8')
