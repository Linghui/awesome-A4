from html import escape
from pathlib import Path
import json,math,re,itertools
root=Path(__file__).resolve().parent
nums=range(5)
def outcome(a,b):
    return 0 if a==b else 1 if (b-a)%5 in (1,2) else -1
M=[[outcome(a,b) for b in nums] for a in nums]
for a in nums:
    assert sorted(M[a])==[-1,-1,0,1,1]
    for b in nums: assert outcome(a,b)==-outcome(b,a) and (outcome(a,b)==0)==(a==b)
a=tuple(nums);b=(0,3,4,2,1)
assert sorted(a)==sorted(b)==list(nums)
replay=tuple(outcome(x,y) for x,y in zip(a,b))
assert replay==(0,1,1,-1,1)
games=[tuple(outcome(x,y) for x,y in zip(a,order)) for order in itertools.permutations(nums)]
assert len(games)==120 and all(len(g)==5 for g in games)
p=[(30+21*math.sin(n*2*math.pi/5),30-21*math.cos(n*2*math.pi/5)) for n in nums]
def arrow(a,b):
    x,y=a;X,Y=b;d=math.hypot(X-x,Y-y);dx,dy=(X-x)/d,(Y-y)/d
    return f'<line x1="{x+5.9*dx:.2f}" y1="{y+5.9*dy:.2f}" x2="{X-6.8*dx:.2f}" y2="{Y-6.8*dy:.2f}" marker-end="url(#a)"/>'
svg='<svg class="circle" viewBox="0 0 60 60" aria-hidden="true"><defs><marker id="a" markerWidth="5" markerHeight="5" orient="auto" refX="3.5" refY="2.5"><path d="M0 .3l4 2.2L0 4.7z" fill="#222"/></marker></defs><g stroke="#222" fill="none" stroke-width="0.85">'+''.join(arrow(p[n],p[(n+1)%5]) for n in nums)+''.join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.2"/>' for x,y in p)+'</g><g text-anchor="middle" font-size="5.8" font-family="Noto Sans">'+''.join(f'<text x="{x:.2f}" y="{y+2:.2f}">{n}</text>' for n,(x,y) in enumerate(p))+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#151515}main{width:210mm;max-width:100%;padding:11mm 15mm;font:10.1pt/1.39 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:23pt;line-height:1.25}h2{font-size:11.5pt}header{border-bottom:.3mm solid #333;padding-bottom:2.2mm}.sub{font-size:11pt;margin-top:.75mm}.print{margin-top:2mm}
.flow{display:grid;grid-template-columns:1fr 43mm;align-items:center;gap:3mm;margin-top:1mm}
.circle{width:42mm;margin:auto;direction:ltr}
ol{padding-inline-start:4.5mm}li+li{margin-top:1mm}.alt{border-inline-start:.45mm solid #444;padding-inline-start:2mm;margin-top:1mm}
.example{margin-top:2.3mm}table{border-collapse:collapse;width:100%;text-align:center;font-size:9.3pt}td,th{border:.22mm solid #555;padding:.42mm 1mm}
.example p{margin-top:.75mm}footer{font-size:8pt;margin-top:1.3mm}
.deck{display:grid;grid-template-columns:repeat(5,1fr);border-top:.28mm dashed #333;border-inline-start:.28mm dashed #333;margin-top:3mm;direction:ltr}
.card{height:35mm;border-inline-end:.28mm dashed #333;border-bottom:.28mm dashed #333;display:grid;place-items:center}
.mark{width:23mm;height:23mm;border:.6mm solid #151515;display:grid;place-items:center;font:700 35pt/1 'Noto Sans',sans-serif}.card.round .mark{border-radius:50%}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def show(s):
    return re.sub(r'\{([0-4])\}',r'<bdi dir="ltr">\1</bdi>',escape(s))
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t={k:show(v) for k,v in json.loads(f.read_text()).items()};lang='pt-BR' if l=='pt' else l
    context='rtl' if l=='ar' else 'ltr'
    keys={1:'round_card',-1:'square_card',0:'tie'}
    rows=''.join(f'<tr><td><bdi dir="ltr">{i}</bdi></td><td><bdi dir="ltr">{x}</bdi></td><td><bdi dir="ltr">{y}</bdi></td><td>{t[keys[r]]}</td></tr>' for i,(x,y,r) in enumerate(zip(a,b,replay),1))
    deck=''.join(f'<div class="card {cl}"><span class="mark">{n}</span></div>' for cl in ('round','square') for n in nums)
    page=f"""<!doctype html><html lang="{lang}" dir="{context}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p></header>
<p class="print">{t['instructions']}</p><div class="flow"><ol><li>{t['hide']}</li><li>{t['rule']}</li><li>{t['score']}</li></ol>{svg}</div>
<p class="alt">{t['alternative']}</p>
<section class="example"><h2>{t['example']}</h2><table><thead><tr><th>{t['round_']}</th><th>{t['round_card']}</th><th>{t['square_card']}</th><th>{t['result']}</th></tr></thead><tbody>{rows}</tbody></table><p>{t['final']}</p></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · Inspiration: Dettamada, Deck’n’po</bdi></footer>
<div class="deck">{deck}</div></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
