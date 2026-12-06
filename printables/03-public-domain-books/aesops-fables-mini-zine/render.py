#!/usr/bin/env python3
"""Render 5-language 1-Sheet 8-Page Pocket Book of Aesop's Fables (Public Domain)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from zine_maker import render_zine_html

COVER_SVG = """
<svg viewBox="0 0 80 74" width="74" height="68" xmlns="http://www.w3.org/2000/svg">
  <circle cx="40" cy="37" r="32" fill="none" stroke="#111" stroke-width="1.3"/>
  <circle cx="40" cy="37" r="28" fill="none" stroke="#111" stroke-width="0.5" stroke-dasharray="2,2"/>
  <!-- Minimalist open book + rising sun -->
  <path d="M 18 46 Q 29 41 40 46 Q 51 41 62 46 L 62 28 Q 51 23 40 28 Q 29 23 18 28 Z" fill="#fff" stroke="#111" stroke-width="1.3"/>
  <line x1="40" y1="28" x2="40" y2="46" stroke="#111" stroke-width="1"/>
  <circle cx="40" cy="18" r="4.2" fill="none" stroke="#111" stroke-width="1.1"/>
  <line x1="40" y1="10" x2="40" y2="12.5" stroke="#111" stroke-width="1"/>
  <line x1="31" y1="14" x2="33.5" y2="15.5" stroke="#111" stroke-width="1"/>
  <line x1="49" y1="14" x2="46.5" y2="15.5" stroke="#111" stroke-width="1"/>
  <line x1="25" y1="53" x2="55" y2="53" stroke="#111" stroke-width="0.9"/>
