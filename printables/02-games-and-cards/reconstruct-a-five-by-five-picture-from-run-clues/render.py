from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
KEY=('11100','10100','11100','00111','00101')
ROW=((3,),(1,1),(3,),(3,),(1,1))
COL=((3,),(1,1),(5,),(1,),(2,))
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.4 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 16mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.2}header{border-bottom:.25mm solid #777;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.spec,footer{font-size:9.5pt}section{padding:2mm 3mm;border:.25mm solid #777}figure{margin:2mm auto;text-align:center;direction:ltr}svg{display:block;margin:auto;max-width:100%}.rtl{font:10.8pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:2mm}"""
def board(l,sol=False):
 def n(i):
  return str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(i)
 x,y,d=23,21,14
 out=[]
 if not sol:
  out+=['<path d="M6 17h11m-2-2 2 2-2 2 M19 5v11m-2-2 2 2 2-2" stroke="#444" fill="none" stroke-width=".65"/>']
  out += [f'<text x="{12+5*(1-len(r))}" y="{y+d*i+8.5}" text-anchor="start">'+''.join(f'<tspan dx="{0 if j==0 else 2}">{n(k)}</tspan>' for j,k in enumerate(r))+'</text>' for i,r in enumerate(ROW)]
  out += [f'<text x="{x+d*j+7}" y="{18-(len(c)-1-i)*6}" text-anchor="middle">{n(k)}</text>' for j,c in enumerate(COL) for i,k in enumerate(c)]
 else:
  out += [f'<rect x="{x+j*d+.8}" y="{y+i*d+.8}" width="12.4" height="12.4" fill="#333"/>' for i,row in enumerate(KEY) for j,k in enumerate(row) if k=='1']
 out += [f'<path d="M{x} {y+d*i}H{x+5*d} M{x+d*i} {y}V{y+5*d}" fill="none" stroke="#555" stroke-width=".38"/>' for i in range(6)]
 vb='22 20 72 72' if sol else '0 0 97 94'
 return f'<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="{34 if sol else 104}mm" height="{34 if sol else 101}mm" viewBox="{vb}" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="4.7" aria-hidden="true">' + ''.join(out)+'</svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k): return escape(t[k])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('rules')}</p>{board(l)}<p>{e('hint')}</p><section><p>{e('reveal')}</p>{board(l,True)}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''', encoding='utf8')
