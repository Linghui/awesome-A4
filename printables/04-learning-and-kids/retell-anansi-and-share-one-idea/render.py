import json
from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
C={f.stem:json.loads(f.read_text()) for f in sorted((p/'translations').glob('*.json'))}
pot='<path d="M43 19 Q60 14 77 19 Q72 24 74 28 Q85 39 84 50 Q84 58 60 58 Q36 58 36 50 Q35 39 46 28 Q48 24 43 19Z M43 19 Q59 25 77 19 M39 48 Q60 54 81 48"/>'
spider='<ellipse cx="38" cy="42" rx="12" ry="10"/><circle cx="50" cy="42" r="6"/><path d="M35 33 L28 25 21 27 M41 33l3-12 8-2 M28 39l-8-6-8 3 M28 44l-9 3-8-3 M34 50l-7 6-8-2 M40 51l3 9 8 2 M47 36l8-9 7 1 M47 48l7 9 7-2"/>'
icons=[pot,'<path d="M90 9 V64 M101 11V64 M90 23l-14-6 M101 28l13-7"/> <g transform="translate(15 1) scale(.75)">'+spider+'</g><g transform="translate(11 24) scale(.58)">'+pot+'</g>',spider+'<path d="M75 15l6 9 10-1-7 7 2 10-11-5-8 5 1-11-6-6 10 1z"/>',pot+'<path d="M32 29l-12-6 M31 42l-17 1 M88 31l14-6 M90 45l13 5 M55 9V5 M68 9l5-5"/>']
def panel(i,text):
 art=f'<svg dir="ltr" viewBox="0 0 120 70" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#202020" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{icons[i]}</g></svg>'
 return f'<section><div class="number"><bdi>{i+1}</bdi></div>{art}<p>{escape(text)}</p></section>'
labels={
'en':('Source','Ghanaian folktale; source adaptation: Ingrid Schechter. Source illustration: Wiehan de Jager (not reused).'),
'zh':('来源','加纳民间故事；原改编：Ingrid Schechter。原插图：Wiehan de Jager（本页未使用）。'),
'es':('Fuente','Cuento popular de Ghana; adaptación original: Ingrid Schechter. Ilustración original: Wiehan de Jager (no reutilizada).'),
'fr':('Source','Conte populaire du Ghana ; adaptation d’origine : Ingrid Schechter. Illustration d’origine : Wiehan de Jager (non réutilisée).'),
'sw':('Chanzo','Hadithi ya jadi ya Ghana; toleo la chanzo: Ingrid Schechter. Picha za chanzo: Wiehan de Jager (hazikutumiwa hapa).'),
'pt':('Fonte','Conto popular de Gana; adaptação original: Ingrid Schechter. Ilustração original: Wiehan de Jager (não reutilizada).'),
'ar':('المصدر','حكاية شعبية من غانا؛ تكييف المصدر: Ingrid Schechter. رسوم المصدر: Wiehan de Jager (لم تُستخدم هنا).')}
url='https://www.africanstorybook.org/read/downloadbooklet.php?a=1&amp;d=0&amp;id=32524&amp;layout=booklet'
for l,t in C.items():
 lead,note=map(escape,labels[l])
 credit=f'{lead}: <bdi dir="ltr"><a href="{url}">Anansi and wisdom (Colour-in), AfricanStorybook.org #32524</a></bdi>. {note} <bdi dir="ltr">© African Storybook Initiative 2014. <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</bdi>'
 loc={'pt':'pt-BR','zh':'zh-Hans'}.get(l,l); dr='rtl' if l=='ar' else 'ltr'

 out=p/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{escape(t[0])}</title><style>
 @page{{size:A4;margin:14mm}}*{{box-sizing:border-box}}body{{margin:0;color:#161616;font:13pt/1.38 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}h1{{margin:0;font-size:28pt;font-weight:400}}h2{{font-size:14pt;margin:0 0 2mm;font-weight:400}}.sub{{margin:2mm 0 5mm;font-size:11pt}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:3mm}}section{{border:.3mm solid #777;border-radius:2mm;padding:2mm 3mm;min-height:54mm}}.number{{font-size:10pt}}svg{{display:block;width:38mm;max-width:100%;margin:auto}}p{{margin:0}}section p{{margin-top:2mm}}aside{{margin-top:5mm}}footer{{font-size:8pt;padding-top:4mm;margin-top:5mm;border-top:.25mm solid #777}}a{{color:inherit}}
 </style><h1>{escape(t[0])}</h1><p class="sub">{escape(t[1])}</p><main class="grid">{''.join(panel(i,s) for i,s in enumerate(t[2:6]))}</main><aside><h2>{escape(t[6])}</h2><p>{escape(t[7])}</p></aside><footer><p>{escape(t[8])}</p><p>{credit}</p></footer></html>''')
