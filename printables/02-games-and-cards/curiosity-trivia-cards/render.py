#!/usr/bin/env python3
"""Render 5-language 18-card Curiosity Trivia & Kids Interactive Quiz Deck (2p A4)."""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# Each language has 18 culturally universal, kid-friendly, high-value quiz & imagination cards!
DATA = {
    "en": {
        "title": "World Curiosity Quiz Cards",
        "subtitle": "Cut along dashed lines (18 Cards) · Single-sided B&W · Answers upside-down below each question",
        "ans_prefix": "Answer: ",
        "cards": [
            ("NATURE", "Which animal is the tallest land animal on Earth?", "The giraffe (up to 5.5 meters tall)!"),
            ("SCIENCE", "What gas do green plants release into the air when they make food in sunlight?", "Oxygen — the air we breathe!"),
            ("EARTH", "Which river in Africa is one of the two longest rivers in the world?", "The Nile River (~6,650 km)."),
            ("BODY", "How many times does a healthy resting human heart beat in one single day?", "About 100,000 times every day!"),
            ("SPACE", "Why does the Moon shine bright in the night sky?", "It reflects sunlight like a giant mirror."),
            ("WATER", "At what temperature (in °C) does clean water boil at sea level?", "100°C — boiling kills germs in water!"),
            ("MATH", "A farmer has 4 baskets with 6 mangoes each. If she shares 5 mangoes, how many are left?", "19 mangoes (4 × 6 − 5 = 19)."),
            ("ANIMALS", "How many hearts does an octopus have?", "Three hearts — and blue blood!"),
            ("IMAGINE", "GROUP CHALLENGE: Name 3 ways your school or village could save clean water every day.", "Open discussion — celebrate every creative idea!"),
            ("SCIENCE", "Why do we see lightning BEFORE we hear thunder during a storm?", "Light travels nearly a million times faster than sound."),
            ("EARTH", "How many continents are there on planet Earth?", "7: Africa, Asia, Europe, N. America, S. America, Oceania, Antarctica."),
            ("NATURE", "Why are honeybees so important for the food humans eat?", "They pollinate flowers so fruits, nuts & crops can grow."),
            ("BODY", "Which organ in your body uses about 20% of all your energy even while resting?", "Your brain!"),
            ("SPACE", "How long does it take Earth to travel once completely around the Sun?", "One year (about 365.25 days)."),
            ("MATH", "Riddle: I am an odd number. Take away one letter and I become 'even'. What number am I?", "SEVEN (remove 'S' → EVEN)!"),
            ("HEALTH", "For how many seconds should you scrub your hands with soap to wash away germs?", "At least 20 seconds (sing a short song twice!)."),
            ("ANIMALS", "Which mammal can truly fly — not just glide?", "The bat!"),
            ("IMAGINE", "STORY GAME: If you could invent one helpful machine for your community, what would it do?", "Everyone takes 30 seconds to pitch their invention!")
        ]
    },
    "fr": {
        "title": "Cartes Quiz Curiosité du Monde",
        "subtitle": "Découpe sur les pointillés (18 cartes) · Noir & Blanc · Réponses à l'envers en bas",
        "ans_prefix": "Réponse : ",
        "cards": [
            ("NATURE", "Quel est l'animal terrestre le plus grand de la planète ?", "La girafe (jusqu'à 5,5 mètres de haut) !"),
            ("SCIENCE", "Quel gaz les plantes vertes libèrent-elles grâce au soleil ?", "L'oxygène — l'air que nous respirons !"),
            ("TERRE", "Quel grand fleuve d'Afrique est l'un des deux plus longs du monde ?", "Le Nil (environ 6 650 km)."),
            ("CORPS", "Combien de fois le cœur humain bat-il environ en une seule journée ?", "Environ 100 000 fois par jour !"),
            ("ESPACE", "Pourquoi la Lune brille-t-elle dans le ciel la nuit ?", "Elle reflète la lumière du Soleil comme un miroir."),
            ("EAU", "À quelle température (en °C) l'eau bout-elle au niveau de la mer ?", "100 °C — faire bouillir l'eau tue les microbes !"),
            ("MATHS", "Une agricultrice a 4 paniers de 6 mangues. Elle en offre 5. Combien en reste-t-il ?", "19 mangues (4 × 6 − 5 = 19)."),
            ("ANIMAUX", "Combien de cœurs possède une pieuvre ?", "Trois cœurs — et du sang bleu !"),
            ("IDÉES", "DÉFI DE GROUPE : Cite 3 façons simples d'économiser l'eau potable chaque jour.", "Discussion ouverte — bravo à chaque bonne idée !"),
            ("SCIENCE", "Pourquoi voit-on l'éclair AVANT d'entendre le tonnerre ?", "La lumière voyage beaucoup plus vite que le son."),
            ("TERRE", "Combien y a-t-il de continents sur la planète Terre ?", "7 : Afrique, Asie, Europe, Amérique du N., du S., Océanie, Antarctique."),
            ("NATURE", "Pourquoi les abeilles sont-elles si précieuses pour notre nourriture ?", "Elles pollinisent les fleurs pour faire pousser fruits et récoltes."),
            ("CORPS", "Quel organe utilise environ 20 % de toute l'énergie de ton corps ?", "Ton cerveau !"),
            ("ESPACE", "Combien de temps la Terre met-elle pour faire un tour complet du Soleil ?", "Un an (environ 365 jours et quart)."),
            ("MATHS", "Devinette : Je suis un nombre entre 10 et 20. Mes deux chiffres additionnés font 7. Qui suis-je ?", "16 (1 + 6 = 7) !"),
            ("SANTÉ", "Pendant combien de secondes faut-il se laver les mains au savon ?", "Au moins 20 secondes (chante une petite chanson deux fois) !"),
            ("ANIMAUX", "Quel est le seul mammifère capable de voler vraiment ?", "La chauve-souris !"),
            ("IDÉES", "JEU D'HISTOIRE : Si tu pouvais inventer une machine utile pour ton village ou école, que ferait-elle ?", "Chacun a 30 secondes pour présenter son invention !")
        ]
    },
    "sw": {
        "title": "Kadi za Maswali ya Udadisi Duniani",
        "subtitle": "Kata kwenye mistari yenye nukta (Kadi 18) · Nyeusi na Nyeupe · Majibu yamegeuzwa chini",
        "ans_prefix": "Jibu: ",
        "cards": [
            ("ASILI", "Ni mnyama gani wa nchi kavu mrefu zaidi duniani?", "Twiga (hadi urefu wa mita 5.5)!"),
            ("SAYANSI", "Mimea ya kijani hutoa gesi gani hewani inapotengeneza chakula juani?", "Oksijeni — hewa tunayovuta!"),
            ("DUNIA", "Ni mto gani barani Afrika ni mmoja wa mito miwili mirefu zaidi duniani?", "Mto Naili (takriban kilomita 6,650)."),
            ("MWILI", "Moyo wa binadamu hupiga mara ngapi kwa siku moja?", "Takriban mara 100,000 kila siku!"),
            ("ANGA", "Kwa nini Mwezi hung'aa angani wakati wa usiku?", "Unaakisi mwanga wa Jua kama kioo kikubwa."),
            ("MAJI", "Maji safi huchemka katika joto gani (nyuzi C) usawa wa bahari?", "100°C — kuchemsha maji huua vijidudu!"),
            ("HESABU", "Mkulima ana vikapu 4 vyenye maembe 6 kila kimoja. Akigawa maembe 5, yanabaki mangapi?", "Maembe 19 (4 × 6 − 5 = 19)."),
            ("WANYAMA", "Pweza ana mioyo mingapi?", "Mioyo mitatu — na damu ya buluu!"),
            ("WAZO", "CHANGAMOTO YA KUNDI: Taja njia 3 za kutunza maji safi shuleni au nyumbani kila siku.", "Majadiliano wazi — pongeza kila wazo zuri!"),
            ("SAYANSI", "Kwa nini tunaona umeme wa radi KABLA ya kusikia ngurumo?", "Mwanga husafiri kwa kasi kubwa sana kuliko sauti."),
            ("DUNIA", "Kuna mabara mangapi duniani?", "7: Afrika, Asia, Ulaya, Amerika Kaskazini, Kusini, Oceania, Antaktika."),
            ("ASILI", "Kwa nini nyuki ni muhimu sana kwa chakula cha binadamu?", "Wanachavusha maua ili matunda na mazao yakue."),
            ("MWILI", "Ni kiungo gani cha mwili kinachotumia takriban 20% ya nguvu zako zote?", "Ubongo wako!"),
            ("ANGA", "Dunia huchukua muda gani kuzunguka Jua mara moja kamili?", "Mwaka mmoja (takriban siku 365 na robo)."),
            ("HESABU", "Fumbo: Mimi ni namba kati ya 10 na 20. Ukijumlisha tarakimu zangu unapata 7. Mimi ni namba gani?", "16 (1 + 6 = 7)!"),
            ("AFYA", "Unapaswa kusugua mikono kwa sabuni kwa sekunde ngapi kuondoa vijidudu?", "Angalau sekunde 20 (imba wimbo mfupi mara mbili)!"),
            ("WANYAMA", "Ni mnyama gani pekee anayenyonyesha awezaye kuruka kweli angani?", "Popo!"),
            ("WAZO", "MCHEZO WA HADITHI: Ungeweza kuvumbua kifaa kimoja cha kusaidia jamii yako, kingefanya nini?", "Kila mtu achukue sekunde 30 kuelezea uvumbuzi wake!")
        ]
    },
    "es": {
        "title": "Tarjetas de Preguntas y Curiosidad",
        "subtitle": "Recorta por las líneas punteadas (18 tarjetas) · Blanco y Negro · Respuestas invertidas abajo",
        "ans_prefix": "Respuesta: ",
        "cards": [
            ("NATURA", "¿Cuál es el animal terrestre más alto del planeta?", "La jirafa (hasta 5,5 metros de altura)."),
            ("CIENCIA", "¿Qué gas liberan las plantas verdes al aire cuando reciben luz solar?", "Oxígeno — el aire que respiramos."),
            ("TIERRA", "¿Qué gran río de África es uno de los dos ríos más largos del mundo?", "El río Nilo (unos 6.650 km)."),
            ("CUERPO", "¿Cuántas veces late aproximadamente el corazón humano en un solo día?", "¡Unas 100.000 veces cada día!"),
            ("ESPACIO", "¿Por qué brilla la Luna en el cielo nocturno?", "Refleja la luz del Sol como un espejo gigante."),
            ("AGUA", "¿A qué temperatura (en °C) hierve el agua a nivel del mar?", "A 100 °C — ¡hervir el agua elimina gérmenes!"),
            ("MATES", "Una agricultora tiene 4 cestas con 6 mangos cada una. Si regala 5, ¿cuántos quedan?", "19 mangos (4 × 6 − 5 = 19)."),
            ("ANIMALES", "¿Cuántos corazones tiene un pulpo?", "¡Tres corazones y sangre azul!"),
            ("IMAGINA", "RETO EN GRUPO: Nombra 3 formas de cuidar y ahorrar agua limpia cada día.", "¡Debate abierto — celebren cada idea creativa!"),
            ("CIENCIA", "¿Por qué vemos el relámpago ANTES de escuchar el trueno?", "La luz viaja casi un millón de veces más rápido que el sonido."),
            ("TIERRA", "¿Cuántos continentes existen en el planeta Tierra?", "7: África, Asia, Europa, América N., América S., Oceanía y Antártida."),
            ("NATURA", "¿Por qué son tan importantes las abejas para nuestra alimentación?", "Polinizan las flores para que crezcan frutas, semillas y cultivos."),
            ("CUERPO", "¿Qué órgano de tu cuerpo usa cerca del 20 % de toda tu energía?", "¡Tu cerebro!"),
            ("ESPACIO", "¿Cuánto tarda la Tierra en dar una vuelta completa alrededor del Sol?", "Un año (unos 365,25 días)."),
            ("MATES", "Acertijo: Soy un número entre 10 y 20. Si sumas mis dos cifras obtienes 7. ¿Quién soy?", "¡El 16 (1 + 6 = 7)!"),
            ("SALUD", "¿Durante cuántos segundos debes frotarte las manos con jabón?", "Al menos 20 segundos (canta una canción corta dos veces)."),
            ("ANIMALES", "¿Qué mamífero es capaz de volar de verdad?", "¡El murciélago!"),
            ("IMAGINA", "JUEGO DE HISTORIAS: Si inventaras una máquina útil para tu comunidad, ¿qué haría?", "¡Cada jugador tiene 30 segundos para contar su invento!")
        ]
    },
    "zh": {
        "title": "世界好奇心问答游戏卡",
        "subtitle": "沿虚线剪成 18 张卡片 · 单面黑白省墨 · 答案倒印在每张卡片底部",
        "ans_prefix": "答案：",
        "cards": [
            ("自然", "地球上陆地身高最高的动物是什么？", "长颈鹿（身高可达 5.5 米）！"),
            ("科学", "绿色植物在阳光下制造养分时，会向空气中释放什么气体？", "氧气——正是我们呼吸的空气！"),
            ("地理", "非洲哪条大河是世界上最长的两条河流之一？", "尼罗河（全长约 6,650 公里）。"),
            ("人体", "一颗健康的人类心脏，一天大约会跳动多少次？", "大约 10 万次！"),
            ("宇宙", "为什么月亮在夜晚的空中看起来这么明亮？", "它像一面大镜子一样反射太阳光。"),
            ("水源", "在海平面标准气压下，水在多少摄氏度会沸腾？", "100°C——把水烧开可以有效杀灭病菌！"),
            ("数学", "农夫有 4 个篮子，每个篮子有 6 个芒果，分给朋友 5 个后还剩几个？", "19 个芒果（4 × 6 − 5 = 19）。"),
            ("动物", "章鱼一共有几颗心脏？", "3 颗心脏——而且它的血液是蓝色的！"),
            ("共创", "小组挑战：说出 3 个每天在学校或家里节约干净饮用水的好办法。", "开放讨论——为每一个有创意的想法鼓掌！"),
            ("科学", "打雷下雨时，为什么我们总是先看到闪电，后听到雷声？", "光的传播速度比声音快近一百万倍。"),
            ("地理", "地球上一共有哪七大洲？", "非洲、亚洲、欧洲、北美洲、南美洲、大洋洲、南极洲。"),
            ("自然", "为什么蜜蜂对人类每天吃的食物至关重要？", "它们帮花朵传粉，水果、坚果和农作物才能结果。"),
            ("人体", "即使在安静休息时，身体哪个器官就消耗了约 20% 的能量？", "你的大脑！"),
            ("宇宙", "地球绕太阳公转完整一圈需要多长时间？", "一年（约 365.25 天）。"),
            ("数学", "数字谜题：我是一个 10 到 20 之间的数，两位数字相加等于 7，我是谁？", "16（1 + 6 = 7）！"),
            ("健康", "用肥皂洗手时，至少要认真搓洗多少秒才能有效洗净病菌？", "至少 20 秒（差不多唱两遍生日快乐歌）！"),
            ("动物", "唯一真正具备持续飞行能力的哺乳动物是什么？", "蝙蝠！"),
            ("想象", "故事接龙：如果你能为家乡或学校发明一台有用的机器，它会做什么？", "每人用 30 秒向大家介绍你的神奇发明！")
        ]
    }
}


