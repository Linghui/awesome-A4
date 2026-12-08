from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
MAP=R.name.startswith('find-why');CAM=R.name.startswith('compare-centered')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;font:10.5pt/1.32 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.12}header{border-bottom:.25mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.95mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.answer{border:.24mm solid #777;padding:2mm 3mm;margin:2mm 0}.answer h2{margin-top:0}.cards{display:flex;justify-content:center;direction:ltr;margin:2mm 0}.tile{width:12mm;height:10mm;border:.24mm dashed #444;border-right:0;display:grid;place-items:center}.tile:last-child{border-right:.24mm dashed #444}figure{margin:3mm auto;text-align:center;direction:ltr}.views{display:flex;direction:ltr;gap:12mm;justify-content:center;text-align:center;margin:.5mm 0 2mm}.views figure{margin:0}.views figcaption{font-size:9.5pt}.rtl{font:10.6pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2mm}"""
def n(v,l):return str(v).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(v)
def rawsvg(body,w,h):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" font-family="Arial, Noto Sans Arabic, sans-serif" aria-hidden="true">{body}</svg>'
def figure(body,w,h): return '<figure dir="ltr">'+rawsvg(body,w,h)+'</figure>'
def map_board():
 z='<path d="M9 4H72V24H9Z M30 4V24 M51 4V24" fill="none" stroke="#171717" stroke-width=".55"/>'
 z+='<path d="M91 25L13 105H169Z M91 47L66 77H116Z M91 25V47 M13 105L66 77 M169 105L116 77" fill="none" stroke="#171717" stroke-width=".65" stroke-linejoin="round"/>'
 return figure(z,180,107)
def tokens():
 s=['<circle cx="6" cy="6" r="3.7" fill="none" stroke="#151515" stroke-width=".72"/>','<path d="M2 6H10M6 2V10" stroke="#151515" stroke-width=".82"/>','<circle cx="6" cy="6" r="2.6" fill="#151515"/>','<path d="M6 1.8L10 9.9H2Z" fill="none" stroke="#151515" stroke-width=".72"/>']
 return '<div class="cards" dir="ltr">'+''.join('<div class="tile">'+rawsvg(q,12,12).replace('12mm','9mm')+'</div>' for q in s)+'</div>'
def cam_art(l):
 z=[]
 for x,delta,label in [(31,0,'A'),(90,4,'B1'),(149,-4,'B2')]:
  ay=34;y=ay+delta;top=y-12
  z.append(f'<text x="{x}" y="5" font-size="5" font-weight="bold" text-anchor="middle">{label}</text>')
  z.append(f'<circle cx="{x}" cy="{y}" r="12" fill="white" stroke="#151515" stroke-width=".66"/><path d="M{x-19} {ay}H{x+18}" stroke="#666" stroke-width=".40" stroke-dasharray="1.7 1.3"/>')
  z.append(f'<path d="M{x-15} {top}H{x+15}" stroke="#151515" stroke-width="1.05"/><circle cx="{x}" cy="{ay}" r="1" fill="#151515"/>')
  if delta:z.append(f'<path d="M{x-2} {y}H{x+2} M{x} {y-2}V{y+2}" stroke="#666" stroke-width=".43"/>')
  z.append(f'<path d="M{x+16} {top}H{x+21} M{x+16} {ay}H{x+21} M{x+19} {top}V{ay}" stroke="#777" stroke-width=".38"/><text x="{x+23}" y="{(top+ay)/2+1.4}" font-size="4.0">{n(12-delta,l)}</text>')
 return figure(''.join(z),180,53)
def plans(l):
 s=[]
 for x,label,values in [(35,'A',[[0,1],[2,1]]),(108,'B',[[1,0],[2,1]])]:
  s.append(f'<text x="{x-7}" y="11" text-anchor="middle" font-size="5.5" font-weight="bold">{label}</text>')
  for i,row in enumerate(values):
   for j,k in enumerate(row):
    u=x+15*j;v=6+15*i
    s.append(f'<rect x="{u}" y="{v}" width="15" height="15" fill="white" stroke="#555" stroke-width=".38"/><text x="{u+7.5}" y="{v+9}" font-size="5" text-anchor="middle">{n(k,l)}</text>')
  s.append(f'<path d="M{x+15} 48V39 M{x+12.8} 41.5L{x+15} 39L{x+17.2} 41.5" stroke="#151515" stroke-width=".62" fill="none"/>')
 return figure(''.join(s),180,50)
def silhouettes(t):
 s='<path d="M4 25H25V15H15V5H4Z" fill="#ddd" stroke="#151515" stroke-width=".5"/>'
 return '<div class="views" dir="ltr">'+''.join(f'<figure>{rawsvg(s,29,29)}<figcaption dir="auto">{escape(t[k])}</figcaption></figure>' for k in ('front','side'))+'</div>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
 picture=(map_board()+tokens()) if MAP else (cam_art(l) if CAM else plans(l))
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
 <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
 {block('start')}{picture}{block('play')}{'' if (MAP or CAM) else silhouettes(t)}<div class="answer">{block('check')}</div>{block('replay')}
 <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
