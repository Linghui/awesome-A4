from html import escape
from pathlib import Path
import json

BASE=Path(__file__).resolve().parent
PICTURES=[('circle',False),('square',True),('triangle',False),('circle',True),('circle',False),('triangle',True),('circle',True),('square',True),('circle',False)]
# Keep same-property icons identifiable while varying scale/rotation deliberately.
OUTLINES={'circle':'<circle cx="22" cy="22" r="15" />','square':'<rect x="8.5" y="8.5" width="27" height="27" rx="0" />','triangle':'<path d="M22 6 39 36H5Z" />'}
VAR=[1,1,1,.94,.83,1,1.05,.87,1.06]
def icon(i,shape,striped):
    outline=OUTLINES[shape]
    stripes=''
    if striped:
        rows=''.join(f'<path d="M0 {y}H44" />' for y in range(6,40,6))
        stripes=f'<clipPath id="shape-{i}">{outline}</clipPath><g clip-path="url(#shape-{i})" stroke-width="1.5">{rows}</g>'
    a=(1-VAR[i-1])*22
    return f'<svg viewBox="0 0 44 44" aria-hidden="true"><g transform="translate({a:.2f} {a:.2f}) scale({VAR[i-1]})" fill="none" stroke="#202020" stroke-width="1.7">{stripes}{outline}</g></svg>'
bins={'circle_only':[],'stripes_only':[],'both':[],'neither':[]}
for i,(shape,striped) in enumerate(PICTURES,1):
    bins['both' if shape=='circle' and striped else 'circle_only' if shape=='circle' else 'stripes_only' if striped else 'neither'].append(i)
assert bins=={'circle_only':[1,5,9],'stripes_only':[2,6,8],'both':[4,7],'neither':[3]}
assert sorted(x for v in bins.values() for x in v)==list(range(1,10))

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#202020;background:white;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt;margin-bottom:1mm}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.guide{border-block:1px solid;padding:2.2mm 0;margin:3mm 0 3mm}.gallery{display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:1mm;direction:ltr;margin-bottom:4mm}.piece{display:grid;place-items:center;border:1px solid #777;padding:1.2mm 0;font-size:10pt}.piece svg{width:15mm;height:15mm}.board{height:110mm;position:relative;border:1px solid;padding:0;isolation:isolate;margin:0 0 3mm}.board svg{position:absolute;inset:0;width:100%;height:100%}.place{position:absolute;text-align:center;width:36%;top:35%;transform:translateX(-50%);font-size:11pt;font-weight:600}.inside{left:26%}.outside{left:74%}.both{left:50%;top:46%;width:18%}.neither{left:26%;top:86%}.line{height:7mm;display:block;margin:auto;width:58%;border-bottom:1px solid #4c4c4c}.both .line{width:80%}.neither .line{height:5mm}.talk{font-size:10pt;margin:0 0 2.5mm}.answer{border:1.25px dashed;padding:2mm;font-size:9.5pt;margin-top:2mm}.answer h2{font-size:10.5pt}.answer ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1mm;line-height:1.32}.answer bdi{white-space:nowrap;display:block}footer{margin-top:2mm;font-size:8pt}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] .place{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[dir=rtl] .inside,html[dir=rtl] .neither{left:74%}html[dir=rtl] .outside{left:26%}"""
for p in sorted((BASE/'translations').glob('*.json')):
    l=p.stem; t=json.loads(p.read_text()); out=BASE/'editions'/l; out.mkdir(parents=True,exist_ok=True)
    e=lambda k:escape(t[k]); dir='rtl' if l=='ar' else 'ltr'
    gallery=''.join(f'<div class="piece">{icon(i,*props)}<bdi>{i}</bdi></div>' for i,props in enumerate(PICTURES,1))
    places=[('inside','circles'),('outside','stripes'),('both','both'),('neither','neither')]
    labels=''.join(f'<div class="place {cls}">{e(k)}<span class="line"></span></div>' for cls,k in places)
    answers=''.join(f'<li>{e(k)}<bdi>{", ".join(map(str,bins[bin]))}</bdi></li>' for (_,k),bin in zip(places,bins))
    s=f"""<!doctype html><html lang="{l}" dir="{dir}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header><p class="guide">{e('guide')}</p><h2>{e('gallery')}</h2><section class="gallery">{gallery}</section><section class="board" aria-label="{e('summary')}"><svg viewBox="0 0 186 110" aria-hidden="true"><g fill="none" stroke="#252525" stroke-width=".56"><circle cx="68" cy="47" r="43"/><circle cx="118" cy="47" r="43"/></g></svg>{labels}</section>
<p class="talk">{e('discussion')}</p><section class="answer"><h2>{e('key')}</h2><ul>{answers}</ul></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    (out/'source.html').write_text(s,encoding='utf-8')