def render_card(idx: int, cat: str, q: str, a: str, ans_prefix: str) -> str:
    return f"""
    <div class="card">
      <div class="card-top">
        <span class="cat-badge">{html.escape(cat)}</span>
        <span class="card-num">#{idx:02d}</span>
      </div>
      <div class="card-q">{html.escape(q)}</div>
      <div class="card-a-wrap">
        <div class="card-a">{html.escape(ans_prefix + a)}</div>
      </div>
    </div>
    """


def render_lang(lang: str, d: dict) -> str:
    p1_cards = "".join(
        render_card(i + 1, c[0], c[1], c[2], d["ans_prefix"])
        for i, c in enumerate(d["cards"][:9])
    )
    p2_cards = "".join(
        render_card(i + 10, c[0], c[1], c[2], d["ans_prefix"])
        for i, c in enumerate(d["cards"][9:18])
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(d['title'])} - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    padding: 9mm 10mm 8mm 10mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    overflow: hidden;
  }}
  .page:last-child {{ page-break-after: auto; }}
  header {{
    display: flex;
    flex-direction: column;
    gap: 0.8mm;
    border-bottom: 1.2pt solid #111;
    padding-bottom: 2mm;
    margin-bottom: 3mm;
  }}
  header h1 {{ font-size: 13pt; font-weight: 800; }}
  header .sub {{ font-size: 7.4pt; color: #444; }}
  .deck {{
    flex: 1;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    border-top: 0.6pt dashed #555;
    border-left: 0.6pt dashed #555;
  }}
  .card {{
    border-right: 0.6pt dashed #555;
    border-bottom: 0.6pt dashed #555;
    padding: 4.5mm 4.2mm 4mm 4.2mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
  }}
  .card::before {{
    content: "";
    position: absolute;
    inset: 2.2mm;
    border: 0.8pt solid #111;
    border-radius: 2mm;
    pointer-events: none;
  }}
  .card-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1mm 1.5mm 0 1.5mm;
  }}
  .cat-badge {{
    font-size: 6.5pt;
    font-weight: 800;
    letter-spacing: 0.08em;
    border: 0.7pt solid #111;
    padding: 0.5mm 1.8mm;
    border-radius: 1mm;
  }}
  .card-num {{
    font-family: Menlo, Consolas, monospace;
    font-size: 7.5pt;
    font-weight: 700;
    color: #555;
  }}
  .card-q {{
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 2mm 2mm;
    font-size: 9.8pt;
    line-height: 1.42;
    font-weight: 700;
    color: #000;
  }}
  .card-a-wrap {{
    border-top: 0.5pt dotted #888;
    margin: 0 1.5mm 0.8mm 1.5mm;
    padding-top: 1.8mm;
  }}
  .card-a {{
    transform: rotate(180deg);
    text-align: center;
    font-size: 7pt;
    line-height: 1.35;
    color: #333;
  }}
  footer {{
    margin-top: 2.5mm;
    display: flex;
    justify-content: space-between;
    font-size: 7pt;
    color: #555;
  }}
