#!/usr/bin/env python3
"""Original paper-ramp experiment. Generate seven standalone editions."""
from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
L=('en','zh','es','fr','pt','sw','ar')
C={l:json.loads((R/'translations'/f'{l}.json').read_text()) for l in L}
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;padding:12mm 14mm;color:#191919;font:11pt/1.34 "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif}h1{font-size:25pt;line-height:1.15;margin:1mm 0 3mm}h2{font-size:12pt;margin:0 0 1mm}p{margin:1.5mm 0}section{margin-top:4mm} .intro{font-size:12pt;border-bottom:1px solid;padding-bottom:3mm;font-weight:600} .help{padding:2.5mm 3mm;border-inline-start:1.2mm solid #555;background:#f4f4f4} .writing{height:10mm;border-bottom:1px solid #777}svg{display:block;width:100%;height:36mm;margin:2mm 0 1mm}svg text{font:600 11px "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;fill:#191919;text-anchor:middle}table{width:100%;border-collapse:collapse;margin-top:3mm;table-layout:fixed}th,td{border:1px solid #666;padding:2mm;font-size:9.5pt;min-height:7mm;text-align:center}thead th{background:#f2f2f2}th:first-child{width:33%}tbody td{height:10mm}.example{border:1px dashed #555;padding:2mm 3mm}footer{font-size:8pt;margin-top:4mm;border-top:1px solid #777;padding-top:2mm}'''
def html(lang,v):
 assert len(v)==26,(lang,len(v))
 (title, intro, st, setup, covers, start, towel, support, ft, fair, gt, guess, rec, how, *end)=map(escape,v)
 diagram=f'''<svg viewBox="0 0 440 95" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{st}"><g direction="ltr">
   <path d="M45 72h350M86 70V34h37v36" fill="none" stroke="#333" stroke-width="2"/>
   <path d="M68 26L320 70" fill="none" stroke="#111" stroke-width="5"/>
   <path d="M330 67l6-5 7 5 7-5 7 5h30" fill="none" stroke="#555" stroke-width="2"/>
   <g transform="rotate(10 117 27)"><rect x="110" y="16" width="16" height="11" rx="2" fill="#fff" stroke="#111" stroke-width="2"/><path d="M135 27v10" stroke="#111" stroke-width="1.4"/></g>
   <path d="M144 23l45 8m-8-6 8 6-9 3" fill="none" stroke="#555" stroke-width="1.6"/>
   <text x="113" y="10">{start}</text><text x="107" y="88">{support}</text><text x="356" y="86">{towel}</text></g></svg>'''
 hdr=''.join(f'<th scope="col">{s}</th>' for s in end[:5])
 rows=''.join(f'<tr><th scope="row">{s}</th><td></td><td></td><td></td><td></td></tr>' for s in end[5:7])
 return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head>
<body><main><h1>{title}</h1><p class="intro">{intro}</p>
<section><h2>{st}</h2><p>{setup}</p>{diagram}<p>{covers}</p></section>
<section class="help"><h2>{ft}</h2><p>{fair}</p></section>
<section><h2>{gt}</h2><p>{guess}</p><div class="writing"></div></section>
<section><h2>{rec}</h2><p>{how}</p><table><thead><tr>{hdr}</tr></thead><tbody>{rows}</tbody></table></section>
<section><h2>{end[7]}</h2><p>{end[8]}</p><div class="writing"></div></section>
<section class="example"><h2>{end[9]}</h2><p>{end[10]}</p></section>
<footer>{end[11]} · <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>'''
def main():
 I={k:{'title':v[0],'summary':v[1],'instructions':v[-1]} for k,v in C.items()}
 m=dict(id=R.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pen'],ink_friendly=True,created_at='2026-12-07',tags=['science','fair-test','friction','paper'],languages=list(L),i18n=I)
 for k in ('en','zh'):
  for f in I[k]:m[f+'_'+k]=I[k][f]
 (R/'meta.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 for k,v in C.items():
  d=R/'editions'/k;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(html(k,v))
if __name__=='__main__':main()
