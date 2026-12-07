"""Render the A4 interactive figure and answer panel for all locales."""
import json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
def svg(w,h,s):
    return f'<svg aria-hidden="true" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" direction="ltr" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
def diagram():
    s=""""""
    for x,mass,filled in ((1,680,True),(85,180,False)):
        s+=f'<g transform="translate({x} 0)" stroke="#333" stroke-width=".6">'
        s+='<rect x="5" y="2" width="66" height="62" rx="4" fill="white"/>'
        s+=f'<path d="M22 17H55L51 43H26Z" fill="{"#d7d7d7" if filled else "white"}"/>'
        s+='<rect x="20" y="14" width="37" height="4" rx="1.4" fill="white"/><path d="M15 43H62V59H15Z" fill="white"/><rect x="22" y="46" width="33" height="9" rx="1.4" fill="white"/>'
        s+=f'<text x="38.5" y="52.5" font-size="5.4" text-anchor="middle" stroke="none" fill="#111">{mass} g</text></g>'
    return svg(162,67,s)
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11.4pt/1.31 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif}
main{width:210mm;padding:12mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.13}h2{font-size:12.1pt;margin-bottom:.7mm}
header{border-bottom:.3mm solid #666;padding-bottom:2.6mm;margin-bottom:3mm}.summary{margin:1mm 0}.small,footer{font-size:9pt}
.questions{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin:3mm 0}.box{border:.26mm solid #777;padding:2.2mm}.answers{border:.32mm dashed #666;padding:2.7mm;margin:3mm 0}.answers section+section{margin-top:2mm}
svg{display:block;margin:1mm auto 0;max-width:100%}.rtl{font:11.1pt/1.38 'Noto Sans Arabic','Noto Sans',sans-serif}footer{border-top:.25mm solid #aaa;margin-top:3mm;padding-top:1.5mm}bdi{unicode-bidi:isolate}"""
for f in (root/'translations').glob('*.json'):
    lang=f.stem;t=json.loads(f.read_text())
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang);d='rtl' if lang=='ar' else 'ltr'
    o=root/'editions'/lang;o.mkdir(parents=True,exist_ok=True)
    def k(key):
        s=escape(t[key])
        if d=='rtl': s=re.sub(r'680 − 180 = 500',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s)
        return s
    def section(h,b,cls=""):
        return f'<section class="{cls}"><h2>{k(h)}</h2><p>{k(b)}</p></section>'
    doc=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{k('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{k('title')}</h1><p class="summary">{k('summary')}</p><p class="small">{k('instructions')}</p></header>
{section('setuphead','setup')}<figure>{diagram()}</figure>
<div class="questions">{section('q1head','q1','box')}{section('q2head','q2','box')}</div>
<div class="answers">{section('answerhead','answer')}{section('reasonhead','reason')}</div>
{section('replayhead','replay')}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
    (o/'source.html').write_text(doc,encoding='utf-8')
