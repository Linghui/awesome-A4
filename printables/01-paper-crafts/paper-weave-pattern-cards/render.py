#!/usr/bin/env python3
"""Original CC0 A4 paper weaving kit. Dimensions in mm. Run from any cwd."""
from pathlib import Path
from html import escape as esc
import json
P=Path(__file__).resolve().parent
D={
'en':["Paper Weave Pattern Cards","Cut a paper loom and make three patterns by passing strips over and under its bands.","Print both A4 pages single-sided at 100%. You need scissors. Do not cut past the marked dots.","1 · Cut out the loom","Cut around the solid rectangle. Fold on the dotted line. Cut each marked slit from the folded edge up to its dot, through both layers. Unfold.","2 · Cut the strips","Cut out all six strips. From the left, weave them into the loom one at a time, starting at the top. Leave the ends sticking out.","3 · Pick a pattern","Each row is one strip; each column is one loom band. Start at the left arrow. A dot means the strip goes over the band; a blank square means it goes under.","Over","Under","Checkerboard","Pairs","Steps","Fold line","Loom","Strips","Pattern cards"],
'zh':["纸条编织图案卡","剪一张纸织机，用纸条在经带上穿上绕下，编出三种花样。","两页 A4 均按 100% 单面打印。需要剪刀。不要剪过圆点。","1 · 剪出纸织机","沿实线剪下长方形，沿点线对折。每道剪口从折边开始，剪穿两层纸，到圆点就停。最后摊开。","2 · 剪出纸条","剪下六根纸条。从上到下，每根都由左向右穿过纸织机，在两端留出一截。","3 · 选择图案","图中每行是一根纸条，每列是一根经带。从左侧箭头开始。圆点表示纸条从经带上方穿过，空格表示从下方穿过。","在上","在下","棋盘格","成双","阶梯","折线","纸织机","纸条","图案卡"],
'fr':["Cartes de motifs de tissage en papier","Découpez un métier en papier et réalisez trois motifs en passant des bandes dessus et dessous.","Imprimez les deux pages A4 au recto à 100 %. Prévoyez des ciseaux. Ne dépassez pas les points.","1 · Découpez le métier","Découpez le rectangle au trait plein. Pliez au pointillé. Pour chaque fente, coupez les deux épaisseurs du pli jusqu’au point. Dépliez.","2 · Découpez les bandes","Découpez les six bandes. En partant du haut, tissez-les l’une après l’autre de gauche à droite. Laissez dépasser les extrémités.","3 · Choisissez un motif","Chaque ligne correspond à une bande et chaque colonne à un brin du métier. Commencez à la flèche de gauche. Point : passez dessus. Case vide : passez dessous.","Dessus","Dessous","Damier","Paires","Escalier","Pli","Métier","Bandes","Cartes de motifs"],
'es':["Tarjetas de patrones para tejer papel","Recorta un telar de papel y crea tres diseños pasando las tiras por encima y por debajo.","Imprime las dos páginas A4 por una sola cara al 100 %. Necesitas tijeras. No cortes más allá de los puntos.","1 · Recorta el telar","Recorta el rectángulo por la línea continua. Dóblalo por la línea de puntos. Haz cada corte desde el doblez hasta su punto, atravesando las dos capas. Desdobla.","2 · Recorta las tiras","Recorta las seis tiras. Empezando arriba, teje una a una de izquierda a derecha. Deja que sobresalgan los extremos.","3 · Elige un patrón","Cada fila es una tira y cada columna una banda del telar. Empieza por la flecha izquierda. Punto: la tira pasa por encima. Casilla vacía: pasa por debajo.","Encima","Debajo","Cuadros","Pares","Escalera","Doblez","Telar","Tiras","Tarjetas de patrones"],
'pt':["Cartões de padrões para tecer papel","Recorte um tear de papel e crie três padrões passando tiras por cima e por baixo das faixas.","Imprima as duas páginas A4 em um só lado, em tamanho real (100%). Use uma tesoura. Não ultrapasse os pontos.","1 · Recorte o tear","Recorte o retângulo pela linha contínua. Dobre na linha pontilhada. Faça cada corte da dobra até o ponto, passando pelas duas camadas. Desdobre.","2 · Recorte as tiras","Recorte as seis tiras. Comece no alto e passe uma por vez, da esquerda para a direita. Deixe as pontas para fora.","3 · Escolha um padrão","Cada linha é uma tira; cada coluna é uma faixa do tear. Comece pela seta da esquerda. Ponto: passe por cima. Casa vazia: passe por baixo.","Por cima","Por baixo","Xadrez","Pares","Escada","Dobra","Tear","Tiras","Cartões de padrões"],
'sw':["Kadi za miundo ya kusuka karatasi","Kata kiunzi cha karatasi na usuke miundo mitatu kwa kupitisha vipande juu na chini ya mikanda yake.","Chapisha kurasa mbili za A4 upande mmoja kwa ukubwa kamili (100%). Tumia mkasi. Usikate kupita nukta.","1 · Kata kiunzi cha kusukia","Kata mstatili kwenye mstari mzima. Kunja kwenye mstari wa nukta. Kwa kila mpasuo, kata tabaka zote mbili kuanzia kwenye mkunjo hadi nukta. Kunjua.","2 · Kata vipande","Kata vipande vyote sita. Anza juu; pitisha kipande kimoja baada ya kingine, kutoka kushoto kwenda kulia. Acha ncha zitokeze.","3 · Chagua muundo","Kila safu mlalo ni kipande kimoja; kila safu wima ni mkanda wa kiunzi. Anza kwenye mshale wa kushoto. Nukta: pitisha juu ya mkanda. Kisanduku tupu: pitisha chini yake.","Juu","Chini","Mraba kwa mraba","Jozi","Ngazi","Mkunjo","Kiunzi","Vipande","Kadi za miundo"],
'ar':["بطاقات أنماط لنسج الورق","قصّ نولًا ورقيًا واصنع ثلاثة أنماط بتمرير الأشرطة فوق شرائح النول وتحتها.","اطبع ورقتَي A4 على وجه واحد بالحجم الفعلي (100%). تحتاج إلى مقص. لا تتجاوز نقاط التوقّف عند القصّ.","1 · قصّ النول","قصّ المستطيل على الخط المتّصل واطوِه على خط النقاط. ابدأ كل شقّ عند الثنية واقصص طبقتَي الورق حتى النقطة، ثم ابسط الورقة.","2 · قصّ الأشرطة","قصّ الأشرطة الستة. ابدأ من أعلى النول، ومرّر كل شريط من اليسار إلى اليمين. اترك الطرفين بارزَين.","3 · اختر نمطًا","كل صف يمثّل شريطًا وكل عمود يمثّل شريحة من النول. ابدأ من السهم على اليسار. النقطة: يمرّ الشريط فوق الشريحة. المربّع الفارغ: يمرّ تحتها.","فوق","تحت","رقعة مربّعات","أزواج","درجات","خطّ الطيّ","النول","الأشرطة","بطاقات الأنماط"]
}
W,H=144,123
patterns=[
 [[(i+j)%2==0 for i in range(9)] for j in range(6)],
 [[(i//2+j)%2==0 for i in range(9)] for j in range(6)],
 [[((i-j)%4)<2 for i in range(9)] for j in range(6)]
]
assert all(len(p)==6 and all(len(r)==9 and 0<sum(r)<9 for r in p) for p in patterns)
def svg(w,h,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" dir="ltr" viewBox="0 0 {w} {h}" style="width:{w}mm;height:{h}mm" aria-hidden="true" fill="none" stroke="#222" stroke-width=".24">{body}</svg>'
def loom():
 # Nine 16 mm loom bands, eight 98 mm interior slits. Equal width avoids drift.
 inner='<rect x="0.5" y="0.5" width="144" height="122" stroke-width=".36"/>'
 for i in range(1,9):
  x=.5+16*i
  inner+=f'<line x1="{x}" x2="{x}" y1="12.5" y2="110.5" stroke-width=".35"/><circle cx="{x}" cy="12.5" r=".85" fill="#222"/><circle cx="{x}" cy="110.5" r=".85" fill="#222"/>'
 inner+='<path d="M 0.5,61.5 H 144.5" stroke-dasharray=".5 1.7" stroke="#555"/>'
 return svg(145,123,inner)
def strips():
 # 176 mm for 16 mm excess on both sides; shared cuts to save ink.
 body='<rect x=".5" y=".5" width="176" height="84" stroke-width=".36"/>'
 for i in range(1,6):
  body+=f'<path d="M .5,{.5+14*i} H 176.5" stroke-width=".32"/>'
 return svg(177,85,body)
def pattern(m):
 body='<path d="M.6,3.7 h4.9 m-1.8,-1.6 1.8,1.6 -1.8,1.6" stroke-width=".45"/><rect x="7" y="1" width="45" height="30"/>'
 for i in range(1,9):
  body+=f'<path d="M {7+5*i},1 V31"/>'
 for j in range(1,6):
  body+=f'<path d="M 7,{1+5*j} H52"/>'
 for j,row in enumerate(m):
  for i,over in enumerate(row):
   if over: body+=f'<circle cx="{9.5+5*i}" cy="{3.5+5*j}" r=".95" fill="#222" stroke="none"/>'
 return svg(53,32,body)
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#161616;font:10.5pt/1.42 'Noto Sans CJK SC','Noto Sans Arabic','DejaVu Sans',sans-serif}.page{width:210mm;height:297mm;padding:11mm 12mm 10mm;break-after:page;position:relative}.page:last-child{break-after:auto}.brand{font-size:8pt;font-weight:bold;letter-spacing:.08em;direction:ltr;text-align:left}h1{margin:3mm 0 1mm;font-size:23pt;line-height:1.3}h2{font-size:14pt;margin:4mm 0 1mm}p{margin:0 0 2mm}.art{display:flex;align-items:center;justify-content:center;direction:ltr}.loom-wrap{margin-top:6mm;position:relative}.fold{position:absolute;top:50%;max-width:19mm;left:0;transform:translateY(-50%);font-size:7.5pt;line-height:1.25}[dir=rtl] .fold{left:auto;right:0}footer{position:absolute;left:12mm;right:12mm;bottom:9mm;border-top:.24mm solid #555;padding-top:1.5mm;font-size:8pt;display:flex;justify-content:space-between;direction:ltr}.legend{display:flex;gap:6mm;align-items:center;font-size:9pt;margin:2mm 0 3mm}.legend span{display:inline-flex;align-items:center;gap:1.5mm}.demo{display:inline-grid;width:4mm;height:4mm;place-items:center;border:.23mm solid #222}.demo em{width:1.6mm;height:1.6mm;border-radius:50%;background:#222}.cards{display:flex;gap:3mm;justify-content:space-between;flex-wrap:nowrap;direction:ltr}.cards article{text-align:center;border:.2mm dashed #777;padding:2mm}.cards strong{display:block;line-height:1.3;min-height:8mm;align-content:center;font-size:9.5pt}[dir=rtl] article{direction:rtl}svg{display:block;overflow:visible}[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] p,[dir=rtl] .legend{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif}"""
def html(lang, vals):
 legend_dot='<svg viewBox="0 0 10 10" width="10" height="10" aria-hidden="true" style="width:2.3mm;height:2.3mm;display:block"><circle cx="5" cy="5" r="3.5" fill="#222"/></svg>' if lang in ('en','zh','ar','sw') else '<em></em>'
 title,summary,setup,h1,s1,h2,s2,h3,s3,over,under,*tail=map(esc,vals)
 names=tail[:3]; fold=tail[3]
 prefix=f'<!doctype html><html lang="{lang}" dir="{"rtl" if lang=="ar" else "ltr"}"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'
 footer=lambda i:f'<footer><span>awesome-A4 · CC0 1.0</span><span>{i} / 2</span></footer>'
 card_html=''.join(f'<article><strong>{label}</strong>{pattern(m)}</article>' for label,m in zip(names,patterns))
 return prefix+f"""<section class="page"><div class="brand">AWESOME-A4 / 01</div><h1>{title}</h1><p>{summary}</p><p>{setup}</p><h2>{h1}</h2><p>{s1}</p><div class="art loom-wrap">{loom()}<span class="fold">{fold}</span></div>{footer(1)}</section>
<section class="page"><div class="brand">AWESOME-A4 / 02</div><h2>{h2}</h2><p>{s2}</p><div class="art">{strips()}</div><h2>{h3}</h2><p>{s3}</p><div class="legend"><span><i class="demo">{legend_dot}</i>{over}</span><span><i class="demo"></i>{under}</span></div><div class="cards">{card_html}</div>{footer(2)}</section></body></html>"""
def main():
 meta=dict(id="paper-weave-pattern-cards",category="01-paper-crafts",license="CC0-1.0",pages=2,orientation="portrait",print_mode="single-sided",tools_needed=["scissors"],ink_friendly=True,created_at="2026-12-07",tags=["paper-craft","weaving","classroom","black-and-white"],languages=list(D),i18n={k:dict(zip(("title","summary","instructions"),v[:3])) for k,v in D.items()})
 for k in ['zh','en']:
  for field,val in meta["i18n"][k].items():meta[f"{field}_{k}"]=val
 (P/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
 for k,v in D.items():
  p=P/'editions'/k/'source.html';p.parent.mkdir(exist_ok=True,parents=True);p.write_text(html(k,v))
if __name__=='__main__': main()
