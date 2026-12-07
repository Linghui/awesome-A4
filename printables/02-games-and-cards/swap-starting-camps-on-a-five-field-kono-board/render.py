from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:10.5pt/1.33 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 14mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.13}header{border-bottom:.25mm solid #777;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.9mm}.small,footer{font-size:9.1pt}.board svg{display:block;margin:1mm auto}.line{margin:1.7mm 0}.sample{border:.25mm solid #777;padding:1.5mm 2mm;margin:2mm 0 3mm}.tiles{direction:ltr;display:grid;grid-template-columns:repeat(7,18.5mm);margin:1mm auto;justify-content:center}.tile{height:18.5mm;border-right:.25mm dashed #444;border-bottom:.25mm dashed #444;display:grid;place-items:center}.tile:nth-child(-n+7){border-top:.25mm dashed #444}.tile:nth-child(7n+1){border-left:.25mm dashed #444}.rtl{font:10.5pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:2mm}"""
def mark(t,x,y,r,width=.65):
    if t=='circle':return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#111" stroke-width="{width}" fill="white"/>'
    return f'<path d="M{x} {y-r}L{x+r} {y+r*.75}H{x-r}Z" stroke="#111" stroke-width="{width}" fill="white"/>'
def board():
    def lab(x,y,t):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="4.2">{t}</text>'
    s=''
    for c in range(5):s+=lab(15+20*c,5,chr(65+c))
    for r in range(5):
        s+=lab(5,13+20*r,r+1)
        s+=f'<path d="M15 {11+20*r}H95 M{15+20*r} 11V91" stroke="#bbb" stroke-width=".30"/>'
    for r in range(4):
        for c in range(4):
            x=15+20*c;y=11+20*r
            s+=f'<path d="M{x} {y}l20 20 M{x+20} {y}l-20 20" stroke="#777" stroke-width=".32" stroke-dasharray="1.5 1.5"/>'
    for r in range(5):
        for c in range(5):
            x=15+20*c;y=11+20*r
            if r==0 or r==1 and c in (0,4):s+=mark('circle',x,y,3.8,.57)
            elif r==4 or r==3 and c in (0,4):s+=mark('triangle',x,y,4.2,.57)
            else:s+=f'<circle cx="{x}" cy="{y}" r="1.25" fill="#444"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="111mm" height="98mm" viewBox="0 0 111 98" direction="ltr" aria-hidden="true">{s}</svg>'
def tile(t):
    return f'<div class="tile"><svg width="14mm" height="14mm" viewBox="0 0 14 14" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{mark(t,7,7,4.35)}</svg></div>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p class="line">{e('setup')}</p><figure class="board">{board()}</figure>
<p class="line">{e('move')}</p><p class="line">{e('end')}</p><p class="small sample">{e('example')}</p>
<p class="small">{e('cut')}</p><div class="tiles">{tile('circle')*7+tile('triangle')*7}</div><footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>''',encoding='utf-8')
