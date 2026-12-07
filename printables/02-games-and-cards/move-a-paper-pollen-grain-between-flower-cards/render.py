from pathlib import Path
from html import escape
import re,json
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.5pt/1.47 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.1}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:3mm}header p,.rule{margin-top:1.4mm}.small,footer,figcaption{font-size:10pt}.mat{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:4mm 0 2mm;direction:ltr}.flower{text-align:center;border:.25mm solid #555;border-radius:2mm;padding:1.5mm}.flower svg{width:100%;height:auto;display:block}.flower figcaption{font:700 13pt Arial,sans-serif;margin-bottom:1mm}.token{display:flex;align-items:center;justify-content:center;gap:3mm;margin:6mm 0}.token svg{width:24mm;height:24mm}.check{margin-top:4mm;border-top:.25mm solid #555;padding-top:2.5mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.53}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
def grain():
    return '<ellipse cx="15" cy="15" rx="5.4" ry="4.2" fill="#eee" stroke="#222" stroke-width="1.2"/><path d="M12 15h.2m2.9-1.6h.2m2.9 2h.2m-3 1.2h.2" stroke="#111" stroke-width="1.5" stroke-linecap="round"/>'
def blossom(code,kind,spot):
    petals=''.join(f'<ellipse cx="28" cy="20" rx="6.8" ry="11" transform="rotate({i*72} 28 34)"/>' for i in range(5)) if kind=='round' else '<path d="m28 10 5 11 12-5-5 12 11 6-11 5 5 12-12-5-5 11-5-11-12 5 5-12-11-5 11-6-5-12 12 5Z"/>'
    badge='<circle cx="28" cy="67" r="5"/>' if kind=='round' else '<path d="m28 61 6 11H22Z"/>'
    if spot=='source':
        center='<g transform="translate(13 19)">'+grain()+'</g>'
    else:
        center='<circle cx="28" cy="34" r="7.8" fill="white" stroke-width="1.2"/><circle cx="28" cy="34" r="4.2" stroke-width=".55" fill="none"/>'
    return f'<figure class="flower"><figcaption>{code}</figcaption><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 76" stroke="#222" stroke-width="1" fill="white" aria-hidden="true"><g>{petals}</g>{center}{badge}</svg></figure>'
panel=blossom('A','round','source')+blossom('B','point','target')+blossom('C','round','target')
marker='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 30" aria-hidden="true"><rect x="1" y="1" width="28" height="28" fill="none" stroke="#222" stroke-width=".6" stroke-dasharray="1.5 1"/>'+grain()+'</svg>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());dr='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k]);return re.sub(r'[A-C]',lambda m:f'<bdi>{m.group()}</bdi>',s) if l=='ar' and k in ('model','play','check') else s
    p=P/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{tag}" dir="{dr}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{dr}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('model')}</p><div class="mat">{panel}</div><p class="small">{e('mat')}</p>
<p class="rule">{e('play')}</p><div class="token">{marker}<p>{e('token')}</p></div>
<p class="check">{e('check')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
