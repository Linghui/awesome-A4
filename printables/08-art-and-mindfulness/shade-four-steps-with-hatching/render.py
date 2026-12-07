from pathlib import Path
import json
from html import escape as h

root=Path(__file__).resolve().parent
css="""
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717;font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
main{position:relative;width:210mm;height:297mm;padding:10.5mm 13mm;font-size:11pt;line-height:1.36}
h1{font-size:23pt;line-height:1.17;margin:0 0 1mm}h2{font-size:14pt;margin:4mm 0 1mm}p{margin:0 0 2mm}
.small,footer{font-size:9pt;color:#454545}.swatches,.practice{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.practice{margin-block:1.5mm 0}.swatches{text-align:center}.swatches svg{display:block;width:100%;height:16mm}.label{font-size:9pt}
.spheres{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2mm 0}.spheres figure{border:.26mm solid #666;border-radius:1.4mm;margin:0;text-align:center;padding:2mm}
.spheres svg{display:block;width:100%;height:68mm}.spheres figcaption{font-weight:650}
.check{margin-block-start:2mm;border-top:.25mm solid #666;padding-block-start:2mm}.answer{font-size:9.5pt}footer{position:absolute;inset-inline:13mm;bottom:10mm}:lang(ar){font-family:"Noto Sans Arabic","Noto Sans",sans-serif}
"""
spacing=(10,6,4,2)
counts=tuple(len(range(s,40,s)) for s in spacing)
assert counts==(3,6,9,19)
def tile(s=None):
 lines='' if not s else ''.join(f'<path d="M{x} 1v14"/>' for x in range(s,40,s))
 return f'<svg viewBox="0 0 40 16" aria-hidden="true"><rect x=".5" y=".5" width="39" height="15" rx=".3" fill="none" stroke="#666" stroke-width=".3"/><g stroke="#222" fill="none" stroke-width=".34">{lines}</g></svg>'
def sphere(example):
 # Parallel diagonal strokes clipped to the sphere and to bands perpendicular to the light axis.
 pref='eg' if example else 'try'
 bands=[(39,52,10),(52,64,6),(64,76,4),(76,118,2)]
 def hatch(a,b,s):
  phase=a+s/2
  return ''.join(f'<path d="M{x:g} 0l-70 70"/>' for x in (phase+i*s for i in range(int((b-phase)/s)+1)))
 tone=''.join(hatch(*b) for b in bands) if example else ''
 guides='' if example else '<path d="M41 11L13 39 M53 11L13 51 M65 11L13 63" fill="none" stroke="#aaa" stroke-width=".36" stroke-dasharray="1 1.2"/>'
 return f'<svg viewBox="0 0 80 70" aria-hidden="true"><defs><clipPath id="{pref}-clip"><circle cx="42" cy="37" r="26"/></clipPath></defs><g clip-path="url(#{pref}-clip)" fill="none" stroke="#222" stroke-width=".36">{tone}{guides}</g><circle cx="42" cy="37" r="26" fill="none" stroke="#222" stroke-width=".52"/><path d="M8 4l12 12m-6-1l6 1-1-6" fill="none" stroke="#222" stroke-width=".64" stroke-linecap="round" stroke-linejoin="round"/></svg>'
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text()).items()}
 nums='١٢٣٤' if l=='ar' else '1234'
 swatches=''.join(f'<div>{tile(s)}<span class="label">{i}</span></div>' for s,i in zip(spacing,nums))
 sheets=''.join(f'<div>{tile()}<span class="label">{i}</span></div>' for i in nums)
 page=f'''<!doctype html>
<html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style><main>
<h1>{t['title']}</h1><p>{t['summary']}</p><p class="small">{t['instructions']}</p>
<h2>{t['compare']}</h2><p>{t['principle']}</p>
<div class="swatches">{swatches}</div><p>{t['copy']}</p><div class="swatches practice">{sheets}</div>
<h2>{t['sphere']}</h2><p>{t['light']}</p><div class="spheres">
<figure>{sphere(True)}<figcaption>{t['example']}</figcaption></figure>
<figure>{sphere(False)}<figcaption>{t['turn']}</figcaption></figure>
</div><p>{t['tips']}</p><p class="check">{t['check']}</p><p class="answer">{t['answer']}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 out=root/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(page,encoding='utf-8')
