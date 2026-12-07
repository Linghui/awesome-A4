from pathlib import Path
import json
from html import escape
from itertools import combinations
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.5pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,header{margin:0}h1{font-size:23pt;line-height:1.1}header{padding-bottom:3mm;border-bottom:.3mm solid #333;margin-bottom:3mm}header p,.note,.why{margin-top:2mm}.small,footer{font-size:9.5pt}.deck{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));direction:ltr;gap:2mm;margin:5mm 0}.card{height:55mm;border:.3mm dashed #333;display:grid;place-items:center;padding:3mm;grid-template-rows:repeat(3,1fr)}.card svg{width:13mm;height:13mm}.why{border-top:.25mm solid #444;padding-top:2mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
CARDS=((1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6))
assert all(len(set(a)&set(b))==1 for a,b in combinations(CARDS,2))
SYMS=('<circle cx="12" cy="12" r="8"/>','<path d="M12 3 22 21H2Z"/>','<rect x="4" y="4" width="16" height="16"/>','<path d="M12 3v18M3 12h18"/>','<path d="M2 13q2.5-7 5-1t5 0 5 0 5-1"/>','<path d="m12 2 3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1Z"/>','<path d="M7 3v18M17 3v18M7 7h10M7 12h10M7 17h10"/>')
def symbol(n):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SYMS[n-1]}</svg>'
deck=''.join('<div class="card">'+''.join(symbol(v) for v in cards[i%3:]+cards[:i%3])+'</div>' for i,cards in enumerate(CARDS))
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    o=P/'editions'/l/'source.html';o.parent.mkdir(parents=True,exist_ok=True)
    o.write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="note">{e('setup')}</p><p class="note">{e('move')}</p><p class="note">{e('hard')}</p>
<div class="deck">{deck}</div><p class="why">{e('why')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
