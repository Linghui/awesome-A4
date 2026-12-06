"""Render the original Hidden Islands printable; requires only Python stdlib."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
STYLE = """@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;color:#000;background:#fff}
body{font-family:"Noto Sans CJK SC","Noto Sans","DejaVu Sans",sans-serif}
main{width:210mm;height:296mm;padding:9mm 10mm;overflow:hidden;position:relative}
.card{height:139.5mm;position:relative;padding:2mm 1mm}
.series{font-weight:700;letter-spacing:.08em;font-size:8pt}
h1{font-size:26pt;line-height:1.09;margin:1mm 0}
p{margin:0}.lead{font-size:10pt;line-height:1.3}
.boards{display:flex;justify-content:space-between;margin-top:3mm}
figure{margin:0;width:88mm}
figcaption{font-size:11pt;font-weight:700;margin:0 0 .3mm 9mm}
svg{display:block;width:86mm;height:69mm}
.rules{margin:2mm 0 0;padding-left:5mm;font-size:8.6pt;line-height:1.26}
.rules li{padding-left:1mm;margin:0 0 .7mm}
.legend{position:absolute;right:1mm;top:5mm;font-size:8.5pt;white-space:nowrap}
.cut{position:absolute;left:10mm;right:10mm;top:148.5mm;border-top:.25mm dashed #555;text-align:center}
.cut span{display:inline-block;position:relative;top:-2.7mm;padding:0 3mm;background:white;font-size:7pt}
.second{padding-top:5.5mm}
"""
def grid():
    # 8 × 8, cells are 8 mm wide and 7.4 mm high in the printed sheet.
    lines = ['M7 5H71V64.2H7Z']
    lines += [f'M{7+8*i} 5V64.2' for i in range(1,9-1)]
    lines += [f'M7 {5+7.4*i:.1f}H71' for i in range(1,9-1)]
    letters = ''.join(f'<text x="{11+8*i}" y="3.7">{c}</text>' for i,c in enumerate('ABCDEFGH'))
    numbers = ''.join(f'<text x="4" y="{9.8+7.4*i:.1f}">{i+1}</text>' for i in range(8))
    return f'<svg viewBox="0 0 78 66" preserveAspectRatio="xMinYMin meet" aria-hidden="true"><path d="{" ".join(lines)}" stroke="#202020" stroke-width=".24" fill="none"/><g fill="#000" font-size="3.15" text-anchor="middle">{letters}{numbers}</g></svg>'
def card(t, second=False):
    return (f'<section class="card{" second" if second else ""}"><p class="series">{t["series"]}</p>'
            f'<h1>{t["title"]}</h1><p class="lead">{t["subtitle"]}</p><p class="legend">{t["legend"]}</p>'
            f'<div class="boards"><figure><figcaption>{t["islands"]}</figcaption>{grid()}</figure>'
            f'<figure><figcaption>{t["guesses"]}</figcaption>{grid()}</figure></div>'
            f'<ol class="rules"><li>{t["setup"]}</li><li>{t["turn"]}</li><li>{t["win"]}</li></ol></section>')
for file in sorted((ROOT / "translations").glob("*.json")):
    t = {k:escape(v) for k,v in json.loads(file.read_text(encoding="utf-8")).items()}
    label = f'<div class="cut"><span>{t["cut"]}</span></div>'
    out = ROOT / "editions" / file.stem
    out.mkdir(parents=True,exist_ok=True)
    html = (f'<!doctype html><html lang="{file.stem}"><meta charset="utf-8"><title>{t["title"]}</title>'
            f'<style>{STYLE}</style><main>{card(t)}{label}{card(t,True)}</main></html>')
    if file.stem == "ar":
        html = html.replace('<html lang="ar">', '<html lang="ar" dir="rtl">', 1)
        html = html.replace("</style>", 'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}.series,h1,.lead,.legend,figcaption,.rules,.cut{direction:rtl;text-align:right;}.cut{text-align:center}.legend{right:auto;left:1mm}.rules{padding-left:0;padding-right:5mm}.rules li{padding-left:0;padding-right:1mm}.series{letter-spacing:0}.legend{unicode-bidi:plaintext}</style>', 1)
    (out/"source.html").write_text(html,encoding="utf-8")
