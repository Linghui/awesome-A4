from pathlib import Path
from html import escape
import json,re
from xml.etree import ElementTree as ET
D=Path(__file__).resolve().parent
RECT='M.5 .5H109.5V54.5H.5Z'
PATHS={
 'leaf':'M20 42L30 34C26 24 39 14 59 12C71 11 82 13 94 8C92 28 80 42 63 45C52 47 42 43 33 38Z',
 'arch':'M32 54.5V30A23 23 0 0 1 78 30V54.5Z',
}
def example(k,filled):
    a='A' if filled else 'B'
    uid=f'{k}-{a}'
    central=PATHS[k]
    selected=central if filled else RECT+' '+central
    strokes=''.join(f'M{x} 55l55 -55' for x in range(-57,111,7))
    chart=f'''<svg viewBox="0 0 110 55" xmlns="http://www.w3.org/2000/svg" role="presentation" data-layout="{k}" data-mark-side="{'inside' if filled else 'around'}">
    <defs><clipPath id="h-{uid}"><path data-part="hatch" d="{selected}" clip-rule="evenodd"/></clipPath></defs>
    <path d="{strokes}" clip-path="url(#h-{uid})" fill="none" stroke="#666" stroke-width=".62"/><path data-part="shared" d="{central}" fill="none" stroke="#222" stroke-width=".9" stroke-linejoin="round"/><path d="{RECT}" fill="none" stroke="#222" stroke-width=".78"/></svg>'''
    n=ET.fromstring(chart);ns={'s':'http://www.w3.org/2000/svg'}
    assert n.find('s:path[@data-part="shared"]',ns).attrib['d']==central
    assert n.find('.//s:path[@data-part="hatch"]',ns).attrib['d']==selected
    return chart
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}p,h1,h2,figure{margin:0}h1{font-size:23pt;line-height:1.24}h2{font-size:13pt}.summary{font-size:13pt}.spec,footer{font-size:9pt}header{padding-bottom:2mm;border-bottom:.37mm solid #333;margin-bottom:3mm}.pair{margin:4mm 0 3mm}.images{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5mm;margin-top:1mm}.images figure{width:100%;text-align:center}.images svg{display:block;width:100%;height:35mm;margin:.8mm auto}.cap,.interpret{font-size:10pt}.cap{font-weight:600}.talk{border-top:.27mm dashed #444;padding-top:2mm;margin-top:4mm}.talk p+p{margin-top:2mm}.sketch{margin-top:3mm;font-size:10pt}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] .cap{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 if l=='ar':
  for k in ('a','b'):
   t[k]=re.sub(r'^[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',t[k])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 def pair(k,name,states):
  f=''.join(f'<figure><figcaption class="cap">{t[cap]}</figcaption>{example(k,inside)}<p class="interpret">{t[desc]}</p></figure>' for cap,desc,inside in zip(('a','b'),states,(True,False)))
  return f'<section class="pair"><h2>{t[name]}</h2><div class="images">{f}</div></section>'
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p>{t['intro']}</p>{pair('leaf','leaf',('la','lb'))}{pair('arch','arch',('aa','ab'))}
<section class="talk"><p>{t['play']}</p><p>{t['ask']}</p><p>{t['shadow']}</p></section>
<p class="sketch">{t['sketch']}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
