from itertools import combinations
from heapq import heappush,heappop
from pathlib import Path
def fastest(times):
    h=[(0,0,0,())]; seen=set()
    while h:
        score,mask,side,moves=heappop(h)
        if (mask,side) in seen: continue
        seen.add((mask,side))
        if mask==15:return score,moves
        here=[i for i in range(4) if bool(mask&(1<<i))==bool(side)]
        for n in (1,2):
            for indexes in combinations(here,n):
                vals=tuple(times[i] for i in indexes)
                heappush(h,(score+max(vals),mask^sum(1<<i for i in indexes),1-side,moves+((side,vals),)))
assert fastest((1,3,6,8))[0]==18
assert fastest((1,3,6,9))[0]==19
assert fastest((1,4,5,8))[0]==19
p=Path(__file__).parent
svg='''<svg viewBox="0 0 460 126" xmlns="http://www.w3.org/2000/svg" dir="ltr" aria-hidden="true"><rect x="6" y="6" width="162" height="114" rx="8" fill="none" stroke="#444" stroke-width="1.5"/><rect x="292" y="6" width="162" height="114" rx="8" fill="none" stroke="#444" stroke-width="1.5"/><path d="M168 52H292M168 76H292" stroke="#444" stroke-width="2"/><text x="87" y="38" text-anchor="middle" font-size="22">A</text><text x="373" y="38" text-anchor="middle" font-size="22">B</text></svg>'''
lantern='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="none" stroke="#222" stroke-width="1.5" d="M8 8V6a4 4 0 018 0v2M6 11l2-3h8l2 3v8H6zM6 11h12M12 13l2 3-2 1-2-1z"/></svg>'
cards=''.join('<div>'+v+'</div>' for v in ('1','3','6','8',lantern))
css='''@page{size:A4;margin:15mm}body{margin:0;color:#191919;font:12pt/1.39 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.15;margin:0 0 3mm}p{margin:0 0 3mm}.sub{font-size:11pt}.board{margin:3mm 0}.board svg{width:100%;height:auto}.key{border-top:1px dashed #777;padding-top:3mm;font-size:11pt}.cut{display:grid;grid-template-columns:repeat(5,23mm);justify-content:center;direction:ltr;gap:3mm}.cut div{border:1px dashed #777;border-radius:2mm;height:13mm;box-sizing:border-box;display:grid;place-items:center;font-size:18pt}.check{margin-top:3mm}'''

import json
from html import escape
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;code={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,sub,intro,move,rule,play,key,answer=map(escape,json.loads(f.read_text()))
 o=p/'editions'/lc;o.mkdir(parents=True,exist_ok=True)
 fonts='html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'
 (o/'source.html').write_text(f'''<!doctype html><html lang="{code}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}{fonts}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><p><strong>{move}</strong> {rule}</p><div class="board">{svg}</div><p>{play}</p><div class="key"><p><strong>{key}</strong> {answer}</p></div><div class="cut">{cards}</div></html>''',encoding='utf-8')
