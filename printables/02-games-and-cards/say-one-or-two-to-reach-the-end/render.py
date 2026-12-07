from pathlib import Path
from html import escape
from itertools import product,accumulate
from functools import lru_cache
import json,re

D=Path(__file__).resolve().parent
FINISH=7
def legal(pos):return tuple(s for s in (1,2) if pos+s<=FINISH)
@lru_cache(None)
def win(pos):
    return any(not win(pos+step) for step in legal(pos))
assert [p for p in range(7) if not win(p)]==[1,4]
assert [s for s in legal(0) if not win(s)]==[1]
def verify_round(opponents):
    pos=1
    seq=[1]
    for opponent in opponents:
        assert opponent in legal(pos)
        pos+=opponent
        assert pos<FINISH and 3-opponent in legal(pos)
        pos+=3-opponent
        seq.extend((opponent,3-opponent))
    assert pos==FINISH
    assert tuple(accumulate(seq))[::2]==(1,4,7)
    return (0,*accumulate(seq))
assert set(tuple(x for x in product((1,2),repeat=2)))=={(1,1),(1,2),(2,1),(2,2)}
for choices in product((1,2),repeat=2):verify_round(choices)
A=verify_round((2,1));B=verify_round((1,2))
assert A==(0,1,3,4,5,7) and B==(0,1,2,4,6,7)

def svg():
    nodes=''.join(f'<rect x="{4+i*22}" y="7" width="15.2" height="20" rx="2"/>' for i in range(8))
    lines=''.join(f'<path d="M{20+i*22} 17 H{24.8+i*22}" marker-end="url(#head)"/>' for i in range(7))
    num=''.join(f'<text x="{11.6+i*22}" y="17">{i}</text>' for i in range(8))
    return f"""<svg viewBox="0 0 177 34" role="img" aria-label="0 → 1 → 2 → 3 → 4 → 5 → 6 → 7">
<defs><marker id="head" markerWidth="3" markerHeight="3" refX="2.6" refY="1.5" orient="auto"><path d="M0 0L3 1.5 0 3Z" fill="#222"/></marker></defs>
<g fill="white" stroke="#222" stroke-width=".7">{nodes}</g><rect x="158" y="7" width="15.2" height="20" rx="2" fill="white" stroke="#222" stroke-width="1.45"/>
<g stroke="#222" stroke-width="1.02" fill="none">{lines}</g><g class="fig-num">{num}</g></svg>"""

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.41 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:24pt;line-height:1.2}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.play{border-block:1px solid #666;padding:2.6mm 0;margin:3mm 0 1.4mm}.track{margin-block:2mm 3mm}.track svg{display:block;width:100%;direction:ltr}.fig-num{font:700 8px Arial,sans-serif;fill:#222;text-anchor:middle;dominant-baseline:central;direction:ltr}.end,.challenge{font-size:10pt;margin-top:1.5mm}.challenge{border:1px solid #aaa;padding:2.6mm 3mm;margin-bottom:3mm}.answer{border:1.2px dashed;margin:2mm 0 0;padding:2.4mm 3mm}.answer h2{font-size:12pt;margin-bottom:.8mm}.why,.trace{font-size:10pt}.trace{border-top:1px solid #999;padding-top:1.6mm;margin-top:1.6mm}.trace bdi.trace-seq{display:block;margin-top:1mm;font:700 10pt 'Noto Sans',sans-serif;}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
def fmt_path(xs):return ' → '.join(map(str,xs))
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;v=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(v[k])
    amt=re.compile(r'(?<![A-Za-z0-9])(?:\+[12]|[AB])(?![A-Za-z0-9])')
    t=lambda k:amt.sub(lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="play">{t('play')}</p><figure class="track">{svg()}</figure><p class="end">{e('end')}</p>
<p class="challenge">{e('challenge')}</p><section class="answer"><h2>{e('cover')}</h2><p class="why">{t('why')}</p>
<div class="trace"><p>{t('eg1')}</p><bdi class="trace-seq" dir="ltr">{fmt_path(A)}</bdi></div>
<div class="trace"><p>{t('eg2')}</p><bdi class="trace-seq" dir="ltr">{fmt_path(B)}</bdi></div>
</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
