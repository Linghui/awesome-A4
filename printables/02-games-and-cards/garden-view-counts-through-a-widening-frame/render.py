from pathlib import Path
from html import escape
import json
board=['T.S.O','.OO.O','T.SOT','.ST.T','S..TT']
def view(s):
 n=0; result=[]
 for d in range(1,5):
  coords=[]
  for t in range(max(0,2-d),min(4,2+d)+1):
   coords.append({'N':(d,t),'S':(4-d,t),'W':(t,d),'E':(t,4-d)}[s])
  n=len({board[a][b] for a,b in coords}-{'.'})
  result.append(n)
 return result
assert view('N')==[1,3,2,2]
assert view('S')==[2,3,1,3]
forms={
 'S':'<rect x="-2.7" y="-2.7" width="5.4" height="5.4"/>',
 'O':'<circle r="3"/>',
 'T':'<path d="M0 -3.3l3.6 6.3h-7.2z"/>',
 '.':''
}
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 83 102" width="112mm" dir="ltr" aria-hidden="true"><g transform="translate(9 19)">']
svg+=['<path d="M0 0h65v65H0Z" fill="none" stroke="#333" stroke-width=".45"/>']
for k in range(1,5):
 svg.append(f'<path d="M{13*k} 0v65 M0 {13*k}h65" stroke="#555" stroke-width=".35"/>')
for r,row in enumerate(board):
 for c,v in enumerate(row):
  if v!='.':svg.append(f'<g transform="translate({c*13+6.5} {r*13+6.5})" fill="#222">{forms[v]}</g>')
svg+=[ '<text x="32.5" y="-12" text-anchor="middle" font-size="5.3">A</text><path d="M32.5 -9v6m-2.2-2.4 2.2 2.4 2.2-2.4" stroke="#222" fill="none"/>', '<text x="32.5" y="81" text-anchor="middle" font-size="5.3">B</text><path d="M32.5 74v-6m-2.2 2.4 2.2-2.4 2.2 2.4" stroke="#222" fill="none"/>', '</g></svg>' ]
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#222}h1{font-size:23pt;margin:0}p{margin:3mm 0}svg{display:block;margin:0 auto}.answer{border-top:1px dashed #555;padding-top:3mm}'''

css+='''html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,start,count,ex,answer=map(escape,json.loads(f.read_text()))
 if lc=='ar':
  for fml in ('1 + 3 + 2 + 2 = 8','2 + 3 + 1 + 3 = 9'):
   answer=answer.replace(fml, f'<bdi dir="ltr">{fml}</bdi>')
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{start}</p><p>{count}</p>{''.join(svg)}<p>{ex}</p><p class="answer">{answer}</p></html>''')
