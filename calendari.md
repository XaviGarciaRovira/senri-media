# Calendari de publicacions de Senri

Registre de tot el que es publica, per no repetir contingut i per seguir les sèries.
Comptes: @senriapp (Instagram, TikTok, YouTube). Metricool blogId 7939447, fus Europe/Madrid.

## Pla vigent (des del 11 nov 2026)
- **NOU OBJECTIU (21 des, Xavi; diagnosi a claude/senri-diagnosi-embut.md del projecte): visites a la web i primeres sessions acabades, no visionats.** ~40.900 visionats en un mes van portar 22 visites. El contingut de viatge atrau el públic que menys es queda. Aquest bloc mana sobre les decisions anteriors quan xoquin. Vigent des de la setmana del 28 des (la del 21 ja estava programada; aquella setmana només s'hi afegeixen les històries).
  1. **UTM només on l'enllaç no es veu** (decisió de Xavi, 21 des: les bios es queden tal com estan, sense paràmetres, perquè no facin estrany): històries `https://senrijapanese.com/?utm_source=instagram&utm_medium=story&utm_campaign=<AAAA-MM-DD>&lang=es` (l'adhesiu només mostra el text). Bios d'IG/TikTok, bàner i descripcions de YouTube: enllaç net (`https://senrijapanese.com/es/`); les visites de la bio es mesuren pel referrer (l.instagram.com, tiktok.com, youtube.com). Quan l'app accepti `try` (encara no), afegir `&try=<tipus>` a les històries.
  2. **Històries d'Instagram cada dia (1–2):** (a) compartir el reel del dia a la història amb un text «Nuevo vídeo 👇»; (b) una història de plantilla (`tools/senri-shorts/scripts/render_story.py`, guió a guions/historias-<dilluns>.json, imatges a historias/<dilluns>-setmana/) amb la pregunta o les paraules del reel i «La respuesta y 5 más como esta, en Senri» + adhesiu d'enllaç amb UTM («Pruébalo gratis»). Avís diari a Xavi 15 min després del reel.
  3. **Setmana tipus de 7 reels:** 3 **«Pregunta tipo JLPT N5 del día»** (escena `quiz`, 1–2 preguntes reals de format JLPT —lectura de kanji, partícula, paraula que falta—, contingut de Senri i del banc del simulacre `data/exam.json` sense repetir-ne cap de les que surten a l'examen si es pot; títol YT «Pregunta JLPT N5: …») · 2 que **ensenyen l'app de debò** (gravació amb Playwright: el «Per què?» d'una errada, el traçat de kanji, un exercici d'escolta) · 2 dels formats que ja funcionen (katakana, frases útils). **A més, 1 reel extra de paraules** («3 palabras de…» o «Si sabes katakana…»), dc, a la franja que deixa el carrusel, només a Instagram. **Sobrevive en Japón, com a molt 1 cada 2 setmanes.**
  4. **Ganxo i tancament:** els 2 primers segons, text gran i una pregunta directa (≤ 7 paraules). **Un vídeo de cada dos no dona totes les respostes**: l'última pregunta amb `"locked": true` (escenes guess i quiz: «La respuesta, en Senri» + «y 5 más como esta · enlace en el perfil»). Últim pla: escena `cta` amb la crida concreta, per defecte «Haz el test de 2 minutos · Gratis · enlace en el perfil» (també al text del post). Mai dir fins a quin nivell arriba l'app.
  5. **Cadència:** TikTok 1 vídeo al dia (a mà, com fins ara). Instagram: reel diari + històries diàries + **1 carrusel per setmana** (decisió de Xavi, 22 des; abans en deia 2) **amb una explicació llarga** (gramàtica o frases útils pas a pas, 7–10 diapositives, que es desen; no un repàs), dg a la franja del carrusel. Motiu: del 2 al 20 des, 48 persones de mitjana per carrusel contra 532 per reel, i cap compartit. Els 3 de la setmana del 21 des, ja programats, surten igual. YouTube: el mateix short.
  6. **Informe dels dilluns** amb la skill `embuts-apps-aprenentatge`: visionats, desats, seguidors per xarxa, i els 3 vídeos/històries que han portat més visites (utm_campaign = data). **Atribució (decisió de Xavi, 29 des): amb les dades de la mateixa app** (`client_metrics` de Supabase, columnes `src`/`med`/`cmp`: inapp → try → welcome → session1 → day2 per campanya), sense pagar Web Analytics Plus (Vercel ja no deixa consultar els UTM, error 402). Vercel (`aggregate_pageviews`, projecte `prj_vC69YUqmBUqWHFaEsFg4CmamlENy`, equip `team_keq2YIT2fyMVE2RzvDMQJUPY`) només per a visitants, referrerHostname i país.
  7. **Límits:** sense la veu de Xavi, sense veu sintètica en castellà (preguntes sense veu; VOICEVOX en japonès sí), només eines i música gratuïtes.
  8. **Programació:** IG i YT continuen a vidIQ (Metricool gratuït = 20 publicacions/mes per xarxa, no arriba a 8 reels + 1 carrusel per setmana; només estadístiques i reserva). TikTok i històries, a mà amb avisos.
  9. **Pendents de Xavi** (recordar-los a cada informe fins que estiguin fets): posar l'enllaç (net) https://senrijapanese.com/es/ al bàner del canal de YouTube. ~~Passar TikTok a compte d'empresa~~: **descartat per Xavi el 23 des** (Senri no és empresa i ell no és autònom); no tornar-ho a proposar.
- **Decisió (14 des, aprovada per Xavi):** sèrie **«¿Sabías que Senri hace esto?»** (funcionalitats de l'app), 1 vídeo per setmana des del 21 des, en lloc d'un dels 5 guess. Cada vídeo obre amb el problema i no amb l'app (p. ex. «¿Confundes シ y ツ?» → Senri t'explica per què has fallat), 10–15 s, gravació real de l'app feta amb Playwright (cal una escena nova a render_short.py), i acaba amb «Gratis y sin anuncios: enlace en el perfil». **Mai «sin cuenta»** (des que hi ha compte opcional amb correu o Google, Xavi no ho vol): el text per defecte de les eines ja és «Sin anuncios · enlace en el perfil»; la bio de TikTok també s'ha de canviar. Ordre proposat: 1) «Per què?» dels errors, 2) traçar kanji amb el dit, 3) simulacre del JLPT, 4) avís diari, 5) pronunciació amb gravació, 6) Pluja de kana. Mesura: abast i visites al perfil contra la mitjana dels guess; si en 3 setmanes queda per sota de la meitat, passa a històries.
- **Decidit el 21 des (Xavi): prova viral/tranquil acabada** (vegeu la línia de sota i «Prova de Xavi»). Proposta original del 14 des: si la setmana del 14 torna a donar el mateix a TikTok amb so viral i tranquil (la del 7: 748 vs 714 de mitjana), s'acaba la prova i es fa servir **qualsevol so** per sota del 10 %; la prova següent, 2 guess de ~15 s a TikTok.
  - **Reiterada el 21 des:** la setmana del 14 dona el mateix (viral 650 vs tranquil 625; 2 setmanes: 748/650 vs 714/625). **Xavi (21 des): s'acaba la prova viral/tranquil i es prova sense so** (creu que no cal).
- **Prova de TikTok automàtic (Xavi, 24 des): un sol vídeo**, katakana #8, dg 27 des 11:30, programat amb vidIQ (postId 19be27e3-8c15-4c20-a975-36116c6932c4; públic, comentaris activats, sense so de TikTok perquè vidIQ no en pot afegir). És una excepció: la resta de TikToks continuen a mà. Mesura a 48 h (dt 29): contra la mateixa sèrie a mà (#2 696 · #3 702 · #4 672 · #5 252 · #6 786 · #7) i contra els vídeos a mà sense so de la setmana del 28, per separar l'efecte del so. Els últims automàtics (26 nov–2 des) van fer 0–25. n=1: és una pista, no una prova.
  - **Resultat (dt 29 des, 48 h, vidIQ): 755 visualitzacions, 21 m'agrada, 4 comentaris, 1 compartit. Es comporta com els penjats a mà**: els 7 a mà del 20 al 28 des fan 751–798 (mitjana 774: katakana #6 789 · Sabías #1 798 · preguntas 773 · Sobrevive #9 777 · katakana #7 765 · Sobrevive #10 764 · Sabías #2, sense so, 751 en 22 h). No es repeteix el que va passar del 26 nov al 2 des (0–25). Un sol vídeo.
  - **Segona prova (Xavi, 29 des): setmana del 4 al 10 gen, 3 TikToks automàtics i 4 a mà.** Automàtics (vidIQ, només destinació TIKTOK, mateixa hora que el reel, sense so de TikTok, sense avís de penjar-lo a mà): **dl 4, dc 6 i dv 8**. A mà: dt 5, dj 7, ds 9 i dg 10 (els dos del repte, a mà). Si un automàtic queda per sota de 100 visualitzacions, s'aturen els següents i es tornen a penjar a mà. Resultat, dl 11. La resta de setmanes, tots a mà fins que el Xavi decideixi.
- **Prova de Xavi (21 des), setmana del 28 des:**
  1. **TikTok sense so:** 3 vídeos sense cap so de TikTok (dl, dc, dv) i 3 amb un so qualsevol per sota del 10 % (dt, dj, ds); dg fora. Mateix format guess. El resum del 4 gen compara les visualitzacions (amb soroll de ±10 %, cal una diferència clara).
  2. **Format «agressiu»** (variant del guess, 2 vídeos a IG, YT i TT): 0–2 s només la pregunta («¿Qué significa?»); 2–5 s apareix la paraula gran i es deixa pensar (compte de 3); revelació (significat + romaji + veu); i, per acabar, una frase curta d'exemple de Senri (amb furigana, traducció i veu). Una o dues paraules, ~10–15 s, per comparar amb els guess de 24 s (també la idea del 1 des de vídeos més curts). Cal una opció a `scene_guess` (render_short.py): `delay` (la paraula surt després del títol) i `example` {jp, kana, es, say}.
