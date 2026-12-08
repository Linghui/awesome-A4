from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def walk(lengths,count):
 x=y=0;path=[];dirs=((1,0),(0,1),(-1,0),(0,-1))
 for i in range(count):
  d=lengths[i%len(lengths)];a,b=dirs[i%4];x+=a*d;y+=b*d;path.append((x,y))
 return path
one=walk([1,2,3],12);two=walk([1,2,3,4],8)
assert (0,0) not in one[:-1] and one[-1]==(0,0)
assert two[3]==(-2,-2) and two[7]==(-4,-4)
assert all(-6<=x<=4 and -6<=y<=4 for x,y in one+two)
def grid():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 146 109" dir="ltr" aria-hidden="true"><path d="']
 for i in range(11):
  y=8+9*i;x=20+9*i;s.append(f'M20 {y}h90 M{x} 8v90 ')
 s+=['" stroke="#777" stroke-width=".42" fill="none"/><circle cx="74" cy="62" r="2.5" stroke="#222" stroke-width=".86" fill="white"/><path d="M75 60.6h5m-1.5-1.2 1.5 1.2-1.5 1.2" stroke="#222" stroke-width=".7" fill="none"/></svg>']
 h=''.join(s);ET.fromstring(h);return h
style='''@page{size:A4;margin:15mm}body{margin:0;color:#161616;font:12.4pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.1;margin:0 0 4mm}p{margin:3.4mm 0}.grid svg{display:block;width:131mm;height:auto;margin:2.4mm auto}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 if l=='ar':
  def bi(s):return re.sub(r'1، 2، 3(?:، 4)?',lambda m:'<bdi dir="ltr">'+m[0].replace('،',',')+'</bdi>',s)
  b,c,d=map(bi,(b,c,d))
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="grid">{grid()}</div><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
