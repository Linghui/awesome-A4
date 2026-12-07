from html import escape
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
TIMES=('09:00','10:30','12:00','13:30','15:00')
LEVELS=((1,2,3,2,1),(4,2,1,2,3))
def tod(v):
    h,m=map(int,v.split(':')); return h*60+m
assert [tod(b)-tod(a) for a,b in zip(TIMES,TIMES[1:])]==[90]*4
assert TIMES[LEVELS[0].index(max(LEVELS[0]))]=='12:00' and max(LEVELS[0])==3
assert TIMES[LEVELS[1].index(min(LEVELS[1]))]=='12:00' and min(LEVELS[1])==1
assert LEVELS[1][TIMES.index('10:30')]==LEVELS[1][TIMES.index('13:30')]==2
assert LEVELS[0][2]-LEVELS[1][2]==2
for row in LEVELS:assert len(row)==len(TIMES) and all(0<=n<=4 for n in row)
def coords(i,h):return 24+30*i,90-19*h
def graph(row,b,metric):
    hlines=[]
    for i in range(5):
        x,y=coords(0,i)
        hlines.append(f'<path d="M{x} {y}H{coords(4,0)[0]}"/><text class="num" x="16" y="{y+2.1}">{i}</text>')
    vlines=[]
    points=[]
    for i,(h,time) in enumerate(zip(row,TIMES)):
        x,y=coords(i,h)
        vlines.append(f'<path d="M{x} 14V90"/><text class="num" x="{x}" y="102">{time}</text>')
        points.append(f'<rect x="{x-2.3}" y="{y-2.3}" width="4.6" height="4.6"/>' if b else f'<circle cx="{x}" cy="{y}" r="2.55"/>')
    ls=' '.join(f'{x},{y}' for x,y in (coords(i,h) for i,h in enumerate(row)))
    dash=' stroke-dasharray="3 1.6"' if b else ''
    alt=escape(metric+' · '+', '.join(f'{time}: {n}' for time,n in zip(TIMES,row)),quote=True)
    return f'<svg viewBox="0 0 160 108" role="img" aria-label="{alt}"><g class="lines">{"".join(hlines)}{"".join(vlines)}</g><path class="axes" d="M24 11V90H146"/><polyline class="line" points="{ls}"{dash}/><g class="data">{"".join(points)}</g></svg>'

def time_ltr(s):return re.sub(r'\b\d\d:\d\d\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(s))

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#212121;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}p,h1,h2,figure,ol{margin:0}h1{font-size:21pt;line-height:1.2}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.fiction,.guide{font-size:10pt;margin-top:2mm}.fiction{padding:1.5mm 2mm;border:.75px solid;font-weight:600}.charts{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}.chart{padding:2mm 2.5mm;border:1px solid #999}.chart figcaption{font-size:11pt;font-weight:650;text-align:center}.chart .axis-title{font-size:9pt;margin:.7mm 0 0;text-align:center}.chart svg{display:block;width:100%;direction:ltr}.num{font:7.4px Arial,sans-serif;text-anchor:middle;fill:#222;stroke:none;direction:ltr}.lines{stroke:#a2a2a2;fill:none;stroke-width:.43}.axes{stroke:#444;fill:none;stroke-width:.72}.line{stroke:#1b1b1b;fill:none;stroke-width:1.5}.data{fill:#222;stroke:#222;stroke-width:.2}.questions,.solution{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 2.8mm;list-style:none;padding:0}.q{font-size:9.7pt;min-height:18mm;border:.75px solid #aaa;padding:1.6mm 2mm}.q .line-to-write{height:4mm;display:block;border-bottom:1px solid #888;margin-top:1mm}.q bdi.no,.solution bdi.no{font-weight:700}.answer{border:1.2px dashed;margin-top:3mm;padding:2mm 2.8mm}.answer h2{font-size:11.1pt;margin-bottom:1.2mm}.solution{font-size:9.5pt}.solution li{line-height:1.28}footer{font-size:8pt;margin-top:2.2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] .fiction,html[lang=zh] figcaption{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    e=lambda k:escape(t[k]);direction='rtl' if l=='ar' else 'ltr'
    t_=t
    def record(t,b):
        label=e('day2' if b else 'day1')
        return f'<figure class="chart"><figcaption>{label}</figcaption><p class="axis-title">{e("height")}</p>{graph(t,b,t_["height"])}</figure>'
    qs=''.join(f'<li class="q"><bdi class="no">{i}.</bdi> {time_ltr(text)}<span class="line-to-write"></span></li>' for i,text in enumerate(t['questions'],1))
    ans=''.join(f'<li><bdi class="no">{i}.</bdi> {time_ltr(text)}</li>' for i,text in enumerate(t['answers'],1))
    (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="fiction">{e('fiction')}</p><p class="guide">{time_ltr(t['guide'])}</p>
<section class="charts">{record(LEVELS[0],False)}{record(LEVELS[1],True)}</section>
<ol class="questions">{qs}</ol><section class="answer"><h2>{e('key')}</h2><ol class="solution">{ans}</ol></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