</svg>
"""

SPECS = {
    "en": {
        "doc_title": "Aesop's Fables — 8-Page Pocket Book (EN)",
        "cover_eyebrow": "PUBLIC DOMAIN POCKET LIBRARY",
        "cover_title": "Aesop's Fables",
        "cover_title_sub": "Six Timeless Stories",
        "cover_subtitle": "Classic wisdom tales retold in clear English for young readers, families, and classrooms everywhere.",
        "cover_author": "Aesop (c. 620–564 BCE)",
        "cover_badge": "1-SHEET BOOK",
        "cover_svg": COVER_SVG,
        "back_note": "One sheet of paper can hold a whole world of wisdom. Fold this free pocket book, read it aloud, and pass it on to a friend!",
        "license_line": "Public Domain Text · CC0 Design · Print & Share Freely",
        "pages": [
            {
                "num": 2, "kicker": "FABLE I", "title": "The Tortoise & the Hare",
                "body_html": "<p>A speedy Hare laughed at a slow Tortoise and challenged him to a race. As soon as they started, the Hare zoomed far ahead.</p><p>Sure of winning, the Hare lay down under a shady tree and fell fast asleep. Step by steady step, the Tortoise kept walking without stopping.</p><p>When the Hare woke up and sprinted to the finish, the Tortoise was already smiling past the line.</p>",
                "moral": "Moral: Slow and steady effort wins the race."
            },
            {
                "num": 3, "kicker": "FABLE II", "title": "The Crow & the Pitcher",
                "body_html": "<p>On a hot dry day, a thirsty Crow found a tall pitcher with a little water at the very bottom. Her beak could not reach it.</p><p>Instead of giving up, she looked around and noticed small pebbles on the ground. One by one, she dropped pebbles into the pitcher.</p><p>With every stone, the water rose higher and higher—until at last she drank her fill!</p>",
                "moral": "Moral: Careful thinking solves problems that force cannot."
            },
            {
                "num": 4, "kicker": "FABLE III", "title": "The Lion & the Mouse",
                "body_html": "<p>A tiny Mouse accidentally woke a sleeping Lion. The Lion caught her, but the Mouse begged: 'Spare me! One day I may help you.'</p><p>The Lion laughed and let her go. Days later, the Lion was trapped in a hunter's rope net and roared for help.</p><p>The little Mouse hurried over, gnawed through the thick ropes with her sharp teeth, and set the great Lion free.</p>",
                "moral": "Moral: No act of kindness, however small, is ever wasted."
            },
            {
                "num": 5, "kicker": "FABLE IV", "title": "The Ant & the Grasshopper",
                "body_html": "<p>All summer long, a busy Ant carried grain back to her nest. A Grasshopper sat singing in the warm grass and teased her for working so hard.</p><p>'Why worry today? We have plenty of sun!' he laughed. The Ant smiled and kept storing food for the cold months ahead.</p><p>When winter winds arrived and the fields stood empty, the Ant had enough to eat—and shared a lesson about preparing early.</p>",
                "moral": "Moral: Prepare today for the days of need tomorrow."
            },
            {
                "num": 6, "kicker": "FABLE V", "title": "The Fox & the Grapes",
                "body_html": "<p>A hungry Fox spotted juicy grapes hanging high on a vine. He backed up, ran, and leaped with all his might—but missed.</p><p>He jumped a second time, then a third, stretching his paws as high as he could. Still, the grapes stayed just out of reach.</p><p>Tired out, the Fox walked away muttering: 'Those grapes are probably sour anyway!'</p>",
                "moral": "Moral: It is easy to belittle what we cannot easily achieve."
            },
            {
                "num": 7, "kicker": "FABLE VI", "title": "The Bundle of Sticks",
                "body_html": "<p>A wise parent whose children often argued handed them a tightly tied bundle of sticks. 'Try to break this bundle,' she said.</p><p>Each child pulled and bent with all their strength, yet not a single stick snapped. Then she untied the cord and gave each child one stick.</p><p>Every single stick snapped easily in half. 'See?' she smiled. 'Together you are strong; divided you break easily.'</p>",
                "moral": "Moral: Unity and teamwork give us unbreakable strength."
            },
        ]
    },
    "fr": {
        "doc_title": "Fables d'Ésope — Petit Livre de Poche (FR)",
        "cover_eyebrow": "BIBLIOTHÈQUE LIBRE DE POCHE",
        "cover_title": "Fables d'Ésope",
        "cover_title_sub": "Six Histoires Classiques",
        "cover_subtitle": "Six fables intemporelles en français clair pour les enfants, les familles et les écoles du monde entier.",
        "cover_author": "Ésope (env. 620–564 av. J.-C.)",
        "cover_badge": "LIVRE 1 FEUILLE",
        "cover_svg": COVER_SVG,
        "back_note": "Une seule feuille A4 peut contenir un trésor de sagesse. Plie ce petit livre gratuit, lis-le à voix haute et partage-le !",
        "license_line": "Domaine Public · Design CC0 · Imprimez et partagez librement",
        "pages": [
            {
                "num": 2, "kicker": "FABLE I", "title": "Le Lièvre et la Tortue",
                "body_html": "<p>Un Lièvre très rapide se moquait d'une Tortue et la défia à la course. Dès le départ, le Lièvre fila loin devant.</p><p>Sûr de gagner, il s'allongea à l'ombre d'un arbre et s'endormit. Pas à pas, la Tortue continua d'avancer sans jamais s'arrêter.</p><p>Quand le Lièvre se réveilla et courut vers l'arrivée, la Tortue avait déjà franchi la ligne avec le sourire.</p>",
                "moral": "Morale : Rien ne sert de courir ; la constance gagne la course."
            },
            {
                "num": 3, "kicker": "FABLE II", "title": "La Corneille et la Cruche",
                "body_html": "<p>Par une journée brûlante, une Corneille assoiffée trouva une grande cruche avec un peu d'eau tout au fond. Son bec ne pouvait l'atteindre.</p><p>Au lieu d'abandonner, elle ramassa de petits cailloux au sol et les laissa tomber un par un dans la cruche.</p><p>À chaque caillou, le niveau de l'eau monta — jusqu'à ce qu'elle puisse enfin boire à sa soif !</p>",
                "moral": "Morale : L'intelligence résout ce que la force seule ne peut faire."
            },
            {
                "num": 4, "kicker": "FABLE III", "title": "Le Lion et le Rat",
                "body_html": "<p>Un petit Rat réveilla par erreur un Lion endormi. Le Lion l'attrapa, mais le Rat supplia : « Laisse-moi vivre ! Un jour je pourrai t'aider. »</p><p>Le Lion rit et le relâcha. Quelques jours plus tard, le Lion se retrouva prisonnier d'un filet de chasseur.</p><p>Le petit Rat accourut, rongea patiemment les grosses cordes avec ses dents et libéra le grand Lion.</p>",
                "moral": "Morale : Aucun geste de bonté, même minuscule, n'est jamais perdu."
            },
            {
                "num": 5, "kicker": "FABLE IV", "title": "La Fourmi et la Cigale",
                "body_html": "<p>Tout l'été, une Fourmi travailleuse rapporta des grains dans son nid. Une Cigale chantait dans l'herbe et se moquait de ses efforts.</p><p>« Pourquoi travailler sous ce beau soleil ? » riait-elle. La Fourmi sourit et continua de faire ses réserves.</p><p>Quand les vents froids arrivèrent et que les champs furent vides, la Fourmi avait de quoi manger et rappela la valeur de la prévoyance.</p>",
                "moral": "Morale : Prépare aujourd'hui ce dont tu auras besoin demain."
            },
            {
                "num": 6, "kicker": "FABLE V", "title": "Le Renard et les Raisins",
                "body_html": "<p>Un Renard affamé aperçut de beaux raisins bien mûrs tout en haut d'une treille. Il prit son élan et sauta — mais les manqua.</p><p>Il sauta une deuxième fois, puis une troisième, en étirant ses pattes au maximum. Les raisins restaient hors de portée.</p><p>Épuisé, le Renard s'éloigna en grognant : « De toute façon, ces raisins sont sûrement trop verts ! »</p>",
                "moral": "Morale : Il est facile de mépriser ce qu'on ne réussit pas à atteindre."
            },
            {
                "num": 7, "kicker": "FABLE VI", "title": "Le Faisceau de Bâtons",
                "body_html": "<p>Un parent sage, voyant ses enfants se disputer, leur tendit un fagot de bâtons bien attachés. « Essayez de le casser », dit-il.</p><p>Chacun tira de toutes ses forces, sans réussir. Alors il dénoua la corde et donna un seul bâton à chaque enfant.</p><p>Chaque bâton se brisa net. « Voyez », sourit-il : « Unis, vous êtes invincibles ; divisés, vous êtes fragiles. »</p>",
                "moral": "Morale : L'union et l'entraide donnent une force invincible."
            },
        ]
    },
    "sw": {
        "doc_title": "Hadithi za Esopo — Kitabu Kidogo cha Mfukoni (SW)",
        "cover_eyebrow": "MAKTABA HURU YA MFUKONI",
        "cover_title": "Hadithi za Esopo",
        "cover_title_sub": "Hadithi Sita za Hekima",
        "cover_subtitle": "Hadithi fupi za kale zenye mafunzo mema kwa watoto, familia, na shule kote duniani.",
        "cover_author": "Esopo (karibu 620–564 KK)",
        "cover_badge": "KARATASI 1",
        "cover_svg": COVER_SVG,
        "back_note": "Karatasi moja ya A4 inaweza kubeba hazina ya hekima. Kunja kitabu hiki cha bure, soma kwa sauti, na mpe rafiki yako!",
        "license_line": "Mali ya Umma (Public Domain) · CC0 · Chapisha na shiriki bure",
        "pages": [
            {
                "num": 2, "kicker": "HADITHI I", "title": "Kobe na Sungura",
                "body_html": "<p>Sungura mwenye kasi alimcheka Kobe mwendo wa taratibu na kumwalika mashindano ya mbio. Walipoanza tu, Sungura alitimua mbio mbali sana.</p><p>Akiwa na uhakika wa kushinda, Sungura alilala chini ya mti wenye kivuli. Kobe aliendelea kutembea hatua kwa hatua bila kuchoka.</p><p>Sungura alipoamka na kukimbia kwa nguvu, alikuta Kobe tayari amevuka mstari wa ushindi akitabasamu.</p>",
                "moral": "Funzo: Bidii na uvumilivu wa daima huleta ushindi."
            },
            {
                "num": 3, "kicker": "HADITHI II", "title": "Kunguru na Mtungi wa Maji",
                "body_html": "<p>Siku moja yenye jua kali, Kunguru mwenye kiu aliona mtungi mrefu wenye maji kidogo sana chini. Mdomo wake haukuyafikia.</p><p>Badala ya kukata tamaa, alitazama chini akaona mawe madogo. Akachukua jiwe moja baada ya jingine na kuyaangusha ndani ya mtungi.</p><p>Kila jiwe lilipandisha maji juu zaidi — hadi mwishowe akanywa maji na kukata kiu chake!</p>",
                "moral": "Funzo: Fikra nzuri na ubunifu hutatua matatizo magumu."
            },
            {
                "num": 4, "kicker": "HADITHI III", "title": "Simba na Panya",
                "body_html": "<p>Panya mdogo alimwamsha Simba aliyekuwa amelala bila kukusudia. Simba alimkamata, lakini Panya aliomba: 'Nihurumie! Siku moja naweza kukusaidia.'</p><p>Simba alicheka akamwachilia. Siku chache baadaye, Simba alinaswa kwenye wavu wa mwindaji akanguruma akiomba msaada.</p><p>Panya yule mdogo alikimbia, akatafuna kamba nene za wavu kwa meno yake makali, akamwokoa Simba mkuu.</p>",
                "moral": "Funzo: Hakuna tendo la wema, hata dogo kiasi gani, linalopotea bure."
            },
            {
                "num": 5, "kicker": "HADITHI IV", "title": "Siafu na Panzi",
                "body_html": "<p>Msimu wote wa mavuno, Siafu mwenye bidii alibeba nafaka kwenda kwenye ghala lake. Panzi alikuwa akiimba juani akimcheka Siafu kwa kufanya kazi sana.</p><p>'Kwa nini uhangaike leo wakati chakula kipo?' Panzi alicheka. Siafu alitabasamu na kuendelea kuhifadhi chakula.</p><p>Msimu wa ukame ulipofika na mashamba kuwa matupu, Siafu alikuwa na chakula cha kutosha na akashiriki funzo la kujiandaa mapema.</p>",
                "moral": "Funzo: Jiandae leo kwa ajili ya siku ngumu za kesho."
            },
            {
                "num": 6, "kicker": "HADITHI V", "title": "Mbweha na Zabibu",
                "body_html": "<p>Mbweha mwenye njaa aliona zabibu tamu zikining'inia juu ya mzabibu. Alirudi nyuma, akakimbia na kuruka juu sana — lakini hakuzifikia.</p><p>Aliruka mara ya pili, kisha ya tatu, akinua miguu yake juu kabisa. Bado zabibu zilikuwa juu mno.</p><p>Alipochoka, Mbweha aliondoka akinong'ona: 'Hata hivyo, zabibu zile lazima ni chachu!'</p>",
                "moral": "Funzo: Ni rahisi kudharau kitu kizuri tunaposhindwa kukipata."
            },
            {
                "num": 7, "kicker": "HADITHI VI", "title": "Fungu la Vijiti",
                "body_html": "<p>Mzazi mwenye hekima aliwapa watoto wake waliokuwa wakigombana fungu la vijiti vilivyofungwa pamoja. 'Jaribuni kuvunja fungu hili,' alisema.</p><p>Kila mtoto alijaribu kwa nguvu zake zote, lakini hakuna kijiti kilichovunjika. Kisha akafungua kamba akampa kila mmoja kijiti kimoja.</p><p>Kila kijiti kilivunjika kirahisi sana. 'Mnaona?' alitabasamu. 'Umoja ni nguvu; utengano ni udhaifu.'</p>",
                "moral": "Funzo: Umoja na ushirikiano hutupa nguvu zisizoshindika."
            },
        ]
    },
    "es": {
        "doc_title": "Fábulas de Esopo — Libro de Bolsillo (ES)",
        "cover_eyebrow": "BIBLIOTECA LIBRE DE BOLSILLO",
        "cover_title": "Fábulas de Esopo",
        "cover_title_sub": "Seis Historias Clásicas",
        "cover_subtitle": "Seis relatos llenos de sabiduría en español claro para niñas, niños, familias y escuelas del mundo.",
        "cover_author": "Esopo (c. 620–564 a. C.)",
        "cover_badge": "1 HOJA = 8 PÁG",
        "cover_svg": COVER_SVG,
        "back_note": "Una sola hoja A4 puede guardar un mundo de sabiduría. ¡Dobla este librito gratuito, léelo en voz alta y compártelo!",
        "license_line": "Dominio Público · Diseño CC0 · Imprime y comparte libremente",
        "pages": [
            {
                "num": 2, "kicker": "FÁBULA I", "title": "La Liebre y la Tortuga",
                "body_html": "<p>Una Liebre veloz se burlaba de una Tortuga y la retó a una carrera. Al comenzar, la Liebre corrió muy lejos por delante.</p><p>Segura de ganar, se recostó bajo la sombra de un árbol y se quedó dormida. Paso a paso, la Tortuga siguió avanzando sin detenerse.</p><p>Cuando la Liebre despertó y corrió hacia la meta, la Tortuga ya había cruzado la línea con una gran sonrisa.</p>",
                "moral": "Moraleja: La constancia y el esfuerzo paso a paso vencen la prisa."
            },
            {
                "num": 3, "kicker": "FÁBULA II", "title": "El Cuervo y la Jarra",
                "body_html": "<p>En un día caluroso, un Cuervo sediento halló una jarra alta con un poco de agua en el fondo. Su pico no lograba alcanzarla.</p><p>En vez de rendirse, buscó piedritas en el suelo y las dejó caer una por una dentro de la jarra.</p><p>Con cada piedra, el agua subió más y más — ¡hasta que por fin pudo beber y calmar su sed!</p>",
                "moral": "Moraleja: El ingenio resuelve problemas que la fuerza no puede."
            },
            {
                "num": 4, "kicker": "FÁBULA III", "title": "El León y el Ratón",
                "body_html": "<p>Un pequeño Ratón despertó sin querer a un León dormido. El León lo atrapó, pero el Ratón rogó: '¡Déjame ir! Algún día te ayudaré.'</p><p>El León rió y lo soltó. Días después, el León cayó en una red de cazadores y rugió pidiendo auxilio.</p><p>El pequeño Ratón llegó corriendo, royó las cuerdas gruesas con sus dientes y liberó al gran León.</p>",
                "moral": "Moraleja: Ningún acto de bondad, por pequeño que sea, es en vano."
            },
            {
                "num": 5, "kicker": "FÁBULA IV", "title": "La Hormiga y la Cigarra",
                "body_html": "<p>Durante todo el verano, una Hormiga llevó granos a su nido. Una Cigarra cantaba feliz y se burlaba de tanto trabajo.</p><p>'¿Por qué preocuparte con este sol?' reía. La Hormiga sonrió y siguió guardando provisiones.</p><p>Al llegar los vientos fríos y quedar vacíos los campos, la Hormiga tenía alimento y enseñó el valor de prepararse a tiempo.</p>",
                "moral": "Moraleja: Prepárate hoy para los días difíciles de mañana."
            },
            {
                "num": 6, "kicker": "FÁBULA V", "title": "El Zorro y las Uvas",
                "body_html": "<p>Un Zorro hambriento vio unas uvas jugosas muy altas en una parra. Tomó impulso y saltó con fuerza, pero no las alcanzó.</p><p>Saltó una segunda y una tercera vez estirando las patas todo lo posible. Las uvas seguían fuera de su alcance.</p><p>Cansado, el Zorro se marchó murmurando: '¡De todos modos seguro que estaban verdes!'</p>",
                "moral": "Moraleja: Es fácil menospreciar aquello que nos cuesta conseguir."
            },
            {
                "num": 7, "kicker": "FÁBULA VI", "title": "El Haz de Varas",
                "body_html": "<p>Un padre sabio vio discutir a sus hijos y les entregó un manojo de varas bien atadas. 'Intenten romperlo', les dijo.</p><p>Cada hijo tiró con todas sus fuerzas sin lograrlo. Entonces desató la cuerda y dio una sola vara a cada uno.</p><p>Cada vara se quebró al instante. '¿Ven?', sonrió: 'Unidos son fuertes; divididos se rompen fácilmente.'</p>",
                "moral": "Moraleja: La unión y el trabajo en equipo nos hacen invencibles."
            },
        ]
    },
    "zh": {
        "doc_title": "伊索寓言精选 — 一纸八页口袋书 (ZH)",
        "cover_eyebrow": "公版经典 · 一纸口袋书",
        "cover_title": "伊索寓言精选",
        "cover_title_sub": "Aesop's Fables · 六则经典",
        "cover_subtitle": "一张普通 A4 纸，剪一刀折成 8 页随身小书。把流传两千五百年的智慧免费送给每一位小朋友。",
        "cover_author": "伊索（约公元前 620–564）",
        "cover_badge": "一纸八页",
        "cover_svg": COVER_SVG,
        "back_note": "一张纸就能装下一整个故事世界。折好这本免费口袋小书，大声读出来，读完后把它送给身边的朋友吧！",
        "license_line": "公有领域经典文本 · CC0 排版设计 · 欢迎无限免费印制与传播",
        "pages": [
            {
                "num": 2, "kicker": "寓言一", "title": "龟兔赛跑",
                "body_html": "<p>跑得飞快的兔子嘲笑行动缓慢的乌龟，向它发起赛跑挑战。比赛一开始，兔子一溜烟就冲出老远。</p><p>兔子觉得胜券在握，便躺在大树荫下美美地睡起了大觉。乌龟却不慌不忙，一步一个脚印持续向前爬。</p><p>等兔子一觉醒来拼命冲向终点时，乌龟早已微笑着迈过了终点线。</p>",
                "moral": "寓意：不骄不躁、持之以恒，才能赢得最终胜利。"
            },
            {
                "num": 3, "kicker": "寓言二", "title": "乌鸦喝水",
                "body_html": "<p>炎热干燥的一天，一只口渴的乌鸦找到一个高颈水瓶，可瓶底只有一点点水，它的长嘴怎么也够不着。</p><p>乌鸦没有放弃，它环顾四周，发现地上有许多小石子。于是它叼起石子，一颗接一颗放进水瓶里。</p><p>每放进一颗石子，水面就升高一点——很快，清凉的水漫到瓶口，乌鸦畅快地喝了个够！</p>",
                "moral": "寓意：遇事冷静动脑，智慧能解决蛮力办不到的难题。"
            },
            {
                "num": 4, "kicker": "寓言三", "title": "狮子与小老鼠",
                "body_html": "<p>一只小老鼠不小心惊醒了熟睡的狮子。狮子按住它，小老鼠恳求道：“饶了我吧！也许将来我也能帮到您。”</p><p>狮子哈哈大笑放走了它。几天后，狮子掉进了猎人的绳网陷阱，动弹不得。</p><p>小老鼠听见吼声飞奔而来，用锋利的小牙咬断了粗绳，成功救出了百兽之王。</p>",
                "moral": "寓意：再微小的善意都不会白费，每个人都有自己的力量。"
            },
            {
                "num": 5, "kicker": "寓言四", "title": "蚂蚁与蚱蜢",
                "body_html": "<p>整个夏天，勤劳的蚂蚁都在忙着把谷粒搬回巢穴。蚱蜢却整天在暖洋洋的草地上唱歌，笑话蚂蚁太辛苦。</p><p>“今天阳光正好，何必操心明天？”蚱蜢笑着说。蚂蚁只是微笑着继续为寒冬储备口粮。</p><p>当凛冽的寒风吹过空荡荡的田野时，蚂蚁安稳过冬，也让大家懂得了未雨绸缪的可贵。</p>",
                "moral": "寓意：今日踏实准备，方能从容面对未来的考验。"
            },
            {
                "num": 6, "kicker": "寓言五", "title": "狐狸与葡萄",
                "body_html": "<p>一只饥饿的狐狸看见高高的藤架上挂满晶莹多汁的葡萄。它退后助跑，使出全身力气一跃而起，却差了一截。</p><p>它跳了第二次、第三次，把爪子伸到最高，依然碰不到那串甜美的葡萄。</p><p>筋疲力尽的狐狸转身走开，嘴里嘟囔着：“哼，那些葡萄肯定是酸的，我才不稀罕呢！”</p>",
                "moral": "寓意：得不到时轻易贬低目标，不如诚实面对并提升自己。"
            },
            {
                "num": 7, "kicker": "寓言六", "title": "一捆木棍",
                "body_html": "<p>一位智慧的长辈看见孩子们经常争吵，便递给他们一捆紧紧绑在一起的木棍：“试试看能不能把这捆木棍折断。”</p><p>每个孩子都拼尽全力去掰，木棍却纹丝不动。随后长辈解开绳子，给每人分了一根木棍。</p><p>只听“咔嚓”几声，每根木棍都轻轻松松折断了。长辈微笑着说：“团结一心便坚不可摧，各自为战就容易折断。”</p>",
                "moral": "寓意：团结合作能汇聚起任何困难都打不倒的力量。"
            },
        ]
    },
}


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    editions = HERE / "editions"
    # Additional editions are sourced from independently maintained locale files.
    additional = {file.stem: json.loads(file.read_text(encoding="utf-8"))
                  for file in trans_dir.glob("*.json") if file.stem not in SPECS}
    for values in additional.values():
        values.setdefault("cover_svg", COVER_SVG)
    for lang, spec in {**SPECS, **additional}.items():
        saved = {k: v for k, v in spec.items() if k != "cover_svg"}
        (trans_dir / f"{lang}.json").write_text(json.dumps(saved, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = editions / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_zine_html(spec, lang=lang)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}.sheet{direction:rtl}.panel-inner,.fold-guide-box{text-align:right;direction:rtl}.cover-title,.cover-eyebrow,.back-brand,.page-kicker{letter-spacing:normal}.story-body{line-height:1.38;}.fold-svg text{letter-spacing:0}'+"</style></head>", 1)
            doc = doc.replace('1. Fold in 8ths', '1. اطوِ إلى 8 أقسام')
            doc = doc.replace('2. Cut center slit', '2. شقّ الوسط')
            doc = doc.replace('3. Push into +', '3. ادفع لتشكّل +')
            doc = doc.replace('4. Fold flat!', '4. اطوِه كتاباً')
            doc = doc.replace('HOW TO FOLD (1 SHEET -&gt; 8 PAGES)', 'طيّ ورقة إلى ثماني صفحات')
            doc = doc.replace('CUT HERE ONLY', 'القصّ هنا فقط')
            doc = doc.replace('POCKET ZINE (AR)', 'كتاب جيب')
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
