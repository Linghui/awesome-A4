#!/usr/bin/env python3
"""Generate seven compact original offline A4 pages from a shared map."""
from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
# Shared artwork; the localized content and key live in translations/*.json.
loc={p.stem:json.loads(p.read_text(encoding='utf-8')) for p in sorted((R/'translations').glob('*.json'))}
T={k:loc[k]['copy'] for k in ('en','zh','es','fr','pt','sw','ar')}
P={k:v['print'] for k,v in loc.items()}
K={k:v['key'] for k,v in loc.items()}
# 3 mm/km near central Jingdezhen; north up. One original vector map, no route lines.
points=[(38,108),(50,111.6),(127.4,44.7),(149.3,19.5),(29,12.3)]
def en(s):return escape(s,quote=True)
def render(lang,items):
 title,intro,heading,north,instr,clues,question,check,hist,caption=map(en,items)
 nums="١٢٣٤٥" if lang=="ar" else "12345"
 marks="".join(f'<circle cx="{x}" cy="{y}" r="4"/><text x="{x}" y="{y+1.2}">{num}</text>' for (x,y),num in zip(points,nums))
 units={'zh':'10 千米','ar':'١٠ كم'}.get(lang,'10 km')
 svg=f'''<svg viewBox="0 0 180 121" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{heading}"><rect x=".6" y=".6" width="178.8" height="119.8" rx="1.5" fill="none" stroke="#555" stroke-width=".45"/><g fill="none" stroke="#ddd" stroke-width=".25"><path d="M20 1V120M40 1V120M60 1V120M80 1V120M100 1V120M120 1V120M140 1V120M160 1V120M1 20H179M1 40H179M1 60H179M1 80H179M1 100H179"/></g><g fill="white" stroke="#111" stroke-width=".62" font-size="3.7" text-anchor="middle">{marks}</g><path d="M166 24V11m-3 5 3-5 3 5M140 112v3m0-1.5h30m0-1.5v3" fill="none" stroke="#111" stroke-width=".6"/><g font-size="4" text-anchor="middle"><text x="166" y="8">{north}</text><text x="155" y="110">{units}</text></g></svg>'''
 legend=''.join(f'<li><b>{n}</b> {en(label)}</li>' for n,label in zip(nums,K[lang].split(';')))
 rows="".join('<li><span aria-hidden="true" class="blank"></span>'+x+'</li>' for x in clues.split(';'))
 css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;padding:11mm 14mm;font-family:"Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;font-size:10.5pt;line-height:1.26;color:#171717}h1{font-size:21pt;margin:2mm 0}p{margin:1.8mm 0} h2{font-size:12pt;margin:3mm 0 1mm}svg{width:100%;height:110mm;display:block}svg text{fill:#111;stroke:none;font-weight:700}ol{padding:0;margin:2mm 0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:2mm 5mm}li{font-size:10pt}.blank{display:inline-block;width:6mm;margin-inline-end:2mm;border-bottom:1px solid #111}.question{margin-top:4mm;border-bottom:1px solid #888;padding-bottom:11mm}.answer{margin-top:3mm;border-top:1px dashed #777;padding-top:2mm}.legend{border-bottom:1px solid #aaa;padding:0 0 2mm;margin:1mm 0 3mm}.legend li{font-size:8.6pt}.legend b{display:inline-block;min-width:4mm}footer{margin-top:3mm;font-size:8pt;color:#333}.caption{font-size:8.4pt}'''
 return f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><main><h1>{title}</h1><p>{intro}</p><h2>{heading}</h2>{svg}<p class="caption">{caption}</p><ol class="legend">{legend}</ol><p>{instr}</p><ol>{rows}</ol><p class="question">{question}</p><p>{hist}</p><p class="answer">{check}</p><footer><bdi>AwesomeA4 · CC0 1.0 · UNESCO 48 COM 8B.16 · 1765</bdi></footer></main></html>'''
def main():
 I={k:v.split('|') for k,v in T.items()}
 assert all(len(v)==10 and len(v[5].split(';'))==5 for v in I.values())
 m=dict(id=R.name,category="04-learning-and-kids",license="CC0-1.0",pages=1,orientation="portrait",print_mode="single-sided",tools_needed=["pen"],ink_friendly=True,created_at="2026-12-07",tags=["map","porcelain","jingdezhen","heritage"],languages=list(T),i18n={k:dict(title=v[0],summary=v[1],instructions=P[k]) for k,v in I.items()})
 for k in ('en','zh'):
  for field in ('title','summary','instructions'):m[field+'_'+k]=m['i18n'][k][field]
 (R/'meta.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 for k,v in I.items():
  f=R/'editions'/k/'source.html';f.parent.mkdir(parents=True,exist_ok=True);f.write_text(render(k,v),encoding='utf-8')
if __name__=='__main__':main()
