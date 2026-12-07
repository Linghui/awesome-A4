"""Make the seven language editions of this original map-legend worksheet."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = ('en','zh','fr','es','sw','pt','ar')
# Grid origin is always at the physical north-west corner, including in RTL.
FEATURES = {
    'fountain': (1,0,'K','M-9 5h18m-9 0v-10m0 2q-5-6-8 0m8 0q5-6 8 0'),
    'picnic':   (3,1,'L','M-7-4H7M-9 2H9M-4-4l-3 9m11-9 3 9'),
    'info':     (0,2,'M','M-6-7h12V4H-6zM0 4v4m0-9v3m0-5v.1'),
    'play':     (2,3,'P','M-8 6l4-12h8l4 12M0-6v9m-2 0h4'),
}
assert len({v[2] for v in FEATURES.values()})==4
assert len({v[:2] for v in FEATURES.values()})==4
assert next(k for k,v in FEATURES.items() if v[1]==3)=='play'
KEY = {v[2]:k for k,v in FEATURES.items()}
assert list(KEY.items())==[('K','fountain'),('L','picnic'),('M','info'),('P','play')]

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html{color:#171717;background:white}
body{margin:0;font:10.5pt/1.3 "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif}
main{width:210mm;padding:11mm 13mm}
h1,h2,figure,p{margin:0}
header{padding-bottom:2.5mm;border-bottom:.25mm solid}
header small,footer{font-size:8.8pt}
h1{font-size:23pt;line-height:1.12;margin:1.2mm 0}
h2{font-size:13pt;margin:0 0 1mm}
.compare,.design,.check{margin-top:3.2mm}
.compare p,.design p{margin-top:.7mm}
.maps{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:3mm}
figure{min-width:0}
figcaption{display:flex;justify-content:space-between;gap:2mm;align-items:center;font-size:10.5pt}
figcaption span{font-size:9pt;white-space:nowrap}
figcaption svg{width:3mm;height:3.8mm;vertical-align:middle}
.plot{display:block;width:100%;height:58mm;margin:1mm 0;fill:none}
.grid{stroke:#888;stroke-width:.62}
.frame{stroke:#333;stroke-width:.95}
.feature{stroke:#171717;stroke-width:1.55;stroke-linecap:round;stroke-linejoin:round;fill:none}
.letter{fill:#171717;text-anchor:middle;font:700 10px "Noto Sans",sans-serif;direction:ltr}
ul{list-style:none;margin:1mm 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1mm 2mm}
li{display:flex;align-items:center;gap:1mm;font-size:9.5pt;min-width:0;line-height:1.1}
li .icon{width:7mm;height:5mm;flex:none}
.letter-box{display:inline-grid;place-items:center;border:.2mm solid #777;width:5mm;height:5mm;flex:none;font-weight:bold}
.write{border-bottom:.23mm solid #777;flex:1;min-width:7mm;height:4mm}
.practice{display:grid;grid-template-columns:1fr 70mm;gap:5mm;margin-top:2mm;align-items:center}
.practice ul{display:block}
.practice li{min-height:9mm;border-bottom:.2mm dotted #999;gap:2mm}
.north{justify-content:center;gap:1mm;text-align:center;font-size:9pt;margin-bottom:0}
.north svg{width:3mm;height:3.8mm;vertical-align:middle}
.box{border:.23mm solid #555;min-width:7mm;height:6mm}
.practice .plot{height:49mm;margin:0}
.check{border:.25mm dashed #666;padding:2mm 3mm;font-size:9.7pt}
footer{margin-top:1.5mm}
"""
ARROW = '<svg aria-hidden="true" viewBox="0 0 12 15"><path d="M6 14V2M2 6l4-4 4 4" fill="none" stroke="#222" stroke-width="1.2"/></svg>'

def diagram(mode):
    grid=' '.join(f'M{20*x} 0v80 M0 {20*x}h80' for x in range(1,4))
    tokens=[]
    for x,y,letter,shape in FEATURES.values():
        px,py=10+20*x,10+20*y
        if mode=='icons':
            tokens.append(f'<path class="feature" transform="translate({px} {py})" d="{shape}"/>')
        if mode=='letters':
            tokens.append(f'<text class="letter" x="{px}" y="{py+3.5}">{letter}</text>')
    return f'<svg class="plot" viewBox="-1 -1 82 82" aria-hidden="true"><path class="grid" d="{grid}"/><rect class="frame" x="0" y="0" width="80" height="80"/>{"".join(tokens)}</svg>'

def legend(t, mode):
    labels=[]
    for k,(_,_,letter,shape) in FEATURES.items():
        if mode=='icons':
            token=f'<svg class="icon" viewBox="-11 -10 22 20" aria-hidden="true"><path class="feature" d="{shape}"/></svg>{t[k]}'
        elif mode=='letters':
            token=f'<bdi class="letter-box">{letter}</bdi><span class="write"></span>'
        else:
            token=f'<span class="box"></span>{t[k]}'
        labels.append('<li>'+token+'</li>')
    return '<ul>'+''.join(labels)+'</ul>'

for lang in LANGS:
    t={k:escape(v) for k,v in json.loads((ROOT/'translations'/f'{lang}.json').read_text()).items()}
    arrow=f'{ARROW} {t["north"]}'
    e=ROOT/'editions'/lang/'source.html'
    e.parent.mkdir(parents=True,exist_ok=True)
    e.write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title><style>{CSS}</style><main>
<header><small><bdi>AwesomeA4</bdi> · {t['instructions']}</small><h1>{t['title']}</h1><p>{t['summary']}</p></header>
<section class="compare"><h2>{t['compare']}</h2><p>{t['step_1']}</p><p>{t['step_2']}</p></section>
<div class="maps"><figure><figcaption><b>{t['map_a']}</b><span>{arrow}</span></figcaption>{diagram('icons')}<b>{t['key']}</b>{legend(t,'icons')}</figure>
<figure><figcaption><b>{t['map_b']}</b><span>{arrow}</span></figcaption>{diagram('letters')}<b>{t['key']}</b>{legend(t,'letters')}</figure></div>
<section class="design"><h2>{t['design']}</h2><p>{t['step_3']}</p><p>{t['step_4']}</p><div class="practice">
<div><b>{t['key']}</b>{legend(t,'blank')}</div><figure><figcaption class="north">{arrow}</figcaption>{diagram('blank')}</figure></div></section>
<section class="check"><strong>{t['check']}</strong><p>{t['answer']}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>''',encoding='utf-8')
