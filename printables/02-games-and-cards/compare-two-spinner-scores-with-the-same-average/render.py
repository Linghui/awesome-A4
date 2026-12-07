from pathlib import Path
from html import escape
from math import sin,cos,pi
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:10.7pt/1.37 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:12mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.8mm}.small,footer{font-size:9.4pt}.spinner{margin:2mm 0;text-align:center}.spinner svg{display:block;margin:auto}.line{margin:2mm 0}.key{border-top:.25mm dashed #888;padding-top:2mm;margin:2.7mm 0}.deck{display:grid;grid-template-columns:repeat(4,22mm);justify-content:center;gap:3mm;margin:1mm 0 2mm}.tile{border:.3mm dashed #555;height:21mm;display:grid;place-items:center}.rtl{font:10.4pt/1.5 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:2.5mm}"""
def icon(shape,x,y,r):
    if shape=='circle':return f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="#111" stroke-width=".66"/>'
    pts=[]
    for i in range(10):
        a=-pi/2+i*pi/5;k=r if i%2==0 else r*.44
        pts.append(f"{x+k*cos(a):.2f},{y+k*sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="white" stroke="#111" stroke-width=".66"/>'
def dial():
    g='<circle cx="39" cy="39" r="33" fill="white" stroke="#222" stroke-width=".60"/><path d="M39 6V72 M6 39H72" stroke="#666" stroke-width=".48"/><circle cx="39" cy="39" r="1" fill="#111"/>'
    for x,y,t in ((24,24,'circle'),(54,24,'circle'),(24,54,'circle'),(54,54,'star')):
        g+=icon(t,x,y,5.5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="78mm" height="78mm" viewBox="0 0 78 78" aria-hidden="true">{g}</svg>'
def tiles():
    e=lambda t:f'<div class="tile"><svg width="15mm" height="15mm" viewBox="0 0 15 15" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{icon(t,7.5,7.5,4.8)}</svg></div>'
    return ''.join(e(t) for t in ('circle','circle','circle','star'))
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('setup')}</p><figure class="spinner">{dial()}</figure><p class="line">{e('rules')}</p>
<p class="line">{e('try')}</p><p class="key">{e('check')}</p><p class="small">{e('note')}</p>
<p class="small line">{e('cut')}</p><div class="deck" aria-hidden="true">{tiles()}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
