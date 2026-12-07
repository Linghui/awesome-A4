import json
from html import escape as e
from pathlib import Path
ROOT=Path(__file__).resolve().parent
STYLES="""
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#171717;font:11pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
main{width:210mm;height:297mm;padding:11mm 13mm;position:relative}
h1{font-size:23pt;margin:0 0 1mm;line-height:1.22}
h2{font-size:13pt;margin:0 0 1.5mm}
p{margin:0 0 2mm}.tools{font-size:9pt;color:#444}
ol{margin:3mm 0 3mm;padding-inline-start:5mm}
li{padding-inline-start:1mm;margin:0 0 1.15mm}
.example{border:1px solid #555;border-radius:2mm;padding:2mm 3mm;margin:3mm 0 5mm}
.example svg{display:block;margin:0 auto;width:124mm;height:17mm}
.example p{margin:0;font-size:10pt}
.cards{display:grid;grid-template-columns:repeat(3,1fr);border-block-start:1px dashed #444;border-inline-start:1px dashed #444}
.card{height:39mm;display:grid;gap:.8mm;place-content:center;text-align:center;border-block-end:1px dashed #444;border-inline-end:1px dashed #444}
.card svg{width:48mm;height:26mm;display:block}
.card b{font-size:11pt}
footer{position:absolute;bottom:10mm;inset-inline:13mm;border-top:1px solid #aaa;padding-top:1.6mm;color:#444;font-size:8pt}
"""
def svg(path,start,end,rtl,w,h):
    x,y,ang=end
    transform=f'translate({w},0) scale(-1,1)' if rtl else ''
    return f'<svg aria-hidden="true" viewBox="0 0 {w} {h}"><g transform="{transform}"><path d="{path}" fill="none" stroke="#151515" stroke-width=".92" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{start[0]}" cy="{start[1]}" r="1.45"/><path d="M-3 -2 L0 0 L-3 2" fill="none" stroke="#151515" stroke-width=".92" stroke-linecap="round" stroke-linejoin="round" transform="translate({x} {y}) rotate({ang})"/></g></svg>'
icons={'rise':('M6 18 L48 7',(6,18),(48,7,-15)),'level':('M6 13 H48',(6,13),(48,13,0)),'fall':('M6 7 L48 18',(6,7),(48,18,15))}
for f in sorted((ROOT/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text());rtl=l=='ar';d='rtl' if rtl else 'ltr'
    steps=''.join('<li>'+e(t[k])+'</li>' for k in ('cut','trace','connect','play'))
    ex=svg('M6 16 L42 5 H80 L116 16',(6,16),(116,16,17),rtl,122,22)
    cards=''.join(f'<div class="card">{svg(*icons[k],rtl,54,24)}<b>{e(t[k])}</b></div>' for _ in range(3) for k in icons)
    out=ROOT/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{d}"><meta charset="utf-8"><title>{e(t["title"])}</title><style>{STYLES}</style><main><h1>{e(t["title"])}</h1><p>{e(t["summary"])}</p><p class="tools">{e(t["instructions"])}</p><ol>{steps}</ol><section class="example"><h2>{e(t["example"])}</h2>{ex}<p>{e(t["caption"])}</p></section><section class="cards">{cards}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n',encoding='utf-8')
