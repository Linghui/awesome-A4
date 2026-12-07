#!/usr/bin/env python3
"""Generate seven compact, high-contrast editions from a common A4 layout."""
import json
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
langs=('en','zh','es','fr','sw','pt','ar')
K='title intro badge case premise yes no a b c select test test_intro test_card pred_a pred_b explain explain_intro answer answer_text extra summary print'.split()
copy={l:dict(zip(K,json.loads((root/'translations'/f'{l}.json').read_text()))) for l in langs}
rules=(lambda s,f:s=='tri',lambda s,f:f,lambda s,f:s=='circle')
clues=(('tri',True,True),('circle',False,False))
tests=(('tri',False),('tri',True),('square',False))
possible=[i for i,r in enumerate(rules) if all(r(s,f)==y for s,f,y in clues)]
assert possible==[0,1]
assert [j+1 for j,(s,f) in enumerate(tests) if len({rules[i](s,f) for i in possible})>1]==[1]
assert [i for i in possible if rules[i](*tests[0])]==[0]
def icon(shape,filled):
    geom={'tri':'<path d="M20 6 34 32H6Z"/>','circle':'<circle cx="20" cy="20" r="13"/>','square':'<rect x="9" y="9" width="22" height="22"/>'}
    return f'<svg viewBox="0 0 40 40" role="presentation" aria-hidden="true" fill="{ "#111" if filled else "white"}" stroke="#111" stroke-width="2">{geom[shape]}</svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}
body{font-family:"Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;color:#111;margin:0;padding:12mm 14mm 10mm;line-height:1.28;font-size:10pt}
h1{font-size:23pt;line-height:1.08;margin:1mm 0} h2{margin:4mm 0 1.1mm;font-size:13pt} p{margin:1.3mm 0}
.badge,footer{font-size:8pt;color:#444}.deck{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:2mm 0}
.clues{grid-template-columns:repeat(2,1fr)}.card{min-height:19mm;display:flex;align-items:center;justify-content:center;gap:2mm;border:.35mm solid #111;border-radius:1.5mm;font-weight:700;font-size:10pt}
svg{width:12mm;height:12mm;flex:none}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:2mm 0}.rule{padding:2mm;border-block-start:.3mm solid #555}
.write{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;font-size:9pt}.write span{padding-block-end:6mm;border-block-end:.3mm solid #555}
.reason{height:10mm;border-block-end:.3mm solid #555}.answer{border:.4mm dashed #444;margin-block-start:4mm;padding:2mm 3mm}.answer h2{margin:0;font-size:10pt}.extra{margin-block-start:2mm}footer{margin-block-start:3mm}
"""
for l in langs:
    t={k:escape(v) for k,v in copy[l].items()}
    num=('١','٢','٣') if l=='ar' else ('1','2','3')
    cards=''.join(f'<div class="card">{icon(s,f)}<span>{t["yes" if y else "no"]}</span></div>' for s,f,y in clues)
    pool=''.join(f'<div class="card">{icon(s,f)}<bdi>{num[j]}</bdi></div>' for j,(s,f) in enumerate(tests))
    r=''.join(f'<div class="rule">{t[k]}</div>' for k in ('a','b','c'))
    direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{t['title']}</title><style>{style}</style>
    <main><header><span class="badge">{t['badge']}</span><h1>{t['title']}</h1><p>{t['intro']}</p></header>
    <h2>{t['case']}</h2><p>{t['premise']}</p><div class="deck clues">{cards}</div><div class="rules">{r}</div><p><strong>{t['select']}</strong></p>
    <h2>{t['test']}</h2><p>{t['test_intro']}</p><div class="deck">{pool}</div><div class="write"><span>{t['test_card']}</span><span>{t['pred_a']}</span><span>{t['pred_b']}</span></div>
    <h2>{t['explain']}</h2><p>{t['explain_intro']}</p><div class="reason"></div>
    <section class="answer"><h2>{t['answer']}</h2><p>{t['answer_text']}</p></section><p class="extra">{t['extra']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
    f=root/'editions'/l/'source.html'; f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(page+'\n',encoding='utf-8')
i18n={l:{'title':copy[l]['title'],'summary':copy[l]['summary'],'instructions':copy[l]['print']} for l in langs}
meta=dict(id=root.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pen'],ink_friendly=True,created_at='2026-12-07',tags=['paired-game','reasoning','patterns','counterexample'],languages=list(langs),i18n=i18n)
for l in ('en','zh'):
    for k,v in i18n[l].items():meta[f'{k}_{l}']=v
(root/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
