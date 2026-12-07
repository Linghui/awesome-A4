from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.1pt/1.41 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm;min-height:280mm;break-after:page}main:last-of-type{break-after:auto}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.14}header{border-bottom:.25mm solid;padding:0 0 3mm;margin:0 0 4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.step{margin:2.7mm 0}.step bdi{display:inline-block;min-width:5mm}.mat{position:relative;border:.25mm solid #666;height:110mm;width:180mm;text-align:center;margin:4mm 0}.mat::before,.mat::after{content:'';position:absolute;border-top:.35mm dashed #777;left:12mm;right:12mm}.mat::before{top:30mm}.mat::after{top:75mm}.near,.far,.aud{position:absolute;left:0;right:0;text-align:center}.far{top:21mm}.near{top:66mm}.aud{bottom:4mm}.pieces{display:flex;justify-content:center;gap:13mm;margin:6mm 0;text-align:center;direction:ltr}.piece{max-width:99mm}.piece svg{display:block;margin:2mm auto}.door{display:grid;place-items:center;text-align:center;margin-top:7mm}.door svg{display:block}.rtl{font:10.8pt/1.54 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:3.5mm}"""
def svg(width,height,d,fold,art):
    return f'<svg width="{width}mm" height="{height}mm" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="{d}" fill="white" stroke="#111" stroke-width=".58" stroke-linejoin="round"/><path d="{fold}" fill="none" stroke="#444" stroke-width=".45" stroke-dasharray="2 1.25"/>{art}</svg>'
door=svg(100,78,'M5 57V8H95V57H93V75H75V57H73V18H27V57H25V75H7V57Z','M7 57H25 M75 57H93','<path d="M11 14h11 M78 14h11 M15 19v31 M85 19v31" fill="none" stroke="#bbb" stroke-width=".4"/>')
bird=svg(69,60,'M6 38V8H64V38H62V56H44V38H25V56H7V38Z','M7 38H25 M44 38H62','<path d="M21 24c3-3 8-4 12-2c4-10 12-9 14-2l4 2-4 2c-2 6-9 9-18 7l-8 2 4-6z" fill="none" stroke="#222" stroke-width=".77"/><circle cx="43" cy="20" r=".85"/>')
leaf=svg(69,60,'M6 38V8H64V38H62V56H44V38H25V56H7V38Z','M7 38H25 M44 38H62','<path d="M23 31C22 17 37 15 49 13C47 24 41 34 23 31ZM20 34 43 18" fill="none" stroke="#222" stroke-width=".75"/>')
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    st=''.join(f'<p class="step"><bdi>{n}.</bdi>{e("step"+str(n))}</p>' for n in range(1,4))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
{st}<div class="mat"><span class="far">{e('far')}</span><span class="near">{e('near')}</span><span class="aud">{e('audience')} ↑</span></div>
<p>{e('play')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main>
<main class="{d}"><header><h1>{e('pieces')}</h1><p>{e('rule')}</p></header>
<figure class="door"><figcaption>{e('door')}</figcaption>{door}</figure>
<div class="pieces"><figure class="piece" dir="{d}"><figcaption>{e('bird')}</figcaption>{bird}</figure><figure class="piece" dir="{d}"><figcaption>{e('leaf')}</figcaption>{leaf}</figure></div>
<p>{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
