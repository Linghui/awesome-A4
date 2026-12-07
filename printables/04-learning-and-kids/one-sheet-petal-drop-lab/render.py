#!/usr/bin/env python3
"""Render one editable CC0 design into seven offline portrait-A4 HTML editions."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
LANGS = ('en', 'zh', 'fr', 'es', 'sw', 'pt', 'ar')
WIDTH, HEIGHT = 36, 92
BLADE_W, BLADE_L, SPINE_W = 18, 39, 12
CREASES = 80, 86
CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;color:#181818;background:white}
main{width:210mm;min-height:297mm;padding:11mm 12mm 10mm;font:10.6pt/1.26 "Noto Sans","Noto Sans CJK SC",sans-serif}
[lang=ar] main{font:12.8pt/1.16 "Noto Naskh Arabic","Noto Sans Arabic",sans-serif}
h1{font-size:22pt;line-height:1.1;margin:0 0 2mm}h2{font-size:12pt;margin:0 0 1.25mm}
p{margin:0 0 2mm}.muted{font-size:.89em}
ol{margin:0 0 1.5mm;padding-inline-start:5mm}li{margin-bottom:1.3mm}
.parts{margin:2mm 0 3.3mm;padding:2.1mm 0 .9mm;border-block:.65pt solid #303030}
.rotors{display:flex;justify-content:center;gap:11mm;margin-top:1.2mm;direction:ltr}
.rotors figure{width:66mm;text-align:center;margin:0}
.rotors svg{display:block;margin:0 auto}
figcaption{margin:0 0 1mm;font-weight:bold}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin:2mm 0}
th,td{border:.65pt solid #444;text-align:start;padding:.85mm 2mm}.run{width:18%}.blank{height:7.2mm}
footer{border-top:.65pt solid #666;padding-top:1.55mm;font-size:.87em;margin-top:2mm}footer p{margin:0}
"""

def rotor_svg():
    x = (WIDTH - SPINE_W) // 2
    outer = f'M0 0H{WIDTH}V{HEIGHT}H0Z M{BLADE_W} 0V{BLADE_L} M0 {BLADE_L}H{x} M{WIDTH-x} {BLADE_L}H{WIDTH}'
    # Gap the horizontal blade crease at the outer cut-in slots; the remaining
    # center spine is the hinge. Full-width tip creases go only on the stem.
    folds = f'M{x} {BLADE_L}H{WIDTH-x} M{x} {BLADE_L}V{HEIGHT} M{WIDTH-x} {BLADE_L}V{HEIGHT} ' + ' '.join(f'M0 {y}H{WIDTH}' for y in CREASES)
    # Keep the blades able to hinge across their full bearing width. The cut-in
    # slots disconnect outer wings from the lower side flaps; the center gap
    # beneath each blade is a separate 6-mm span of the common hinge line.
    return f"""<svg aria-hidden="true" width="38mm" height="94mm" viewBox="-1 -1 38 94" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="#202020" stroke-width=".28" stroke-linecap="round" stroke-linejoin="round">
<path d="{outer}"/><path d="{folds}" stroke-dasharray="1.25 .85"/>
<path d="M10 58h3l-1.35-1.35m1.35 1.35-1.35 1.35M26 58h-3l1.35-1.35m-1.35 1.35 1.35 1.35M18 75v-4l-1.4 1.4m1.4-1.4 1.4 1.4"/>
</g><g fill="#141414" font-family="Noto Sans,sans-serif" font-size="4" text-anchor="middle"><text x="9" y="18">1</text><text x="27" y="18">2</text></g></svg>"""

def page(lang, d):
    t={k:escape(v) for k,v in d.items()}
    step=''.join(f'<li>{t[f"s{i}"]}</li>' for i in range(1,4))
    rotors=''.join(f'<figure><figcaption><bdi>{k}</bdi></figcaption>{rotor_svg()}</figure>' for k in ('A','B'))
    data=''.join(f'<tr><th scope="row"><bdi>{i}</bdi></th><td class="blank"></td><td></td></tr>' for i in range(1,4))
    return f"""<!doctype html><html lang="{lang if lang!='pt' else 'pt-BR'}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<meta charset="utf-8"><title>{t['title']} | AwesomeA4</title><style>{CSS}</style>
<main><h1>{t['title']}</h1><p>{t['summary']}</p><p class="muted">{t['instructions']}</p>
<h2>{t['make']}</h2><ol>{step}</ol>
<section class="parts"><p><strong>{t['key']}</strong></p><div class="rotors">{rotors}</div></section>
<h2>{t['test']}</h2><p>{t['drops']}</p><p>{t['codes']}</p>
<table><thead><tr><th class="run">{t['run']}</th><th><bdi>A</bdi></th><th><bdi>B</bdi></th></tr></thead><tbody>{data}</tbody></table>
<p><strong>{t['think']}</strong></p><footer><p>{t['safety']}</p><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""

def main():
    data={}
    for lang in LANGS:
        data[lang]=json.loads((ROOT/'translations'/f'{lang}.json').read_text(encoding='utf-8'))
        out=ROOT/'editions'/lang
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(lang,data[lang]),encoding='utf-8')
    fields=('title','summary','instructions')
    meta=dict(id=ROOT.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',
              print_mode='single-sided',tools_needed=['scissors','pencil'],ink_friendly=True,created_at='2026-12-07',
              tags=['science','motion','cut-and-fold','experiment'],languages=list(LANGS),
              i18n={l:{k:t[k] for k in fields} for l,t in data.items()})
    meta.update({f'{k}_{l}':data[l][k] for l in ('en','zh') for k in fields})
    (ROOT/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

if __name__=='__main__': main()
