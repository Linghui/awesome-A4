from html import escape
from pathlib import Path
import json, math, re

D=Path(__file__).resolve().parent
CLOCKS={'A':(5,55),'B':(7,0),'C':(12,45),'D':(2,25),'E':(9,30),'F':(10,10)}
TIMES=[(9,30),(2,25),(7,0),(10,10),(5,55),(12,45)]
KEY=[next(k for k,v in CLOCKS.items() if v==t) for t in TIMES]
assert KEY==list('EDBFAC') and sorted(CLOCKS.values())==sorted(TIMES)
def point(deg,r):
    rad=math.radians(deg)
    return 50+r*math.sin(rad),50-r*math.cos(rad)
def hour(h,m):return ((h%12)*30+m/2)%360
def minute(m):return m*6
assert [(hour(*t),minute(t[1])) for t in CLOCKS.values()]==[(177.5,330),(210,0),(22.5,270),(72.5,150),(285,180),(305,60)]
assert hour(3,30)==105 and minute(30)==180
def clock(h,m):
    ticks=[]
    for i in range(60):
        large=i%5==0
        a,b=point(i*6,41 if large else 44); c,d=point(i*6,46)
        ticks.append(f'<path d="M{a:.3f} {b:.3f} {c:.3f} {d:.3f}" stroke-width="{1.2 if large else .55}"/>')
    dials=[]
    for i in range(1,13):
        a,b=point(i*30,34);dials.append(f'<text x="{a:.2f}" y="{b:.2f}">{i}</text>')
    hx,hy=point(hour(h,m),20);mx,my=point(minute(m),31)
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="47.5" fill="none" stroke="#181818" stroke-width="1.4"/><g stroke="#333" fill="none">{"".join(ticks)}</g><g class="digits">{"".join(dials)}</g><g fill="none" stroke="#111" stroke-linecap="round"><path d="M50 50 {hx:.3f} {hy:.3f}" stroke-width="4"/><path d="M50 50 {mx:.3f} {my:.3f}" stroke-width="1.8"/></g><circle cx="50" cy="50" r="3.1" fill="#111"/></svg>'
def tstr(hm):return f'{hm[0]}:{hm[1]:02d}'
def bidi_time(txt):return re.sub(r'\b\d{1,2}:\d{2}\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(txt))
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#202020;background:white;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.21}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.guide{border-block:1px solid;padding:2mm 0;margin:3mm 0}.example{font-size:10pt;margin-top:1mm}.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}.piece{display:flex;flex-direction:column;align-items:center;border:1px solid #999;padding:1.5mm 0;font-size:11pt;font-weight:600}.piece svg{display:block;width:46mm;height:46mm;direction:ltr}.digits{font:8.5px 'Noto Sans',sans-serif;text-anchor:middle;dominant-baseline:central;fill:#111;direction:ltr}.task{margin-top:3.2mm;margin-bottom:1.6mm;font-weight:600}.pool{display:grid;grid-template-columns:repeat(3,1fr);gap:1.4mm 3.4mm}.match{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #888;padding:1mm 2mm}.slot{width:11mm;height:6.5mm;border:1px solid #666}.note{font-size:9pt;margin-top:2.5mm}.answer{margin-top:2mm;border:1.25px dashed;padding:1.7mm 2mm}.answer h2{font-size:10pt}.keys{display:grid;grid-template-columns:repeat(6,1fr);gap:1mm;font-size:10pt;text-align:center;margin-top:1mm}footer{margin-top:2mm;font-size:8pt}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] .task{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text());out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    e=lambda k:escape(t[k]); direction='rtl' if l=='ar' else 'ltr'
    gallery=''.join(f'<div class="piece"><bdi>{c}</bdi>{clock(h,m)}</div>' for c,(h,m) in CLOCKS.items())
    pool=''.join(f'<div class="match"><bdi dir="ltr">{tstr(v)}</bdi><span class="slot"></span></div>' for v in TIMES)
    vals=''.join(f'<bdi dir="ltr">{tstr(v)} = {c}</bdi>' for v,c in zip(TIMES,KEY))
    (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main><header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header><section class="guide"><p>{bidi_time(t['guide'])}</p><p class="example">{bidi_time(t['example'])}</p></section><div class="gallery">{gallery}</div><p class="task">{e('task')}</p><section class="pool">{pool}</section><p class="note">{e('note')}</p><section class="answer"><h2>{e('key')}</h2><div class="keys">{vals}</div></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
