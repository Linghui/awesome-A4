from pathlib import Path
import html,json,hashlib
data={
"en":"""How a flat picture feels deep
A pencil exercise inspired by Hokusai’s Great Wave.
Look closely
In the sketch, mark ① on the nearest shape, ② on the one in between and ③ on the farthest. Which shape hides part of another?
Move the mountain forward
Use the same three shapes in the empty frame. Draw a much larger mountain so that it covers part of the boat. Change the size and position of the wave to make it look far away. Keep part of every shape visible.
Explain your choice
The ______ looks closest because ______________________________.
Check after drawing
In the example: ① wave, ② boat, ③ mountain. The wave covers part of the boat’s bow. Bigger size and overlap can suggest depth, but size alone is not proof.
Print one side, in black and white at 100% on A4. Use a pencil; no scissors or internet needed.""",
"zh":"""平面画怎样画出远近？
从葛饰北斋的《神奈川冲浪里》得到灵感的铅笔练习。
看一看
在示意图中，把①写在最近的形状上，②写在中间的形状上，③写在最远的形状上。哪个形状挡住了另一个形状的一部分？
把山移到前面
在空白画框里重画这三个形状。把山画大很多，让它挡住船的一部分。改变浪的尺寸和位置，让它看起来在远处。每个形状都要露出一部分。
说说你的选择
________ 看起来最近，因为 ________________________。
画完再看参考答案
示意图中：①浪、②船、③山。浪遮住了一部分船头。画得大、挡住别的形状，都可以表现远近，但只看大小不能确定。
用 A4 纸按 100% 实际尺寸黑白单面打印。准备铅笔，无需剪刀或网络。""",
"es":"""Cómo dar profundidad a un dibujo plano
Una actividad con lápiz inspirada en La gran ola, de Hokusai.
Observa
En el dibujo, marca con ① la forma más cercana, con ② la intermedia y con ③ la más lejana. ¿Qué forma tapa una parte de otra?
Trae la montaña al frente
Vuelve a dibujar las tres formas en el recuadro vacío. Haz la montaña mucho más grande para que tape parte de la barca. Cambia el tamaño y la posición de la ola para que parezca lejana. Deja visible parte de cada forma.
Explica tu decisión
________ parece estar más cerca porque ______________________.
Comprueba después de dibujar
En el ejemplo: ① ola, ② barca, ③ montaña. La ola tapa parte de la proa. Un tamaño mayor y la superposición hacen que algo parezca más cercano, pero el tamaño por sí solo no basta.
Imprime en A4, por una sola cara, al 100 % y en blanco y negro. Basta un lápiz; no necesitas tijeras ni internet.""",
"fr":"""Donner de la profondeur à un dessin
Un exercice au crayon inspiré de La Grande Vague de Hokusai.
Observe
Sur le dessin, note ① sur la forme la plus proche, ② sur celle du milieu et ③ sur la plus lointaine. Quelle forme en cache une autre en partie ?
Ramène la montagne au premier plan
Redessine les trois formes dans le cadre vide. Dessine une montagne bien plus grande qui cache une partie de la barque. Change la taille et la position de la vague pour qu’elle semble loin. Laisse visible une partie de chaque forme.
Explique ton choix
________ semble le plus proche parce que ___________________.
Vérifie après avoir dessiné
Dans l’exemple : ① vague, ② barque, ③ montagne. La vague cache une partie de l’avant de la barque. La taille et le chevauchement peuvent suggérer la profondeur, mais la taille seule ne suffit pas.
Imprime en noir et blanc, au recto d’une feuille A4 à 100 %. Il suffit d’un crayon, sans ciseaux ni Internet.""",
"sw":"""Jinsi mchoro unavyoonyesha umbali
Zoezi la penseli lililochochewa na wimbi kubwa la Hokusai.
Tazama
Kwenye mchoro, weka ① kwenye umbo la karibu zaidi, ② kwenye umbo la katikati na ③ kwenye umbo la mbali zaidi. Ni umbo gani linaloficha sehemu ya jingine?
Leta mlima mbele
Chora tena maumbo hayo matatu kwenye kisanduku tupu. Chora mlima mkubwa zaidi ili ufiche sehemu ya mashua. Badili ukubwa na mahali pa wimbi ili lionekane kuwa mbali. Acha sehemu ya kila umbo ionekane.
Eleza chaguo lako
________ linaonekana kuwa karibu zaidi kwa sababu ______________.
Kagua baada ya kuchora
Katika mfano: ① wimbi, ② mashua, ③ mlima. Wimbi linaficha sehemu ya mbele ya mashua. Ukubwa na kufunikana vinaweza kuonyesha umbali, lakini ukubwa pekee hautoshi.
Chapisha kwenye karatasi ya A4 kwa ukubwa wa asilimia 100, upande mmoja, kwa rangi nyeusi na nyeupe. Unahitaji penseli tu; hakuna mkasi wala intaneti.""",
"pt":"""Como dar profundidade a um desenho
Uma atividade a lápis inspirada em A Grande Onda, de Hokusai.
Observe
No desenho, marque com ① a forma mais próxima, com ② a do meio e com ③ a mais distante. Qual forma esconde parte de outra?
Traga a montanha para a frente
Desenhe as três formas no quadro vazio. Faça uma montanha bem maior para cobrir parte do barco. Mude o tamanho e a posição da onda para ela parecer distante. Deixe visível uma parte de cada forma.
Explique sua escolha
________ parece estar mais perto porque ______________________.
Confira depois de desenhar
No exemplo: ① onda, ② barco, ③ montanha. A onda encobre parte da proa. O tamanho e a sobreposição podem sugerir profundidade, mas o tamanho sozinho não basta.
Imprima em A4, só na frente, em preto e branco e em escala de 100%. Use um lápis; não precisa de tesoura nem internet.""",
"ar":"""كيف نُظهر العمق في رسم مسطّح؟
تمرين بقلم الرصاص مستوحى من لوحة «الموجة العظيمة» لهوكوساي.
تأمّل الرسم
ضع ① على أقرب شكل، و② على الشكل الأوسط، و③ على أبعد شكل. أيّ شكل يحجب جزءًا من شكل آخر؟
قرّب الجبل
أعد رسم الأشكال الثلاثة في الإطار الفارغ. ارسم جبلًا أكبر بكثير ليحجب جزءًا من القارب. غيّر حجم الموجة وموقعها لتبدو بعيدة. اترك جزءًا من كلّ شكل ظاهرًا.
اشرح اختيارك
________ يبدو الأقرب لأنّ ________________________.
تحقّق بعد الرسم
في المثال: ① الموجة، ② القارب، ③ الجبل. تحجب الموجة جزءًا من مقدّمة القارب. قد يوحي الحجم والتداخل بالعمق، لكنّ الحجم وحده لا يكفي.
اطبع بالأبيض والأسود على ورقة بحجم A4، على وجهٍ واحد وبمقياس 100٪. تحتاج إلى قلم رصاص فقط، بلا مقصّ أو إنترنت."""
}
met="https://www.metmuseum.org/art/collection/search/36491"
out=Path(__file__).resolve().parent
asset="""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 198" width="100%" height="57mm" aria-hidden="true" style="display:block">
<defs><clipPath id="scene"><rect x="5" y="5" width="630" height="188"/></clipPath></defs>
<rect x="5" y="5" width="630" height="188" fill="white" stroke="black" stroke-width="2"/>
<g clip-path="url(#scene)" stroke="black" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="white">
<path d="M360 102 Q390 91 426 44 Q440 57 448 60 Q456 58 466 50 Q501 94 530 102Z"/>
<path d="M411 64 l12 6 11-7 12 6 14-5 14 4" fill="none" stroke-width="1.4"/>
<path d="M285 116h313m-62-17h66m-43 54h64m-41 19h30M331 112h20" fill="none" stroke-width="1.5"/>
<path d="M225 93 Q335 133 510 123 Q492 147 476 149 Q348 151 278 125Z"/>
<path d="M285 116 Q384 144 492 135m-188-19 26-27m54 41 23-30m39 30 22-24" fill="none" stroke-width="2"/>
<path d="M-2 200V125 Q24 44 113 24 Q183 7 239 54 Q266 77 281 108 Q256 87 239 87 Q249 103 251 120 Q233 104 213 101 Q220 122 209 139 Q205 109 182 100 Q154 89 125 104 Q102 122 113 171 Q118 184 136 195Z"/>
<path d="M20 165 Q49 69 116 47 Q175 28 210 54 M49 193 Q56 108 119 73 Q156 55 188 65 M81 192 Q82 151 94 128" fill="none" stroke-width="2"/>
<path d="M151 174q29-5 58-19m-91 31q45-7 61-14m55 1q36-7 56-5m11-7 66 3m-130 21 106-3m33-14 54 2" fill="none" stroke-width="1.5"/>
</g>
</svg>"""
sums=[
"One sheet: mark the three depth layers in a wave scene, then redraw the same shapes in a different order and explain how overlap changes the view.",
"一张纸：标出海浪示意图中的三个远近层次，再重画三个形状的前后关系，说说遮挡怎样影响远近感。",
"Una hoja: distingue tres planos en una escena con una ola, cambia el orden de las formas y explica cómo la superposición cambia la profundidad.",
"Une feuille pour repérer trois plans, réorganiser les formes d’une scène de vague et expliquer le rôle du chevauchement.",
"Karatasi moja ya kutambua sehemu tatu za mchoro wa wimbi, kupanga maumbo upya na kueleza jinsi kufunikana kunavyoonyesha umbali.",
"Uma folha: identifique três planos em uma cena com ondas, reorganize as formas e explique como a sobreposição muda a profundidade.",
"ورقة واحدة لتمييز ثلاثة مستويات في مشهد موجة، وإعادة ترتيب الأشكال، وشرح كيف يغيّر التداخل الإحساس بالعمق."]
font={"zh":"'Noto Sans CJK SC',sans-serif","ar":"'Noto Sans Arabic','Noto Naskh Arabic',sans-serif"}
i18n={}
for (lang,raw), summary in zip(data.items(),sums):
    title, sub, s1,t1,s2,t2,s3,t3,s4,t4,prints=map(html.escape,raw.splitlines())
    i18n[lang]={"title":raw.splitlines()[0],"summary":summary,"instructions":raw.splitlines()[-1]}
    source=f"""<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;background:#fff;color:#181818;font-family:{font.get(lang,"'Liberation Sans', sans-serif")};font-size:10.5pt;line-height:1.26}}
main{{width:210mm;min-height:297mm;padding:11mm 11mm;position:relative;margin:auto}}
h1{{font-size:26pt;line-height:1.11;margin:0 0 2.2mm}} p{{margin:0 0 2.7mm}} .sub{{font-size:11.4pt;border-bottom:1pt solid #111;padding-bottom:3mm;margin-bottom:3mm}} h2{{font-size:13pt;margin:2.4mm 0 1mm;line-height:1.2}}
.scene{{margin:1mm 0 2mm}} .frame{{height:63mm;border:1pt solid #222;position:relative;margin:2mm 1.4mm 3mm}} .frame hr{{position:absolute;inset-inline:0;top:38%;border:0;border-top:.4pt dashed #999}}
.answer{{border-top:.75pt dashed #333;padding-top:1mm;font-size:9.5pt;margin-top:3mm}} .answer h2{{font-size:11.3pt}}
footer{{border-top:.6pt solid #333;margin-top:2mm;padding-top:2mm;font-size:8.5pt}} .print{{font-weight:600}} .brand{{font-size:8pt;margin-top:1mm;margin-bottom:0}}
[dir=rtl] h1{{line-height:1.3}} [dir=rtl] body{{line-height:1.5}} [dir=rtl] .frame{{height:55mm}} [dir=rtl] h2{{line-height:1.4}}
</style></head><body><main>
<h1>{title}</h1><p class="sub">{sub}</p>
<h2>1 · {s1}</h2><p>{t1}</p><div class="scene">{asset}</div>
<h2>2 · {s2}</h2><p>{t2}</p><div class="frame" aria-hidden="true"><hr></div>
<h2>3 · {s3}</h2><p>{t3}</p>
<div class="answer"><h2>{s4}</h2><p>{t4}</p></div>
<footer><p class="print">{prints}</p><p class="brand" dir="ltr">Awesome-A4 · CC0 1.0 · Met 36491</p></footer>
</main></body></html>"""
    p=out/"editions"/lang/"source.html";p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(source,encoding="utf-8")
