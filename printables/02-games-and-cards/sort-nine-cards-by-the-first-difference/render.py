from pathlib import Path
p=Path(__file__).parent
cards=['AC','BA','A','CA','ABC','B','C','AB','BBC']
def index(order):return {k:i for i,k in enumerate(order)}
def sorted_ids(order):
 ranks=index(order)
 return sorted(range(1,len(cards)+1),key=lambda i:tuple(ranks[ch] for ch in cards[i-1]))
assert sorted_ids('ABC')==[3,8,5,1,6,2,9,7,4]
assert sorted_ids('CBA')==[7,4,6,9,2,3,1,8,5]
def mark(c,x,y,scale=1):
 shape={'A':'<circle r="7"/>','B':'<path d="M0-8l8 14h-16z"/>','C':'<rect x="-6.5" y="-6.5" width="13" height="13"/>'}[c]
 return f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="#151515" stroke-width="1.55">{shape}</g>'
def symbols(s):
 return '<svg class="mini" viewBox="0 0 68 20" dir="ltr" xmlns="http://www.w3.org/2000/svg">'+''.join(mark(ch,(i+1)*17-6,10,.74) for i,ch in enumerate(s))+'</svg>'
def board():
 z=['<svg viewBox="0 0 500 228" dir="ltr" xmlns="http://www.w3.org/2000/svg"><path d="M1 1h498v226H1zM167 1v226M333 1v226M1 76h498M1 152h498" stroke="#666" fill="none" stroke-dasharray="4 3"/>']
 for i,s in enumerate(cards):
    x,y=(i%3)*166,(i//3)*76
    z.append(f'<text x="{x+15}" y="{y+20}" font-size="13" fill="#1a1a1a">{i+1}</text>')
    for j,ch in enumerate(s): z.append(mark(ch,x+84+31*(j-(len(s)-1)/2),y+42,1.42))
 return ''.join(z)+'</svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#181818;font:12.2pt/1.4 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 3.5mm}.small{font-size:10.8pt}.mini{display:inline-block;width:22mm;height:5.7mm;vertical-align:middle;direction:ltr}.cards svg{display:block;width:100%;max-height:84mm;margin:3mm 0}footer{border-top:1px dashed #777;padding-top:3mm;margin-top:5mm}footer p{margin:0 0 2mm}'

from html import escape
import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,setup,r1,join,r2,end,play,prefix,key,replay=map(escape,v)
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 one=', '.join(map(str,sorted_ids('ABC')))
 two=', '.join(map(str,sorted_ids('CBA')))
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,strong){{font-weight:400}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro} <bdi dir="ltr">{symbols('ABC')}</bdi></p><p>{setup} <bdi dir="ltr">{symbols('A')}</bdi> {r1} <bdi dir="ltr">{symbols('AB')}</bdi>{join} <bdi dir="ltr">{symbols('AB')}</bdi> {r2} <bdi dir="ltr">{symbols('BA')}</bdi>{end}</p><div class="cards">{board()}</div><p>{play} <bdi dir="ltr">{symbols('CBA')}</bdi> {prefix}</p><footer><p><strong>{key}</strong> <bdi dir="ltr">1: {one}.</bdi> <bdi dir="ltr">2: {two}.</bdi></p><p class="small">{replay}</p></footer></html>''')
