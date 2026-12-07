from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
edge="M5 14H75C74 27 67 37 56 41L54 45H26L24 41C13 37 6 27 5 14Z"
pattern='<path d="M11 20H69 M14 26H66 M25 39H55"/><path d="M20 29l3 4 3-4 3 4 3-4 3 4 3-4 3 4 3-4 3 4 3-4 3 4 3-4 3 4 3-4"/>'
def img(decorated=False):
 return f'<svg viewBox="0 8 80 41" role="presentation" xmlns="http://www.w3.org/2000/svg" data-example="{"decorated" if decorated else "outline"}"><path d="{edge}" fill="none" stroke="#222" stroke-width="1.2" stroke-linejoin="round"/><g fill="none" stroke="#444" stroke-width=".8" stroke-linecap="round">{pattern if decorated else ""}</g></svg>'
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.38 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}p,h1,h2,figure{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt;line-height:1.35}.sub{font-size:12pt}.spec,footer{font-size:9pt}header{padding-bottom:2.3mm;margin-bottom:2.8mm;border-bottom:.35mm solid #333}.example{margin:3mm 0;padding:1.8mm 3mm;border:.24mm solid #555}.duo{display:flex;align-items:start;justify-content:center;gap:11mm}.duo figure{text-align:center}.duo svg{display:block;width:49mm;height:24mm;margin-inline:auto}.duo figcaption{font-size:9pt}.drawing{margin:3mm 0 0}.drawing p{margin:1mm 0 1.6mm}.frame{height:60mm;border:.28mm solid #555;margin-inline:auto;width:100%}.note{height:9mm;border-bottom:.22mm solid #777;margin:1.8mm 0 2.5mm}.note span{font-size:10pt}html[lang=zh] h1,html[lang=zh] h2{font-weight:500}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p>{t['choose']}</p><section class="example"><h2>{t['example']}</h2><div class="duo"><figure>{img(True)}<figcaption>{t['detail']}</figcaption></figure><figure>{img()}<figcaption>{t['edge']}</figcaption></figure></div></section>
<section class="drawing"><h2>{t['first']}</h2><p>{t['draw']}</p><div class="frame" aria-hidden="true"></div></section>
<section class="drawing"><h2>{t['second']}</h2><p>{t['next']}</p><div class="frame" aria-hidden="true"></div></section>
<div class="note"><span>{t['note']}</span></div><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
