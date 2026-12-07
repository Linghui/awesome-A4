from pathlib import Path
import json
from html import escape as h
p=Path(__file__).resolve().parent
art='<path d="M4 30h73M22 13h14v13q-7 3-14 0zM36 15q9-2 8 4-1 5-8 5 M23 12q6-3 12 0 M51 25q-1-6 3-8 3-1 4-4 3-3 5 1 0 2 3 4 5 4 3 8-2 3-9 3t-9-4Zm9-13q0-5 3-5"/>'
def example(n,dx):
 return f'<svg viewBox="0 0 53 35" role="presentation"><defs><clipPath id="crop-{n}"><rect x=".55" y=".55" width="51.9" height="33.9"/></clipPath></defs><g clip-path="url(#crop-{n})"><g data-shift="{dx}" transform="translate({dx} 0)">{art}</g></g><rect x=".5" y=".5" width="52" height="34" rx="1" stroke="#717171"/></svg>'
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text()).items()}
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#232323}}
main{{width:210mm;height:296.8mm;padding:10mm 12mm;position:relative;font:10.7pt/1.37 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
h1,p,h2{{margin:0}}h1{{font-size:23pt;line-height:1.23;margin:1.3mm 0 1mm}}h2{{font-size:10.5pt;margin:0 0 1mm}}
.tag{{font-size:8.4pt;color:#505050}}.lead{{font-weight:700;margin-bottom:2mm}}
.rules{{padding-top:1mm;border-top:1px solid #666}}.rules p{{margin:.8mm 0}}
.example{{margin-top:2.5mm;display:flex;align-items:center;gap:4mm;padding:1.6mm 0;border-top:1px solid #999;border-bottom:1px solid #999}}.example h2{{max-width:66mm}}
.examples{{display:grid;grid-template-columns:repeat(2,auto);gap:3mm}}
svg{{fill:none;stroke:#272727;stroke-width:1.25;stroke-linecap:round;stroke-linejoin:round;display:block;width:31mm;height:20.5mm}}
.work{{display:grid;grid-template-columns:repeat(2,1fr);gap:4mm;margin-top:3mm}}
.sketch{{border:1px solid #858585;min-height:53mm;padding:2mm 2.6mm}}.sketch b{{font-size:10pt}}
.reflect{{font-size:10pt;margin-top:2.4mm;border-bottom:1px dotted #777;padding-bottom:2.2mm}}.nocut{{font-size:9.6pt;margin-top:1.8mm}}
.strip{{position:absolute;top:206mm;inset-inline:12mm;min-height:78mm;text-align:center;border-top:.48mm dashed #444;padding-top:1mm}}
.detach{{font-size:8.3pt}}.hold{{font-size:10pt;margin-top:2mm}}.window{{position:absolute;top:21mm;left:calc(50% - 36mm);width:72mm;height:42mm;border:.42mm dashed #313131;display:grid;place-items:center;font-size:11pt}}
.footer{{position:absolute;inset-inline:0;bottom:0;font-size:8pt;color:#555}}
[lang="zh"] h1,[lang="zh"] h2,[lang="zh"] b,[lang="zh"] .lead{{font-weight:400}}
</style><main><p class="tag">{t['materials']}</p><h1>{t['title']}</h1><p class="lead">{t['summary']}</p>
<section class="rules"><p>{t['r1']}</p><p>{t['r2']}</p><p>{t['r3']}</p></section>
<section class="example"><h2>{t['example']}</h2><div class="examples">{example(1,-25)}{example(2,-16)}</div></section>
<section class="work"><div class="sketch"><b>{t['a']}</b></div><div class="sketch"><b>{t['b']}</b></div></section><p class="reflect">{t['reflect']}</p><p class="nocut">{t['nocut']}</p>
<section class="strip"><p class="detach">{t['detach']}</p><p class="hold">{t['hold']}</p><div class="window">{t['window']}</div><p class="footer">{t['brand']} · <bdi>AwesomeA4 · CC0 1.0</bdi></p></section>
</main></html>'''
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
