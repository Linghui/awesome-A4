#!/usr/bin/env python3
"""Render 7-language 1-Sheet 8-Page Pocket Book of World Traditional Proverbs (Public Domain)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from zine_maker import render_zine_html

COVER_SVG = """
<svg viewBox="0 0 80 74" width="72" height="66" xmlns="http://www.w3.org/2000/svg">
  <circle cx="40" cy="37" r="28" fill="none" stroke="#111" stroke-width="1.3"/>
  <ellipse cx="40" cy="37" rx="14" ry="28" fill="none" stroke="#111" stroke-width="0.9"/>
  <line x1="12" y1="37" x2="68" y2="37" stroke="#111" stroke-width="0.9"/>
  <path d="M 16 24 Q 40 31 64 24 M 16 50 Q 40 43 64 50" fill="none" stroke="#111" stroke-width="0.8"/>
  <circle cx="40" cy="37" r="3.2" fill="#111"/>
</svg>
"""

SPECS = {
    "en": {
        "doc_title": "World Wisdom Proverbs — 8-Page Pocket Book (EN)",
        "cover_eyebrow": "PUBLIC DOMAIN · SHARED WISDOM",
        "cover_title": "World Proverbs",
        "cover_title_sub": "Wisdom Across Continents",
        "cover_subtitle": "Timeless traditional proverbs from Africa, Asia, Latin America, Arabia & Europe in one folded A4 booklet.",
        "cover_author": "Traditional Folk Wisdom",
        "cover_badge": "1-SHEET · 8P",
        "cover_svg": COVER_SVG,
        "back_note": "Wisdom belongs to all humanity. Fold this free booklet, share your favorite proverb aloud, and gift it to a friend!",
        "license_line": "Public Domain Folk Wisdom · CC0 Design · Print & Share Freely",
        "pages": [
            {"num": 2, "kicker": "I · UNITY", "title": "Walking Together", "body_html": "<p>“If you want to go fast, go alone. If you want to go far, go together.” — <i>African Proverb</i></p><p>“When spider webs unite, they can tie up a lion.” — <i>Ethiopian Proverb</i></p><p>“One finger cannot lift a pebble.” — <i>Hopi Proverb</i></p>", "moral": "Reflect: Who helped you reach where you are today?"},
            {"num": 3, "kicker": "II · PATIENCE", "title": "Little by Little", "body_html": "<p>“Little by little fills the measure (Haba na haba hujaza kibaba).” — <i>Swahili Proverb</i></p><p>“A journey of a thousand miles begins with a single step.” — <i>Chinese Proverb</i></p><p>“Drops of water hollow out solid stone.” — <i>Latin Proverb</i></p>", "moral": "Reflect: What small daily habit will change your year?"},
            {"num": 4, "kicker": "III · LEARNING", "title": "Curiosity & Knowledge", "body_html": "<p>“Knowledge is like a garden: if it is not cultivated, it cannot be harvested.” — <i>Guinean Proverb</i></p><p>“Seek knowledge from the cradle to the grave.” — <i>Arabic Proverb</i></p><p>“He who asks a question is a fool for five minutes; he who never asks remains one forever.” — <i>Chinese Proverb</i></p>", "moral": "Reflect: What is one question you want to explore today?"},
            {"num": 5, "kicker": "IV · KINDNESS", "title": "Generous Hearts", "body_html": "<p>“A candle loses nothing by lighting another candle.” — <i>World Proverb</i></p><p>“A warm word can keep three winter months warm.” — <i>East Asian Proverb</i></p><p>“The hand that gives gathers.” — <i>West African Proverb</i></p>", "moral": "Reflect: Whose day can you brighten with a kind word?"},
            {"num": 6, "kicker": "V · COURAGE", "title": "Through Storms", "body_html": "<p>“Smooth seas never made a skilled sailor.” — <i>African Proverb</i></p><p>“Fall seven times, stand up eight.” — <i>Japanese Proverb</i></p><p>“However long the night, the dawn will break.” — <i>West African Proverb</i></p>", "moral": "Reflect: What difficult moment made you stronger?"},
            {"num": 7, "kicker": "VI · HOPE", "title": "Planting Trees", "body_html": "<p>“The best time to plant a tree was 20 years ago. The second best time is today.” — <i>Classic Proverb</i></p><p>“We do not inherit the Earth from our ancestors; we borrow it from our children.” — <i>Indigenous Proverb</i></p><p>“Even the tallest tree began as a tiny seed.” — <i>Universal Wisdom</i></p>", "moral": "Reflect: What good seed can you plant for tomorrow?"}
        ]
    },
    "fr": {
        "doc_title": "Proverbes de Sagesse du Monde — Livre de Poche (FR)",
        "cover_eyebrow": "DOMAINE PUBLIC · SAGESSE PARTAGÉE",
        "cover_title": "Proverbes du Monde",
        "cover_title_sub": "Sagesse des Continents",
        "cover_subtitle": "Proverbes traditionnels d'Afrique, d'Asie, d'Amérique latine et du monde réunis sur une seule feuille A4.",
        "cover_author": "Sagesse Populaire",
        "cover_badge": "1 FEUILLE · 8P",
        "cover_svg": COVER_SVG,
        "back_note": "La sagesse appartient à toute l'humanité. Plie ce livret gratuit, lis ton proverbe préféré et offre-le !",
        "license_line": "Domaine Public · Design CC0 · Imprimez et partagez librement",
        "pages": [
            {"num": 2, "kicker": "I · UNION", "title": "Marcher Ensemble", "body_html": "<p>« Tout seul on va plus vite, ensemble on va plus loin. » — <i>Proverbe africain</i></p><p>« Quand les toiles d'araignées s'unissent, elles peuvent attacher un lion. » — <i>Proverbe éthiopien</i></p><p>« Un seul doigt ne peut ramasser un caillou. » — <i>Proverbe traditionnel</i></p>", "moral": "Réflexion : Qui t'a aidé à avancer cette semaine ?"},
            {"num": 3, "kicker": "II · PATIENCE", "title": "Petit à Petit", "body_html": "<p>« Petit à petit, l'oiseau fait son nid. » — <i>Proverbe francophone</i></p><p>« Un voyage de mille lieues commence toujours par un premier pas. » — <i>Proverbe chinois</i></p><p>« Goutte à goutte, l'eau creuse la pierre. » — <i>Proverbe latin</i></p>", "moral": "Réflexion : Quel petit pas peux-tu faire dès aujourd'hui ?"},
            {"num": 4, "kicker": "III · SAVOIR", "title": "Cultiver la Connaissance", "body_html": "<p>« La connaissance est un jardin : si on ne la cultive pas, on ne peut la récolter. » — <i>Proverbe guinéen</i></p><p>« Cherche le savoir du berceau jusqu'au tombeau. » — <i>Proverbe arabe</i></p><p>« Celui qui pose une question risque de paraître ignorant 5 minutes ; celui qui ne demande jamais le reste toute sa vie. »</p>", "moral": "Réflexion : Quelle question aimerais-tu explorer aujourd'hui ?"},
            {"num": 5, "kicker": "IV · BONTÉ", "title": "Cœurs Généreux", "body_html": "<p>« Une bougie ne perd rien en allumant une autre bougie. » — <i>Sagesse universelle</i></p><p>« Une parole douce réchauffe trois mois d'hiver. » — <i>Proverbe asiatique</i></p><p>« La main qui donne est toujours au-dessus de celle qui reçoit. » — <i>Proverbe africain</i></p>", "moral": "Réflexion : Quelle bonne parole peux-tu offrir aujourd'hui ?"},
            {"num": 6, "kicker": "V · COURAGE", "title": "Traverser l'Orage", "body_html": "<p>« Une mer calme n'a jamais formé un marin habile. » — <i>Proverbe africain</i></p><p>« Tombe sept fois, relève-toi huit fois. » — <i>Proverbe japonais</i></p><p>« Aussi longue que soit la nuit, le soleil finit toujours par se lever. » — <i>Proverbe d'Afrique de l'Ouest</i></p>", "moral": "Réflexion : Quelle épreuve t'a rendu plus fort ?"},
            {"num": 7, "kicker": "VI · ESPOIR", "title": "Planter des Arbres", "body_html": "<p>« Le meilleur moment pour planter un arbre était il y a 20 ans. Le deuxième meilleur moment, c'est aujourd'hui. »</p><p>« Nous n'héritons pas de la Terre de nos ancêtres, nous l'empruntons à nos enfants. »</p><p>« Même le plus grand baobab a commencé par une graine minuscule. »</p>", "moral": "Réflexion : Quelle graine de bien peux-tu semer pour demain ?"}
        ]
    },
    "sw": {
        "doc_title": "Methali za Hekima Duniani — Kitabu cha Mfukoni (SW)",
        "cover_eyebrow": "MALI YA UMMA · HEKIMA YA PAMOJA",
        "cover_title": "Methali za Dunia",
        "cover_title_sub": "Hekima Kutoka Mabara Yote",
        "cover_subtitle": "Methali za hekima kutoka Afrika, Asia, Amerika Kusini na Uarabuni kwenye karatasi moja ya A4.",
        "cover_author": "Hekima za Jadi",
        "cover_badge": "KARATASI 1 · 8P",
        "cover_svg": COVER_SVG,
        "back_note": "Hekima ni mali ya wanadamu wote. Kunja kitabu hiki cha bure, soma kwa sauti, na mpe rafiki yako!",
        "license_line": "Mali ya Umma · CC0 · Chapisha na sambaza bure",
        "pages": [
            {"num": 2, "kicker": "I · UMOJA", "title": "Kutembea Pamoja", "body_html": "<p>“Ukitaka kwenda haraka, nenda peke yako. Ukitaka kwenda mbali, nenda na wenzako.” — <i>Methali ya Kiafrika</i></p><p>“Utando wa buibui ukiungana unaweza kumfunga simba.” — <i>Methali ya Ethiopia</i></p><p>“Kidole kimoja hakivunji chawa.” — <i>Methali ya Kiswahili</i></p>", "moral": "Tafakari: Ni nani amekusaidia kufika ulipo leo?"},
            {"num": 3, "kicker": "II · SUBIRA", "title": "Haba na Haba", "body_html": "<p>“Haba na haba hujaza kibaba.” — <i>Methali ya Kiswahili</i></p><p>“Safari ya maili elfu huanza na hatua moja.” — <i>Methali ya Kichina</i></p><p>“Tone baada ya tone hujaza ndoo.” — <i>Hekima ya Dunia</i></p>", "moral": "Tafakari: Ni tabia gani ndogo ya kila siku itakayobadilisha maisha yako?"},
            {"num": 4, "kicker": "III · ELIMU", "title": "Kutafuta Maarifa", "body_html": "<p>“Maarifa ni kama shamba: usipolima hutavuna.” — <i>Methali ya Guinea</i></p><p>“Tafuta elimu tangu utotoni hadi uzee.” — <i>Methali ya Kiarabu</i></p><p>“Kuuliza si ujinga; ni njia ya kujua.” — <i>Methali ya Kiswahili</i></p>", "moral": "Tafakari: Ni swali gani jipya unataka kulichunguza leo?"},
            {"num": 5, "kicker": "IV · WEMA", "title": "Moyo wa Ukarimu", "body_html": "<p>“Mshumaa haupotezi mwanga wake kwa kuwasha mshumaa mwingine.” — <i>Hekima ya Dunia</i></p><p>“Neno jema huleta joto wakati wa baridi.” — <i>Methali ya Asia</i></p><p>“Mkono unaotoa hubarikiwa.” — <i>Methali ya Afrika</i></p>", "moral": "Tafakari: Unaweza kufurahisha moyo wa nani leo?"},
            {"num": 6, "kicker": "V · UJASIRI", "title": "Kuvuka Dhoruba", "body_html": "<p>“Bahari tulivu haimtengenezi nahodha hodari.” — <i>Methali ya Kiafrika</i></p><p>“Anguka mara saba, inuka mara nane.” — <i>Methali ya Kijapani</i></p><p>“Hata usiku uwe mrefu kiasi gani, asubuhi itafika.” — <i>Methali ya Afrika Magharibi</i></p>", "moral": "Tafakari: Ni changamoto gani iliyokufanya uwe imara zaidi?"},
            {"num": 7, "kicker": "VI · TUMAINI", "title": "Kupanda Miti", "body_html": "<p>“Wakati bora wa kupanda mti ulikuwa miaka 20 iliyopita. Wakati wa pili bora ni leo.” — <i>Methali ya Kale</i></p><p>“Hatukurithi Dunia kutoka kwa mababu; tumeiazima kutoka kwa watoto wetu.”</p><p>“Hata mbuyu mkubwa ulianza kama mbegu ndogo.” — <i>Methali ya Afrika</i></p>", "moral": "Tafakari: Ni mbegu gani njema unayoweza kupanda leo?"}
        ]
    },
    "es": {
        "doc_title": "Proverbios de Sabiduría del Mundo — Librito (ES)",
        "cover_eyebrow": "DOMINIO PÚBLICO · SABIDURÍA COMPARTIDA",
        "cover_title": "Proverbios del Mundo",
        "cover_title_sub": "Sabiduría entre Continentes",
        "cover_subtitle": "Proverbios tradicionales de África, Asia, América Latina y el mundo en una sola hoja A4 plegada.",
        "cover_author": "Sabiduría Popular",
        "cover_badge": "1 HOJA · 8P",
        "cover_svg": COVER_SVG,
        "back_note": "La sabiduría pertenece a toda la humanidad. ¡Dobla este librito gratuito, compártelo en voz alta y regálalo!",
        "license_line": "Dominio Público · Diseño CC0 · Imprime y comparte libremente",
        "pages": [
            {"num": 2, "kicker": "I · UNIÓN", "title": "Caminar Juntos", "body_html": "<p>«Si quieres ir rápido, camina solo; si quieres llegar lejos, camina acompañado.» — <i>Proverbio africano</i></p><p>«Cuando las telarañas se unen, pueden atar a un león.» — <i>Proverbio etíope</i></p><p>«Un solo dedo no puede levantar una piedra.» — <i>Proverbio tradicional</i></p>", "moral": "Reflexiona: ¿Quién te ha ayudado a avanzar últimamente?"},
            {"num": 3, "kicker": "II · PACIENCIA", "title": "Poco a Poco", "body_html": "<p>«Poco a poco se llena la medida.» — <i>Proverbio suajili</i></p><p>«Un viaje de mil millas comienza con un solo paso.» — <i>Proverbio chino</i></p><p>«Gota a gota el agua horada la piedra.» — <i>Proverbio latino</i></p>", "moral": "Reflexiona: ¿Qué pequeño hábito diario transformará tu año?"},
            {"num": 4, "kicker": "III · SABER", "title": "Curiosidad y Estudio", "body_html": "<p>«El conocimiento es como un jardín: si no se cultiva, no se cosecha.» — <i>Proverbio guineano</i></p><p>«Busca el saber desde la cuna hasta la tumba.» — <i>Proverbio árabe</i></p><p>«Quien pregunta es ignorante cinco minutos; quien nunca pregunta, lo es toda la vida.»</p>", "moral": "Reflexiona: ¿Qué pregunta nueva quieres investigar hoy?"},
            {"num": 5, "kicker": "IV · BONDAD", "title": "Corazones Generosos", "body_html": "<p>«Una vela no pierde nada por encender otra vela.» — <i>Sabiduría universal</i></p><p>«Una palabra amable abriga tres meses de invierno.» — <i>Proverbio asiático</i></p><p>«La mano que da siempre recoge frutos.» — <i>Proverbio de África Occidental</i></p>", "moral": "Reflexiona: ¿A quién puedes alegrar hoy con un gesto amable?"},
            {"num": 6, "kicker": "V · VALENTÍA", "title": "En la Tormenta", "body_html": "<p>«Un mar en calma nunca hizo a un marinero experto.» — <i>Proverbio africano</i></p><p>«Cae siete veces, levántate ocho.» — <i>Proverbio japonés</i></p><p>«Por más larga que sea la noche, siempre llega el amanecer.» — <i>Proverbio africano</i></p>", "moral": "Reflexiona: ¿Qué reto difícil te hizo más fuerte?"},
            {"num": 7, "kicker": "VI · ESPERANZA", "title": "Plantar Árboles", "body_html": "<p>«El mejor momento para plantar un árbol fue hace 20 años. El segundo mejor momento es hoy.»</p><p>«No heredamos la Tierra de nuestros ancestros; la tomamos prestada de nuestros hijos.»</p><p>«Hasta el árbol más alto nació de una semilla diminuta.»</p>", "moral": "Reflexiona: ¿Qué buena semilla puedes plantar hoy para el futuro?"}
        ]
    },
    "pt": {
        "doc_title": "Provérbios de Sabedoria do Mundo — Livrinho (PT)",
        "cover_eyebrow": "DOMÍNIO PÚBLICO · SABEDORIA COMPARTILHADA",
        "cover_title": "Provérbios do Mundo",
        "cover_title_sub": "Sabedoria entre Continentes",
        "cover_subtitle": "Provérbios tradicionais de África, Ásia, América Latina e do mundo em uma única folha A4 dobrada.",
        "cover_author": "Sabedoria Popular",
        "cover_badge": "1 FOLHA · 8P",
        "cover_svg": COVER_SVG,
        "back_note": "A sabedoria pertence a toda a humanidade. Dobre este livrinho gratuito, leia em voz alta e presenteie alguém!",
        "license_line": "Domínio Público · Design CC0 · Imprima e compartilhe livremente",
        "pages": [
            {"num": 2, "kicker": "I · UNIÃO", "title": "Caminhar Juntos", "body_html": "<p>“Se quiser ir rápido, vá sozinho. Se quiser ir longe, vá acompanhado.” — <i>Provérbio africano</i></p><p>“Quando teias de aranha se unem, conseguem prender um leão.” — <i>Provérbio etíope</i></p><p>“Um dedo só não levanta uma pedra.” — <i>Sabedoria tradicional</i></p>", "moral": "Reflita: Quem ajudou você a chegar até aqui hoje?"},
            {"num": 3, "kicker": "II · PACIÊNCIA", "title": "Pouco a Pouco", "body_html": "<p>“Pouco a pouco se enche a medida.” — <i>Provérbio suaíli</i></p><p>“Uma jornada de mil milhas começa com um único passo.” — <i>Provérbio chinês</i></p><p>“Água mole em pedra dura, tanto bate até que fura.” — <i>Provérbio lusófono</i></p>", "moral": "Reflita: Qual pequeno hábito diário vai transformar seu ano?"},
            {"num": 4, "kicker": "III · SABER", "title": "Cultivar o Conhecimento", "body_html": "<p>“O conhecimento é como um jardim: se não for cultivado, não pode ser colhido.” — <i>Provérbio da Guiné</i></p><p>“Busque conhecimento do berço ao túmulo.” — <i>Provérbio árabe</i></p><p>“Quem faz uma pergunta parece tolo por cinco minutos; quem não pergunta, para sempre.”</p>", "moral": "Reflita: Qual pergunta você gostaria de explorar hoje?"},
            {"num": 5, "kicker": "IV · BONDADE", "title": "Corações Generosos", "body_html": "<p>“Uma vela nada perde ao acender outra vela.” — <i>Sabedoria universal</i></p><p>“Uma boa palavra aquece três meses de inverno.” — <i>Provérbio asiático</i></p><p>“A mão que dá sempre colhe.” — <i>Provérbio africano</i></p>", "moral": "Reflita: O dia de quem você pode iluminar hoje?"},
            {"num": 6, "kicker": "V · CORAGEM", "title": "Nas Tempestades", "body_html": "<p>“Mar calmo nunca fez bom marinheiro.” — <i>Provérbio africano</i></p><p>“Caia sete vezes, levante-se oito.” — <i>Provérbio japonês</i></p><p>“Por mais longa que seja a noite, o amanhecer sempre chega.” — <i>Provérbio da África Ocidental</i></p>", "moral": "Reflita: Qual desafio difícil tornou você mais forte?"},
            {"num": 7, "kicker": "VI · ESPERANÇA", "title": "Plantar Árvores", "body_html": "<p>“A melhor hora para plantar uma árvore foi há 20 anos. A segunda melhor hora é hoje.”</p><p>“Não herdamos a Terra dos nossos ancestrais; tomamos emprestada dos nossos filhos.”</p><p>“Mesmo o maior baobá começou como uma pequena semente.”</p>", "moral": "Reflita: Qual boa semente você pode plantar hoje?"}
        ]
    },
    "ar": {
        "doc_title": "أمثال وحكم من شعوب العالم — كتيب جيب (AR)",
        "cover_eyebrow": "الملكية العامة · حكمة إنسانية مشتركة",
        "cover_title": "حِكَم العالم",
        "cover_title_sub": "أمثال خالدة عبر القارات",
        "cover_subtitle": "أمثال شعبية خالدة من أفريقيا وآسيا والعالم العربي وأمريكا اللاتينية في كتيب جيب من ورقة A4 واحدة.",
        "cover_author": "التراث الإنساني المشترك",
        "cover_badge": "ورقة واحدة · 8 ص",
        "cover_svg": COVER_SVG,
        "back_note": "الحكمة ملك للإنسانية جمعاء. اطوِ هذا الكتيب المجاني، اقرأه بصوت عالٍ، وأهدِه لصديق!",
        "license_line": "تراث في الملكية العامة · تصميم CC0 · اطبع وشارك مجاناً",
        "pages": [
            {"num": 2, "kicker": "١ · التعاون", "title": "السير معاً", "body_html": "<p>«إن أردت أن تسرع فاذهب وحدك، وإن أردت أن تصل بعيداً فاذهب مع الآخرين.» — <i>مثل أفريقي</i></p><p>«عندما تتحد خيوط العنكبوت تستطيع تقييد أسد.» — <i>مثل إثيوبي</i></p><p>«يد الله مع الجماعة.» — <i>حكمة عربية</i></p>", "moral": "تأمل: من ساعدك في خطواتك مؤخراً؟"},
            {"num": 3, "kicker": "٢ · الصبر", "title": "قليلاً فقليلاً", "body_html": "<p>«قليل على قليل يملأ المكيال.» — <i>مثل سواحيلي</i></p><p>«رحلة الألف ميل تبدأ بخطوة واحدة.» — <i>مثل صيني</i></p><p>«قطرات الماء المتواصلة تحفر الصخر.» — <i>حكمة عالمية</i></p>", "moral": "تأمل: ما العادة اليومية الصغيرة التي ستغير سنتك؟"},
            {"num": 4, "kicker": "٣ · التعلّم", "title": "طلب المعرفة", "body_html": "<p>«المعرفة كالحديقة: إن لم تزرعها وتعتنِ بها لن تحصدها.» — <i>مثل غيني</i></p><p>«اطلبوا العلم من المهد إلى اللحد.» — <i>حكمة عربية</i></p><p>«من يسأل يتعلم، ومن يستحيي من السؤال يبقى جاهلاً.»</p>", "moral": "تأمل: ما السؤال الجديد الذي تود استكشافه اليوم؟"},
            {"num": 5, "kicker": "٤ · اللطف", "title": "قلوب كريمة", "body_html": "<p>«الشمعة لا تخسر شيئاً عندما تضيء شمعة أخرى.» — <i>حكمة عالمية</i></p><p>«الكلمة الطيبة تُدفئ ثلاثة أشهر من الشتاء.» — <i>مثل آسيوي</i></p><p>«اليد المعطاءة تحصد الخير دائماً.» — <i>حكمة أفريقية</i></p>", "moral": "تأمل: كيف تسعد إنساناً بكلمة طيبة اليوم؟"},
            {"num": 6, "kicker": "٥ · الشجاعة", "title": "عبور العواصف", "body_html": "<p>«البحر الهادئ لا يصنع بحاراً ماهراً.» — <i>مثل أفريقي</i></p><p>«اسقط سبع مرات، وانهض ثمانياً.» — <i>مثل ياباني</i></p><p>«مهما طال الليل، لا بد للفجر أن يشرق.» — <i>مثل غرب أفريقي</i></p>", "moral": "تأمل: ما التجربة الصعبة التي جعلتك أقوى؟"},
            {"num": 7, "kicker": "٦ · الأمل", "title": "غرس الأشجار", "body_html": "<p>«أفضل وقت لغرس شجرة كان قبل عشرين عاماً، وثاني أفضل وقت هو اليوم.»</p><p>«نحن لا نرث الأرض من أجدادنا، بل نستعيرها من أبنائنا.»</p><p>«حتى أضخم شجرة بدأت ببذرة صغيرة.»</p>", "moral": "تأمل: ما البذرة الطيبة التي ستغرسها للغد؟"}
        ]
    },
    "zh": {
        "doc_title": "世界智慧谚语集 — 一纸八页口袋书 (ZH)",
        "cover_eyebrow": "公版经典 · 人类共同智慧",
        "cover_title": "世界智慧谚语集",
        "cover_title_sub": "World Proverbs · 跨越五大洲",
        "cover_subtitle": "汇聚非洲、亚洲、阿拉伯、拉美与古希腊流传千年的传统智慧，一张 A4 纸折成 8 页随身小书。",
        "cover_author": "世界民间传统智慧",
        "cover_badge": "一纸八页",
        "cover_svg": COVER_SVG,
        "back_note": "智慧属于全人类。折好这本免费口袋小书，挑一句最喜欢的念给身边人听，读完送给下一位朋友！",
        "license_line": "公有领域传统谚语 · CC0 排版设计 · 欢迎无限免费印制与传播",
        "pages": [
            {"num": 2, "kicker": "一 · 团结", "title": "携手同行", "body_html": "<p>“想走得快，就独自走；想走得远，就一起走。”—— <i>非洲谚语</i></p><p>“当蜘蛛网团结在一起，它们也能捆住雄狮。”—— <i>埃塞俄比亚谚语</i></p><p>“一根手指捡不起一颗石子。”—— <i>美洲传统谚语</i></p>", "moral": "想一想：最近是谁陪伴和帮助了你？"},
            {"num": 3, "kicker": "二 · 坚持", "title": "积少成多", "body_html": "<p>“点滴积累，终满量杯（Haba na haba hujaza kibaba）。”—— <i>东非斯瓦希里谚语</i></p><p>“千里之行，始于足下。”—— <i>中国古语</i></p><p>“水滴石穿，非一日之功。”—— <i>拉丁与中国共同谚语</i></p>", "moral": "想一想：每天坚持哪一件小事会改变你的一年？"},
            {"num": 4, "kicker": "三 · 求知", "title": "耕耘好奇心", "body_html": "<p>“知识就像一座花园：如果不去耕耘，就无法收获。”—— <i>几内亚谚语</i></p><p>“学问当从摇篮求到白头。”—— <i>阿拉伯谚语</i></p><p>“提问者一时不懂，不问者终身不懂。”—— <i>中国谚语</i></p>", "moral": "想一想：今天你最想弄明白哪一个问题？"},
            {"num": 5, "kicker": "四 · 善意", "title": "温暖彼此", "body_html": "<p>“一根蜡烛点亮另一根蜡烛，自己并不会失去光明。”—— <i>世界谚语</i></p><p>“良言一句三冬暖。”—— <i>东亚谚语</i></p><p>“乐于给予的双手，总会收获丰盈。”—— <i>西非谚语</i></p>", "moral": "想一想：今天你可以用哪一句暖心话点亮别人？"},
            {"num": 6, "kicker": "五 · 勇气", "title": "穿越风浪", "body_html": "<p>“风平浪静的大海造就不出优秀的水手。”—— <i>非洲谚语</i></p><p>“七次跌倒，八次站起。”—— <i>日本谚语</i></p><p>“无论黑夜多么漫长，黎明终会破晓。”—— <i>西非谚语</i></p>", "moral": "想一想：哪一次困难让你变得更坚强？"},
            {"num": 7, "kicker": "六 · 希望", "title": "种下一棵树", "body_html": "<p>“种一棵树最好的时间是二十年前，其次是现在。”—— <i>经典谚语</i></p><p>“地球不是从祖先那里继承的，而是向子孙借来的。”—— <i>世界原住民谚语</i></p><p>“再高大的猴面包树，也始于一粒微小的种子。”—— <i>非洲智慧</i></p>", "moral": "想一想：今天你可以为明天种下哪一颗好种子？"}
        ]
    }
}


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    editions = HERE / "editions"
    for lang, spec in SPECS.items():
        saved = {k: v for k, v in spec.items() if k != "cover_svg"}
        (trans_dir / f"{lang}.json").write_text(json.dumps(saved, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = editions / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "source.html").write_text(render_zine_html(spec, lang=lang), encoding="utf-8")


if __name__ == "__main__":
    main()
