from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:12pt}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}figure{text-align:center;margin:2mm 0;direction:ltr}svg{display:block;margin:auto}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
def panel(after):
 def tank(x,w,water,letter):
  def p(i,j,k):return f'{x+12*i+5*j},{51-3.3*j-12*k}'
  def path(points,style,suffix=''):
   return f'<polyline points="{" ".join(p(*a) for a in points)}" {style} {suffix}/>'
  thin='fill="none" stroke="#777" stroke-width=".37"'
  edge='fill="none" stroke="#222" stroke-width=".63"'
  fill='fill="#dbe5ea" stroke="#343434" stroke-width=".42"'
  out=[]
  if water:
   out.append(path([(0,0,0),(w,0,0),(w,0,water),(0,0,water),(0,0,0)],fill))
   out.append(path([(w,0,0),(w,2,0),(w,2,water),(w,0,water),(w,0,0)],'fill="#bacbd3" stroke="#343434" stroke-width=".42"'))
   out.append(path([(0,0,water),(w,0,water),(w,2,water),(0,2,water),(0,0,water)],fill))
  else:
   for i in range(w+1):out.append(path([(i,0,0),(i,2,0)],thin))
   for j in range(3):out.append(path([(0,j,0),(w,j,0)],thin))
  out.append(path([(0,0,0),(w,0,0),(w,2,0),(w,2,3),(0,2,3),(0,0,3),(0,0,0)],edge))
  out.append(path([(0,0,3),(w,0,3),(w,2,3)],edge))
  out.append(path([(w,0,0),(w,0,3)],edge))
  for k in (1,2,3):out.append(path([(-.30,0,k),(0,0,k)],edge))
  out.append(f'<text x="{x+w*6}" y="59" text-anchor="middle">{letter}</text>')
  return ''.join(out)
 return '<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="144mm" height="61mm" viewBox="0 0 144 61" font-family="Arial,sans-serif" font-size="4.8" aria-hidden="true">'+tank(18,2,2 if after else 0,'A')+tank(77,4,1 if after else 0,'B')+'</svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k): return escape(t[k])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><h2>{e('before')}</h2><p>{e('read')}</p>{panel(False)}<p>{e('try')}</p><section><h2>{e('after')}</h2>{panel(True)}<p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
