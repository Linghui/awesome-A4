#!/usr/bin/env python3
"""Rebuild original rhythm deck source, no network or dependencies."""
import hashlib
import html
import json
import sys
from pathlib import Path
from string import Template

ROOT = Path(sys.argv[1]) / "clap-pass-rhythm-deck" if len(sys.argv)>1 else Path(__file__).resolve().parent
ROOT.mkdir(parents=True, exist_ok=True)
this = Path(__file__).resolve()
if this != (ROOT/"render.py").resolve():
 (ROOT/"render.py").write_text(this.read_text(encoding="utf-8"), encoding="utf-8")
i18n = json.loads("{\"en\":[\"Clap, rest, pass\",\"A four-beat rhythm game for 2–5 players. Play with sound or quietly.\",\"Print one A4 page at 100%, single-sided, in black and white. Cut along the dashed lines. Scissors are optional: point to cards instead.\",\"Draw or choose one card. The leader points to its four boxes in order, one per steady beat. Everyone claps on ● and keeps still on ○. In quiet mode, tap one fingertip into your other palm on ● instead.\",\"After beat 4, pass the lead to the next player without adding an extra beat. Try two cards in a row: use the same pace from start to finish.\",\"Check: On card B, clap on beats 1 and 4 only. When you play A then D, clap on beats 1, 3, 6 and 7 of the eight-beat sequence.\",\"Clap / touch\",\"Rest\",\"Start here\",\"Rhythm cards\"],\"zh\":[\"拍手、停一拍、传下去\",\"2–5 人的四拍节奏游戏，可以拍出声音，也可以安静地玩。\",\"A4 黑白单面打印，选择 100% 实际大小。沿虚线剪卡；没有剪刀时，直接指着卡片玩。\",\"抽一张或选一张。领拍人按顺序每拍指一格，速度保持均匀。看到 ● 就拍手，看到 ○ 就静止一拍。安静玩法：看到 ● 时，用一根手指轻点另一只手的掌心。\",\"第 4 拍结束后，让下一位接着领拍，不多停一拍。进阶：连玩两张卡，从头到尾速度不变。\",\"对答案：B 卡只在第 1、4 拍拍手。先玩 A 再玩 D，八拍中只在第 1、3、6、7 拍拍手。\",\"拍手／轻点\",\"静止一拍\",\"从这里开始\",\"节奏卡\"],\"es\":[\"Aplaude, descansa, pasa\",\"Un juego de ritmo de cuatro pulsos para 2–5 personas, con opción silenciosa.\",\"Imprime una hoja A4 en blanco y negro, a una cara y al 100 %. Recorta por las líneas discontinuas o juega señalando las tarjetas sin cortarlas.\",\"Elijan una tarjeta. Quien guía señala las cuatro casillas en orden, una por pulso, a un ritmo constante. Den una palmada con ● y guarden quietud con ○. Para jugar en silencio, toquen la otra palma con un dedo en cada ●.\",\"Después del cuarto pulso, la persona siguiente guía sin añadir una pausa. Prueben dos tarjetas seguidas sin cambiar de ritmo.\",\"Comprueba: con la tarjeta B, aplaude solo en los pulsos 1 y 4. Con A y luego D, aplaude en los pulsos 1, 3, 6 y 7 de la secuencia de ocho.\",\"Aplaude o toca\",\"Pausa\",\"Empieza aquí\",\"Tarjetas de ritmo\"],\"fr\":[\"Frappe, pause, passe\",\"Un jeu de rythme à quatre temps pour 2 à 5 personnes, avec une variante silencieuse.\",\"Imprime une feuille A4 en noir et blanc, au recto et à 100 %. Découpe en suivant les pointillés, ou montre simplement les cartes sans les découper.\",\"Choisissez une carte. La personne qui mène montre les quatre cases dans l’ordre, une par temps, à vitesse régulière. Tapez dans les mains sur ● et restez immobiles sur ○. En silence, touchez l’autre paume du bout d’un doigt sur ●.\",\"Après le quatrième temps, la personne suivante prend le relais sans ajouter de pause. Essayez deux cartes de suite en gardant le même tempo.\",\"Vérifie : pour la carte B, frappe uniquement aux temps 1 et 4. Avec A puis D, frappe aux temps 1, 3, 6 et 7 de la séquence de huit temps.\",\"Frappe ou touche\",\"Pause\",\"Commence ici\",\"Cartes de rythme\"],\"sw\":[\"Piga makofi, tulia, mpe mwenzako zamu\",\"Mchezo wa midundo minne kwa watu 2–5, wenye njia ya kucheza bila sauti.\",\"Chapisha kwenye karatasi moja ya A4, upande mmoja, kwa ukubwa wa 100%, kwa rangi nyeusi na nyeupe. Kata kwenye mistari ya nukta au onyesha kadi bila kuzikata.\",\"Chagueni kadi moja. Kiongozi aonyeshe visanduku vinne kwa mpangilio, kisanduku kimoja kwa kila mpigo, kwa mwendo uleule. Pigeni makofi kwenye ● na mtulie kwenye ○. Ili kucheza kimya, guseni kiganja cha mkono mwingine kwa kidole kwenye kila ●.\",\"Baada ya mpigo wa nne, mpe mtu anayefuata zamu ya kuongoza bila kuongeza mpigo. Jaribuni kadi mbili mfululizo bila kubadili kasi.\",\"Jibu la kujikagua: kwenye kadi B, piga makofi katika mpigo wa 1 na wa 4 tu. Ukicheza A kisha D, piga makofi katika mipigo ya 1, 3, 6 na 7 kati ya minane.\",\"Piga makofi au gusa\",\"Tulia\",\"Anza hapa\",\"Kadi za midundo\"],\"pt\":[\"Bata palmas, pare, passe a vez\",\"Um jogo de ritmo de quatro tempos para 2 a 5 pessoas, com opção silenciosa.\",\"Imprima uma folha A4 em preto e branco, só na frente e em tamanho real (100%). Recorte nas linhas tracejadas ou aponte para as cartas sem cortar.\",\"Escolham uma carta. Quem lidera aponta as quatro casas em ordem, uma por tempo, num ritmo constante. Batam palmas no ● e fiquem imóveis no ○. Para jogar em silêncio, toquem a outra palma com a ponta de um dedo no ●.\",\"Depois do quarto tempo, a próxima pessoa assume a liderança sem acrescentar uma pausa. Tentem duas cartas seguidas sem mudar a velocidade.\",\"Confira: na carta B, bata palmas só nos tempos 1 e 4. Com A e depois D, bata palmas nos tempos 1, 3, 6 e 7 da sequência de oito tempos.\",\"Bata palmas ou toque\",\"Pausa\",\"Comece aqui\",\"Cartas de ritmo\"],\"ar\":[\"صفّق، اسكن، مرّر الدور\",\"لعبة إيقاع من أربع نبضات لشخصين إلى خمسة أشخاص، ولها طريقة صامتة.\",\"اطبع ورقة A4 بالأبيض والأسود، على وجه واحد وبالحجم الفعلي (١٠٠٪). قصّ على الخطوط المتقطعة أو أشر إلى البطاقات دون قصّها.\",\"اختاروا بطاقة. يشير القائد إلى الخانات الأربع بالترتيب من اليمين إلى اليسار، خانةً لكل نبضة، بسرعة ثابتة. صفّقوا عند ● وابقوا ساكنين عند ○. للعب بصمت، المسوا راحة اليد الأخرى بطرف إصبع عند ●.\",\"بعد النبضة الرابعة، يقود اللاعب التالي دون إضافة وقفة. جرّبوا بطاقتين متتاليتين مع الحفاظ على السرعة نفسها.\",\"للتأكد: في البطاقة B صفّق عند النبضتين ١ و٤ فقط. مع A ثم D، صفّق عند النبضات ١ و٣ و٦ و٧ من النبضات الثماني.\",\"صفّق أو المس\",\"اسكن\",\"ابدأ من هنا\",\"بطاقات الإيقاع\"]}")
cards = {"A": (1,0,1,0), "B": (1,0,0,1), "C": (1,1,1,0), "D": (0,1,1,0)}
def beat_ids(seq): return [i for i, val in enumerate(seq, 1) if val]
assert beat_ids(cards["B"]) == [1,4]
assert beat_ids(cards["A"] + cards["D"]) == [1,3,6,7]
def safe(x): return html.escape(x, quote=True)
def num(i, lang): return "٠١٢٣٤٥٦٧٨٩"[i] if lang == "ar" else str(i)
meta = {
 "id": ROOT.name, "category": "02-games-and-cards",
 "title_zh": i18n["zh"][0], "title_en": i18n["en"][0],
 "summary_zh": i18n["zh"][1], "summary_en": i18n["en"][1],
 "instructions_zh": i18n["zh"][2], "instructions_en": i18n["en"][2],
 "languages": list(i18n), "pages": 1, "orientation": "portrait",
 "print_mode": "single-sided", "tools_needed": ["optional scissors"],
 "ink_friendly": True, "license": "CC0-1.0",
 "tags": ["cooperation","music","rhythm","classroom","offline"],
 "created_at": "2026-12-07",
 "i18n": {lang: {"title": t[0],"summary": t[1],"instructions": t[2]} for lang,t in i18n.items()}
}
(ROOT / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2)+"\n",encoding="utf-8")
tpl = Template('''<!doctype html>
<html lang="$lang" dir="$direction">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<style>
@page{size:A4 portrait;margin:12mm}
*{box-sizing:border-box}
body{margin:0;color:#111;background:#fff;font:11pt/1.42 "Noto Sans CJK SC","Noto Sans",system-ui,sans-serif}
body:lang(ar){font-family:Amiri,"Noto Naskh Arabic",serif;font-size:13pt;line-height:1.32}
main{max-width:186mm;margin:auto}
h1{font-size:24pt;line-height:1.15;margin:4mm 0 2mm;font-weight:850}
p{margin:0 0 3mm}
.intro{font-size:12pt;font-weight:600;margin-bottom:6mm}
.steps{border-block-start:1.5pt solid;padding-block-start:3mm}
ol{margin:0 0 5mm;padding-inline-start:7mm}
li{padding-inline-start:1.5mm;margin-bottom:2.2mm}
h2{font-size:13pt;margin:0 0 2.5mm}
.legend{display:flex;flex-wrap:wrap;gap:2mm 9mm;align-items:center;margin:0 0 5mm;font-size:10pt}
.legend>span{display:inline-flex;gap:2mm;align-items:center}
.mark{display:inline-block;width:4.6mm;height:4.6mm;border:0.35mm solid #111;border-radius:50%}
.mark.hit{background:#111;print-color-adjust:exact;-webkit-print-color-adjust:exact}
.cards{display:grid;grid-template-columns:1fr 1fr;border:1.1pt dashed;break-inside:avoid}
article{min-block-size:44mm;padding:4mm;break-inside:avoid}
article:nth-child(odd){border-inline-end:1.1pt dashed}
article:nth-child(-n+2){border-block-end:1.1pt dashed}
.cardTop{display:flex;align-items:baseline;justify-content:space-between;margin-block-end:4mm;gap:3mm}
.cardTop bdi{font-size:17pt;font-weight:850}
.count{font-size:9pt;font-weight:600;text-align:end}
.beats{display:grid;grid-template-columns:repeat(4,1fr);border:.85pt solid;text-align:center}
.beat{display:grid;justify-items:center;align-content:center;gap:1.6mm;min-block-size:19mm}
.beat+ .beat{border-inline-start:.6pt solid}
.beat small{font-size:9pt;font-weight:650}
.answer{margin:7mm 0 4mm;padding:3mm 0 0;border-top:1pt dashed;font-size:10pt}
footer{font:8pt/1.2 system-ui,sans-serif;border-block-start:.5pt solid;padding-top:2mm;text-align:center;color:#444}
@media screen{main{padding:6mm}}
@media print{main{padding:0}}
</style>
<main>
<header><h1>$title</h1><p class="intro">$summary</p></header>
<section class="steps"><ol><li>$print</li><li>$play</li><li>$next</li></ol></section>
<h2>$card_heading</h2>
<div class="legend"><span><i class="mark hit" aria-hidden="true"></i>$hit</span><span><i class="mark" aria-hidden="true"></i>$rest</span></div>
<section class="cards" aria-label="$card_heading">$cards</section>
<p class="answer">$answer</p>
<footer>Awesome-A4 · CC0 1.0</footer>
</main>
</html>
''')
for lang,t in i18n.items():
 title,summary,printing,play,next_step,answer,hit,rest,start,card_heading=t
 direction = 'rtl' if lang == 'ar' else 'ltr'
 if lang=="ar":
    for letter in ("A","B","D"):
        answer=answer.replace(letter, "\u2066"+letter+"\u2069")
 art=[]
 for letter,seq in cards.items():
    marks=''.join(f'<div class="beat" aria-label="{num(i, lang)}: {safe(hit if flag else rest)}"><small>{num(i, lang)}</small><i class="mark{" hit" if flag else ""}" aria-hidden="true"></i></div>' for i,flag in enumerate(seq,1))
    arrow='←' if lang=='ar' else '→'
    art.append(f'<article><div class="cardTop"><span class="count">{safe(start)} {arrow}</span><bdi dir="ltr">{letter}</bdi></div><div class="beats">{marks}</div></article>')
 page=tpl.substitute(lang=lang,direction=direction,title=safe(title),summary=safe(summary),print=safe(printing),play=safe(play),next=safe(next_step),hit=safe(hit),rest=safe(rest),card_heading=safe(card_heading),cards="".join(art),answer=safe(answer))
 d=ROOT/"editions"/lang
 d.mkdir(parents=True,exist_ok=True)
 (d/"source.html").write_text(page,encoding="utf-8")
(ROOT/"sources.md").write_text("""# Source and rights

This original four-card rhythm activity, layouts, graphics, rules and seven editions were made for Awesome-A4 and dedicated under CC0 1.0. The common ideas of clapping, resting, and taking turns are not borrowed from a specific work. No third-party image, audio, score, or typeface file was included. Only locally available fonts are used when rendering.

Rhythm encoding: A 1010; B 1001; C 1110; D 0110. One box per beat; 1 means clap or quiet touch, 0 means rest. The Arabic edition reads the beat grid from right to left. The card patterns and answers are otherwise the same.
""", encoding="utf-8")
print(ROOT)
print("Seven original source editions. Pattern SHA256:",hashlib.sha256(b"clap-pass-rhythm-deck|1010|1001|1110|0110|4beats|silent palm touch").hexdigest())

