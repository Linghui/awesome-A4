from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
def lamp(x,y,name):
 return f'<circle cx="{x}" cy="{y}" r="11" fill="white"/><path d="M{x-6} {y-6}l12 12m0-12-12 12"/><text x="{x}" y="{y-15}" text-anchor="middle" font-size="12" fill="#222" stroke="none">{name}</text>'
def diagram(parallel):
 # Left-side battery symbol separates wires correctly. Junctions are filled.
 src='M21 24V72m0 12v48M10 72h22m-18 12h14'
 if parallel:
  # Break the lower return rail at the battery plates, below the junction.
  wires='M21 24V118m0 12v15M10 118h22m-18 12h14M21 24h29m26 0h26m22 0h34v121H21M158 91h-34m-22 0h-81'
  devices=lamp(113,24,'A')+lamp(113,91,'B')
  dots='<circle cx="21" cy="91" r="2.6" fill="#222"/><circle cx="158" cy="91" r="2.6" fill="#222"/>'
 else:
  wires=src+'M21 24h29m26 0h26m22 0h34v108h-34m-22 0H21'
  devices=lamp(113,24,'A')+lamp(113,132,'B');dots=''
 switch='<circle cx="50" cy="24" r="2.2" fill="white"/><circle cx="76" cy="24" r="2.2" fill="white"/><path d="M52 23l19-11"/>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 178 160" dir="ltr" aria-hidden="true" stroke="#222" stroke-width="1.7" fill="none"><path d="{wires}"/>{devices}{switch}{dots}</svg>'
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.2;margin:0 0 3mm}h2{font-size:12pt;margin:0 0 2mm}.sub{font-size:11pt}p{margin:0 0 3.8mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.pair section{border:1px solid #aaa;border-radius:2mm;padding:3mm}.pair svg{display:block;width:100%;max-height:63mm}.pair h2{text-align:center}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,h2,strong){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;code={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,sub,intro,play,key,ans,replay,a,b=map(escape,json.loads(f.read_text()))
 o=p/'editions'/lc;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{code}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="pair"><section><h2>{a}</h2>{diagram(False)}</section><section><h2>{b}</h2>{diagram(True)}</section></div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''')
