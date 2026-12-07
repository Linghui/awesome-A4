from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
coords=dict(L=(0,1),A=(1,0),B=(1,1),C=(1,2),D=(2,0),E=(2,1),F=(2,2),G=(3,0),H=(3,1),I=(3,2),R=(4,1))
edges='LA LB LC AB BC AD BE CF DE EF DG EH FI GH HI GR HR IR AE CE EG EI'.split()
def board():
    p={k:(15+x*34,19+y*27) for k,(x,y) in coords.items()}
    lines=''.join(f'<line x1="{p[a][0]}" y1="{p[a][1]}" x2="{p[b][0]}" y2="{p[b][1]}"/>' for a,b in edges)
    nodes=''.join(f'<circle cx="{x}" cy="{y}" r="7.3"/><text x="{x}" y="{y+1.75}">{k}</text>' for k,(x,y) in p.items())
    return f'''<svg width="166mm" height="84mm" viewBox="0 0 166 84" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">
<g stroke="#454545" stroke-width=".72">{lines}</g>
<g fill="white" stroke="#111" stroke-width=".54" font-family="Arial" font-size="5.35" text-anchor="middle">{nodes}</g>
<path d="M87 8h39m-6-3 6 3-6 3" fill="none" stroke="#333" stroke-width=".6"/></svg>'''
def token(n):
    if n==0:
        shape='<path d="M16 24c-3-2-2-7 3-10l-.2-7c0-2 1-3 2-1l2 7 1-7c.3-2 1.8-2 2-.2l-.2 8c3 1 5 3 5 6 0 4-2 5-4 5H16Z" fill="white" stroke="#111" stroke-width="1.2"/><circle cx="26.4" cy="18" r=".8"/>'
    else:
        shape='<path d="M12 11h8l3 3h6v7c0 3-5 5-9 3h-4c-3 0-4-4-4-6Z" fill="white" stroke="#111" stroke-width="1.2"/><path d="m12 11-1 6 4 1 1-5" fill="none" stroke="#111" stroke-width="1"/><circle cx="22" cy="17" r=".8"/>'
    return f'<svg viewBox="0 0 42 32" width="21mm" height="16mm" aria-hidden="true">{shape}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11.8pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 14mm}h1,p,figure{margin:0}h1{font-size:22pt;line-height:1.16}header{border-bottom:.25mm solid;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.9mm}.small,footer{font-size:9.7pt}.board{text-align:center;margin:1mm 0}.board svg{display:block;margin:auto}.board text{stroke:none;fill:black}.line{margin:2.7mm 0}.sample{border-top:.25mm solid #888;border-bottom:.25mm solid #888;padding:2mm 0;margin:3mm 0}.tokens{display:grid;grid-template-columns:repeat(4,25mm);gap:5mm;margin-top:1mm;justify-content:center}.token{border:.25mm dashed #555;display:grid;place-items:center;padding:1mm;line-height:1.25}.token span{font-size:9.5pt;padding-bottom:1mm;text-align:center}footer{margin-top:3mm}.rtl{font:11.35pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr'
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    cut=''.join(f'<div class="token">{token(i)}<span>{e("hare" if i==0 else "dog")}</span></div>' for i in range(4))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('setup')}</p><figure class="board">{board()}</figure>
<p class="line">{e('move')}</p><p class="line">{e('win')}</p><p class="small sample">{e('example')}</p>
<p class="small">{e('cut')}</p><div class="tokens">{cut}</div>
<footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
