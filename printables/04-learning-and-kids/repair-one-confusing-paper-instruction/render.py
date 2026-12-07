from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:white;color:#181818}
main{width:210mm;max-width:100%;padding:11.5mm 13mm;font:10.6pt/1.41 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:12pt;margin-bottom:.8mm}
header{padding-bottom:2mm;border-bottom:.3mm solid #333}.summary{font-size:11.4pt;margin-top:.6mm}.print{font-size:9.5pt;margin-top:1.2mm}
section{margin-top:3.8mm;break-inside:avoid}.pair{display:flex;justify-content:space-around;align-items:flex-start;gap:4mm;margin-block:1.4mm}
figure{margin:0;flex:1;text-align:center}svg{width:42mm;height:27mm;display:block;margin:auto}figcaption{font-size:8.9pt;margin-top:.35mm}
.note{font-size:9.8pt}.line{height:7mm;border-bottom:.2mm solid #888}
.check{border-top:.25mm solid #555;padding-top:1.4mm}.footer{font-size:8pt;margin-top:2.4mm}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def diagram(kind, sample=False):
    w,h=126,81
    shape='<polygon points="63,50 52,70 74,70"/>' if kind=='triangle' else '<rect x="53" y="9" width="20" height="20"/>'
    if not sample:mark=''
    elif kind=='triangle':mark='<circle cx="63" cy="19" r="3" fill="#181818"/>'
    else:mark='<path d="M53 61h20"/>'
    assert kind in ('triangle','square')
    return f'<svg viewBox="0 0 {w} {h}" aria-hidden="true"><g fill="none" stroke="#333" stroke-width="1.2"><rect x="1" y="1" width="124" height="79"/><path d="M42 1V80 M84 1V80 M1 40H125"/></g><g fill="none" stroke="#181818" stroke-width="2.4">{shape}{mark}</g></svg>'
def pair(kind, text, samples):
    return '<div class="pair">'+''.join(f'<figure>{diagram(kind,s)}<figcaption>{escape(t)}</figcaption></figure>' for t,s in zip(text,samples))+'</div>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    p1=pair('triangle',t['first_captions'],(False,False))
    p2=pair('triangle',t['second_captions'],(False,True))
    p3=pair('square',t['second_captions'],(False,True))
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    s=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['first']}</h2><p>{t['first_text']}</p>{p1}<p class="note">{t['why']}</p></section>
<section><h2>{t['second']}</h2><p>{t['second_text']}</p>{p2}</section>
<section><h2>{t['third']}</h2><p>{t['third_text']}</p><p>{t['rewrite']}</p><div class="line"></div><div class="line"></div>{p3}<p class="note">{t['model']}</p></section>
<section class="check"><p>{t['recap']}</p></section><p class="footer"><bdi>AwesomeA4 · CC0 1.0</bdi></p></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(s,encoding='utf-8')
