import json, math
from html import escape as h
from pathlib import Path

root=Path(__file__).resolve().parent
folds=(15,68,121,174,196)
pocket,side,side2,side3,overlap,tab=[b-a for a,b in zip((0,*folds),(*folds,210))]
assert side==side2==side3==53
assert 0 < overlap-tab < pocket < overlap < side
height=side*math.sqrt(3)/2
assert math.isclose(math.hypot(side/2,height),side)
svg='''<svg viewBox="0 0 68 52" aria-hidden="true">
<path d="M7 47H60L33.5 1.1L7 47" stroke-width=".7"/>
<path d="M7 47q-2-1.2 0-2.8h15" stroke-width=".6"/>
<path d="M9 43h20q2 0 1.8 1.4t-2 1.5H15" stroke-width=".7"/>
<path d="m17 44.5-2 1.4 2 1.4" stroke-width=".6"/>
</svg>'''
for f in sorted((root/'translations').glob('*.json')):
    lang=f.stem;t={k:h(v) for k,v in json.loads(f.read_text(encoding='utf-8')).items()}
    marks=''.join(f'<div class="crease" style="top:{y}mm"><bdi>{number}</bdi></div>' for y,number in zip(folds,'①②③④⑤'))
    html=f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0;color:#202020;background:white}}
main{{position:relative;width:297mm;height:209.5mm;font:9.25pt/1.3 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
p,h1,h2{{margin:0}}h1{{font-size:15pt;line-height:1.15;margin:0 0 .5mm}}h2{{font-size:9.25pt;margin-bottom:.5mm}}
.tag{{font-size:7.5pt;color:#444}}.base,.label,.front,.diagram{{position:absolute;inset-inline:14mm}}
.base{{top:19mm;inset-inline-end:71mm}}.base p{{margin-top:.65mm}}.base .text{{font-size:8.8pt}}
.label{{font-size:8pt;color:#434343}}.pocket{{top:8.5mm}}.back{{top:126mm}}.flap{{top:180mm}}.tip{{top:197mm}}
.front{{top:75mm;height:41mm;border:.23mm solid #525252;border-radius:1.2mm;padding:2mm 3mm}}
.diagram{{inset-inline-start:auto;inset-inline-end:18mm;top:23mm;width:44mm;text-align:center;font-size:8pt}}
svg{{width:44mm;height:34mm;fill:none;stroke:#252525;stroke-linecap:round;stroke-linejoin:round}}
.crease{{position:absolute;inset-inline:10.5mm;border-top:.22mm dashed #555}}.crease bdi{{position:absolute;inset-inline-end:3mm;top:-2.1mm;background:white;padding-inline:.65mm;font:8pt/1.2 "Noto Sans",sans-serif;color:#222}}
html:lang(zh) h1,html:lang(zh) h2{{font-weight:400}}
</style><main>
{marks}<p class="label pocket">{t['pocket']}</p>
<div class="base"><h1>{t['title']}</h1><p class="tag">{t['instructions']} · <bdi>AwesomeA4 · CC0 1.0</bdi></p><h2>{t['base']}</h2><p class="text">{t['step1']}</p><p class="text">{t['step2']}</p><p class="text">{t['step3']}</p></div>
<div class="diagram">{svg}<p>{t['section']}</p></div>
<section class="front"><p class="label">{t['front']}</p></section>
<p class="label back">{t['back']}</p><p class="label flap">{t['flap']}</p><p class="label tip">{t['tip']}</p>
</main></html>'''
    out=root/'editions'/lang/'source.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(html,encoding='utf-8')
