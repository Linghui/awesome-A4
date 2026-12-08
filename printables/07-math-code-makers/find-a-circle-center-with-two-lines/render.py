from pathlib import Path
from math import cos,sin,pi,sqrt
p=Path(__file__).parent
R=53
def diagram(turn):
    c,s=cos(turn*pi/180),sin(turn*pi/180)
    def xy(x,y): return (105+c*x-s*y,77+s*x+c*y)
    def q(a): return ' '.join(f'{v:.2f}' for v in xy(*a))
    def path(coords,extra=''):
        return f'<path d="M{"L".join(map(q,coords))}" {extra}/>'
    def label(name,x,y):
        u,v=xy(x,y);return f'<text x="{u:.2f}" y="{v:.2f}" font-size="10" text-anchor="middle" fill="#222" stroke="none">{name}</text>'
    def point(x,y,r):
        u,v=xy(x,y);return f'<circle cx="{u:.2f}" cy="{v:.2f}" r="{r}" fill="#222" stroke="none"/>'
    a=sqrt(R*R-27*27); b=sqrt(R*R-29*29)
    assert abs(a*a+27*27-R*R)<1e-8 and abs(b*b+29*29-R*R)<1e-8
    return ''.join(['<svg viewBox="35 12 140 130" xmlns="http://www.w3.org/2000/svg" dir="ltr" fill="none" stroke="#202020" stroke-width="1.45">',path([(-a,-27),(a,-27)]),path([(29,-b),(29,b)]),path([(0,-41),(0,33)],'stroke-dasharray="3 3"'),path([(-36,0),(44,0)],'stroke-dasharray="3 3"'),path([(0,-21),(6,-21),(6,-27)]),path([(23,0),(23,6),(29,6)]),path([(-22,-30),(-22,-24)]),path([(22,-30),(22,-24)]),path([(26,-20),(32,-20)]),path([(26,20),(32,20)]),point(-a,-27,2.1),point(a,-27,2.1),point(29,-b,2.1),point(29,b,2.1),point(0,0,2),label('P',-22,-35),label('Q',19,27),label('X',-8,15),'</svg>'])
css='@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:13pt/1.42 "Noto Sans",sans-serif}h1{font-size:25pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 4mm}.small{font-size:11pt}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;margin:5mm 0}.pair section{border:1px solid #999;border-radius:2mm;padding:3mm}.pair h2{font-size:12pt;margin:0}svg{display:block;width:100%}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:5mm}'

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,h1,h2,play,extra,key,ans,credit=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}.pair h2{{direction:{dr}}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro}</p><div class="pair"><section><h2>{h1}</h2>{diagram(0)}</section><section><h2>{h2}</h2>{diagram(28)}</section></div><p>{play}</p><p>{extra}</p><footer><p><strong>{key}</strong> {ans}</p><p class="small">{credit}</p></footer></html>''')