</style>
</head>
<body>
  <section class="page">
    <header>
      <h1>✂ {html.escape(d['title'])}</h1>
      <span class="sub">{html.escape(d['subtitle'])}</span>
    </header>
    <div class="deck">{p1_cards}</div>
    <footer>
      <span>awesome-A4 · {d.get("footer", "Free CC0 Printable")} ({lang.upper()})</span>
      <span>github.com/Linghui/awesome-A4 · {d.get("page", "Page")} 1/2 ({d.get("cards_label", "Cards")} 01–09)</span>
    </footer>
  </section>
  <section class="page">
    <header>
      <h1>✂ {html.escape(d['title'])}</h1>
      <span class="sub">{html.escape(d['subtitle'])}</span>
    </header>
    <div class="deck">{p2_cards}</div>
    <footer>
      <span>awesome-A4 · {d.get("footer", "Free CC0 Printable")} ({lang.upper()})</span>
      <span>github.com/Linghui/awesome-A4 · {d.get("page", "Page")} 2/2 ({d.get("cards_label", "Cards")} 10–18)</span>
    </footer>
  </section>
</body>
</html>
"""


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    # Additional editions are sourced from independently maintained locale files.
    additional = {file.stem: json.loads(file.read_text(encoding="utf-8"))
                  for file in trans_dir.glob("*.json") if file.stem not in DATA}
    for lang, d in {**DATA, **additional}.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_lang(lang, d)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}h1,.sub,.card-q,.card-a{text-align:right;direction:rtl}.card-q,.card-a{line-height:1.42;}.cat-badge{letter-spacing:0}'+"</style></head>", 1)
            doc = doc.replace('Free CC0 Printable', 'مادة للطباعة مجاناً وفق CC0')
            doc = doc.replace('Page 1/2 (Cards 01–09)', 'الصفحة 1 من 2 (البطاقات 1–9)')
            doc = doc.replace('Page 2/2 (Cards 10–18)', 'الصفحة 2 من 2 (البطاقات 10–18)')
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
