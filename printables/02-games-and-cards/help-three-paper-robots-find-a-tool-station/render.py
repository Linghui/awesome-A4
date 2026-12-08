from pathlib import Path
from html import escape
from itertools import permutations
import json,re
robot={'A':'123','B':'132','C':'213'}
station={'1':'BAC','2':'ACB','3':'CBA'}
hold={};tried={r:set() for r in robot}
while len(hold)<3:
 bids={s:[r] for s,r in hold.items()}
 for r in robot.keys()-set(hold.values()):
  s=next(q for q in robot[r] if q not in tried[r]);tried[r].add(s)
  bids.setdefault(s,[]).append(r)
 hold={s:min(rs,key=station[s].index) for s,rs in bids.items()}
assert hold=={'1':'B','2':'A','3':'C'}
def stable(p):
 assigned=dict(zip('ABC',p));held={s:r for r,s in assigned.items()}
 return not any(robot[r].index(s)<robot[r].index(assigned[r]) and station[s].index(r)<station[s].index(held[s]) for r in robot for s in station)
assert [p for p in permutations('123') if stable(p)]==[('2','1','3')]
style='''@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:12.6pt/1.42 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 4mm}p{margin:3.4mm 0}.tables{display:flex;gap:8mm;direction:ltr;margin:4mm 0}table{width:50%;border-collapse:collapse}td,th{border:.25mm solid #444;text-align:center;padding:1.6mm}th{font-size:10.5pt}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
def table(a,b,rows):
 return f'<table><thead><tr><th>{a}</th><th>{b}</th></tr></thead><tbody>'+''.join(f'<tr><td>{c}</td><td> {" · ".join(rule)} </td></tr>' for c,rule in rows.items())+'</tbody></table>'
for f in sorted(Path('translations').glob('*.json')):
 loc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d,ls=json.loads(f.read_text());t,a,b,c,d=map(escape,(t,a,b,c,d))
 if loc=='ar':
  a,d=(re.sub(r'(?:[ABC]–[123]|[ABC]|[123])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) for s in (a,d))
 h=table(*map(escape,ls[:2]),robot)+table(*map(escape,ls[2:]),station)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="tables">{h}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p></html>'
 q=Path('editions')/loc;q.mkdir(parents=True,exist_ok=True);(q/'source.html').write_text(out)
