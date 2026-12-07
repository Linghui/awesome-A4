#!/usr/bin/env python3
"""Run python render.py for HTML, or pass a Chromium path to regenerate PDFs too."""
from pathlib import Path
import html,json,subprocess,sys

# Original pictogram paths: glass with water; lavatory; bus and stop post;
# shelved books; bench with muted speaker; doorway with sloped, step-free approach.
ICONS=[
'<path d="M18 26h35l-5 33H23zM21 41q6-5 14 0 9 5 15 0M36 7q-9 10-9 13a9 9 0 0 0 18 0q0-3-9-13z"/>',
'<path d="M14 16h15v22H14zM17 22h3M14 38h43v4a15 15 0 0 1-14 15h-4v6H24l4-12a15 15 0 0 1-8-13M29 35h25q4 0 4 4H29"/>',
'<path d="M9 24h40q6 0 6 6v20H7V29q0-5 2-5zM7 39h48M27 24v15M11 45h6m28 0h6M64 26v34M60 60h8"/><circle cx="16" cy="51" r="5" fill="white"/><circle cx="46" cy="51" r="5" fill="white"/><circle cx="64" cy="21" r="5"/>',
'<path d="M10 57h52M14 51V19h11v32zm11 0V13h13v38zm14-29 10-4 12 30-10 4zM19 25v8m12-13v8m15-3 3 7"/>',
'<path d="M14 39h44v9H14zm4 9v9m36-9v9M18 32h36M21 32v7m30-7v7M27 17h6l7-5v15l-7-5h-6zM46 16l7 7m0-7-7 7"/>',
'<path d="M42 45V14h19v31M46 45V18l12 3v24m-7-11h1M8 58h12l19-13h26M27 43l9-6m-6-1h7v6"/>'
]
CSS='''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif;color:#181818}
html[dir=rtl] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}
main{margin:11mm 12mm 0}
h1{font-size:27pt;line-height:1.2; margin:0 0 3mm}
p{margin:0;font-size:11pt;line-height:1.38}
h1+p{font-weight:600}
.guide{margin:2mm 0 2mm}
.grid{display:grid;grid-template-columns:repeat(2,1fr);position:relative;margin-top:5mm;border:0.3mm dashed #858585}
.card{height:67mm;display:grid;grid-template-rows:39mm 1fr;padding:3mm 7mm;align-items:center;text-align:center;break-inside:avoid}
.card:nth-child(odd){border-inline-end:0.3mm dashed #858585}
.card:nth-child(-n+4){border-bottom:0.3mm dashed #858585}
svg{width:37mm;height:37mm;justify-self:center;stroke:#202020}
.card p{font-size:13pt;line-height:1.35;font-weight:600}
footer{margin-top:4mm;border-top:0.2mm solid #aaa;padding-top:2mm;display:flex;gap:6mm;justify-content:space-between;align-items:start}
footer p{font-size:9pt}
strong{font-size:9pt;white-space:nowrap}
'''
def page(lang,s):
    esc=html.escape
    cards=''.join(f'<div class="card"><svg aria-hidden="true" viewBox="0 0 72 72" stroke-width="2.45" fill="none" stroke-linecap="round" stroke-linejoin="round">{icon}</svg><p>{esc(label)}</p></div>' for icon,label in zip(ICONS,s['prompts'],strict=True))
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{esc(s['title'])}</title><style>{CSS}</style><body><main><h1>{esc(s['title'])}</h1><p>{esc(s['summary'])}</p><p class="guide">{esc(s['use'])}</p><p>{esc(s['instructions'])}</p><section class="grid">{cards}</section><footer><p>{esc(s['limit'])}</p><strong dir="ltr">AwesomeA4 · CC0</strong></footer></main></body></html>"""

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    for translation in sorted((root/'translations').glob('*.json')):
        out=root/'editions'/translation.stem
        out.mkdir(parents=True,exist_ok=True)
        src=out/'source.html'
        src.write_text(page(translation.stem,json.loads(translation.read_text(encoding='utf-8'))),encoding='utf-8')
        if len(sys.argv)>1:
            subprocess.run([Path(sys.argv[1]).resolve(),'--no-sandbox','--disable-gpu',
                '--no-pdf-header-footer',f'--print-to-pdf={out / "printable.pdf"}',src.as_uri()],check=True)
