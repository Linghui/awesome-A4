from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
RING=('A1','A2','A3','SA','B1','B2','B3','SB')
centers={'A1':(49,61),'A2':(80,61),'A3':(111,61),'SA':(145,44),
         'B1':(111,26),'B2':(80,26),'B3':(49,26),'SB':(15,44)}
edgepaths={
 ('A1','A2'):'M61 61H67',('A2','A3'):'M92 61H98',
 ('A3','SA'):'M123 61H127L132 55',('SA','B1'):'M132 34L127 26H124',
 ('B1','B2'):'M99 26H93',('B2','B3'):'M68 26H62',
 ('B3','SB'):'M37 26H32L28 34',('SB','A1'):'M28 56L33 61H36'
}
assert set(edgepaths)==set(zip(RING,RING[1:]+RING[:1]))
stack_cue = '<svg viewBox="0 0 30 24" direction="ltr" aria-hidden="true"><rect x="4" y="1" width="22" height="22" rx="5" fill="none" stroke="#555" stroke-width=".85"/><circle cx="13" cy="11" r="7.2" fill="white" stroke="#333" stroke-width=".8"/><circle cx="17" cy="13" r="7.2" fill="white" stroke="#222" stroke-width=".8"/></svg>'
def board(t):
    pits=[]
    for k in RING:
        x,y=centers[k]
        if k[0]=='S':
            pits.append(f'<rect class="store" data-space="{k}" x="{x-11.5}" y="22.5" width="23" height="43" rx="2" fill="white" stroke="#222" stroke-width=".62"/><text x="{x}" y="20" text-anchor="middle" font-size="4.35">{k[1]}</text>')
        else:
            pits.append(f'<rect class="pit" data-space="{k}" x="{x-11}" y="{y-12}" width="22" height="24" rx="4.4" fill="white" stroke="#222" stroke-width=".62"/><text x="{x}" y="{y+1.45}" text-anchor="middle" font-size="4.25">{k}</text>')
    arrows=''.join(f'<path class="move" data-from="{a}" data-to="{b}" d="{p}" stroke="#252525" stroke-width=".66" fill="none" marker-end="url(#arrow)"/>' for (a,b),p in edgepaths.items())
    return f'<svg class="board" viewBox="0 0 160 80" direction="ltr" font-family="sans-serif" role="img" aria-label="{escape(t["summary"])}"><defs><marker id="arrow" viewBox="0 0 5 5" refX="4.5" refY="2.5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L5 2.5 0 5Z" fill="#252525"/></marker></defs>{"".join(pits)}{arrows}</svg>'
dots=''.join(f'<circle class="counter" cx="{14+22*i}" cy="10.6" r="8.5" stroke="#343434" stroke-width=".46" fill="none"/>' for i in range(12))
assert 14+22*11+8.5<274
tokens=f'<svg class="tokens" viewBox="0 0 274 21.2" direction="ltr" aria-hidden="true">{dots}</svg>'
CSS='''@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:10.4pt/1.31 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:297mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:22.4pt;line-height:1.26}h2{font-size:11.55pt;margin-bottom:.5mm}header{border-block-end:.38mm solid #333;padding-bottom:2.15mm;margin-bottom:2.7mm}.print{font-size:8.65pt;margin-top:.7mm}.layout{display:grid;grid-template-columns:160mm minmax(0,1fr);gap:4.6mm;align-items:start}.rules section+section{margin-top:1.6mm}.setupcue{display:flex;align-items:center;gap:1.8mm;margin-top:1mm;font-size:9.2pt}.setupcue svg{width:11mm;flex:none}.drawing{border:.25mm solid #777;padding:2mm 2.3mm}.board{width:100%;height:auto;display:block;direction:ltr}.boardhead{display:flex;justify-content:space-between;gap:4mm;font-size:9.2pt}.drawing p:last-child{font-size:9.2pt}.storekey{border-block-start:.24mm solid #888;padding-top:1.6mm;display:flex;gap:2.1mm}.counters{border-block-start:.42mm dashed #666;margin-top:3mm;padding-top:1.45mm;font-size:9.4pt}.tokens{width:100%;height:auto;display:block;margin-top:1.2mm}footer{font-size:8.15pt;margin-top:1.2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.43}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  s=escape(d[k])
  return re.sub(r'(?<![A-Za-z])[AB](?:[123])?(?![A-Za-z])|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 setup=f'<section><h2>{e("setuphead")}</h2><p>{e("setup")}</p><div class="setupcue">{stack_cue}<p>{e("stackhint")}</p></div></section>'
 rules=setup+''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('turn','example','end'))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><div class="layout"><section class="drawing"><div class="boardhead"><p>{e('top')} <bdi dir="ltr">B</bdi></p><p>{e('bottom')} <bdi dir="ltr">A</bdi></p></div>{board(d)}<p class="storekey">{e('store')} <bdi dir="ltr">A</bdi> · {e('store')} <bdi dir="ltr">B</bdi></p></section><div class="rules">{rules}</div></div><section class="counters"><p>{e('counters')}</p>{tokens}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