- **Decisió (21 des, «endavant» de Xavi):** des del 28 des, **Sobrevive en Japón 1 cop per setmana** (ds) en lloc de 2, i el dc passa a guess. Motiu: 4 setmanes a IG entre 129 i 310 d'abast (guess de la setmana del 14: 587–1.103); es manté 1 perquè té el % vist més alt (48–54 %) i a YT fa 262–495.
- **Decisió (21 des, «endavant» de Xavi; proposada el 7 des):** des del 28 des, **1 carrusel per setmana** (dg, 19:30; des del 22 des, de gramàtica o frases útils i no de repàs) en lloc de 3; el temps va a un guess més. Motiu: 4 setmanes de carrusels amb abast 11–49 i 0 compartits en dues setmanes, contra 592–1.053 dels guess amb paraules.
- **Decisió (4 des, aprovada per Xavi): des del 4 des, TOTS els vídeos de TikTok els penja Xavi a mà des de l'app**, amb un so de TikTok per sota del 10 % de volum. A vidIQ, els vídeos només porten destinació INSTAGRAM i YOUTUBE (mai TIKTOK). Per a cada vídeo, una tasca programada d'un sol cop 20 min abans de l'hora li envia el vídeo, 2–3 sons en tendència i el text per enganxar. Motiu: verbos a mà 725 visualitzacions vs colores per vidIQ 7 (mateix format i durada).
- Instagram: 2 publicacions al dia. Un reel (el vídeo del dia) i un **carrusel** (`render_carousel.py`, vegeu tools/senri-shorts/references/carrusels.md), separats unes 5–7 h: el carrusel va a l'hora que no fa servir el reel (reel 20:30 → carrusel 13:30; reel 13:30 → carrusel 20:30; diumenge reel 11:30 → carrusel 19:30). Motiu: els reels porten gent nova; els carrusels es desen i s'envien, i això fa que Instagram els ensenyi a més gent.
- Decisió (30 nov, aprovada per Xavi): des del 7 des, **el format principal és el guess amb paraules** (4–5 reels per setmana: «3 palabras de…» i «Si sabes katakana…», obrint amb la paraula gran + pregunta, sense icones). **Sobrevive en Japón 2 cops per setmana.** Kanji del día, parelles i Dilo, com a màxim 1 per setmana cadascun, amb fons clar. Motiu: dues setmanes seguides, l'únic reel per sobre de 1.000 d'abast és un guess amb paraules (1.180 i 1.184; la resta 112–283). Vegeu «Resum setmana del 23 nov».
- Decisió (23 nov, aprovada per Xavi): des del 30 nov, **3 carrusels per setmana** (dc, dv, dg) en lloc de 7, sempre «situació + frases» o quiz; dl, dt, dj i ds només el reel. Motiu: en 2 setmanes cap carrusel ha passat de 192 d'abast ni de 2 desats (reels: 124–1.180 i fins a 12 desats). Vegeu «Resum setmana del 16 nov».
- Carrusels per dia (del 30 nov al 27 des; després, només el del dg): dc situació + frases (vocabulari temàtic: estació, botiga, restaurant…) · dv gramàtica fàcil amb frases de Senri · dg quiz o repàs de la setmana. Fins al 29 nov: un al dia (dl taula de kana · dt parelles · dc vocabulari · dj fitxa de kanji · dv gramàtica · ds quiz · dg repàs).
- Text dels posts d'Instagram: acabar demanant que l'**enviïn** («Envíaselo a quien…») i que el desin, a més de comentar. Text alternatiu a cada imatge.
- YouTube: 1 Short al dia (el mateix vídeo). YouTube no premia el volum («no hi ha cap llindar de 5 o 10 shorts al dia») i decideix cada short pel % que «decideix veure'l» en lloc de lliscar: el que compta és el primer segon. Els dies de Trial Reels, la segona variant també surt a YouTube com a Short separat (5 h després) per comparar el % que es queda. Títols amb paraules que es busquen («Cómo se escribe 水 en japonés»). Mai esborrar i tornar a pujar un short.
- Decisió (19 nov, aprovada per Xavi): el format **«¿Puedes leer este cartel?»** (escena `sign`) passa a **2 cops per setmana** (dc i ds; el «Repaso» del ds passa al dg o es fa en carrusel). Motiu: el cartell del 18 nov és el millor reel des de 水 (IG: abast 259, 52 % passa dels 3 s, 7,0 s de mitjana, 6 desats; YT: 32,7 % «se quedaron viendo», el màxim fins ara). Funciona plantejar una situació real (sortir de l'estació, entrar per la porta bona) més que «què vol dir X». Idees: estació, restaurant/carta, botiga (preus), lavabo, ascensor/plantes, horaris.
- Decisió (19 nov): **carrusels cap a «frases que pots fer servir»** (com «Tu primera frase en japonés», abast 201, el millor) i menys taules de referència (abast 20–50, gairebé cap enviament). Cada carrusel: una situació + 3–6 frases de Senri + com respondre.
- YouTube (18 nov): des del 16 nov els shorts es van quedar a 12 visualitzacions. Causa probable: YouTube els ensenyava sobretot al Japó (621 visualitzacions, només el 9 % s'hi queda) i a Corea (11 %), contra el 20–29 % de Mèxic, Espanya o el Perú; la veu japonesa nova (16 nov) ho va empitjorar. Xavi ha posat «Idioma del vídeo: Español» a tots els vídeos. Regles: **títols de YouTube sempre començant per paraules en castellà** (mai per kana o kanji); **mai dues versions del mateix vídeo a YouTube** (les proves d'obertura, només a Instagram).
- Decisió (19 nov, aprovada per Xavi): el cartell passa a ser la sèrie **«Sobrevive en Japón #N»** (xip `series` a l'escena `sign`): una situació de viatge, una sola pregunta, 2 files, ~10 s, tancament «¿Acertaste? Comenta 〇 o ×». Motiu: el que es fa viral en castellà és l'angle «viatge al Japó» (shorts de 12–14 s amb 28–43× la mitjana del canal) i les sèries numerades. #1 i #2 ja programats (dc 25 i ds 28 a les 20:30): la setmana del 23 el carrusel d'aquests dos dies va a les 13:30 i no cal fer cap altre reel per a dc ni ds. Idees següents: ascensor/plantes (上/下, 階), obert/tancat, preus a la konbini (円), andana i horaris (時, 分), rètols d'entrada 入口 a la botiga.
- TikTok (18 nov): connectat a vidIQ (públic, comentaris activats, música acceptada per Xavi). Tots els reels nous surten també a TikTok a la mateixa hora. Reels antics (8–17 nov, el de 水 ja hi era) com a esborrany per pujar-los 2 al dia (10:30 i 17:30) del 19 al 23 nov.
- Publicació (16 nov): Metricool gratuït = 20 publicacions/mes **per xarxa** (es renova l'1 de cada mes; només compten les publicades). No arriba per al nostre ritme. Des del 17 nov es publica amb **vidIQ** (Instagram i YouTube connectats; gratis excepte X): imatges amb vidiq_upload_image (adreça raw), vídeos amb vidiq_video_upload, vidiq_social_post_draft_create amb publishAt i vidiq_social_post_publish només després de l'«endavant». Un cop programat a vidIQ no es pot cancel·lar ni canviar. vidIQ no admet text alternatiu. Metricool queda per a estadístiques i de reserva; quan es mou una publicació a vidIQ, la de Metricool es passa a esborrany abans. Trial Reels: no disponibles fins que el compte tingui més seguidors (error de 16 nov).
- vidIQ (13 nov, pla gratuït: 150 crèdits/mes, ~5 per consulta): ús puntual per investigar el nínxol, no per al seguiment.
  - Paraules clau YouTube (cerques/mes aprox.): «aprender japones» 21.000 (competència 42) · «clases de japones» 13.000 · «curso de japones» 9.800 · «japones desde cero» 4.500 (competència 27, la més fàcil) · «como aprender japones» 3.200. La gent les escriu sense accent: als títols de YouTube posa «japonés» i, a la descripció, també «japones desde cero» / «aprender japones».
  - Shorts de japonès en castellà que funcionen ara: Mariel Estrella (101K, MX), frases útils de 9–13 s a petició dels seguidors («Me han pedido mucho esta frase»). La resta d'outliers són d'humor o cultura sobre el Japó, no d'aprendre. Prova: un vídeo per setmana més curt (10–13 s) amb una sola frase útil.
- So (12 nov): tots els vídeos porten tic-tac al compte enrere, campaneta a la resposta, transició entre escenes i la pronunciació japonesa de Senri (VOICEVOX:春日部つむぎ → «Voz: VOICEVOX:春日部つむぎ» a la descripció). **Sense veu en castellà**: es van provar Kokoro, Piper, Chatterbox i MeloTTS i sonaven robòtiques; Xavi no vol gravar-la. Les eines són a tools/veu (workflow només manual).
- Instagram + YouTube: tot com a esborrany a Metricool; s'aprova («endavant») abans de programar.
- TikTok: setmanes del 9 i 16 nov sense publicar (escalfar el compte; en curs, acaba el 22 nov); després, 3/setmana pujats per Xavi des de l'app amb un so en tendència.
- Hores en prova: entre setmana alternar 13:30 i 20:30; dissabte 20:30; diumenge 11:30 (prova de matí). Al cap de 2–3 setmanes comparar entre setmana vs cap de setmana i matí vs vespre.
- Sèries: dl i dj «Kanji del día #N» · dt «¿Shi o Tsu? / parelles» · dc alterna «¿Qué significa?» i «¿Puedes leer este cartel?» (escena `sign`) · dv «3 palabras de…» · ds «Repaso de la semana» (3 quiz amb el contingut de dl–dv) · dg alterna «Si sabes katakana, ya sabes estas palabras» (`guess` amb paraules en katakana), «Dilo en japonés» (`guess` amb `icon`: imatge → paraula) i «Kanji = dibujo + dibujo» (`combo`) (un format nou per setmana pot anar com a Trial Reel).
- Formats nous (12 nov), triats a partir del que fan els comptes de japonès que funcionen: japonès de situacions reals, imatge en lloc d'explicació, el principiant que ja pot fer alguna cosa. Ja fet: videos/2026-11-18-cartel.mp4 (rètol d'estació 出口/入口 + pissarra コーヒー/パン, llavor 10) → per al dc 18 nov; la tasca de diumenge el fa servir en lloc de fer-ne un de nou.

## Repte «Hiragana en 21 días» (11–31 gen 2027) · setmana 1 APROVADA i programada (27 des)
- Idea acceptada per Xavi el 24 des; pla complet amb textos: https://claude.ai/artifact/BesZrGbhkVgNwVE7rGSV8k. Res es publica fins que l'aprovi.
- 4 dels 7 reels de la setmana (dl, dc, dv, dg) són del repte; dt, dj i ds, 1 pregunta JLPT, 1 de l'app i 1 dels formats que funcionen. Anunci: reels dj 7 i dg 10 gen, i el carrusel del dg 10 (en lloc del de gramàtica).
- Història diària amb els 3 hiragana del dia; `utm_campaign=<AAAA-MM-DD>-reto`.
- 3 hiragana al dia en l'ordre de l'app amb «5 min» (`paceFor(5)` = 3 nous al dia). Fitxes PDF: `tools/fitxes/build-fitxes.mjs`.
- **Setmana 1 JA PREPARADA (27 des; «Em sembla tot be» del Xavi a les 21:22, programada a continuació).** La porta el fil «Preparar fitxes i repte d'hiragana»: vídeos, textos (`guions/2027-01-11-setmana-textos.md`), carrusel de l'anunci i històries (`historias/2027-01-11-setmana/LLEGEIX.md`). Les rutines del diumenge NO els han de tornar a fer:
  - **Preparació del dg 3 gen (setmana del 4 al 10):** ja hi ha fets el reel del dj 7 (13:30), el del dg 10 (11:30) i el carrusel del dg 10 (19:30). Falten els altres 5 reels i el reel extra. Les 7 històries d’aquella setmana ja estan programades a Meta (29 des): no les tornis a fer. Que l'hora del dj 7 sigui 13:30 i la del dg 10, 11:30.
  - **Preparació del dg 10 gen (setmana de l'11 al 17):** ja hi ha fets els 7 reels i les 9 històries. Falten només el reel extra del dc 13 (20:30, IG) i el carrusel de gramàtica del dg 17 (19:30).
  - Llavors de música 81–89 fetes servir. No repetir: 四月, 九月, うれしい, たのしい, いたい, あつい ni la Pluja de kana.

| Data | Hora | Contingut | Tema | Llavor | Durada |
|---|---|---|---|---|---|
| 2027-01-07 | 13:30 | Anunci: かわいい → «3 hiragana al día» | fosc | 81 | 12,7 s |
| 2027-01-10 | 11:30 | «Mañana aprendes estos tres» あ い う | fosc | 82 | 12,0 s |
| 2027-01-10 | 19:30 | Carrusel del repte (8 diapositives) | clar | | |
| 2027-01-11 | 13:30 | Repte dia 1: いい + あ い う | clar | 83 | 15,1 s |
| 2027-01-12 | 20:30 | Pregunta tipo JLPT N5: 四月 + 九月 (locked) | fosc | 84 | 17,1 s |
| 2027-01-13 | 13:30 | Repte dia 3: あき + き く け | clar | 85 | 15,5 s |
| 2027-01-14 | 20:30 | 3 palabras, cómo te sientes: うれしい, たのしい, いたい (locked) | fosc | 86 | 22,0 s |
| 2027-01-15 | 13:30 | Repte dia 5: すし + す せ そ | clar | 87 | 14,7 s |
| 2027-01-16 | 20:30 | ¿Sabías…?: Lluvia de kana (app) | fosc | 88 | 13,8 s |
| 2027-01-17 | 11:30 | Repte dia 7: なつ + て と な + あつい (locked) | clar | 89 | 21,6 s |

**Programació de la setmana 1 (27 des, vidIQ).** IG: els 9 reels i el carrusel, programats a la seva hora (canviar-ne un: vidiq_social_post_draft_update amb replaceScheduled). YT: es puja de 3 en 3 a les 9:10 des del fil del repte: 30 des → 7, 10 i 11 gen (trig_0175AZyM8qfjEa6rJgFrr94h); 31 des → 12, 13 i 14 (trig_019SEHNybvPHhjwtTyNUDgjb); 1 gen → 15, 16 i 17 (trig_01DaR9h162z8k3PYnyAeXqN6). Les descripcions de YT porten l'enllaç net en lloc d'«enlace en el perfil». TT a mà: 9 avisos 20 min abans, amb els vídeos de /mnt/project-files/videos/2027-01-11-repte/. Històries: les 9, programades a Meta Business Suite i comprovades al planificador (historias/2027-01-11-setmana/LLEGEIX.md).

| Peça | postId | Estat |
|---|---|---|
| 2027-01-07 anuncio | c32e818b-8d89-46e3-96af-f80b17674a48 | IG programat · YT programat (jfxIah_zEtI) · avís TT |
| 2027-01-10 manana | b3c4f0c1-ee65-4557-ab0e-0784f7bf1afb | IG programat · YT programat (HOtygd5-O5o) · avís TT |
| 2027-01-10 carrusel | 0db99d7e-8773-4f31-9bf4-7daecb60211f | IG programat |
| 2027-01-11 dia 1 | 3653311b-5fa8-4dc3-b743-821685f64a6e | IG programat · YT programat (87winB5aCyY) · avís TT |
| 2027-01-12 JLPT | 2f479372-45d6-454e-9abc-6ff41d41f1a4 | IG programat · YT programat (4dMiyeneav0) · avís TT |
| 2027-01-13 dia 3 | 82493b26-56e7-4568-ad76-ae2f995ee4a7 | IG programat · YT programat (YOnGBhMATX0) · avís TT |
| 2027-01-14 sentir | d578f839-b012-40c4-81af-374f2118b516 | IG programat · YT programat (pmCupwoHJd0) · avís TT |
| 2027-01-15 dia 5 | 6becf05c-433b-4ca8-9799-4dbea9b51d0e | IG programat · YT programat (qhCgSkdpTRs) · avís TT |
| 2027-01-16 lluvia | 4bee1126-869c-4e42-a48d-760fcb4c3ee6 | IG programat · YT programat (lUo5aXvYxdg) · avís TT |
| 2027-01-17 dia 7 | 09bb3b61-c24f-429e-9171-c15fc8ac2f3b | IG programat · YT programat (PMqYcOTQRZQ) · avís TT |

- Paraules reservades: いい, あき, すし, なつ, くに, さいふ, やさい, くすり, かわいい, ね/れ/わ, さくら.

## Publicats i programats
| Data | Hora | Sèrie | Contingut | Xarxes | Estat |
|---|---|---|---|---|---|
| 2026-11-07 | 20:30 | Kanji del día #1 | 水 (quiz: 火) | IG, YT, TikTok | publicat · dades al resum de sota |
| 2026-11-08 | 20:30 | Especial | 一 二 三 i quiz amb 四 (よん/し) | IG, YT | programat |
| 2026-11-09 | 20:30 | Kanji del día #2 | 山 (quiz: 川) | IG, YT | programat |
| 2026-11-10 | 13:30 | Parelles #1 | シ / ツ · シャツ, タクシー, スポーツ | IG, YT | programat |
| 2026-11-11 | 13:30 | Carrusel #1 | Todo el hiragana (taules, parelles, dakuten) | IG | programat |
| 2026-11-11 | 20:30 | ¿Qué significa? #1 | ねこ 猫 (perro/gato/pájaro) · 犬 | IG, YT | programat |
| 2026-11-12 | 13:30 | Kanji del día #3 | 人 vs 入 (quiz «¿cuál significa entrar?») | IG, YT | programat |
| 2026-11-12 | 20:30 | Carrusel #2 | 5 kanji que son dibujos: 木 日 月 口 目 | IG | programat |
| 2026-11-13 | 20:30 | 3 palabras de… #1 | comida: お茶, お弁当, おいしい | IG, YT | programat |
| 2026-11-13 | 13:30 | Carrusel #3 | Primera frase: X は Y です (g1, g3) | IG | programat |
| 2026-11-14 | 20:30 | Repaso de la semana #1 | 山 · シャツ · 人/入 | IG, YT | programat |
| 2026-11-14 | 13:30 | Carrusel #4 | Quiz hiragana: はな そら つき ゆき | IG | programat |
| 2026-11-15 | 11:30 | ¿Qué significa? #2 | さかな 魚 (carne/pescado/arroz) · 肉 | IG, YT | programat |
| 2026-11-15 | 19:30 | Carrusel #5 | 5 errores típicos (は=wa, を=o, し/ち/つ, ー, っ) | IG | programat |
| 2026-11-16 | 13:30 | Kanji del día #4 (A, obertura actual) | 雨 (quiz: 電) · llavor 11 | IG, YT | programat |
| 2026-11-16 | 18:30 | Kanji del día #4 (B, prova d'obertura: kanji gran + «8 trazos») | 雨 (quiz: 電) · llavor 12 | IG (Trial Reel), YT | programat |
| 2026-11-16 | 20:30 | Carrusel #6 | Katakana v2: «Aunque no sepas katakana, estas 2 palabras ya las lees» (quiz ホテル, カレー → truc → 3 taules) | IG | programat |
| 2026-11-17 | 13:30 | Carrusel #7 (vidIQ, prova) | 5 parejas de katakana: ク/タ ウ/ワ ス/ヌ ル/レ マ/ム + quiz | IG | programat |
| 2026-11-17 | 20:30 | Parelles #2 | ソ / ン · ボタン, ズボン, レストラン · llavor 13 | IG, YT | programat |
| 2026-11-18 | 13:30 | ¿Puedes leer este cartel? #1 | 出口/入口 + コーヒー/パン · llavor 10 | IG, YT, TT | programat (vidIQ) |
| 2026-11-18 | 20:30 | Carrusel #8 | La familia: 父 母 兄 姉 弟 妹 + お〜さん (g1, g2) | IG | programat (vidIQ) |
| 2026-11-19 | 13:30 | Carrusel #9 | Fitxa de kanji 学: 学生 学校 大学 (g1, g8, g7) | IG | programat (vidIQ) |
| 2026-11-19 | 20:30 | Kanji del día #5 | 手 (quiz: 足) · llavor 14 | IG, YT, TT | programat (vidIQ) |
| 2026-11-20 | 13:30 | 3 palabras de… #2 | compras: いくら, 高い, 安い · llavor 15 | IG, YT, TT | programat (vidIQ) |
| 2026-11-20 | 20:30 | Carrusel #10 | を: X を V-ます (g4) | IG | programat (vidIQ) |
| 2026-11-21 | 13:30 | Carrusel #11 | Quiz: kanji que se parecen (大 上 白 車) | IG | programat (vidIQ) |
| 2026-11-21 | 20:30 | Repaso de la semana #2 | 雨 · ボタン · 出口 · llavor 16 | IG, YT, TT | programat (vidIQ) |
| 2026-11-22 | 11:30 | Si sabes katakana… #1 | カメラ, ギター, テレビ · llavor 17 | IG, YT, TT | programat (vidIQ) |
| 2026-11-22 | 19:30 | Carrusel #12 | Repaso de la semana (palabras, ソ/ン, を) | IG | programat (vidIQ) |
| 2026-11-23 | 13:30 | Carrusel #13 | Yōon: ¿Sabes leer しゃしん? (quiz → truc → 3 taules きゃ…ぴょ → 6 paraules) | IG | programat (vidIQ) |
| 2026-11-23 | 20:30 | Kanji del día #6 (X vs Y) | 右 vs 左 («¿cuál significa derecha?») · fosc · llavor 18 | IG, YT, TT | programat (vidIQ) |
| 2026-11-24 | 13:30 | Parelles #3 (prova fons clar) | ぬ / め · いぬ, めがね, ぬぐ · clar · llavor 19 | IG, YT, TT | programat (vidIQ) |
| 2026-11-24 | 20:30 | Carrusel #14 | 5 parejas de hiragana: さ/ち る/ろ ね/わ は/ほ い/り + quiz くるま, ほん | IG | programat (vidIQ) |
| 2026-11-25 | 13:30 | Carrusel #15 | En la estación: 駅 電車 地下鉄 切符 乗る 降りる + frases (g5, g13, g14, g16) | IG | programat (vidIQ) |
| 2026-11-25 | 20:30 | Sobrevive en Japón #1 (cartel) | lavabo 男/女 · vidIQ f93168a5 | IG, YT, TT | programat (vidIQ) |
| 2026-11-26 | 13:30 | Kanji del día #7 | 金 (quiz: 千) · fosc · llavor 20 | IG, YT, TT | programat (vidIQ) |
| 2026-11-26 | 20:30 | Carrusel #16 | Fitxa de kanji 食: 食べる 食べ物 食堂 (g6, g28) | IG | programat (vidIQ) |
| 2026-11-27 | 13:30 | Carrusel #17 | Quiero: 〜たい i 〜がほしい (g12) | IG | programat (vidIQ) |
| 2026-11-27 | 20:30 | 3 palabras de… #3 (obertura: paraula gran + pregunta) | el tiempo: 今日, 明日, 昨日 · clar · llavor 21 | IG, YT, TT | programat (vidIQ) |
| 2026-11-28 | 13:30 | Carrusel #18 | Quiz: ¿qué partícula falta? に で に を (g5, g6, g14) | IG | programat (vidIQ) |
| 2026-11-28 | 20:30 | Sobrevive en Japón #2 (cartel) | pissarra お茶/水 (¥0) · vidIQ 500951ef | IG, YT, TT | programat (vidIQ) |
| 2026-11-29 | 11:30 | Dilo en japonés #1 | icones: 傘, 時計, 花 · clar · llavor 22 | IG, YT, TT | programat (vidIQ) |
| 2026-11-29 | 19:30 | Carrusel #19 | Repaso de la semana (右/左, お金, 昨日/明日, 時計, ぬ/め, 水を飲みたいです) | IG | programat (vidIQ) |
| 2026-11-30 | 13:30 | Kanji del día #8 | 本 (quiz: 休) · fosc · llavor 23 | IG, YT, TT | programat (vidIQ) |
| 2026-12-01 | 20:30 | 3 palabras de… #5 | los colores: 赤い, 青い, 黒い · clar · llavor 30 | IG, YT, TT | programat (vidIQ) |
| 2026-12-02 | 13:30 | Sobrevive en Japón #3 (cartel) | salida 北/南 (estació) · fosc · llavor 25 | IG, YT, TT | programat (vidIQ) |
| 2026-12-02 | 20:30 | Carrusel #20 (situació) | En el restaurante: いらっしゃいませ すみません 箸 おいしい いただきます + 注文をお願いします (u14), g6, g9 + quiz ごちそうさまでした | IG | programat (vidIQ) |
| 2026-12-03 | 20:30 | 3 palabras de… #6 | verbos: 行く, 来る, 帰る · clar · llavor 31 | IG, YT (vidIQ) · TT a mà (prova) | programat; TT el penja Xavi des de l'app amb so en tendència |
| 2026-12-04 | 13:30 | 3 palabras de… #4 | saludos: おはようございます, こんにちは, こんばんは · fosc · llavor 27 | IG, YT (vidIQ) · TT a mà | programat; TT el penja Xavi |
| 2026-12-04 | 20:30 | Carrusel #21 (gramàtica) | Por favor: 〜てください (g14) + 〜ないでください (g23) | IG | programat (vidIQ) |
| 2026-12-05 | 20:30 | Sobrevive en Japón #4 (cartel) | preu: りんご 百五十円 (g22) · clar · llavor 28 | IG, YT (vidIQ) · TT a mà | programat; TT el penja Xavi |
| 2026-12-06 | 11:30 | Si sabes katakana… #2 | ゼロ, ラジオ, カレンダー · fosc · llavor 29 | IG, YT (vidIQ) · TT a mà (prova) | programat; TT el penja Xavi des de l'app amb so en tendència |
| 2026-12-06 | 19:30 | Carrusel #22 (repàs) | Quiz: 本 · 北/南 · こんばんは + palabras de la semana | IG | programat (vidIQ) |
| 2026-12-07 | 20:30 | 3 palabras de… #7 | el invierno: 寒い, 雪, 冬 · clar · llavor 32 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-08 | 13:30 | Si sabes katakana… #3 | バス, メートル, エレベーター · fosc · llavor 33 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-09 | 13:30 | Carrusel #23 (situació) | De compras: 店 これ それ 一つ ください + この本はいくらですか (g3), 切手を二枚ください, りんごを三つ買いました (g19) + quiz 二つ | IG | programat (vidIQ) |
| 2026-12-09 | 20:30 | Sobrevive en Japón #5 (cartel) | ascensor: 上/下 · clar · llavor 34 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-10 | 13:30 | 3 palabras de… #8 | en casa: いってきます, ただいま, おかえりなさい · fosc · llavor 35 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-11 | 13:30 | Carrusel #24 (gramàtica) | Hay: あります / います (g7, 6 frases) + quiz 庭に猫が（　） | IG | programat (vidIQ) |
| 2026-12-11 | 20:30 | Kanji del día #9 | 耳 (quiz: 聞, oreja en la puerta) · clar · llavor 36 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-12 | 20:30 | Sobrevive en Japón #6 (cartel) | hora del tren: 九時/七時 (g22) · fosc · llavor 37 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-13 | 11:30 | Si sabes katakana… #4 | キロ, トイレ, セーター · clar · llavor 38 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-13 | 19:30 | Carrusel #25 (repàs) | Quiz: 雪 · ただいま · 下 · エレベーター | IG | programat (vidIQ) |
| 2026-12-14 | 13:30 | 3 palabras de… #9 | gracias y perdón: ありがとうございます, どういたしまして, ごめんなさい · fosc · llavor 39 · text amb pregunta «Tu opinión» | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-15 | 20:30 | Si sabes katakana… #5 | ナイフ, フォーク, スプーン · clar · llavor 40 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-16 | 13:30 | Sobrevive en Japón #7 (cartel) | màquina: あたたかい / つめたい · fosc · llavor 41 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-16 | 20:30 | Carrusel #26 (situació) | En el hotel: 部屋 鍵 ベッド シャワー 窓 朝ご飯 + この部屋は広いです / 広くないです (g9, g11), シャワーを浴びて、寝ます (g16) + quiz 鍵 | IG | programat (vidIQ) |
| 2026-12-17 | 20:30 | 3 palabras de… #10 | te salvan en Japón: おねがいします, だいじょうぶ, ちょっと · clar · llavor 42 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-18 | 13:30 | 3 palabras de… #11 | adiós: さようなら, いってらっしゃい, おやすみなさい · fosc · llavor 43 · text amb pregunta «Tu opinión» | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-18 | 20:30 | Carrusel #27 (gramàtica) | Me gusta: 〜が好き (g18, 6 frases: 好き 嫌い 上手 下手 わかる できる) + quiz 音楽（　）好きです | IG | programat (vidIQ) |
| 2026-12-19 | 20:30 | Sobrevive en Japón #8 (cartel) | salida 東/西 (estació) · clar · llavor 44 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-20 | 11:30 | Si sabes katakana… #6 | ドア, コップ, パーティー · fosc · llavor 45 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-20 | 19:30 | Carrusel #28 (repàs) | Quiz: どういたしまして · フォーク · あたたかい · 東 | IG | programat (vidIQ) |
| 2026-12-21 | 20:30 | ¿Sabías que Senri hace esto? #1 (app) | «Per què?» de les errades: «kite» → きって (っ pequeña), l'app a pantalla sencera amb subtítols (refet el 20 des a petició de Xavi: dins la finestra es veia forçat) · clar · llavor 46 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-22 | 13:30 | 3 palabras de… #12 | para preguntar: どこ, いつ, だれ · fosc · llavor 47 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-23 | 13:30 | Carrusel #29 (situació) | Direcciones: 道 角 交差点 橋 近く 地図 + まっすぐ 曲がる 渡る + トイレはどこですか (g3), 銀行は九時から三時までです + quiz 角 | IG | programat (vidIQ) |
| 2026-12-23 | 20:30 | Sobrevive en Japón #9 (cartel) | puerta: 押す / 引く (placa) · clar · llavor 48 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-24 | 13:30 | Si sabes katakana… #7 | クラス, グラム, アパート · fosc · llavor 49 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-25 | 13:30 | Carrusel #30 (gramàtica) | Invitar: 〜ませんか / 〜ましょう / 〜ましょうか (g13, 6 frases) + quiz お茶を（　） | IG | programat (vidIQ) |
| 2026-12-25 | 20:30 | 3 palabras de… #13 | el año: 今年, 来年, 去年 · clar · llavor 50 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-26 | 20:30 | Sobrevive en Japón #10 (cartel) | has perdido la cartera: 交番 → / 銀行 ← · fosc · llavor 51 | IG, YT (vidIQ) · TT a mà | programat (vidIQ); TT el penja Xavi |
| 2026-12-27 | 11:30 | Si sabes katakana… #8 | テスト, ページ, ニュース · clar · llavor 52 | IG, YT, TT (vidIQ) | programat (vidIQ); **TT automàtic (prova), publicat 11:30: https://www.tiktok.com/@senriapp/video/7723929147013205287; no penjar-lo a mà** |
| 2026-12-27 | 19:30 | Carrusel #31 (repàs) | Quiz: いつ · 押す · 来年 · 交番 | IG | programat (vidIQ) |
| 2026-12-28 | 13:30 | ¿Sabías que Senri hace esto? #2 (app) | traçat de 中 amb el dit: primer el traç vertical (fora d'ordre) → Senri avisa → els 4 traços bons · fosc · llavor 53 | IG, YT (vidIQ) · TT a mà (sense so) | programat IG · YT 5wWoA84BZl4 · TT penjat per Xavi |
| 2026-12-29 | 20:30 | Pregunta tipo JLPT N5 #1 | 漢字読み: 毎日 (x:1, まいにち) + 六日 (むいか, locked) · clar · llavor 54 | IG, YT (vidIQ) · TT a mà (amb so) | programat IG · YT HZp7La3iOjA · TT no penjat |
| 2026-12-30 | 13:30 | Format directe #1 (katakana) | デパート (pregunta 2 s → paraula → compte → resposta → frase s:16-3) · fosc · llavor 55 · 13,7 s | IG, YT (vidIQ) · TT a mà (sense so) | programat IG · YT Dyr6ofsW8IA · TT penjat per Xavi |
| 2026-12-30 | 20:30 | 3 palabras de… #14 | el tiempo: 晴れ, 曇り, 風 (locked) · clar · llavor 56 | IG (vidIQ) | programat IG |
| 2026-12-31 | 20:30 | Pregunta tipo JLPT N5 #2 | partícula: 七時（に）起きます (s:5-2) + まどを（しめて）ください (x:3, locked) · clar · llavor 57 | IG, YT (vidIQ) · TT: «3 palabras #13 el año» (del 25 des, no penjat; amb so) | programat IG · YT per tasca (28-29 des, límit 3/dia) · TT (el año) penjat per Xavi |
| 2027-01-01 | 13:30 | Format directe #2 (frase útil) | はじめまして + はじめまして。田中です。 · fosc · llavor 58 · 13,3 s | IG, YT (vidIQ) · TT a mà (sense so) | programat IG · YT per tasca (28-29 des, límit 3/dia) · TT penjat per Xavi |
| 2027-01-02 | 20:30 | ¿Sabías que Senri hace esto? #3 (app) | escolta: suena ひ, toques い → «escucha las dos» · clar · llavor 59 | IG, YT (vidIQ) · TT a mà (amb so) | programat IG · YT per tasca (28-29 des, límit 3/dia) · avís TT creat |
| 2027-01-03 | 11:30 | Pregunta tipo JLPT N5 #3 | partícula: 電車（に）乗ります (s:5-5) + 箸（で）食べます (s:6-3, locked) · fosc · llavor 60 | IG, YT (vidIQ) · TT a mà | programat IG · YT per tasca (28-29 des, límit 3/dia) · avís TT creat |
| 2027-01-03 | 19:30 | Carrusel #32 (gramàtica) | El pasado: 〜ます/ません/ました/ませんでした (g10, 6 frases) + quiz 昨日映画を（　） | IG | programat IG |

## Setmana del 28 des (preparada el 27 des)
- Primera setmana del NOU OBJECTIU: 3 «Pregunta tipo JLPT N5» (dt, dj, dg), 2 «¿Sabías…?» amb l'app de debò (dl traçat de kanji, ds escolta), 2 del format directe de la prova de Xavi (dc katakana, dv frase útil) i el reel extra del dc a IG. Sense Sobrevive (l'últim, el 26 des). Locked: JLPT #1, #2 i #3 i 3 palabras #14.
- Format directe (prova de Xavi): `delay` i `example` nous a `scene_guess` (render_short.py): 0–2 s només la pregunta, gran; la paraula surt als 2 s, compte de 3, resposta i frase d'exemple de Senri amb furigana, traducció i veu. 1 paraula, 13–14 s.
- `app_capture.py --mode draw` (dibuixa un kanji amb el ratolí sobre el canvas, amb `--wrong` per a un traç fora d'ordre) i `--mode listen` (escolta de kana, `--pick` l'opció equivocada).
- TikTok, prova sense so: sense so dl 28, dc 30 i dv 1; amb so dt 29, dj 31 i ds 2; dg 3 fora. El dj 31, a TikTok va «3 palabras #13 el año» (no es va poder penjar el 25 des) en lloc de la Pregunta JLPT #2, i no a més a més. Sons (pàgina pública de vidIQ, 27 des, sense els nadalencs): dt The End Of The World (Sienna Spiro) x-7715155665435199494 / Chopin Nocturne No. 2 (moshimo sound design) x-6817665487665629186 · dj Music All Over Her Body (Finn Askew) x-7682898643435554832 / Paper Moon Static (Marnie Cusk) x-7684150368565250075 · ds Babydoll (Jamie Miller) x-7665907954083810078 / Piano famous song Chopin (RYOpianoforte) x-6817195494956075009 · dg (fora de la prova) qualsevol o cap.
- Històries (decisió de Xavi, 27 des): les programa ell els diumenges a Meta Business Suite des de l'ordinador; ja no hi ha avisos diaris d'històries. Imatges a historias/2026-12-28-setmana/ (guió guions/historias-2026-12-28.json), una per dia, 15 min després del reel. Compartir el reel a la història: opcional, sense avís.
- Carrusel: 1 (dg, el pasado g10).

## Setmana del 21 des (preparada el 20 des)
- Primer vídeo de la sèrie **«¿Sabías que Senri hace esto?»** (decisió del 14 des): dl 21, «Per què?» de les errades. Obre amb el problema («¿Escribes «kite» y era kitte?»), captures reals de l'app amb l'escena nova `app` de render_short.py i les captures de `scripts/app_capture.py` (progrés de prova, s'escriu la resposta lletra a lletra i surt el full de correcció). No és シ/ツ (ja es va fer com a parella el 10 nov): l'errada de la っ pequeña és nova. 11 s.
- La resta, segons el pla: 4 guess (3 palabras #12 preguntas i #13 el año; katakana #7 i #8) i Sobrevive 2 cops (dc puerta 押す/引く, ds 交番/銀行). Sense Kanji del día, parelles ni Dilo.
- Nadal: a Senri (N5) no hi ha クリスマス, プレゼント ni ケーキ (són N4 i lookup.mjs no les troba), per això no hi ha cap vídeo de Nadal; el dv 25 va «el año» (今年/来年/去年, com el tiempo 今日/明日/昨日, 1.184 d'abast) i el carrusel de gramàtica és «invitar» (〜ませんか/〜ましょう).
- Hores invertides respecte a la setmana del 14: dl/dc/dv 20:30, dt/dj 13:30, ds 20:30, dg 11:30. Carrusels a l'hora lliure: dc 13:30, dv 13:30, dg 19:30. Tema alternat: dl clar, dt fosc… dg clar.
- Carrusels: 3 (dc direcciones, dv 〜ませんか/〜ましょう, dg repàs), perquè la proposta d'1 per setmana encara no té l'«endavant» de Xavi. Si l'aprova, només es publica el del dg.
- Les dues propostes pendents (1 carrusel per setmana i acabar la prova de so de TikTok) es decideixen al resum de dilluns 21 des: els avisos de TikTok segueixen la prova (viral/tranquil) fins llavors.
- Eines: escena `app` (render_short.py), `scripts/app_capture.py`, i `size` per frase als carrusels (render_carousel.py) perquè les frases llargues no es parteixin. La `cta` dels vídeos ja porta senrijapanese.com.
- YouTube: màxim 3 pujades al dia a vidIQ → els shorts es programen repartits en 3 dies.

## Setmana del 14 des (preparada el 13 des)
- Decisions del resum del 7 des aplicades: 5 guess amb paraules (3 palabras #9 gracias, #10 te salvan, #11 adiós; katakana #5 mesa i #6 ドア/コップ/パーティー) i Sobrevive 2 cops (dc màquina expendedora あたたかい/つめたい, ds salida 東/西). Sense Kanji del día, parelles ni Dilo.
- Hores invertides respecte a la setmana del 7: dl/dc/dv 13:30, dt/dj 20:30, ds 20:30, dg 11:30. Carrusels a l'hora lliure: dc 20:30, dv 20:30, dg 19:30. Tema alternat: dl fosc, dt clar… dg fosc.
- Carrusels: 3 (dc hotel, dv 〜が好き, dg repàs), perquè la proposta d'1 per setmana encara no té l'«endavant» de Xavi. Si l'aprova, només es publica el del dg i els de dc i dv no es publiquen.
- Campanya «Tu opinión»: els textos de dl 14 i dv 18 acaben amb la pregunta sobre l'app en lloc de la crida a comentar.
- Sobrevive #8: 東口/西口 no té àudio a Senri; el cartell fa servir 東/西 sols (com el #3 amb 北/南). 東 només havia sortit en una nota del carrusel de kanji que s'assemblen (21 nov).
- TikTok: tots a mà (tasques d'avís 20 min abans, després de l'«endavant»). YouTube: màxim 3 pujades al dia a vidIQ → els shorts es programen repartits en 3 dies.

## Programat el 27 des (19:17, «endavant» del Xavi)
- IG: 8 reels + carrusel programats a vidIQ. YT 28-30 pujats i posats privats amb publishAt (5wWoA84BZl4, HZp7La3iOjA, Dyr6ofsW8IA). YT 31/1/2 → tasca trig_01ShzVXYMetSWaupC6Njz6hd (28 des 9:10); YT 3 gen → trig_01KhbxyqvigcK7esLokEA4t2 (29 des 9:10).
- Avisos TikTok (PushNotification + targeta): dl28 trig_019yybzssG5tGtWvmznu24oD · dt29 trig_01PZhxNNCUd9JiysfQgnAEeb · dc30 trig_01LrcMRUZSv5vWYyJjJksJjg · dj31 trig_01VRvGE4rmV3aaoRjtezuzCt · dv1 trig_01Wz3w8gk3bnBBgEZVsR7BsD · ds2 trig_012t6JJLvvPUBkorKftfjbkh · dg3 trig_01JRWGD67V1afLENT34qEos1.
- Històries: les programa el Xavi a Meta Business Suite (historias/2026-12-28-setmana/LLEGEIX.md).

## Esborranys a vidIQ (setmana del 28 des, creats el 27 des) · postId / revision
- Pendents de l'«endavant» de Xavi. Vídeos (IG + YT; el del dc 20:30 només IG; cap TikTok): 28 13:30 Sabías #2 7ab16108-1510-4990-ab00-a93177967b2e / 0bc46fd4-f99a115b · 29 20:30 JLPT #1 388dce88-a93c-4d49-a8df-68de87fb2695 / 1ad43640-da143b5a · 30 13:30 directe katakana 3d38ee51-8156-4267-9dfd-7cc22aeb9c9c / a016badd-ec15d1f5 · 30 20:30 3 palabras #14 (IG) e938fdcf-f759-4765-b1af-5854886ca6c1 / 3e544049 · 31 20:30 JLPT #2 75c0afa2-a71a-449b-8319-501497fd77b3 / 158c06a2-99170ad7 · 1 13:30 はじめまして 7d0bc8ec-6384-4239-b5b2-2d8e40746ced / 285ad6bb-aa83dd67 · 2 20:30 Sabías #3 ca629d71-f438-4331-977f-3ba1e2208bdf / 7a8952ea-f4d17bf7 · 3 11:30 JLPT #3 a76ae2be-d39d-4a6a-b6b2-31e11e72ea3a / 22b89d7d-3e04aa7b
- Carrusel (IG): 3 gen 19:30 el pasado 240f325b-afd0-4dbd-be96-75728b190576 / b43fc380
- YouTube: màxim 3 pujades al dia → en publicar, 28, 29 i 30 el mateix dia; 31, 1 i 2 l'endemà a les 9:10 i el 3 l'altre (tornant a posar l'hora abans).
- YouTube de 31 des, 1 i 2 gen programat el 28 des a les 9:10 (IDs: 31 20:30 JLPT #2 0LORrdU20Po · 1 13:30 はじめまして DahRTw8W5VA · 2 20:30 Sabías #3 vKvW0oMzmyo; privats fins a l'hora, hora tornada a posar abans; el del 31 va tornar rateLimitExceeded i vidIQ el va completar al 8è intent, a les 10:13).
- YouTube de 3 gen programat el 29 des a les 9:10 (ID: JLPT #3 iDaOV-DsDnM; privat fins a l'hora, hora tornada a posar abans i després; rateLimitExceeded, vidIQ el va completar al 6è intent). Setmana completa a IG i YT.

## Esborranys a vidIQ (setmana del 21 des, creats el 20 des) · postId / revision
- **«Endavant» de Xavi el 20 des (~20:00)**, després de refer Sabías #1 a pantalla sencera: IG dels 7 vídeos i els 3 carrusels programats. YouTube (privats fins a l'hora) de 21, 22 i 23 pujats el 20 des; els de 24, 25 i 26 els puja la tasca trig_01KywKVkyKGyZFGCzJ5ZuNbM (21 des 9:10) i el de 27 la trig_01SMo5N8Vgr2eVGwwEftLGvw (22 des 9:10). Cap destinació TikTok (TT a mà). Des d'ara, els episodis de «¿Sabías que Senri hace esto?» es fan amb l'app a pantalla sencera (Xavi: «ara ja em sembla bé»). YouTube: màxim 3 pujades al dia → en publicar, el YT de 21, 22 i 23 surt el mateix dia; el de 24, 25 i 26 cal programar-lo l'endemà a les 9:10 i el de 27, l'altre (tornant a posar l'hora de YouTube abans, perquè vidIQ la perd).
Vídeos (IG + YT, hores comprovades): 21 20:30 Sabías #1 (v2, pantalla sencera) 246de75a-f567-413e-91e3-1b4989a249c4 / aa86ac26-b84ccf1a · 22 13:30 preguntas 8585971f-57c1-4513-8524-b74611516051 / 96b196c7-daa00411 · 23 20:30 Sobrevive #9 ac4216b0-3a8c-40a2-85ef-c66584574c47 / 7e5ff55b-b6faba31 · 24 13:30 katakana #7 d53d9ea7-4023-4074-a19d-6d2c36056195 / 1d72782a-ddc5db48 · 25 20:30 el año c3049420-d577-4abc-ba1f-c15ad02ff2b1 / 8fa5ccba-999c5716 · 26 20:30 Sobrevive #10 063c87ad-1444-4418-b38e-aa3786c93a6d / b7119bb7-fe95c63d · 27 11:30 katakana #8 607135cb-e978-4868-8c54-ee830480fded / 337fc670-694adbb8
- YouTube de 24, 25 i 26 des programat el 21 des a les 9:10 (IDs: 24 13:30 katakana #7 XHdQV5-YJUQ · 25 20:30 el año GqzCD-n2AdI · 26 20:30 Sobrevive #10 Nn0P6NgNo1U; privats fins a l'hora, hora tornada a posar abans; els tres van tornar rateLimitExceeded al 1r intent i vidIQ els va completar al 2n).
- YouTube de 27 des programat el 22 des a les 9:10 (ID: katakana #8 Q0jvATxlOY0; privat fins a l'hora, hora tornada a posar abans; rateLimitExceeded al 1r intent, completat al 2n). Setmana completa a IG i YT.
Carrusels (IG): 23 13:30 direcciones 8d3123d1-5727-4a40-9d89-5bf82022a5e9 / 96d8412b · 25 13:30 ませんか 94f2b0b6-9901-42c9-b3a2-c5b5d9da25a6 / a5f05406 · 27 19:30 repaso 1256f4d5-e7f8-43bb-8716-9be924482428 / cb2e8906

## Esborranys a vidIQ (setmana del 14 des, creats el 13 des) · postId / revision
- **«Endavant» de Xavi el 13 des (~20:00):** IG dels 7 vídeos i els 3 carrusels programats. YouTube (privats fins a l'hora): gracias O-AaYI2FbmQ · katakana #5 aWoGezsNgQE · Sobrevive #7 Y2uJVExNTvE (pujats el 13 des). Els de 17, 18 i 19 els puja la tasca trig_0196bxrG8p6dLmikm41jQGvP (14 des 9:10) i el de 20 la trig_01KqbwBaXZETUBaErd4nMLML (15 des 9:10), pel límit de 3 pujades al dia.
- Programat («endavant» de Xavi el 13 des): IG de tot i els 3 carrusels el 13 des; YouTube de 14, 15 i 16 el 13 des; YouTube de 17, 18 i 19 el 14 des a les 9:10 (IDs de YouTube: te salvan bFVcZfXIlr4 · adiós sCo7zGPNFPY · Sobrevive #8 epBtrBBICtc; privats fins a l'hora, hora tornada a posar abans; adiós va tornar rateLimitExceeded i vidIQ el va completar al 3r intent).
- YouTube de 20 des programat el 15 des a les 9:10 (ID: katakana #6 Vt_-2H2RiiQ; privat fins a l'hora, hora tornada a posar abans; rateLimitExceeded al 1r intent, completat al 2n). Setmana completa a IG i YT.
Vídeos (IG + YT, hores comprovades): 14 13:30 gracias 4425066c-48fe-432d-8c67-b3f04c4dfeee / 055b8736-e1a63589 · 15 20:30 katakana #5 72385b4a-9a82-4788-962f-6626a3ea134c / 122bdb8f-fc82abbc · 16 13:30 Sobrevive #7 a7a9e023-85b6-42bd-9460-13c8e843764c / 5592deda-e4cf19c6 · 17 20:30 te salvan 1030a6e4-89e9-4d8c-8762-41ff5761b2d5 / 7c30aded-83510c3b · 18 13:30 adiós 85b83007-da73-4116-9420-5777ebf7ea47 / 406535fc-40cec187 · 19 20:30 Sobrevive #8 8b0a9597-6854-4251-8314-1b4ff02a4f11 / 843256f8-cf4dff14 · 20 11:30 katakana #6 7b41bd15-f3b4-4026-af5c-c0d5b2e8b832 / 48c62634-d41bc394
Carrusels (IG): 16 20:30 hotel 5c1fb370-e219-4cfb-8e7a-179e7e3ac1a6 / f950a971 · 18 20:30 好き e1459b58-7883-4f15-a940-1cf3e05e4b23 / 4271d4bf · 20 19:30 repaso 3cdf36b2-5ac6-45ce-a806-c46408f82bc5 / f715e74f

## Setmana del 7 des (preparada el 6 des)
- Pla del 30 nov aplicat: 4 guess amb paraules (3 palabras #7 invierno i #8 en casa, katakana #3 i #4), Sobrevive 2 cops (dc ascensor, ds hora) i 1 Kanji del día amb fons clar (耳, per veure si el 手 de TikTok es repeteix). Sense Dilo ni parelles.
- Hores invertides respecte a la setmana del 30: dl/dc/dv 20:30, dt/dj 13:30, ds 20:30, dg 11:30. Carrusels a l'hora lliure: dc 13:30, dv 13:30, dg 19:30.
- Carrusels: 3 (dc situació «de compras», dv gramàtica あります/います, dg quiz de repàs). La decisió 3 del resum del 23 nov (baixar a 1 per setmana si cap dels de la setmana del 30 passa de 100 d'abast) queda per al resum de dilluns 7 des: si s'aplica, el de dc o dv es pot passar a esborrany abans de l'hora.
- TikTok: tots a mà (tasques d'avís 20 min abans). YouTube: màxim 3 pujades al dia a vidIQ → programar els shorts repartits en 3 dies.

## Setmana del 23 nov (preparada el 22 nov)
- Proves: (1) parelles amb **fons clar** (ぬ/め, dt 24) per comparar el % «se quedaron» de YT amb els 4 foscos (9,8–12,4 %); (2) «3 palabras de…» obre amb la **primera paraula gran + pregunta** (escena `guess`, dv 27), com es va decidir el 16 nov; (3) Kanji del día #6 en format «X vs Y» (右/左), com 人/入.
- Carrusels cap a frases útils (decisió del 19 nov): estació, 〜たい, quiz de partícules; només una taula de referència (yōon) i amb repte al davant.
- Eina: `render_carousel.py` ara redueix els kana de dues lletres (きゃ…) a les taules perquè no es parteixin.

## Setmana del 30 nov (preparada el 29 nov)
- Pla nou: 3 carrusels (dc situació, dv gramàtica, dg repàs) i cartell 2 cops (dc, ds). Hores invertides respecte a la setmana del 23 (dl/dc/dv 13:30, dt/dj 20:30).
- Decisions del resum del 16 nov aplicades: «Si sabes katakana…» #2 el dg (paraules que un hispanoparlant endevina: ゼロ, ラジオ, カレンダー; si torna a passar de 500 d'abast, sèrie fixa) i Kanji del día d'un sol kanji (本, 見) per veure si el 手 de TikTok és repetible.
- Vídeo curt de la setmana: els dos cartells (9,9 s, una sola pregunta).
- **Canvi del 29 nov (aprovat per Xavi), amb les dades d'IG de la setmana del 23 (vidIQ, 29 nov 19:50):** els dos únics reels que passen de 1.000 visualitzacions són «guess» ×3: 3 palabras #3 el tiempo (1.345, 31 desats, 8 compartits) i katakana #1 (1.362, 12 desats, 7 compartits). La resta, 127–330: cartells 266 i 187 (però el % vist més alt, 52–56 %), ぬ/め 186, 金 149, 右/左 140, 手 156. Per això la parella あ/お (dt) i el kanji 見 (dj) es canvien per «3 palabras de…» en format guess (colors i verbs). Es manté el kanji 本 (dl) per la prova de TikTok i els dos cartells. Setmana: 4 de 7 vídeos guess. Si tornen a guanyar, el guess passa a ser el format principal.
- YouTube: màxim 3 pujades al dia a vidIQ → programar els shorts repartits en 3 dies.

## Programats a vidIQ (setmana del 7 des, «endavant» de Xavi el 6 des a les 19:25) · postId / revision
- IG de tot i els 3 carrusels: programats el 6 des a les 19:25. Cap destinació TikTok (TT a mà, avisos 20 min abans).
- YouTube (privats fins a l'hora): invierno J9lv5z0BMss · katakana #3 OgY4iGSNW9E · Sobrevive #5 jpAHFkQsDbo (pujats el 6 des a les 19:25). en casa jyxs_yinEHI · 耳 -hKB180q908 · Sobrevive #6 aUQSeBdktk8 (pujats el 7 des a les 9:10; YouTube va tornar rateLimitExceeded i vidIQ ho va reintentar sol, completats al 3r intent). katakana #4 sTr9uDG6_ac (pujat el 8 des a les 9:10, hora tornada a posar abans). Setmana completa a IG i YT. **Crèdits de vidIQ esgotats el 8 des** (una consulta de 5 crèdits va ser rebutjada): fins que es renovin, només eines gratuïtes (publicar, esborranys, estat). Nota: als esborranys amb la destinació YT sense publicar, vidIQ perd l'hora de YouTube (scheduledFor null); cal tornar-la a posar amb draft_update abans de publicar.
Vídeos (IG + YT, hores comprovades): 7 20:30 invierno 26c76326-dd0e-4d8a-bc14-5e09e508afc2 / 260c8296-cbaeb7d6 · 8 13:30 katakana #3 1d8f8c7b-a166-4b31-9603-add686cb71c9 / 384c4ddb-7f3504b6 · 9 20:30 Sobrevive #5 dc63961e-e4b6-42c8-aca4-0ceb36af3d28 / 29dea9c8-cdc27408 · 10 13:30 en casa cc7f5852-fab8-474d-95af-7609c0c4d25b / 3e55745c-caf8324a · 11 20:30 耳 fd9a248b-8993-4da4-b716-b462c14a9b17 / 61d2b044-91f28e18 · 12 20:30 Sobrevive #6 3213a502-fe48-4b26-be91-c2b1b0179c68 / 4d6abd82-d98c4e06 · 13 11:30 katakana #4 8031d204-5913-48fc-b6ed-89115557157b / 8494fe85-e7be7ed8
Carrusels (IG): 9 13:30 tienda c11d00a0-f21a-45ff-9df7-1f49b8e3d758 / adb34113 · 11 13:30 あります/います 304a4135-ee37-4fc7-9bae-bd08c30cc9a9 / 0335e8fc · 13 19:30 repaso 90c172d8-ed66-467b-9f2f-faee79ed621c / b17d58e0

## Programats a vidIQ (setmana del 30 nov, «endavant» de Xavi el 30 nov a les 7:38) · postId / revision
- IG i TT de tot, i els 3 carrusels: programats el 30 nov a les 7:38.
- YouTube (privats fins a l'hora): 本 LA5-aBGW5fY · colores K3DK_8CnML4 · Sobrevive #3 nkPI29jg4n0 (pujats el 30 nov a les 7:38) · verbos I8YqoL7R_2w · saludos NqyZHWygazE · Sobrevive #4 uQtateVVJwc (pujats el 30 nov a les 9:06). · katakana #2 efQjFTr2sPA (pujat el 1 des a les 9:06). Setmana completa a les 3 xarxes.
Vídeos (IG + YT + TT, hores comprovades): 30 13:30 本 f8727250-2827-497e-97e5-67d897c7a6bf / 13a8d875-29887c7e-62b4bed5 · 1 20:30 colores (abans あ/お) d45601da-c129-4ceb-9c43-a27e64080f8b / 37919438-c37f1315-e2b16313 · 2 13:30 Sobrevive #3 2102b729-58ee-4f55-8902-983f18e6495b / 6ae3a5c6-934d15fe-f0da87a0 · 3 20:30 verbos (abans 見) 57cc9e4c-d892-4dd1-8fe4-e4f1465bc409 / 0e4b9c31-3158df23-52d3e55c · 4 13:30 saludos 81f8f8f9-c0ed-4672-b24f-96b0f4a0ef76 / 2e465a8c-390a5be0-5fcf08d0 · 5 20:30 Sobrevive #4 f94182b1-913a-4149-8df6-588717ed1426 / 15d5418e-8e68d4e8-f34d703c · 6 11:30 katakana #2 9bae08bf-05db-44e6-9ba4-21c3bff21ce5 / be021c46-e7a18d9f-f58402f0
Nota: en canviar el vídeo d'un esborrany, vidIQ esborra l'hora de YouTube; cal tornar-la a posar.
Carrusels (IG): 2 20:30 restaurante 77e4f821-08df-4574-9d1a-aa95f464c8df / 42196485 · 4 20:30 てください 7a12bf23-52ba-44b5-8b80-33e37cefb92f / 8b32d51a · 6 19:30 repaso fe43b45f-4424-4e15-8839-f466cea019c6 / a47c69f1

## Programats a vidIQ (setmana del 23 nov, «endavant» de Xavi el 22 nov) · postId / revision
- vidIQ gratuït: **màxim 3 pujades a YouTube al dia** (es reinicia a mitjanit del Pacífic, 9:00 a Madrid). Els YT de 27 i 29 nov es van programar el 23 nov a les 9:18. Per a les setmanes següents: repartir la programació dels shorts de YouTube en 2–3 dies o programar-los a mesura.
- YouTube (privats fins a l'hora): 右/左 KblJxxBJsvg · ぬ/め 0WkrW2dfOm0 · 金 NoRbSbogyfw · tiempo fosPxIaWwAE · dilo CzPjQw0_eGE
Vídeos (IG + YT + TT, hores comprovades): 23 20:30 右/左 60455d6a-45ac-48fb-99b6-3cea9efd07ce / 3ac24224-5a963d17-9cb7521e · 24 13:30 ぬ/め 658a0ce2-6447-4893-87d8-fe292c21ac0d / db7b6aa0-dc0073a2-e186e682 · 26 13:30 金 2a94618e-4bbc-4e4f-9035-f1ffd97944da / 08b73305-095ffe9b-10083149 · 27 20:30 tiempo 9a09f1fc-42a1-46b2-b1ef-551340eea6ab / 004b2388-a1eb9dec-e20db017 · 29 11:30 dilo 190a054b-9819-4c55-81fe-0646d8d26c6a / 4cdf7224-932a07dd-93ed612a
Carrusels (IG): 23 13:30 yōon 1e8b0e1b-3ba8-41ba-9770-a26a28f67b8c / 294676a8 · 24 20:30 parejas ab705409-e161-47f9-af16-50bff5b9efea / 0e43b082 · 25 13:30 estación 41361889-9dac-4d77-a8b4-37d52ac1eea7 / 1bf60a8b · 26 20:30 食 ca0845aa-1828-4ed6-aa6f-9c20ef190401 / 228ebbb6 · 27 13:30 たい a3224510-f6b4-4b63-a5e4-1119f5e72d39 / 9298866d · 28 13:30 partículas 590c8019-0693-4a4f-9b89-de0d31c784e1 / 5b822437 · 29 19:30 repaso 57fae446-8fdf-451a-85df-85eefa2adae0 / 48db7563

## Resum setmana del 21 des 2026 (dades del 28 des, 8:50)
Fonts: Metricool (reels IG fins al 26, TikTok, evolució IG/YT/TT), vidIQ 1 consulta (IG tot, 5 crèdits; en queden ~80), Vercel Analytics (referrer, país, dia), Supabase `client_metrics`. **Vercel ja no deixa consultar els UTM** (402: cal el pla Enterprise o Web Analytics Plus): les històries s'atribueixen amb `src/med/cmp` de `client_metrics`, que l'app desa sola. Metricool no té dades d'històries ni dels shorts de YouTube per vídeo. TikTok: el dv 25 (el año) no es va penjar (va el 31 des); Metricool no té el dg 27 (katakana #8, el de vidIQ automàtic).

**Reels (IG) i TikTok**
| Vídeo | Format | IG abast | IG >3 s | IG desats / comp. | TikTok |
|---|---|---|---|---|---|
| Sabías #1 «kite» (dl 21) | app | 163 | 14,9 % | 2 / 0 | 794 (penjat el dt 22 a les 20:39) |
| 3 palabras #12 preguntas (dt 22) | guess | 1.066 | 40,0 % | 21 / 0 | 771 |
| Sobrevive #9 puerta (dc 23) | Sobrevive | 230 | 32,0 % | 4 / 0 | 774 |
| Si sabes katakana #7 (dj 24) | katakana | 1.083 | 45,6 % | 15 / 3 | 762 |
| 3 palabras #13 el año (dv 25) | guess | 1.078 | 39,5 % | **34** / 2 | no penjat |
| Sobrevive #10 cartera (ds 26) | Sobrevive | 169 | 35,2 % | 4 / 0 | 39 |
| Si sabes katakana #8 (dg 27) | katakana | 470 (1 dia) | — | 6 / 2 | sense dades (vidIQ auto) |
- Carrusels IG: direcciones 75 d'abast / 10 desats · invitar 49 / 7 · repàs 31 / 1. 0 compartits (5a setmana seguida).
- Visionats: IG reels ~4.920 · TikTok ≥3.140 (5 vídeos) · YouTube canal 2.356 (21–25; falten 26–27). Total ≥10.400.
- Seguidors: IG 155 → **187 (+32)** · YouTube 47 → 52 (+5) · TikTok 28 → 31 (+3).

**Web (Vercel, 21–27 des, visitants únics)**: 69 (dies: 11 · 6 · 12 · 13 · 10 · 6 · 6). Referrer: cap 58 · l.instagram.com 8 (5 el 23, 1 el 24, 2 el 25) · instagram.com 1 · facebook.com 1 · google.com 1 · **TikTok 0 · YouTube 0**. Països: EUA 20 i Països Baixos 5 (probablement robots en bona part), Espanya 19, Mèxic 9, Xile 5.

**Activació (`client_metrics`, 21–27 des)**: obert dins d'Instagram (`inapp`) 6 · `try` 2 · `welcome` 6 · `session1` 4 · `day2` 2 (cohort W52). Per origen:
| Origen | inapp | try | welcome | session1 | day2 |
|---|---|---|---|---|---|
| Història 23 des (Sobrevive #9 押す/引く) | 1 | 1 | **2** | 1 | **1** |
| Història 21 des (Sabías «kite») | 1 | 0 | 0 | 0 | 0 |
| Instagram sense UTM (bio) | 4 | 0 | 2 | 1 | 0 |
| YouTube («com ens has conegut») | 0 | 0 | 1 | 0 | 0 |
| Directe | 0 | 1 | 1 | 2 | 1 |
Les del 25 i el 27 no es van penjar (rutina-xarxes, memòria del projecte). Les del 22, 24 i 26 no han portat cap visita registrada (Metricool no té dades d'històries per confirmar-ne l'abast). El `try` + `session1` directes del 21 poden ser proves de Xavi.

**Els 3 que han portat més visites:** 1) història del 23 (押す/引く, Sobrevive #9): 5 visites a Vercel, 2 benvingudes, 1 primera sessió, 1 dia 2 · 2) bio d'Instagram: 2 benvingudes, 1 primera sessió · 3) història del 21 (Sabías «kite»): 1 visita, cap benvinguda.

**Embut**: ≥10.400 visionats → ~11 visites des de xarxes (~0,1 %) → 6 benvingudes → 4 primeres sessions (67 %) → 2 dies 2. **On es perd més: visionats → visita** (TikTok i YouTube no porten res; Instagram, només per històries i bio). Un cop a la web, l'activació va bé per a tan poca gent (4 de 6). Per tipus de vídeo: els guess i katakana donen abast i desats (1.066–1.083, fins a 34 desats) però **cap visita atribuïble**; l'única història que porta gent és la d'un Sobrevive (1 publicació: no és cap conclusió). Sabías #1 (app): 163 d'abast i 14,9 % >3 s, el pitjor de la setmana (1 publicació).

**Estadístiques de les històries** (captura d'Instagram de Xavi, 29 des 11:40, últims 7 dies; visualitzacions): 23 des plantilla 押す/引く **28** + reel compartit 34 → 5 visites · 24 des plantilla katakana 30 + reel compartit 41 → 0 visites · 28 des 中 52 (22 h). Les del 22 i el 26 no surten (la del 22 pot haver sortit de la finestra; la del 26 no es va penjar). Amb ~30 persones per història, la del 23 va fer clicar ~1 de cada 6; la del 24, ningú (el text deia «Empieza gratis», la del 23 «Pruébalo gratis» amb una pregunta).

**Decisions per a la setmana del 28 des**
1. **Mesurar les històries amb `try`**: les de la setmana del 28 ja porten `?try=…&q=…` (ja preparat el 27 des). El dilluns 4 gen, per cada `utm_campaign`: inapp → try → session1 → welcome. Si una història porta ≥ 2 primeres sessions, repetir-ne el tipus (només amb 2+ publicacions del mateix tipus). Ull: la del dt 29 diu «六日» però porta `q=毎日`.
2. **Acceptada per Xavi el 29 des:** l'informe dels dilluns atribueix les històries amb `client_metrics` (src/med/cmp), no amb els UTM de Vercel (de pagament); Vercel només per a visitants, referrer i país. No cal pagar Web Analytics Plus amb ~10 visites per setmana.
3. **Apuntar quines històries es publiquen** (o una captura de les estadístiques de la història): sense això no podem separar les que no funcionen de les que no es van penjar.

## Resum setmana del 14 des 2026 (dades del 21 des, 8:50)
Fonts: vidIQ, 6 consultes (30 crèdits; en queden 85 fins al 13 gen): IG tot (limit 20) i reels (retenció), IG compte, TikTok (limit 15), YouTube Analytics per vídeo (14–20 des, **no té el 19 ni el 20**: falten Sobrevive #8 i katakana #6) i visualitzacions actuals dels shorts. Subscriptors YT: Metricool (gratis). «>3 s» = 100 − skipRate. TT so: V = viral, T = tranquil.

**Reels (IG), TikTok i Shorts (YT)**
| Vídeo | Hora | Durada | IG abast | IG >3 s | IG temps (% vist) | IG desats / comp. | TikTok (so) | YT visualitz. (21 des) | YT engaged/views (14–18) |
|---|---|---|---|---|---|---|---|---|---|
| 3 palabras #9 gracias (guess, fosc) | dl 13:30 | 24 s | 587 | 41,3 % | 7,3 s (30 %) | 36 / 3 | 749 (V) | 833 | 40 % (327/824) |
| **Si sabes katakana #5 mesa (guess, clar)** | dt 20:30 | 24 s | 1.045 | **46,8 %** | **16,4 s (69 %)** | 27 / 7 | **252 (T)** | **1.067** | **50 %** (529/1.061) |
| Sobrevive #7 máquina (fosc) | dc 13:30 | 9 s | 158 | 37,0 % | 4,3 s (48 %) | 7 / 1 | **252 (V)** | 495 | 36 % (179/493) |
| 3 palabras #10 te salvan (guess, clar) | dj 20:30 | 24 s | 1.023 | 45,0 % | 8,2 s (34 %) | 41 / **10** | 813 (T) | **61** | 37 % (19/52) |
| **3 palabras #11 adiós (guess, fosc)** | dv 13:30 | 24 s | **1.103** | 45,1 % | 9,2 s (38 %) | **46** / 6 | **814 (V)** | 737 | 44 % (316/717) |
| Sobrevive #8 salida 東/西 (clar) | ds 20:30 | 9 s | 194 | 43,7 % | 4,3 s (48 %) | 4 / 0 | 810 (T) | 262 | sense dades |
| Si sabes katakana #6 (guess, fosc) | dg 11:30 | 24 s | 663 | 45,1 % | 6,4 s (27 %) | 8 / 3 | 786 (V) | 843 | sense dades |

**Carrusels (IG)**
| Carrusel | Hora | Abast | Visualitz. | Desats | Comp. |
|---|---|---|---|---|---|
| En el hotel (situació) | dc 20:30 | 45 | 101 | 5 | 0 |
| 〜が好き (gramàtica) | dv 20:30 | **62** | 120 | 4 | 0 |
| Repaso (1 dia) | dg 19:30 | 28 | 64 | 1 | 0 |

- Seguidors IG: **155** (119 el 14 des, **+36**, el millor salt fins ara; +10 el 17 i +10 el 18, els dies de te salvan i adiós). Subscriptors YT (Metricool): **45** (31 el 13 des, +14; Analytics: +5 de gracias, +3 d'adiós, +2 de katakana #5). TikTok: sense dada de seguidors (no s'ha gastat la consulta).
- Millor: **3 palabras #11 adiós** a IG (1.103 d'abast, 46 desats, el rècord) i **katakana #5** a IG + YT (1.045 i 1.067, el 69 % vist a IG i el 50 % engaged a YT, els màxims fins ara). Primera setmana amb **3 reels per sobre de 1.000** a IG (abans, com a molt 1).
- Pitjor: **Sobrevive #7** (158 a IG, 252 a TT). I te salvan a YT: 61 visualitzacions, quan a IG és el 2n (1.023, 10 compartits, el màxim de la setmana).
- Per format (IG): guess 5 reels, **587–1.103** (mitjana 884; la setmana passada 462). Sobrevive 2 reels, 158–194, i el % vist més alt (48 %) com sempre; 4 setmanes seguides entre 129 i 310 d'abast a IG. Sense kanji, parelles ni Dilo. En 5 setmanes, **tots els reels que passen de 500 a IG són guess amb paraules** (12 de 12).
- Per durada: 9 s (2) 158–194 · 24 s (5) 587–1.103. Continua lligada al format.
- Hores (IG, guess, 2 setmanes): 20:30 715 · 1.045 · 1.023 (mitjana 928) · 13:30 123 · 141 · 587 · 1.103 (489) · 11:30 870 · 663. El 20:30 és més regular, però el millor d'aquesta setmana és de les 13:30: encara no és clar.
- YouTube: 4 shorts amb dades, 36–50 % engaged; els guess (40–50 %) per sobre de Sobrevive (36 %). El cas estrany és te salvan (61): YouTube no l'ha empès gens; el títol és l'únic sense paraules que es busquen («3 palabras en japonés que te salvan en Japón» vs «Cómo decir adiós en japonés…»). Visualitzacions del canal per dia (Metricool): 13 des 1.069 · 14 823 · 15 1.047 · 16 343 · 17 348.
- **TikTok, so viral vs tranquil (2a setmana):** viral 749 · 252 · 814 · 786 (mitjana 650) contra tranquil 252 · 813 · 810 (625). Dues setmanes: viral 748 i 650, tranquil 714 i 625. **El so no canvia res**: es pot acabar la prova. Tots fan ~700–815 menys **dos vídeos clavats a 252** (katakana #5 i Sobrevive #7, 15 i 16 des), un de cada tipus de so: possible restricció o revisió → que Xavi els miri a l'app. Cap vídeo amb 0 visualitzacions.
- Carrusels: 6 setmanes, cap per sobre de 62 d'abast des del 23 nov i **0 compartits en quatre setmanes seguides**. Els desats (1–5) són una desena part dels reels guess (27–46).
- Decisions per a la setmana del 28 des:
  1. **Guess amb paraules, 5 per setmana, i provar 1 «3 palabras» amb títol de YouTube que es busqui** («Cómo se dice … en japonés»), mai sense paraules clau (cas te salvan). Mantenir el Sabías del dilluns (primer episodi avui).
  2. **TikTok: s'acaba la prova de so** (2 setmanes sense diferència) → proposta pendent de l'«endavant» de Xavi al Pla vigent. Xavi: mirar katakana #5 i Sobrevive #7 a TikTok (252, aturats).
  3. **Carrusels a 1 per setmana i Sobrevive a 1 per setmana** (propostes al Pla vigent, pendents de l'«endavant» de Xavi): el temps va a un guess més.
- YouTube Studio, àrea geogràfica (captura de Xavi, 13–19 des, visualitzacions): Mèxic **21,9 %** · Argentina 12,4 % · Perú 9,0 % · **Espanya 8,7 %** · EUA 5,8 % · Colòmbia 5,7 % · Xile 5,4 % · Veneçuela 3,6 % · Bolívia 2,4 % · El Salvador 1,9 %. Els 9 països hispans sumen **71,0 %** (60,6 % la setmana anterior); Espanya puja del 2,2 % al 8,7 % i els EUA hi entren (5,8 %). Ni el Japó ni Corea.
- TikTok (captura de Xavi, 21 des 8:55): la graella coincideix amb vidIQ (katakana #6 786 · Sobrevive #8 810 · adiós 814 · te salvan 813 · Sobrevive #7 252 · katakana #5 252 · gracias 749 · katakana #4 680 · Sobrevive #6 711). Els dos de 252 no mostren cap avís a la graella. No es veuen els seguidors.
- **TikTok Studio, te salvan (captura de Xavi, 21 des 8:59):** 813 visualitzacions, 27 m'agrada, 1 compartit, 2 desats, **0 seguidors nous**. Temps mitjà **3,8 s de 24 s (16 %)**, vist sencer **0,72 %**; als 3 s en queda el **32 %** i «la majoria deixa de mirar-lo al segon 1». Para ti 98,7 %. Totes les visualitzacions el 17 des i després pla (cap segona onada). A IG el mateix vídeo: 8,2 s i 45 % passa dels 3 s. **El problema de TikTok és el primer segon**: el primer fotograma és text petit («3 palabras que te salvan en Japón (1/3) ¿Qué significa?»), la paraula en verd clar sobre gris, un «3» i res que es mogui ni soni; el «(1/3)» avisa que el vídeo és llarg.
- **Prova de retenció a TikTok (proposta del 21 des, per a la setmana del 28 des; s'ajunta amb el format agressiu de Xavi):** versió per a TikTok d'1 sola paraula, 8–10 s: al fotograma 0 una frase-ganxo gran i amb contrast (5–7 paraules, p. ex. «Si dices esto en Japón, te ayudan»), la paraula ja a la pantalla i la veu japonesa des del 0 s; sense «(1/3)» ni logotip a dalt; compte de 3 → resposta → frase curta d'exemple; acaba tornant a la paraula perquè el vídeo es repeteixi. Mesura (captures de TikTok Studio de Xavi): temps mitjà, % als 3 s i vist sencer, contra te salvan (3,8 s · 32 % · 0,72 %). Comparar també amb un Sobrevive (9 s) per separar durada i ganxo.
- **TikTok Studio, Sobrevive #8 (captura de Xavi, 21 des 9:08):** 9,9 s · 810 visualitzacions, 11 m'agrada, 1 desat, **1 seguidor nou**. Temps mitjà **3,0 s (30 %)**, vist sencer **2,53 %**; als 2 s en queda el **41 %** i també «la majoria deixa de mirar-lo al segon 1». Para ti 98,6 %. Dos pics (al publicar i unes 5 h després) i pla fins a les 37 h. **Comparació amb te salvan (24 s): en tots dos marxa ~60 % en els 2–3 primers segons i el temps mitjà és gairebé igual (3,0 vs 3,8 s).** El vídeo curt només millora el % (30 vs 16 %) i el vist sencer (2,5 vs 0,7 %). Conclusió: **el problema és el ganxo del primer segon, no la durada**; la prova de retenció ha de canviar sobretot el fotograma 0 (els dos obren igual: logotip, text petit, imatge quieta).
- **Xavi (21 des):** a TikTok potser no cal so → prova sense so; i provar un format més agressiu (pregunta 2 s → paraula 3 s per pensar → resposta → frase curta d'exemple). Vegeu «Prova de Xavi» al Pla vigent.

## Resum setmana del 7 des 2026 (dades del 14 des, 8:50)
Fonts: vidIQ, 6 consultes (30 crèdits; en queden 120 fins al 13 gen): IG tot (limit 20) i reels (retenció), IG compte, TikTok (limit 15), YouTube Analytics per vídeo (7–13 des, **no té el 12 ni el 13**: falten Sobrevive #6 i katakana #4) i visualitzacions actuals dels shorts. Subscriptors YT: Metricool (gratis). «>3 s» = 100 − skipRate. TT so: V = viral, T = tranquil (prova del 7 des).

**Reels (IG), TikTok i Shorts (YT)**
| Vídeo | Hora | Durada | IG abast | IG >3 s | IG temps (% vist) | IG desats / comp. | TikTok (so) | YT visualitz. (14 des) | YT engaged/views (7–11) |
|---|---|---|---|---|---|---|---|---|---|
| 3 palabras #7 invierno (guess, clar) | dl 20:30 | 24 s | 715 | 40,7 % | 6,5 s (27 %) | 13 / 2 | 741 (V) | 143 | 22 % (30/138) |
| Si sabes katakana #3 (guess, fosc) | dt 13:30 | 24 s | 123 | 32,8 % | 5,6 s (23 %) | 1 / 0 | 702 (T) | 717 | 35 % (244/705) |
| Sobrevive #5 ascensor (clar) | dc 20:30 | 9 s | 242 | 40,3 % | 4,7 s (52 %) | 6 / 1 | 785 (V) | 74 | 13 % (9/69) |
| 3 palabras #8 en casa (guess, fosc) | dj 13:30 | 24 s | 141 | 38,2 % | 7,1 s (30 %) | 5 / 2 | 730 (T) | **833** | **38 %** (287/753) |
| Kanji #9 耳 (clar) | dv 20:30 | 13 s | 238 | 39,8 % | 4,9 s (38 %) | 7 / 2 | 719 (V) | 58 | 6 % (3/50) |
| Sobrevive #6 hora del tren (fosc) | ds 20:30 | 9 s | 129 | 36,6 % | 4,9 s (**54 %**) | 1 / 0 | 709 (T) | 129 | sense dades |
| **Si sabes katakana #4 (guess, clar)** | dg 11:30 | 24 s | **870** | **44,8 %** | 7,0 s (29 %) | **16 / 4** | 672 (Mariah, fora) | **953** | sense dades |

**Carrusels (IG)**
| Carrusel | Hora | Abast | Visualitz. | Desats | Comp. |
|---|---|---|---|---|---|
| De compras (situació) | dc 13:30 | **43** | 98 | 3 | 0 |
| あります / います (gramàtica) | dv 13:30 | 37 | 76 | 3 | 0 |
| Repaso (1 dia) | dg 19:30 | 18 | 34 | 2 | 0 |

- Seguidors IG: **120** (90 el 7 des, +30, el millor salt fins ara). Subscriptors YT (Metricool): **31** (26 el 6 des; Analytics: +3 d'en casa i +2 de katakana #3). TikTok: sense dada de seguidors (no s'ha gastat la consulta).
- Millor: **Si sabes katakana #4**: el millor a IG en abast (870), >3 s (44,8 %), desats (16) i compartits (4), i el millor a YT (953). Els 4 «Si sabes katakana…» fets: IG 1.180 · 1.053 · 123 · 870.
- Pitjor: **katakana #3** a IG (123 d'abast, 32,8 % >3 s, el més baix) — però a YT és el 3r (717, 35 % engaged). I 耳 a YT (6 % engaged).
- Per format (IG): guess 4 reels, 123–870 (mitjana 462; 2 de 4 per sobre de 700). Sobrevive 2 reels, 129–242, i com sempre el % vist més alt (52–54 %). Kanji 1 (238, el millor kanji des de 雨; n=1, amb fons clar). En 4 setmanes, **tots els reels que passen de 500 a IG continuen sent guess amb paraules** (7 de 7).
- Per durada: 9–13 s (3 reels) 129–242 · 24 s (4 reels) 123–870. Va lligada al format; no se separa.
- Hores (IG): els dos guess de 13:30 (katakana #3 123, en casa 141) són els pitjors; els de 20:30 i 11:30, 715 i 870. La setmana passada, el guess de 13:30 (saludos) va fer 726: no és concloent. La setmana del 14 té guess a 13:30 (dl, dv) i a 20:30 (dt, dj): es torna a mirar.
- YouTube: **va al revés que IG**: els dos guess més fluixos a IG són els millors a YT (en casa 833 i 38 % engaged, katakana #3 717 i 35 %). Sobrevive i kanji, fluixos a YT aquesta setmana (13 % i 6 % engaged). Visualitzacions del canal per dia (Metricool): 6 des 1.039 · 7 181 · 8 575 · 9 254 · 10 485.
- **TikTok, so viral vs tranquil:** viral 741 · 785 · 719 (mitjana 748) contra tranquil 702 · 730 · 709 (714). Diferència del 5 %, dins del soroll: **el tipus de so no canvia res** (n=3 per grup, 1 setmana). Tots els vídeos penjats a mà fan 670–790 i cap no passa a una segona onada: sembla el sostre del primer grup de proves de TikTok. Cap vídeo de més de 2 dies amb 0 visualitzacions (els antics de vidIQ, colores 8 i Dilo 2, ja eren coneguts).
- Carrusels: 5 setmanes, cap per sobre de 50 d'abast des del 23 nov i **0 compartits en tres setmanes**. La proposta d'1 per setmana (Pla vigent) continua pendent; els de dc 16 i dv 18 ja són programats.
- TikTok (captura de Xavi, 14 des 9:00): **26 seguidors** (22 el 7 des), 223 m'agrada (143). Graella igual que vidIQ: katakana #4 673 · Sobrevive #6 709 · 耳 719 · en casa 730 · ascensor 785 · katakana #3 702. **L'enllaç de la bio de TikTok encara és senri-kappa.vercel.app**: cal canviar-lo per senrijapanese.com (l'adreça vella funciona, però fa un salt més).
- YouTube Studio, àrea geogràfica (captura de Xavi, 6–12 des, visualitzacions): Mèxic **24,8 %** · Argentina 8,7 % · Colòmbia 5,4 % · Perú 5,3 % · Bolívia 4,3 % · Xile 3,6 % · Equador 3,3 % · Espanya 2,2 % · Veneçuela 2,0 % · Guatemala 1,0 %. **Els 10 països són hispans: 60,6 %** (45,5 % la setmana anterior, 34,8 % la d'abans). Ni el Japó, ni Corea, ni els EUA. Públic sobretot llatinoamericà: Espanya, només el 2,2 %.
- Decisions per a la setmana del 21 des:
  1. **Mantenir guess amb paraules com a format principal** (5 de 7) i Sobrevive 2 cops. Repetir «Si sabes katakana…» 2 cops per setmana: 3 de 4 per sobre de 870 a IG i el millor de YT.
  2. **TikTok: la prova de so continua aquesta setmana (ja preparada) i, si torna a sortir igual, s'acaba** (proposta per al Pla vigent, pendent de l'«endavant» de Xavi: qualsevol so, el que sigui més ràpid de posar). La prova següent per trencar el sostre de ~700: **2 guess curts de 2 paraules (~15 s) a TikTok** contra els de 24 s (la idea del 1 des).
  3. **Carrusels: 1 per setmana (repàs del dg)** des del 21 des, si Xavi hi dona l'«endavant» (vegeu el Pla vigent).

## Resum setmana del 30 nov 2026 (dades del 7 des, 8:50)
Fonts: Instagram i TikTok amb vidIQ (4 consultes; en la 5a **vidIQ es queda sense crèdits** fins que es renovin). YouTube: vidIQ sense crèdits i **Windsor amb la quota diària de YouTube esgotada**; de Metricool només hi ha subscriptors i visualitzacions del canal per dia (fins al 3 des). **Aquesta setmana no hi ha dades de YouTube per vídeo.** «>3 s» = 100 − skipRate.

**Reels (IG) i TikTok**
| Vídeo | Hora | Durada | IG abast | IG >3 s | IG temps mitjà (% vist) | IG desats / comp. | TikTok visualitz. (via) |
|---|---|---|---|---|---|---|---|
| 本 (Kanji #8, fosc) | dl 13:30 | 13 s | 140 | 33,8 % | 3,8 s (30 %) | 4 / 0 | 29 (vidIQ) |
| 3 palabras #5 colores (guess, clar) | dt 20:30 | 24 s | 169 | 34,7 % | 5,9 s (24 %) | 1 / 0 | 7 (vidIQ) |
| Sobrevive #3 (salida 北/南, fosc) | dc 13:30 | 9 s | 156 | 38,2 % | 4,1 s (46 %) | 2 / 0 | 25 (vidIQ) |
| **3 palabras #6 verbos (guess, clar)** | dj 20:30 | 24 s | 592 | 41,5 % | 7,0 s (29 %) | **24** / 3 | 737 (a mà) |
| **3 palabras #4 saludos (guess, fosc)** | dv 13:30 | 24 s | 726 | 43,4 % | **8,4 s** (35 %) | 22 / 0 | 730 (a mà) |
| Sobrevive #4 (precio, clar) | ds 20:30 | 9 s | 190 | 42,0 % | 4,3 s (**48 %**) | 5 / 0 | **805** (a mà) |
| **Si sabes katakana #2 (guess, fosc)** | dg 11:30 | 24 s | **1.053** | **44,2 %** | 7,7 s (32 %) | 9 / 1 | 696 (a mà) |

**Carrusels (IG)**
| Carrusel | Hora | Abast | Visualitz. | Desats | Comp. |
|---|---|---|---|---|---|
| En el restaurante (situació) | dc 20:30 | 29 | 68 | 2 | 0 |
| Por favor: 〜てください (gramàtica) | dv 20:30 | **35** | 63 | 2 | 0 |
| Repaso de la semana | dg 19:30 | 16 | 44 | 1 | 0 |

- Seguidors IG: **90** (70 l'1 des, +20 en una setmana, el màxim fins ara). Subscriptors YT (Metricool): **26** (18 el 27 nov; 21 → 26 entre l'1 i el 6 des). Visualitzacions del canal de YT per dia: 30 nov 48 · 1 des 361 · 2 des 855 · 3 des 612 (la resta encara no hi és). TikTok: sense dada de seguidors.
- Millor: **Si sabes katakana #2**: abast 1.053, el millor >3 s de la setmana (44,2 %), 696 a TikTok. Els dos katakana (1.180 i 1.053) passen de 1.000. Per desats, **verbos (24) i saludos (22)**.
- Pitjor: **colores** (guess, 169 d'abast, 34,7 % >3 s, 1 desat, 7 a TikTok per vidIQ) i 本 (140, 33,8 %).
- Per format: guess amb paraules 4 reels, abast 169–1.053 (3 de 4 per sobre de 500; mitjana 635) i 1–24 desats. Sobrevive 2 reels, 156–190, però el % vist més alt (46–48 %) i el millor TikTok (805). Kanji del día 1 reel, 140 (n=1). En 3 setmanes, **els 5 reels que passen de 500 d'abast són guess amb paraules** (katakana #1 i #2, tiempo, verbos, saludos); colores és l'únic guess amb paraules que no hi arriba (n=1, no se sap si és el tema o l'hora).
- Per durada: 9–13 s (3 reels) 140–190; 24 s (4 reels) 169–1.053. La durada va lligada al format (tots els guess fan 24 s, tots els Sobrevive 9 s): no es pot separar.
- Hores: 13:30 (140, 156, 726) · 20:30 (169, 592, 190) · dg 11:30 (1.053; la setmana passada el Dilo, 127). Tres setmanes sense diferència clara: el format pesa més que l'hora. No es toquen.
- **TikTok: la prova app vs vidIQ queda clara.** Penjats a mà amb so de TikTok: 696–805 (4 de 4, guess i Sobrevive). Per vidIQ: 7–29 (3 de 3). Ja és al Pla vigent (tot a mà des del 4 des). El tiempo (27 nov) i el Dilo (29 nov) continuen a **0 visualitzacions** 8–10 dies després: pendent que Xavi en miri els avisos a l'app (o que els torni a penjar a mà, si no hi ha cap avís).
- Carrusels: 4 setmanes, cap per sobre de 50 d'abast des del 23 nov i **0 compartits en dues setmanes**. Es compleix la condició de la decisió 3 del 30 nov (cap dels 3 passa de 100).
- YouTube Studio, àrea geogràfica (captura de Xavi, 29 nov–5 des, visualitzacions): Mèxic **27,2 %** · Argentina 6,4 % · Espanya 3,5 % · Perú 2,7 % · Colòmbia 2,3 % · Xile 2,0 % · Equador 1,4 %. **Ni Corea ni el Japó surten a la llista** (Corea 6,8 % la setmana anterior; el Japó ja no hi era) i els EUA tampoc. Els 7 països són hispans: 45,5 % de les visualitzacions (34,8 % la setmana anterior). Els títols en castellà funcionen; Corea ja no cal vigilar-la cada setmana.
- TikTok (captura de Xavi, 7 des 8:54): **22 seguidors**, 143 m'agrada. La graella coincideix amb vidIQ: katakana #2 696 · Sobrevive #4 805 · saludos 730 · verbos 737 · Sobrevive #3 25 · colores 7.
- Crèdits de vidIQ: 0 de 150 fins al **13 des a les 9:01** (Madrid). Del 1 al 6 des se n'han gastat 30 en cerques de sons de TikTok (6 cerques) i la resta en resums i revisions. Publicar i programar no gasta crèdits (no surt mai a l'historial): els reels i carrusels programats i les tasques de YouTube de la setmana surten igual. Els avisos de TikTok no fan servir vidIQ.
- Decisions per a la setmana del 14 des:
  1. **Guess amb paraules, 5 de 7 reels** (2 «Si sabes katakana…», el que més abast porta a IG, i 3 «3 palabras de…» de situacions quotidianes: salutacions, verbs, casa). Evitar temes «llista de diccionari» com colors.
  2. **Sobrevive en Japón 2 cops per setmana** (el que més es mira sencer i el millor de TikTok), i Kanji del día 1 com a màxim (el 耳 de dv 11 dirà si el fons clar l'ajuda).
  3. **Carrusels: baixar a 1 per setmana (repàs del dg)** i fer servir aquell temps per als guess. Proposta pendent de l'«endavant» de Xavi (vegeu el Pla vigent). Els de dc 9 i dv 11 ja són programats a vidIQ i no es poden treure.

## Resum setmana del 23 nov 2026 (dades del 30 nov, 7:55)
Fonts: Instagram amb Windsor.ai (al dia fins al 29 nov); YouTube amb vidIQ (visualitzacions actuals de cada short i Analytics 23–29 nov, que **no té els dies 28 i 29**: falten Sobrevive #2 i Dilo, i el tiempo només hi surt amb 336 de 651); TikTok amb Metricool (va endarrerit: el Dilo del 29 encara no hi és i el tiempo hi surt amb 0). «>3 s» = 1 − taxa d'omissió de Windsor.

**Reels (IG) i Shorts (YT)**
| Vídeo | Hora | IG abast | IG >3 s | IG temps mitjà | IG desats / comp. | YT visualitz. (30 nov) | YT engaged/views (23–27) | TikTok visualitz. |
|---|---|---|---|---|---|---|---|---|
| 右/左 (Kanji #6, fosc) | dl 20:30 | 112 | 35,7 % | 4,4 s | 1 / 0 | 97 | 16 % (15/92) | 239 |
| ぬ/め (Parelles #3, clar) | dt 13:30 | 155 | 38,1 % | 4,8 s | 3 / 0 | 189 | 25 % (48/189) | 3 |
| Sobrevive #1 (lavabo) | dc 20:30 | 212 | **45,6 %** | 4,6 s | 4 / 1 | **400** | 29 % (117/398) | **719** |
| 金 (Kanji #7, fosc) | dj 13:30 | 122 | 38,3 % | 5,0 s | 1 / 1 | 47 | 26 % (11/43) | 6 |
| **3 palabras #3 el tiempo (guess, clar)** | dv 20:30 | **1.184** | 41,6 % | **6,4 s** | **31 / 8** | **651** | **42 %** (141/336) | 0 (endarrerit) |
| Sobrevive #2 (agua) | ds 20:30 | 155 | 43,1 % | 5,1 s | 1 / 0 | 295 | sense dades | 9 (endarrerit) |
| Dilo en japonés #1 (icones, clar) | dg 11:30 | 117 | 40,5 % | 4,5 s | 2 / 0 | 27 (1 dia) | sense dades | sense dades |

A TikTok també es van pujar dos reels antics el 23 nov: 雨 7 i ソ/ン 4.

**Carrusels (IG)**
| Carrusel | Hora | Abast | Visualitz. | Desats | Comp. |
|---|---|---|---|---|---|
| Yōon しゃしん | dl 13:30 | 34 | 70 | 1 | 0 |
| 5 parejas hiragana | dt 20:30 | 24 | 60 | 2 | 0 |
| En la estación | dc 13:30 | 16 | 40 | 1 | 0 |
| Fitxa 食 | dj 20:30 | 19 | 41 | 1 | 0 |
| Quiero: 〜たい | dv 13:30 | **40** | 65 | 1 | 0 |
| Quiz partículas | ds 13:30 | 20 | 42 | 2 | 0 |
| Repaso | dg 19:30 | 11 | 26 | 2 | 0 |

- Seguidors IG (Metricool): 63 (22 nov) → 70 (28 nov), +7, el salt gran el dv 27 (62 → 69), el dia del tiempo. Subscriptors YT: 17 → 18 (27 nov; el 28 encara no hi és; Analytics: +1 del tiempo i +1 de ぬ/め). TikTok: sense dada de seguidors.
- Millor: **3 palabras #3 el tiempo** (guess): abast 1.184 (×5,6 el segon), 31 desats i 8 compartits, el millor de YouTube en retenció (42 % engaged) i en visualitzacions (651), i 7 seguidors nous a IG aquell dia. Amb el katakana #1 de la setmana passada (1.180), **2 de 2 «guess» amb paraules passen de 1.100 d'abast**; cap altre reel d’aquestes dues setmanes ha passat de 283.
- Pitjor: 右/左 (35,7 % >3 s, 16 % engaged a YT, el més baix) i 金 (47 visualitzacions a YT). El Dilo (guess amb icones) es queda a 117 d'abast: el que funciona és la paraula escrita que s'endevina, no el dibuix (n=1).
- Sobrevive en Japón: el millor >3 s d'IG les dues vegades (45,6 % i 43,1 %), el 2n i 3r de YT (400 i 295) i el millor de TikTok de llarg (719). Format sòlid a les tres xarxes, però no porta gent nova a IG (155–212).
- YouTube: el canal es recupera (tiempo 651, Sobrevive 400/295 contra ~100 la setmana passada). Fons: clars 25–42 % engaged (ぬ/め, tiempo) vs foscos 16–26 % (右/左, 金): continua la tendència, sense ser concloent.
- TikTok: Sobrevive #1 719 i 右/左 239, la resta 0–9 (els del 27–29 encara poden pujar). Com la setmana passada, 1–3 vídeos s'enduen gairebé tot, sense relació amb IG.
- TikTok (captura de Xavi, 30 nov 8:54): Sobrevive #1 720 · 右/左 239 · Sobrevive #2 9 · 雨 (antic) 7 · 金 6 · ソ/ン (antic) 4 · ぬ/め 3 · **tiempo 0** (3 dies després) · Dilo 0. Que el tiempo (el millor a IG i YT) tingui 0 visualitzacions al cap de 3 dies fa pensar que TikTok no l'ha arribat a repartir (revisió o restricció). Cal mirar-ho a l'app (avisos del vídeo o «Estadístiques»).
- YouTube Studio, àrea geogràfica (captura de Xavi, 22–28 nov, visualitzacions): Mèxic 16,9 % · Estats Units 11,3 % · Espanya 9,8 % · **Corea del Sud 6,8 %** (15,9 % el 15–21 nov) · Perú 3,1 % · Argentina 2,6 % · Xile 1,2 % · Colòmbia 1,2 %. **El Japó no surt.** Per primer cop, el públic és sobretot de parla hispana (34,8 % entre els 6 països hispans de la llista i 46,1 % comptant-hi els EUA): els títols en castellà i «Idioma: Español» funcionen. Corea continua baixant; tornar-ho a mirar d'aquí a una setmana.
- Carrusels: 3 setmanes i 19 carrusels, abast 10–192 (aquesta setmana 11–40), 0 compartits en tota la setmana. Des d'avui en són 3 per setmana.
- Hores: 13:30 (ぬ/め 155, 金 122) vs 20:30 (112–1.184; sense el tiempo, 112–212). Dues setmanes sense diferència clara: el format pesa més que l'hora. No es toquen.
- Decisions per a la setmana del 7 des:
  1. **Guess amb paraules com a format principal** (4–5 de 7 vídeos): «3 palabras de…» i «Si sabes katakana…», obrint amb la paraula gran + pregunta. Sense icones (el Dilo no ha funcionat). La setmana del 30 ja en porta 4: si colors, verbs, saludos i katakana #2 també passen de 500, queda fixat.
  2. **Sobrevive en Japón es manté 2 cops per setmana** (és el que més reté a IG i el que porta TikTok). Kanji del día i parelles, com a molt 1 per setmana cadascun, amb fons clar.
  3. Carrusels: si cap dels 3 d'aquesta setmana (restaurante, てください, repaso) passa de 100 d'abast, baixar a 1 per setmana (repàs del dg) i posar aquell temps en reels guess.
- **Canvi al Pla vigent (aprovat per Xavi el 30 nov, 8:54):** «Des del 7 des, el format principal és el guess amb paraules (4–5 reels per setmana), Sobrevive en Japón 2 cops per setmana i la resta de sèries (Kanji del día, parelles, Dilo) com a màxim 1 per setmana.» Motiu: dues setmanes seguides, l'únic reel per sobre de 1.000 d'abast és un guess amb paraules (1.180 i 1.184; la resta 112–283).

## Resum setmana del 16 nov 2026 (dades del 23 nov, 8:50)
Fonts: Instagram amb Windsor.ai (més al dia que Metricool, que no tenia el 22 nov); YouTube amb vidIQ (visualitzacions actuals de cada short i, per al % que es queda, Analytics 16–22 nov, que encara no té ni el Repaso del 21 ni el katakana del 22); TikTok amb Metricool (només fins al 21 nov al matí). El Trial Reel 雨 B no surt a cap API.

**Reels (IG) i Shorts (YT)**
| Vídeo | Hora | IG abast | IG >3 s | IG temps mitjà | IG desats / comp. | YT visualitz. (23 nov) | YT engaged/views (16–22) | TikTok visualitz. |
|---|---|---|---|---|---|---|---|---|
| 雨 A (Kanji #4) | dl 13:30 | 182 | 35,7 % | 4,9 s | 4 / 0 | 17 | 41 % (7/17) | – |
| 雨 B (Trial, YT separat) | dl 18:30 | – | – | – | – | 21 | 35 % (7/20) | – |
| ソ/ン (Parelles #2, fosc) | dt 20:30 | 159 | 39,6 % | 3,8 s | 2 / 0 | 18 | 33 % (6/18) | – |
| Cartel 出口/入口 | dc 13:30 | 283 | 51,9 % | 6,9 s | 6 / 0 | 112 | **35 %** (39/110) | 16 |
| 手 (Kanji #5) | dj 20:30 | 124 | 35,4 % | 4,1 s | 2 / 0 | 98 | 16 % (16/98) | **256** |
| Compras (3 palabras #2) | dv 13:30 | 134 | 38,1 % | 4,8 s | 1 / 0 | 97 | 7 % (6/88) | 12 |
| Repaso #2 | ds 20:30 | 217 | 41,7 % | 6,7 s | 5 / 0 | 111 | sense dades | 33 |
| **Si sabes katakana… #1** | dg 11:30 | **1.180** | 42,7 % | 6,5 s | **12 / 7** | **259** (1 dia) | sense dades | 6 |

**Carrusels (IG)**
| Carrusel | Hora | Abast | Visualitz. | Desats | Comp. |
|---|---|---|---|---|---|
| Katakana v2 (repte → taula) | dl 20:30 | 25 | 54 | 1 | 0 |
| 5 parejas katakana | dt 13:30 | 68 | 139 | 0 | 0 |
| La familia | dc 20:30 | 51 | 106 | 2 | 1 |
| Fitxa 学 | dj 13:30 | 44 | 77 | 1 | 0 |
| を (gramàtica) | dv 20:30 | 20 | 66 | 2 | 0 |
| Quiz kanji que se parecen | ds 13:30 | 23 | 55 | 2 | 0 |
| Repaso (carrusel) | dg 19:30 | 10 | 28 | 1 | 0 |

- Seguidors IG: 56 (16 nov) → 58 (21 nov; el 22 encara no hi és). Subscriptors YT: 15 → 17. TikTok: sense dada de seguidors.
- Millor: **«Si sabes katakana…» #1** (dg 11:30): abast 1.180 (×4 el segon), 12 desats i 7 compartits (els primers compartits de reel en dues setmanes) i 259 visualitzacions a YT en un dia (el màxim des del 16 nov). Obre amb una paraula que el principiant ja pot llegir: «ja pots fer alguna cosa». n=1. Segon: el cartell (51,9 % >3 s a IG i 35 % engaged a YT, el millor a les dues xarxes).
- Pitjor: compras (38,1 % >3 s, 7 % engaged a YT) i 手 (35,4 %, 4,1 s), però 手 és de lluny el millor a TikTok (256; la resta 1–35).
- Carrusels: 2 setmanes i 12 carrusels amb abast 10–192 (aquesta setmana 10–68) i 0–2 desats; els reels, 124–1.180 i 1–12 desats. Ni el canvi a «frases que pots fer servir» (família, を) ni l'estructura repte → resposta ho han mogut. Avui els carrusels no porten gent ni es desen més que els reels.
- YouTube: els shorts nous es queden a ~100 visualitzacions (abans del 16 nov, 400–1.000). L'API de vidIQ no dona països (només «KR 0»). YouTube Studio (captura de Xavi, 15–21 nov): només surt **Corea del Sur, 15,9 %** de les visualitzacions; cap altre país arriba al mínim que YouTube ensenya (ni el Japó ni els de parla hispana). El Japó ja no surt (el 18 nov era el gruix): «Idioma del vídeo: Español» i els títols en castellà sembla que han tret el Japó, però Corea encara en treu 1 de cada 6. El katakana (259 en un dia) diu que el canal no està parat.
- TikTok (captura de Xavi, 23 nov 9:11; hores de Madrid): 手 256 (dj 20:30) · さかな 223 (dg 17:30, reel antic) · comida 176 (ds 17:30, reel antic) · シ/ツ 35 · Repaso #2 33 · 人/入 33 · compras 13 · katakana 6 (dg 11:30; a IG va ser el millor) · ねこ 6 · Repaso #1 3. Tres vídeos passen de 170 i la resta es queden per sota de 40, sense relació clara amb l'hora ni amb el resultat a IG: a un compte nou, TikTok reparteix gairebé a l'atzar. Cal més setmanes abans de decidir res per a TikTok.
- Hores: 13:30 (雨, cartell, compras: abast 134–283) vs 20:30 (ソ/ン, 手, Repaso: 124–217) — sense diferència clara; el contingut pesa més que l'hora. Diumenge 11:30 ha guanyat aquesta setmana, però el 魚 (15 nov) no té dades d'abast per comparar. Les hores no es toquen.
- Decisions per a la setmana del 30 nov:
  1. Repetir **«Si sabes katakana…»** (escena `guess`) un altre cop la setmana del 30 (no esperar dues setmanes per alternança) per confirmar si és el format o l'atzar. Paraules que un hispanoparlant endevina (p. ex. パン, ピザ, サッカー). Si torna a passar de 500 d'abast, passa a sèrie fixa setmanal.
  2. **Carrusels: de 7 a 3 per setmana** (dc, dv, dg), sempre «situació + frases» o quiz; el temps que s'estalvia va a reels. Aprovat per Xavi el 23 nov; s'aplica des del 30 nov (els 7 d'aquesta setmana ja són programats a vidIQ).
  3. YouTube: mantenir títols en castellà i idioma «Español»; tornar a mirar Corea a Studio d'aquí a una setmana. TikTok: repetir un «Kanji del día» d'un sol kanji per veure si el 手 (256) és repetible.

## Prova d'obertura (setmana del 16 nov)
- dl 16: el mateix Kanji del día #4 (雨) amb dues obertures. A = obertura actual (traç des del fotograma 0 amb «¿Qué significa?»), REEL a les 13:30. B = kanji gran i ple + «Este kanji tiene **8 trazos**» (estil 水), TRIAL_REEL a les 18:30 i Short separat a YouTube. Sense pista (hint) en cap de les dues perquè l'única diferència sigui l'obertura. Comparar % que passa dels 3 s (IG) i % que es queda (YT).
- Carrusels (16 nov, Xavi): el de taules soles no convida a lliscar. Estructura nova: portada amb repte → pregunta i resposta a la diapositiva següent → el truc → la referència per desar al final. Comparar els guardats i el % de diapositives vistes amb el d'hiragana (11 nov).
- Hores invertides respecte a la setmana del 9 (dl/dc/dv 13:30, dt/dj 20:30) perquè cada sèrie es vegi a totes dues franges.

## Resum del primer vídeo (8 nov, ~13 h després)
- Instagram: 1.835 visualitzacions, 1.454 comptes, 93 m'agrada, 8 comentaris, 18 guardats, 11 republicacions. 86,5 % no seguidors. Edat: 25–34 36 %, 18–24 29 %, 13–17 20 %. Temps mitjà 6,9 s de 17 s; només el 46,6 % passa dels 3 s.
- YouTube: 1.067 visualitzacions, 7 m'agrada, 5 comentaris, +1 subscriptor (dades de l'app; Metricool encara no les té). La corba s'aplana al cap d'unes hores.
- TikTok: 1 visualització. Escalfament del compte fins al 22 nov.
- Lectura: si el 53 % marxa abans dels 3 s i la mitjana és 6,9 s, els que es queden en veuen uns 13 de 17 (≈75–80 %). El problema és l'obertura, no el mig.
- Decisions: obertura amb moviment des del fotograma 0 (traç que comença de seguida o quiz directe) i barra de progrés. Es manté el compte enrere de 3 s i la velocitat del traç (no es toca el que funciona). Vídeos de la setmana del 9 nov refets (fitxers -v3).
- Corba de retenció d'Instagram (8 nov): ~80 % a 1 s, ~60 % a 2 s, ~47 % a 3 s (omissió 53,1 %); baixa a poc a poc fins a ~27 % als 9 s, just quan s'acaba l'escena del kanji i surt el significat; durant el quiz es manté pla (~25→21 %); cau al tancament (~12 %). Orígens: pestanya Reels 63,6 %, Històries 21,6 % (republicacions), Explorar 6,6 %. 9 seguidors nous. Lectura corregida: l'obertura és la pèrdua principal, però també es perd gent quan surt la resposta; el quiz aguanta bé.
- Canvi afegit: en els vídeos de kanji, una frase que surt amb la resposta i anuncia el repte final (camp `teaser`).
- A comprovar amb la setmana del 9 nov: % que passa dels 3 s (abans 46,6 %) i temps mitjà. Comparar amb almenys 5 vídeos abans de treure conclusions.

## Resum del vídeo 一二三四 (8 nov, 3 h després)
- Instagram: 327 visualitzacions, 253 comptes, omissió 67,2 % (pitjor que el 水: 53,1 %), temps mitjà 5 s, 7 m'agrada, 1 comentari, 1 guardat, 2 republicacions, 0 seguidors nous. Orígens: Històries 50,3 %, pestanya Reels 34 %. 70,6 % no seguidors.
- YouTube: 582 visualitzacions en 3 h, 5 m'agrada, 1 comentari.
- Lectura: el primer fotograma només tenia el títol (els kanji entraven als 0,5 s) i era fosc i buit. El del 水 tenia un kanji gran visible i va retenir més. Hipòtesi: cal un caràcter gran visible al fotograma 0.
- Canvis: escena kanji amb question mostra el kanji en gris des del fotograma 0; la llista mostra el primer element des del fotograma 0. Refets 山 (-v5) i comida (-v4).

## Resum setmana del 2 nov 2026 (dades de Metricool, 9 nov 8:45)
Període 2–9 nov: 2 vídeos publicats (tots dos a les 20:30). Metricool no dona la retenció en % d'IG ni cap mètrica de YouTube (només títols); YouTube amb les últimes dades de l'app.

| Vídeo | Xarxa | Visualitzacions | Abast | Passen dels 3 s | Temps mitjà | Guardats | Compartits | Comentaris | M'agrada |
|---|---|---|---|---|---|---|---|---|---|
| 水 (7 nov, dv 20:30) | IG | 2.118 | 1.606 | 45,0 % | 6,9 s / 17 s | 18 | 4 | 11 | 98 |
| 水 | YT | 1.067 (app, 8 nov) | – | – | – | – | – | 5 | 7 |
| 水 | TikTok | 5 | – | – | – | – | – | 4 | 4 |
| 一二三四 (8 nov, ds 20:30) | IG | 363 | 277 | 33,9 % | 5,6 s | 1 | 1 | 1 | 10 |
| 一二三四 | YT | 878 (app, 13 h; corba plana des de ~4 h) | – | – | – | – | – | 1 | 7 |

- Millor: 水 (IG ×5,8 visualitzacions, ×18 guardats, 45 % passa dels 3 s). Pitjor: 一二三四 (33,9 % passa dels 3 s, 1 guardat). Diferència principal: el 水 obria amb un kanji gran; el 一二三四 amb un títol sobre fons buit. Amb només 2 vídeos no és concloent (l'IG del 8 nov també té menys hores i més Històries).
- 13:30 vs 20:30: encara no es pot comparar (cap vídeo a les 13:30; el primer és el dt 10 nov).
- TikTok: 5 visualitzacions; escalfament en curs (9–22 nov), sense publicar.
- Decisions per a la setmana del 9 nov:
  1. Mantenir el caràcter gran al fotograma 0 en tots els vídeos (ja aplicat als -v3/-v4/-v5) i mesurar-ho: objectiu ≥ 45 % que passa dels 3 s i temps mitjà ≥ 7 s.
  2. Repetir el format «un sol kanji + quiz» (Kanji del día); vigilar el format llista (3 palabras de… dv 13) i el Repaso (ds 14), que s'assemblen al 一二三四.
  3. Hores: mantenir l'alternança 13:30/20:30 i comparar dt 10 i dj 12 (13:30) amb dl 9, dc 11 i dv 13 (20:30). Dades de YouTube a mà fins que Metricool les doni.

## Resum del vídeo 山 (9 nov, 14 h després)
- Instagram: 362 visualitzacions, 276 comptes, omissió 66,4 % (igual que 一二三四), temps mitjà 4 s de 12, 10 m'agrada, 1 comentari, 2 guardats, 3 republicacions, 0 seguidors nous. Orígens: Històries 42,8 %, Reels 34 %, Feed 17,8 %. 67 % no seguidors.
- YouTube: 418 visualitzacions en 14 h, 2 m'agrada, 1 comentari (s'atura al cap de 2–3 h). Vist vs lliscat: 20,3 % es van quedar, 79,7 % van lliscar. 404 de 418 venen del feed de Shorts, 9 de la cerca. 89 «visualitzacions interessades».
- Lectura: el kanji en gris dins el requadre no ha millorat l'omissió. Diferència amb el 水 (53 %): allà el kanji era gran, sòlid i sense requadre, i la frase tenia una xifra concreta («4 trazos»). Hipòtesi: caràcter gran i ple + pregunta concreta al fotograma 0. La resta de la setmana (シ ツ, ねこ, 人 入) ja obre així: servirà de prova.
- YouTube «es van quedar» (des de la publicació, 10 nov): 水 8,2 % · 一二三四 11,9 % · 山 20,3 %. A YouTube passa al revés que a Instagram: l'obertura nova (moviment des del fotograma 0, barra de progrés, vídeo més curt) és la que més reté. La hipòtesi del «kanji gran i ple» NO queda confirmada.
- Decisió per a la setmana del 16: mantenir l'obertura actual (no tornar a l'estil 水). La baixada d'Instagram pot venir de la distribució (més Històries i menys pestanya Reels) i de l'empenta inicial del compte nou, no només del vídeo. Fer una prova neta a Instagram: el mateix Kanji del día amb dues obertures (actual vs kanji gran i ple amb dada concreta) publicades com a TRIAL_REEL. Decidir amb almenys 5 vídeos per variant.

## Instagram a l'11 nov (Metricool)
| Vídeo | Hora | Visualitz. | Comptes | M'agrada | Coment. | Guard. | Temps mitjà | >3 s |
|---|---|---|---|---|---|---|---|---|
| 水 | ds 20:30 | 2.157 | 1.621 | 99 | 11 | 18 | 6,9 s | 45,1 % |
| 一二三四 | dg 20:30 | 518 | 378 | 15 | 3 | 1 | 5,8 s | 33,8 % |
| 山 | dl 20:30 | 423 | 317 | 11 | 1 | 2 | 4,3 s | 32,5 % |
| シ/ツ | dt 13:30 | 198 | 143 | 12 | 4 | 1 | 6,5 s | 40,6 % (23 h) |
- Seguidors IG: 44 → 50. Subscriptors YT: 12 → 14.
- A Instagram, les obertures amb caràcters grans i una pregunta (水, シ/ツ) retenen més (41–45 %) que la de text sol (一二三四) o la del kanji en gris dins el requadre (山) (~33 %). A YouTube, el 山 va ser el que més va retenir. La prova amb Trial Reels de la setmana del 16 ha de resoldre-ho.
- L'abast baixa vídeo a vídeo (1.621 → 143). Pot ser el final de l'empenta inicial del compte nou; seguir-ho.

## Resum setmana del 9 nov 2026 (dades de Metricool, 16 nov 8:50)
Període 9–15 nov: 7 reels i 5 carrusels. Els del dg 15 (魚 11:30 i carrusel d'errors 19:30) encara no tenen dades a Metricool. YouTube: Metricool només dona els títols (cap xifra) → cal el % «se quedaron» de YouTube Studio. TikTok: cap publicació (escalfament fins al 22 nov).

**Reels (Instagram)**
| Vídeo | Hora | Visualitz. | Abast | >3 s | Temps mitjà | Guard. | Comp. | Coment. | M'agrada |
|---|---|---|---|---|---|---|---|---|---|
| 山 Kanji #2 | dl 20:30 | 433 | 323 | 32,4 % | 4,3 s | 2 | 1 | 1 | 11 |
| シ/ツ Parelles #1 | dt 13:30 | 225 | 154 | 40,9 % | 6,5 s | 1 | 0 | 4 | 13 |
| ねこ ¿Qué significa? #1 | dc 20:30 | 185 | 144 | 38,2 % | 5,0 s | 0 | 0 | 1 | 10 |
| 人/入 Kanji #3 | dj 13:30 | 351 | 289 | **51,6 %** | 6,5 s | 2 | 0 | 1 | 13 |
| comida 3 palabras #1 | dv 20:30 | 165 | 139 | 30,2 % | 3,5 s | 2 | 0 | 1 | 7 |
| Repaso #1 | ds 20:30 | 180 | 156 | 38,7 % | 6,2 s | 1 | 0 | 2 | 10 |
| 魚 ¿Qué significa? #2 | dg 11:30 | – | – | – | – | – | – | – | – |

**Carrusels (Instagram)**
| Carrusel | Hora | Abast | Visualitz. | Guard. | Comp. | Coment. | M'agrada |
|---|---|---|---|---|---|---|---|
| Todo el hiragana | dc 13:30 | 55 | 103 | 1 | 0 | 1 | 6 |
| 5 kanji dibujos | dj 20:30 | 68 | 162 | 1 | 0 | 1 | 9 |
| X は Y です | dv 13:30 | **192** | 299 | 1 | 1 | 1 | 7 |
| Quiz hiragana | ds 13:30 | 31 | 73 | 1 | 0 | 0 | 6 |
| 5 errores típicos | dg 19:30 | – | – | – | – | – | – |

- Seguidors IG: 49 (9 nov) → 53 (14 nov). Subscriptors YT: 14 → 15.
- Millor reel: 人/入 (51,6 % passa dels 3 s, el millor fins ara, per sobre del 水 45 %). Obre amb dos kanji grans i una pregunta concreta («¿cuál significa entrar?»). El segon millor en retenció és シ/ツ (40,9 %), també una parella. Pitjor: comida (30,2 %, 3,5 s), format llista, com el 一二三四 (33,8 %).
- 13:30 vs 20:30: 13:30 (2 reels) 46,3 % >3 s de mitjana i 222 d'abast; 20:30 (4 reels) 34,9 % i 190 (146 sense el 山). Però les dues de 13:30 són les parelles, que també són el format que millor va: hora i format barrejats, n=2. No concloent; la setmana del 16 inverteix les hores.
- Carrusels: abast molt baix (31–192; els reels 139–323) i 1 guardat cadascun → no es pot dir quin tema es desa més. L'únic que surt de la mitjana és el de gramàtica (X は Y です, abast ×3), n=1. 0 seguidors des de carrusels.
- YouTube: sense xifres (Metricool no les dona). Pendent que Xavi passi el % «se quedaron» i les visites des de la cerca de シ/ツ, ねこ, 人/入, comida, Repaso i 魚.
- YouTube Studio (captura de Xavi, 16 nov 9:04, últims 28 dies): canal 14,2 % «se quedaron viendo» / 85,8 % saltaron. Shorts destacats: 水 1,2 K · 一二三四 1,1 K · comida 1,0 K · 山 729 · Repaso 425 (シ/ツ, ねこ, 人/入 i 魚 per sota del top 5). La comida, la pitjor a IG (30,2 % >3 s), és la 3a a YouTube: el format llista no va malament a YT. Matisa la decisió 2: no deixar el format llista fins a tenir el % «se quedaron» de cada short.
- YouTube per short (captures de Xavi, 16 nov 9:23, «se quedaron viendo» des de la publicació · visualitzacions interessades):

| Short | Hora | Se quedaron | Interessades | IG >3 s (comparació) | Fons de l'obertura |
|---|---|---|---|---|---|
| 山 | dl 20:30 | **22,1 %** | 172 | 32,4 % | clar |
| comida | dv 20:30 | 19,7 % | 227 | 30,2 % | clar |
| ねこ | dc 20:30 | 14,8 % | 64 | 38,2 % | clar |
| Repaso | ds 20:30 | 13,6 % | 69 | 38,7 % | clar |
| 一二三四 | dg 20:30 | 11,9 % | 160 | 33,8 % | fosc |
| シ/ツ | dt 13:30 | 11,3 % | 24 | 40,9 % | fosc |
| 人/入 | dj 13:30 | 9,8 % | 14 | **51,6 %** | fosc |
| 水 | ds 20:30 | 8,5 % | 113 | 45,1 % | clar (obertura antiga) |

- Lectura: YouTube i Instagram van **a l'inrevés**. Els que més retenen a IG (人/入, 水, シ/ツ) són els que menys a YT, i els pitjors d'IG (山, comida) són els millors de YT. Possibles causes, barrejades i amb n petita: (a) l'escena de parelles té fons fosc i a YT els tres de fons fosc queden a 10–12 % i els clars nous a 14–22 %; (b) a YT funciona el moviment des del fotograma 0 (llista, traç), a IG la pregunta concreta amb caràcters grans; (c) hora: a YT les 20:30 (14–22 %) guanyen a les 13:30 (10–11 %), al revés que a IG, però les dues de 13:30 són parelles.
- Decisions corregides:
  1. No triar obertura pels resultats d'una sola xarxa. La prova 雨 A/B (avui) es mira a les dues: % >3 s a IG i % «se quedaron» a YT.
  2. El format llista **es manté** (2n millor a YT, 1,0 K visualitzacions). El canvi d'obertura del dv 20 (paraula gran + pregunta) segueix sent una prova, no una substitució.
  3. Per veure si és el fons fosc: el ソ/ン (dt 17, parelles) surt amb fons fosc; si a YT torna a quedar per sota del 12 %, provar l'escena de parelles amb fons clar la setmana del 23.
- 魚 (dg 11:30, 22 h): 12,4 % «se quedaron», 71 interessades. Fons fosc → 4 de 4 vídeos foscos entre 9,8 i 12,4 %, i els clars nous entre 13,6 i 22,1 %. La hipòtesi del fons guanya pes (encara barrejada amb el format: 3 dels 4 foscos són parelles o quiz amb opcions).
- Orígens YouTube (canal, 18 oct–14 nov): feed de Shorts 4,9 K (93,8 %) · cerca de YouTube 208 (3,9 %) · pàgines del canal 62 (1,2 %) · altres <1 %. La cerca ja aporta alguna cosa; mantenir títols amb paraules que es busquen («Cómo se escribe X en japonés», «japones desde cero» a la descripció).
- Trial Reels: el primer és el dl 16 18:30 (雨 B); comparar la setmana que ve.
- Decisions per a la setmana del 16 (i preparar la del 23):
  1. Obertura: la que guanya a IG és «dos caràcters grans + pregunta concreta» (人/入, シ/ツ). La prova 雨 A/B continua igual; per a la setmana del 23 posar almenys un altre «X vs Y» de kanji (p. ex. 木/本, 日/目) com a Kanji del día.
  2. Format llista («3 palabras de…»): segon pitjor resultat. El dv 20 (compras) hauria d'obrir amb la primera paraula gran i una pregunta («¿Cómo se dice "¿cuánto cuesta?"?») en lloc del títol. Si torna a quedar per sota del 35 %, deixar-lo.
  3. Carrusels: repetir gramàtica (を del dv 20 ja ho és) i mesurar l'estructura nova (repte → resposta → truc → taula, des del katakana v2). Mantenir hores fins tenir 2 setmanes.

## Programats a Metricool (setmana del 16 nov, aprovats per Xavi el 15 nov) · uuid
16 13:30 雨 A 1281771298705653937 · 16 18:30 雨 B (trial) 7118371957775483786 · 16 20:30 carr. katakana v2 -4779296519501035086 · 17 13:30 carr. parejas -5854539274802936529 · 17 20:30 ソ/ン 6105152511694620473 · 18 13:30 cartel -2235423624247097806 · 18 20:30 carr. familia 1593905415992004114 · 19 13:30 carr. 学 5057611344700195959 · 19 20:30 手 3284237774253410069 · 20 13:30 compras -6669598357699343941 · 20 20:30 carr. を 7501078870691695107 · 21 13:30 carr. quiz kanji -7701801460244657786 · 21 20:30 repaso 472348895330583282 · 22 11:30 katakana 405735511462661185 · 22 19:30 carr. repaso -240370088255534466

## Llavors de música fetes servir
1 (11-07), 2–6 (11-09 a 11-13), 7 (11-08), 8 (11-14), 9 (11-15), 10 (11-18 cartel), 11–17 (setmana del 16 nov; 12 = variant B del 16), 18–22 (setmana del 23 nov), 23, 25, 27–29 (setmana del 30 nov; 24 i 26 eren de vídeos descartats), 30–31 (canvis del 29 nov), 32–38 (setmana del 7 des), 39–45 (setmana del 14 des), 46–52 (setmana del 21 des). 53–60 (setmana del 28 des). La pròxima: 61.

## Revisió de l'estat (1 des, 10:00, vidIQ)
- Programació: setmana del 30 nov completa a IG, YT i TT, cap error a vidIQ. La tasca de diumenge 6 des prepara la del 7 des; el resum de dilluns 7 des ara agafa Instagram i TikTok de vidIQ (Windsor era de prova).
- Instagram: 70 seguidors (igual que el 28 nov). 30 dies: 11.557 visualitzacions, 6.922 d'abast, 139 desats, 26 compartits.
- TikTok: **els vídeos de 24–25 s no arrenquen**: tiempo 0, Dilo 0 i katakana #1 6 visualitzacions (els tres de 24 s). Els de 9–15 s: Sobrevive #1 720, 手 256, 右/左 239, さかな 223. Pendent que Xavi miri a l'app si el tiempo i el Dilo tenen algun avís. Proposta: a TikTok, guess de 2 paraules (~15 s) en lloc de 3.
- YouTube: tiempo 654, katakana #1 414, Sobrevive #1 400 i #2 295; la resta 21–189.

## Prova TikTok: app vs vidIQ (aprovada per Xavi l'1 des)
- Motiu: des del 26 nov cap vídeo de TikTok passa de 24 visualitzacions (tiempo 0, Dilo 0) sense avisos; causa probable, el compte sembla automàtic (tot per API, sense activitat, ràfega de 3/dia del 19–23 nov) i sense so de TikTok.
- Xavi, 10 min al dia: fer servir @senriapp com una persona (mirar vídeos de japonès, seguir 10–15 comptes, likes, respondre comentaris).
- Setmana del 30 nov: guess per vidIQ = colores (dt 1) i saludos (dv 4) · guess penjats per Xavi des de l'app amb so en tendència a volum baix = verbos (dj 3, 20:30) i katakana #2 (dg 6, 11:30). El TikTok de verbos i katakana #2 a vidIQ s'ha passat a esborrany (no surt). Sobrevive #3 i #4 continuen per vidIQ.
- Mesura: visualitzacions al cap de 48 h i % de «Para ti» a Fuentes de tráfico. Màxim 1 vídeo al dia a TikTok, sense ràfegues.
- 3 des, verbos (TT a mà): so proposat Chopin Nocturne No. 2 Piano Mono (moshimo sound design), https://www.tiktok.com/music/x-6817665487665629186; alternatives: Piano famous song Chopin Deep deep clear beauty (RYOpianoforte), https://www.tiktok.com/music/x-6817195494956075009, i Paper Moon Static (Marnie Cusk), https://www.tiktok.com/music/x-7684150368565250075. Volum: so afegit 10–15 %, original 100 %.
- **Primer resultat (4 des, 11:20, vidIQ):** verbos penjat a mà amb so de TikTok al <10 % → **725 visualitzacions i 21 m'agrada** en 15 h, i alguns seguidors nous (Xavi). Mateix format i durada (guess, 24 s) per vidIQ: colores **7** (dt 1). Sobrevive #3 per vidIQ: 25. La durada no era el problema; el canal de publicació sí (n=1, falta katakana #2 del dg 6).
- Nota de Xavi: amb el so afegit per sota del 10 % no se sent; en apujar el so original TikTok hi posa una marca, i no passa res.
- La tasca de diumenge: si la prova encara no té resultat, deixar 2 guess de la setmana per penjar a mà (enviar-los a Xavi amb el text) i la resta per vidIQ.
- 4 des, saludos (TT a mà, 13:30): so proposat QKThr (Aphex Twin), https://www.tiktok.com/music/x-6771810675950880769 (ambient instrumental); alternativa: Coming Up Roses (Harry Styles), https://www.tiktok.com/music/x-7613798254214187009; si no, un instrumental de «Recomendados». La cerca per nínxol de vidIQ no en va trobar cap; els pianos del 3 des no es repeteixen. Volum: so afegit <10 %, original 100 %.
- 5 des, Sobrevive #4 precio (TT a mà, 20:30): so proposat Everything On Fire (Maia Toakley), https://www.tiktok.com/music/x-7666873891742959632 (balada suau de muntatges); alternativa: Love Me (JMSN), https://www.tiktok.com/music/x-7247921798926059521 (R&B lent); si no, un instrumental de «Recomendados». La cerca per nínxol de vidIQ no en va trobar cap i al rànquing general no queda cap piano/lo-fi nou (Chopin, Paper Moon, QKThr i Coming Up Roses ja s'han fet servir). Volum: so afegit <10 %, original 100 %.
- 6 des, katakana #2 (TT a mà, 11:30): so proposat Piano famous song Chopin Deep deep clear beauty (RYOpianoforte), https://www.tiktok.com/music/x-6817195494956075009 (piano sol); alternativa: Paper Moon Static (Marnie Cusk), https://www.tiktok.com/music/x-7684150368565250075; si no, un instrumental de «Recomendados». La cerca per nínxol de vidIQ no en va trobar cap i el rànquing general no té cap piano/lo-fi nou; el Chopin Nocturne del 3 des no es repeteix. Volum: so afegit 10–15 %, original 100 %.
- **Setmana del 7 des (cerca del 6 des, 2 consultes vidIQ):** la cerca per nínxol («learn languages Japan study») no troba cap so; al rànquing general (25 de 411) l'únic so tranquil i nou és **All I Want for Christmas Is You (Mariah Carey)**, https://www.tiktok.com/music/x-222454852260487168 (nadalenc, per al desembre). La resta són de ball o d'humor. Com que no n'hi ha més de tranquils, es tornen a fer servir els tres pianos/lo-fi que continuen en tendència: Chopin Nocturne No. 2 (moshimo sound design) x-6817665487665629186 (el de verbos, 725), Piano famous song Chopin (RYOpianoforte) x-6817195494956075009 i Paper Moon Static (Marnie Cusk) x-7684150368565250075. Per dia: dl 7 Mariah / Paper Moon · dt 8 Chopin moshimo / RYO · dc 9 Paper Moon / Chopin moshimo · dj 10 RYO / Mariah · dv 11 Chopin moshimo / Paper Moon · ds 12 RYO / Paper Moon · dg 13 Mariah / Chopin moshimo. Si cap no agrada, un instrumental de «Recomendados».
- Tasques d'avís (20 min abans, push): 7 des trig_017LNv7Hnb2CnbnTjJ1prn5z · 8 trig_016TMjStYzUTU3A5V8U7tRjC · 9 trig_01Hibfcpk3CMHHgbrDf3XoZn · 10 trig_01WRS3ywQf5pswgLZYpeMikg · 11 trig_01QRWyAQa5YRbupg3cqssdyZ · 12 trig_01GqL7CEZ9Wmrujb3VfALqej · 13 trig_01LcLG7fw2B6JZhLqzCiNBSG.
- **Prova de so viral vs tranquil (aprovada per Xavi el 7 des):** amb el so per sota del 10 % no se sent, així que pot ser qualsevol. Setmana del 7 des: **so viral dl 7, dc 9 i dv 11** (dl: JINGLE BELL ROCK BRAZIL, DJ Paul Bigata, x-7704612694343289601 / Mariah · dc: Flower In A Hurricane, Justice/Tame Impala/SZA, x-7693697225445246977 / Housewife, Tate McRae · dv: Music All Over Her Body, Finn Askew, x-7682898643435554832 / Dame Hombro, x-7694368978487134214); **so tranquil dt 8, dj 10 i ds 12** (pianos de sempre); dg 13 (Mariah/Chopin) fora de la comparació. El resum de dilluns 14 compara les visualitzacions; si guanyen els virals, només virals. Si Xavi fa servir un altre so (compte d'empresa: només música comercial), anotar-lo aquí.
- **Sons sense crèdits (7 des):** des d'ara els sons surten de la pàgina pública https://vidiq.com/trending-tiktok-sounds/ (rànquing diari gratuït; té la mateixa llista que la consulta de 5 crèdits) i d'articles de tendències (que.es…), no de vidiq_tiktok_trending_sound_search. El resum de dilluns mira primer el saldo de vidIQ (vidiq_balance, gratis) i, si no n'hi ha prou, fa servir Windsor/Metricool per a YouTube. Tasques actualitzades: preparació de diumenge, resum de dilluns i avisos de dl 7, dc 9 i dv 11.
- **Setmana del 14 des (sons del 13 des, pàgina pública de vidIQ + que.es, 0 crèdits):** la prova continua fins que el resum de dilluns 14 decideixi. **So viral dl 14, dc 16, dv 18 i dg 20; so tranquil dt 15, dj 17 i ds 19.** dl: Rockin' Around The Christmas Tree (Brenda Lee) x-6814378834477975553 / Babydoll (Jamie Miller) x-7665907954083810078 · dt: Chopin Nocturne No. 2 (moshimo sound design) x-6817665487665629186 / Paper Moon Static (Marnie Cusk) x-7684150368565250075 · dc: Coming Up Roses (Harry Styles) x-7613798254214187009 / forget everything (PROTZ MARC KEANU) x-7601137889958709249 · dj: Piano famous song Chopin (RYOpianoforte) x-6817195494956075009 / Chopin moshimo · dv: Music All Over Her Body (Finn Askew) x-7682898643435554832 / JINGLE BELL ROCK BRAZIL (DJ Paul Bigata) x-7704612694343289601 · ds: Paper Moon / RYO · dg: All I Want for Christmas Is You (Mariah Carey) x-222454852260487168 / Flower In A Hurricane (Justice, Tame Impala, SZA) x-7693697225445246977. A les llistes no hi ha cap lo-fi nou: els dies tranquils tornen als tres pianos/ambient. Si Xavi en fa servir un altre, anotar-lo aquí.
- Tasques d'avís (20 min abans, push): 14 des trig_01WPUCWUkcvs4q9xuFpKyEvE · 15 trig_01THwX4vxRRmyeyGv7XPrDgs · 16 trig_01R4Q2uJRygLrcLds6w1Ykwt · 17 trig_017nvGuBttiZeJYsBB4qwvL9 · 18 trig_01StvLk5mExbmMWkNaohgLaw · 19 trig_018TH1QnV3REZMSDW42HNfDE · 20 trig_01HetaLrCyGUwkMCMjvhPN1G.
- **Setmana del 21 des (sons del 20 des, pàgina pública de vidIQ + que.es, 0 crèdits):** la prova continua fins que el resum de dilluns 21 decideixi. **So viral dl 21, dc 23, dv 25 i dg 27; so tranquil dt 22, dj 24 i ds 26.** dl: Jingle Bell Rock (Bobby Helms) x-6814378818761918465 / where am i supposed to go? (ridgeclub) x-7619524185941608494 · dt: Chopin Nocturne No. 2 (moshimo sound design) x-6817665487665629186 / my moon my man (niki, cover de Finneas) x-7701470458784320288 · dc: All I Want For Christmas Is You (Mariah Carey) x-222454852260487168 / Babydoll (Jamie Miller) x-7665907954083810078 · dj: Piano famous song Chopin (RYOpianoforte) x-6817195494956075009 / QKThr (Aphex Twin) x-6771810675950880769 · dv: Rockin' Around The Christmas Tree (Brenda Lee) x-6814378834477975553 / JINGLE BELL ROCK BRAZIL (DJ Paul Bigata) x-7704612694343289601 · ds: Paper Moon Static (Marnie Cusk) x-7684150368565250075 / Chopin moshimo · dg: Coming Up Roses (Harry Styles) x-7613798254214187009 / Little Things (Adrián Berenguer) x-6981828410792216577. Si Xavi en fa servir un altre, anotar-lo aquí.
- Tasques d'avís (20 min abans, push): 21 des trig_01Patgqhnbkzitvh2ShSvMgR · 22 trig_01R9DvkTbTyvafkBuw4HWcYW · 23 trig_0124g91pWFSNkYuvPmSAWDLf · 24 trig_0119pRp3h1Sbcc1t6HNJ8oGo · 25 trig_013zdtSQR7qYuNAat9tPxZEP · 26 trig_012Tc8nH3EHj4puLHuXYvs7Z · 27 trig_012FoEke5yP39JwrBA3VzduZ.

## Campanya «Tu opinión» (10–15 des, aprovada per Xavi el 10 des; avançada perquè «com més aviat millor»)
Objectiu: validar amb usuaris reals les hipòtesis de claude/senri-persona-fit.md (projecte): per a què estudien, què els faria tornar cada dia (avís, simulacre, sincronització, botigues) i què trobarien a faltar.
- **Històries d'Instagram** (fons a historias/2026-12-opinion/01-06.png; Xavi hi posa l'adhesiu a la zona buida sota la fletxa), una al dia cap a les 20:00:
  - dj 10 · 01 «¿Ya has probado Senri?» → Encuesta: «Sí, la uso» / «Todavía no»
  - dv 11 · 02 «¿Para qué estudias japonés?» → Encuesta (4): «Aprobar el JLPT» / «Viajar a Japón» / «Anime y manga» / «Trabajo o estudios»
  - ds 12 · 03 «¿Qué te haría usar Senri cada día?» → Encuesta (4): «Un aviso diario» / «Simulacro del JLPT» / «Móvil y ordenador» / «Más palabras al día»
  - dg 13 · 04 «Si Senri desapareciera mañana, ¿qué echarías de menos?» → Preguntas
  - dl 14 · 05 «¿Cómo sabes si vas bien con el japonés?» → Preguntas
  - dt 15 · 06 «¡Gracias por responder!» → Enlace: formulari amb ?src=ig_story
  - L'endemà de cada enquesta, compartir-ne el resultat en una història («Habéis votado…»). Les respostes de les caixes de preguntes, compartir-ne 1–2 contestades.
  - Guardar-les totes en una història destacada «Tu opinión».
- **Formulari de Tally** «Senri · Tu opinión» (J16a74, castellà, 2 pàgines, només 2 preguntes obligatòries; camp ocult `src`). Enllaços: bio d'Instagram ?src=ig_bio, històries ?src=ig_story, TikTok ?src=tt, YouTube ?src=yt. Publicat el 10 des (https://tally.so/r/J16a74). Pregunta afegida: «¿Hasta qué nivel te gustaría llegar?» (N5–N1); la intro no diu fins a quin nivell arriba l'app (ha de créixer fins a N1).
- **Textos dels vídeos de la setmana del 14 des** (la tasca de diumenge): 2 dels 7 vídeos acaben amb una pregunta sobre l'app en lloc de la crida habitual a comentar, p. ex. «¿Ya usas Senri? Cuéntanos qué le falta 👇» i «Si pudieras pedirle una cosa a Senri, ¿qué sería? 👇». No més de 2, perquè no sembli publicitat.
- **Missatges directes** de Xavi a qui comenta, desa o respon les històries (3–5 persones):
  «¡Hola! Soy Xavi, el que hace Senri 🙂 Vi que [comentaste / respondiste la historia]. ¿Has probado la app? Estoy buscando 3 o 4 personas para charlar 10 minutos (por mensaje o llamada) sobre qué te sirve y qué no. Me ayudaría muchísimo. ¡Gracias!»
  Preguntes de la conversa: les 3 de la secció 5.4 de senri-persona-fit.md.
- Avisos: una tasca programada d'un sol cop cada dia a les 19:50 (10–15 des) li envia la imatge, els textos de l'adhesiu, la música i què compartir del dia anterior.
- Resum: el dilluns 21 des, recompte de les enquestes (captures de Xavi), respostes del formulari (fetch_submissions de Tally) i converses → què canviar a l'app.

## Bios amb l'adreça nova (14 des)
- Instagram: «Aprende japonés gratis, unos minutos al día 🇯🇵 / Del hiragana al JLPT, con simulacros de examen / Sin anuncios · móvil y ordenador · en català 👇» · enllaços: https://senrijapanese.com/es/ («Senri: aprende japonés gratis») i https://tally.so/r/J16a74?src=ig_bio («Tu opinión (2 min)»).
- TikTok: «Japonés gratis, unos minutos al día 🇯🇵 Del hiragana al JLPT · Sin anuncios 👇» + senrijapanese.com/es/
- YouTube: descripció i enllaços amb senrijapanese.com (sense «sin cuenta»: compte opcional per desar el progrés).
- Històries «Tu opinión» 01–06 i pàgina final del formulari de Tally ja porten senrijapanese.com.
