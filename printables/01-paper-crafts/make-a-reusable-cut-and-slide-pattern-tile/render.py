from pathlib import Path
import json
from html import escape
from xml.etree import ElementTree
edge=[(6,0),(6,8),(12,14),(4,21),(10,29),(6,35),(6,43)]
W=42
def points(ps):return ' '.join(f'{x},{y}' for x,y in ps)
narrow=[*edge,(0,43),(0,0)]
translated=[(x+W,y) for x,y in edge]
assert [(x-W,y) for x,y in translated]==edge
final=[*edge,*reversed(translated)]
def panel():
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 168 53" dir="ltr" aria-hidden="true"><g fill="none" stroke="#222" stroke-width=".55" stroke-linejoin="round">']
 p+=['<g transform="translate(4 5)"><rect width="42" height="43"/><polyline points="'+points(edge)+'" stroke-dasharray="1.25 .95"/></g>']
 p+=['<g transform="translate(60 5)"><polygon points="'+points(final)+'"/><path d="M42 0v43" stroke-dasharray="1.1 .8"/><path d="M18 23H37m-3-2 3 2-3 2"/></g>']
 p+=['<g transform="translate(115 4) scale(.52)">'+''.join(f'<polygon transform="translate({W*j} {43*i})" points="{points(final)}"/>' for i in range(2) for j in range(2))+'</g>']
 p+=['</g></svg>'];s=''.join(p);ElementTree.fromstring(s);return s
style='''@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:12.5pt/1.40 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.09;margin:0 0 4mm}p{margin:3.5mm 0}.diagrams{direction:ltr;margin-top:4mm}.diagrams svg{width:100%;height:auto;display:block}.steps{display:flex;direction:ltr;text-align:center;margin:1mm 0 3mm;font-weight:600}.steps span{width:33.33%}.check{border-top:1px dashed #666;padding-top:2.5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,*labels=map(escape,ls)
 steps='<div class="steps">'+''.join(f'<span dir="{dr}">{x}</span>' for x in labels)+'</div>'
 s=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><p>{c}</p><p class="check">{d}</p><div class="diagrams">{steps}{panel()}</div></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(s)
