from pathlib import Path
p=Path(__file__).parent
from itertools import product
S='RRRTSTXSSXXSTRTX';end='RRTTSSXXSXTSTRRX'
def move(s,a):
 ax,i,d=a;out=list(s);line=[4*i+j if ax=='R' else 4*j+i for j in range(4)]
 for j,k in enumerate(line):out[line[(j+d)%4]]=s[k]
 return ''.join(out)
M=[(a,i,k)for a,i,k in product('RC',range(4),(-1,1))]
trials=[(a,b) for a in M for b in M if a[0]!=b[0] and move(move(S,a),b)==end]
assert trials==[(('R',1,1),('C',2,-1))] and all(move(S,a)!=end for a in M)
assert move(move(S,('C',2,-1)),('R',1,1))[2]=='X'  # reverse leaves cross in top row, column 3
def mark(c,x,y,sc=1):
 z={'R':'<circle cx="0" cy="0" r="6.1"/>','T':'<path d="M0 -6.8l6.5 12h-13z"/>','S':'<rect x="-5.6" y="-5.6" width="11.2" height="11.2"/>','X':'<path d="M-5 -5l10 10m0-10l-10 10"/>'}[c]
 return f'<g transform="translate({x} {y}) scale({sc})" stroke="#181818" stroke-width="1.65" fill="none">{z}</g>'
def grid(s):
 z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 143" dir="ltr" aria-hidden="true"><rect x="27" y="22" width="104" height="104" stroke="#222" stroke-width="1.2" fill="none"/><path d="M53 22v104m26 -104v104m26 -104v104M27 48h104m-104 26h104m-104 26h104" stroke="#888" fill="none"/>']
 for i in range(4):
  z.append(f'<text x="{40+26*i}" y="16" font-size="10" text-anchor="middle">{i+1}</text><text x="17" y="{40+26*i}" font-size="10" text-anchor="middle">{i+1}</text>')
 for i,c in enumerate(s):z.append(mark(c,40+26*(i%4),35+26*(i//4)))
 return ''.join(z)+'</svg>'
demo='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 230 43" dir="ltr" aria-hidden="true"><path d="M6 11h85v22H6zM27 11v22m21-22v22m21-22v22M137 11h85v22h-85zM158 11v22m21-22v22m21-22v22" stroke="#777" fill="none"/><path d="M105 22h20m-5-4 5 4-5 4" stroke="#161616" fill="none" stroke-width="1.5"/>'+''.join(mark(c,o+i*21,22,.84) for o,row in [(16,'TRSX'),(147,'XTRS')] for i,c in enumerate(row))+'</svg>'
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.8pt/1.4 "Noto Sans",sans-serif}h1{font-size:25pt;font-weight:400;margin:0 0 3mm}.sub{font-size:11pt}p{margin:0 0 4mm}.demo{width:120mm;max-width:100%;margin:auto}.boards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0;direction:ltr}.boards section{border:1px solid #aaa;padding:3mm}.boards h2{font-size:11pt;margin:0}.boards svg{max-width:66mm;margin:auto}svg{width:100%;display:block}footer{border-top:1px dashed #888;padding-top:4mm;margin-top:6mm}'''

import json
from html import escape
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; values=json.loads(f.read_text())
 title,sub,intro,start,target,play,answer,replay=map(escape,values)
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 direction='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}.boards h2{{direction:{direction}}}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="demo">{demo}</div><div class="boards"><section><h2>{start}</h2>{grid(S)}</section><section><h2>{target}</h2>{grid(end)}</section></div><p>{play}</p><footer><p>{answer}</p><p>{replay}</p></footer></html>''')
