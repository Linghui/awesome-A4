from pathlib import Path
from html import escape
from itertools import combinations_with_replacement,combinations
from functools import cache
import re,json
D=Path(__file__).resolve().parent
tiles=tuple(combinations_with_replacement(range(4),2))
assert len(tiles)==len(set(tiles))==10
top=1<<tiles.index((3,3))
all_cards=(1<<len(tiles))-1
def options(hand,left,right):
    for i,(a,b) in enumerate(tiles):
        bit=1<<i
        if hand&bit:
            if a==left:yield bit,b,right
            if b==left:yield bit,a,right
            if a==right:yield bit,left,b
            if b==right:yield bit,left,a
assert (1<<tiles.index((1,2)),2,3) in list(options(all_cards,1,3))
@cache
def run(hand,other,left,right,passed):
    opts=set(options(hand,left,right))
    if not opts:
        if passed:
            rem=lambda mask:sum(a+b for i,(a,b) in enumerate(tiles) if mask&(1<<i))
            dif=rem(hand)-rem(other)
            return 1,{('tie' if not dif else 'blocked',)}
        n,ends=run(other,hand,left,right,True)
        return n+1,ends
    longest=0;ends=set()
    for bit,l,r in opts:
        if hand^bit:
            n,results=run(other,hand^bit,l,r,False)
            longest=max(longest,n)
            ends.update(results)
        else:ends.add(('empty',))
    return longest+1,ends
def prove():
    masks=[sum(1<<i for i in cs) for cs in combinations(range(10),5)]
    mx=0;found=set()
    for hand in masks:
        other=all_cards^hand
        starter,second=(hand,other) if hand&top else (other,hand)
        n,outcome=run(second,starter^top,3,3,False)
        mx=max(mx,n+1)
        found.update(outcome)
    assert len(masks)==252 and mx==14 and found=={('empty',),('blocked',)}
    return len(masks),mx,run.cache_info().currsize
assert prove()[1]<=20
pip={0:(),1:((.5,.5),),2:((.32,.7),(.68,.3)),3:((.3,.72),(.5,.5),(.7,.28))}
def sheet():
    w,h=90,26
    path=f'M1 1h{2*w}v{5*h}H1Z M{w+1} 1v{5*h} '+''.join(f'M1 {1+i*h}h{2*w} ' for i in range(1,5))
    out=f'<path d="{path}" stroke-dasharray="2.05 1.2" stroke-width=".33" fill="none" stroke="#444"/>'
    for i,tile in enumerate(tiles):
        x=1+i%2*w;y=1+i//2*h
        out+=f'<path d="M{x+w/2} {y+.7}v{h-1.4}" stroke="#333" stroke-width=".45"/>'
        for j,n in enumerate(tile):
            for u,v in pip[n]:
                out+=f'<circle cx="{x+j*w/2+(u-.5)*h+w/4:.2f}" cy="{y+v*h:.2f}" r="1.25" fill="#222"/>'
    return f'<svg class="tiles" viewBox="0 0 182 132" aria-hidden="true">{out}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#222;background:#fff;font:10.5pt/1.4 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.8mm}.rules{padding:2.2mm 0;border-block:1px solid #777;margin:2.8mm 0}.rules p+p{margin-top:1.45mm}.example{padding:1.15mm 2.3mm;border-inline-start:1.3mm solid #777}.tiles{width:100%;display:block;margin-top:3mm;direction:ltr}footer{margin-top:2.2mm;font-size:8pt}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh] h1{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    def e(k):
        return re.sub(r'\[([0-3]–[0-3])\]',r'<bdi dir="ltr">\1</bdi>',escape(t[k]))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="rules"><p>{e('prep')}</p><p>{e('play')}</p><p class="example">{e('example')}</p><p>{e('finish')}</p><p>{e('again')}</p></section>
{sheet()}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
if __name__=='__main__': print('Labeled deals, max turns including opening, memo states:',prove())