meta={"id":out.name,"category":"08-art-and-mindfulness",
      "languages":list(data),"pages":1,"orientation":"portrait","print_mode":"single-sided",
      "tools_needed":["pen"],"ink_friendly":True,"license":"CC0-1.0","tags":["drawing","art","museum","perspective","pencil"],"created_at":"2026-12-07","i18n":i18n,
      "sources":[{"url":met,"title":"The Metropolitan Museum of Art · Under the Wave off Kanagawa","license":"Public Domain","source_id":"met:36491","credit":"Katsushika Hokusai, ca. 1830–32; source of inspiration only; original activity artwork, not the Museum’s image."}]}
for lang in ("en","zh"):
    for k,v in i18n[lang].items(): meta[k+"_"+lang]=v
(out/"meta.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
fp=hashlib.sha256(asset.encode()).hexdigest()
(out/"sources.md").write_text(f"""# Sources and rights

Inspiration: Katsushika Hokusai, *Under the Wave off Kanagawa*, ca. 1830–32, [The Metropolitan Museum of Art, object 36491]({met}). The object page marks the work Public Domain. Checked 2026-12-07.

The example is an original schematic made for this activity, not a reproduction or traced asset; no museum image, fonts downloaded from the web, logos, or museum prose are embedded. Original illustration, exercise, and translations are dedicated under CC0 1.0. The artwork echoes the idea of three depth layers, not the exact composition of the print. No affiliation with the Museum is implied.

Core fingerprint (SHA-256 of the exact inline example SVG, UTF-8): `{fp}`.
""",encoding="utf-8")
print(fp)
