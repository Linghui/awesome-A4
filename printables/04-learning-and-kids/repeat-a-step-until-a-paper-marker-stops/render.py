from html import escape
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
ORDER='ABCDEF'
NEXT=dict(zip(ORDER,ORDER[1:]+ORDER[:1]))
STAR={'C','F'}
def fixed(pos,n=3):
    for _ in range(n):pos=NEXT[pos]
    return pos,n
def to_star(pos):
    steps=0
    while pos not in STAR and steps<len(ORDER):
        pos=NEXT[pos]
        steps+=1
    assert pos in STAR
    return pos,steps
assert {p:fixed(p) for p in ORDER}==dict(zip(ORDER,zip('DEFABC',[3]*6)))
assert {p:to_star(p) for p in ORDER}=={'A':('C',2),'B':('C',1),'C':('C',0),'D':('F',2),'E':('F',1),'F':('F',0)}
assert max(to_star(p)[1] for p in ORDER)==2

WORDS={
'en':('Rule 1','Rule 2','Letter · moves'),
'zh':('规则 1','规则 2','终点字母 · 步数'),
'es':('Regla 1','Regla 2','Letra · pasos'),
'fr':('Règle 1','Règle 2','Lettre · pas'),
'sw':('Sheria ya 1','Sheria ya 2','Herufi · hatua'),
'pt':('Regra 1','Regra 2','Letra · passos'),
'ar':('القاعدة 1','القاعدة 2','الحرف · الخطوات'),
}
DOTS={'A':(26,28),'B':(87,28),'C':(148,28),'D':(148,65),'E':(87,65),'F':(26,65)}
def drawing():
    parts=[]
    for src,dst in NEXT.items():
        x,y=DOTS[src];a,b=DOTS[dst]
        u,v=(1 if a>x else -1 if a<x else 0),(1 if b>y else -1 if b<y else 0)
        parts.append(f'<path class="arrowline" d="M{x+14*u} {y+14*v} L{a-15*u} {b-15*v}" marker-end="url(#arrow)"/>')
    for label,(x,y) in DOTS.items():
        parts.append(f'<circle class="station" cx="{x}" cy="{y}" r="11.8"/><text class="letter" x="{x}" y="{y}">{label}</text>')
        if label in STAR:
            sy=y+15 if y>36 else y-15
            parts.append(f'<path class="star" transform="translate({x} {sy})" d="M0 -4 1 -1.25 4 -1.25 1.6 .6 2.5 3.4 0 1.65 -2.5 3.4 -1.6 .6 -4 -1.25 -1 -1.25Z"/>')
    return f'<svg viewBox="0 5 174 84" role="img" aria-label="A → B → C ★ → D → E → F ★ → A"><defs><marker id="arrow" markerWidth="4" markerHeight="4" refX="3.75" refY="2" orient="auto"><path d="M0 0L4 2 0 4Z" fill="#222"/></marker></defs>{"".join(parts)}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#222;background:white;font:11pt/1.37 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure,table{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.choose,.how{font-size:10pt;margin-top:2mm}.rulebox{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:2.5mm 0}.rulebox p{border:1px solid #777;padding:2mm 2.5mm;font-size:10pt}.diagram{margin:1mm auto 0;max-width:151mm}.diagram svg{display:block;width:100%;direction:ltr}.station,.arrowline,.star{fill:white;stroke:#222;stroke-width:.9}.arrowline{fill:none;stroke-width:1.12}.star{stroke-width:.72}.letter{font:bold 9px Arial,sans-serif;text-anchor:middle;dominant-baseline:central}.example,.round{font-size:10pt;margin-top:1.5mm}.starts{display:flex;align-items:center;gap:2mm;margin-top:1.6mm;font-size:10pt}.token{border:1px solid #777;font-weight:650;padding:.4mm 1.65mm}.answer{border:1.2px dashed;padding:2mm 3mm;margin-top:3mm}.answer h2{font-size:11.5pt}.answer p{font-size:9.5pt;margin-top:.7mm}.answer table{border-collapse:collapse;width:100%;margin-top:1.1mm;text-align:center;font-size:9.7pt}.answer th,.answer td{border:1px solid #aaa;padding:.65mm .8mm}.answer td bdi{white-space:nowrap;}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] th{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
STARTS=('A','C','D')
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;v=json.loads(p.read_text());out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    direction='rtl' if l=='ar' else 'ltr'
    def t(k):
        return re.sub(r'\b[ABCDEF]\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[k]))
    def value(pair):return f'<bdi dir="ltr">{pair[0]} · {pair[1]}</bdi>'
    rows=''.join(f'<tr><th scope="row"><bdi>{src}</bdi></th><td>{value(fixed(src))}</td><td>{value(to_star(src))}</td></tr>' for src in STARTS)
    tokens=''.join(f'<bdi class="token">{src}</bdi>' for src in STARTS)
    (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{t('title')}</h1><p class="lead">{t('summary')}</p><p class="print">{t('print')}</p></header>
<p class="choose">{t('choose')}</p><p class="how">{t('arrow')}</p><section class="rulebox"><p>{t('fixed')}</p><p>{t('stop')}</p></section>
<figure class="diagram">{drawing()}</figure><p class="example">{t('test')}</p><p class="round">{t('round')}</p><p class="starts">{t('prompts')} {tokens}</p>
<section class="answer"><h2>{t('key')}</h2><p>{escape(WORDS[l][2])}</p>
<table><thead><tr><th scope="col">{t('prompts')}</th><th scope="col">{escape(WORDS[l][0])}</th><th scope="col">{escape(WORDS[l][1])}</th></tr></thead><tbody>{rows}</tbody></table>
<p>{t('why')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
