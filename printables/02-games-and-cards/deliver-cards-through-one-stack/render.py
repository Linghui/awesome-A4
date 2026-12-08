from pathlib import Path
from html import escape as esc
from itertools import permutations
import json
from dataclasses import dataclass
p=Path(__file__).parent
def moves(order,cap=4):
    pile=[]; j=0; steps=[]
    for need in order:
        while not pile or pile[-1]!=need:
            if j==4 or len(pile)==cap:return None
            x='ABCD'[j];pile.append(x);j+=1;steps.append('+'+x)
        steps.append('−'+pile.pop())
    return steps
assert moves('BDCA')==['+A','+B','−B','+C','+D','−D','−C','−A']
assert moves('CADB') is None
assert moves('DCBA') and moves('DCBA',3) is None
assert sum(moves(t) is not None for t in permutations('ABCD'))==14
svg=['<svg xmlns="http://www.w3.org/2000/svg" dir="ltr" viewBox="0 0 480 165" aria-hidden="true">']
for x,k in [(10,'I'),(182,'II'),(354,'III')]:
 svg.append(f'<rect x="{x}" y="5" width="116" height="148" rx="7" stroke="#555" fill="none"/><text x="{x+58}" y="29" text-anchor="middle" font-size="17">{k}</text><rect x="{x+21}" y="55" width="74" height="63" rx="4" stroke="#aaa" stroke-dasharray="4 3" fill="none"/>')
for x in (137,309):svg.append(f'<path d="M{x} 81h34m-8-6 8 6-8 6" fill="none" stroke="#333" stroke-width="1.7"/>')
svg=''.join(svg)+'</svg>'
cards=''.join(f'<div>{ch}</div>' for ch in 'ABCD')
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12pt/1.38 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.15;margin:0 0 3mm}p{margin:0 0 3mm}.small{font-size:11pt}.board{margin:2mm 0}.board svg{width:100%;display:block}.cut{display:grid;grid-template-columns:repeat(4,26mm);justify-content:center;gap:4mm;direction:ltr}.cut div{display:grid;place-items:center;height:22mm;border:1px dashed #888;border-radius:1.5mm;font-size:19pt}footer{border-top:1px dashed #777;padding-top:3mm;margin-top:4mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
def render(v,lc):
 title,sub,setup,turn,rule,play,check,answer,replay=map(esc,v)
 dr='rtl' if lc=='ar' else 'ltr'; loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 return f'''<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="small">{sub}</p><p>{setup}</p><p><strong>{turn}</strong> {rule}</p><div class="board">{svg}</div><p>{play}</p><div class="cut">{cards}</div><footer><p><strong>{check}</strong> {answer}</p><p class="small">{replay}</p></footer></html>'''
for src in sorted((p/'translations').glob('*.json')):
 lc=src.stem
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(render(json.loads(src.read_text()),lc))
