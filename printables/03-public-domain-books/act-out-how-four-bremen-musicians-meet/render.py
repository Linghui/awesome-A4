from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
ICONS={
'donkey':'<path d="M8 17C5 12 1 7 3 2c4 0 7 7 9 12 3-1 6-1 8 0C22 6 24 2 28 2c2 5-2 12-5 16 1 4 3 8 0 11-3 3-13 3-16-1-3-4 0-7 1-11zM11 21h1m8 0h1m-10 6h10"/>',
'dog':'<path d="M8 13c-5-1-6 5-5 9 2 3 4 0 5-3 0 8 4 11 9 11s10-3 10-11c1 3 3 6 5 3 1-4 0-10-5-9-3-4-5-5-10-5S11 9 8 13zm5 7h1m7 0h1m-7 5q2 2 4 0"/>',
'cat':'<path d="M5 20L7 6l8 7q3-1 6 0l8-7 2 14c0 6-5 10-13 10S5 27 5 20zm7 0h1m9 0h1m-7 4 2 2 2-2M2 23l8 2M3 28l7-1m16-2 8-2m-9 4 7 1"/>',
'rooster':'<path d="M8 13q0-4 4-4-1-6 3-6 3 1 3 5 2-5 5-4 3 1 0 6 3 1 5 5l5 3-5 3q-1 7-6 8H9c4-2 6-5 5-8-4-1-6-4-6-8zm14 4h1m5 4c3 6-2 9-4 4"/>',
}
assert len(set(ICONS.values()))==4
def icon(k):
 return f'<svg viewBox="0 0 36 34" role="presentation" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</g></svg>'
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.41 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}p,h1,h2{margin:0}h1{font-size:22pt;line-height:1.23}.sub{font-size:12.5pt}.spec,footer{font-size:9pt}header{border-bottom:.38mm solid #333;margin-bottom:2.7mm;padding-bottom:2.4mm}.history{font-size:10pt;margin-bottom:2.4mm}.roles{margin:3.3mm 0;border-top:.27mm solid #555}.animal{display:grid;grid-template-columns:20mm 1fr;gap:3mm;border-bottom:.25mm solid #555;padding:2.3mm 1mm;min-height:28mm;align-items:center}.animal svg{display:block;width:17mm;height:17mm;margin:auto}.animal h2{font-size:12pt;line-height:1.3;margin-bottom:.65mm}.animal .voice{margin-top:1mm;border-inline-start:.57mm solid #666;padding-inline-start:2mm}.again{margin-top:2.5mm}footer{margin-top:3mm;border-top:.23mm solid #666;padding-top:1.4mm}footer div{direction:ltr;text-align:start;line-height:1.36}footer a{color:inherit;text-decoration:none}html[lang=zh] h1,html[lang=zh] .animal h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 acts=''.join(f'<section class="animal">{icon(k)}<div><h2>{t[k]}</h2><p>{t[f"d{i}"]}</p><p class="voice">{t[f"voice{i}"]}</p></div></section>' for i,k in enumerate(ICONS,1))
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p class="history">{t['adapted']}</p><p>{t['setup']}</p><div class="roles">{acts}</div><p>{t['finish']}</p><p class="again">{t['again']}</p>
<footer><div>Brothers Grimm · <a href="https://www.gutenberg.org/cache/epub/19068/pg19068-images.html#illus-155-t">The Bremen Town Musicians</a> · Lucy Crane edition, 1886</div><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
