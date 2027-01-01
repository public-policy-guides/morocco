# Backlog — repères socio-fiscaux : Maroc

FAIT (relais 111, 30/12, décision 1 de l'auteur « aide-moi à la solutionner ») : (1) ~/data/policy-guides-sources/morocco
tiré (264e139) — les deux fichiers bloquants étaient identiques à origin/main (copies dans /tmp/pgs-morocco-avant-pull) ;
(2) mena déjà à jour ; mena/corpus/index.db mis à jour par ppg-index (340 documents égyptiens purgés, Q336 a ; copie
/tmp/mena-index-avant.db) ; (3) Q208 a terminé pour le Maroc : provenance du BO versionnée sous corpus/official-gazettes,
corpus/jo ignoré (benjello/policy-guides-sources-morocco#6), repath du guide (21 fichiers). Après fusion de #6 : dans le
main tree des sources, `git fetch && git reset --mixed origin/main` (ne touche pas l'ancien chemin gelé).
[x] Index du Maroc (roadmap 30/12, Q361 a) : core#448 (exclude + .Pdf), sources-morocco#7 ([index] maroc, jo exclu),
    guide #232 ([besoins] index = morocco/corpus/index.db). [x] Indexation finie le 30/12 (~1 h) : 12 922 documents (official-gazettes 12 736, dont 11 119 scans sans texte ;
    national-sources 184 ; dgi 2 ; aucun jo) ; [fait] à roadmap ; /tmp/core-index-run retiré. [ ] OCR du corpus (accord roadmap 30/12) : core#452 (ppg-index ocr --limit, langue d'après _Ar/_fr et pdf/<langue>/,
    une page à la fois, --jobs 1). Lots de 500 PDF, récents d'abord, script /tmp/ocr-maroc/lot.sh (ocr puis indexer) sous
    `ppg-long --memory-max 2G --wait 30` ; reprise : relancer (ocr/*.txt déjà écrits sautés). Lot 1 lancé le 30/12 à 10 h 28
    (log /tmp/ocr-maroc/lot1.log) : 500 PDF, 35 663 pages, 11 642 restants ; 12 BO > 400 p. écartés (à traiter à part).
    [fait] à roadmap par lot ; estimation de durée après le lot 1 (provisoire : 5-10 s/page, lot 1 = 2-4 jours, tout = 5-10 semaines).
    Cadence mesurée (30/12 14 h 30) : 32 docs, 1 548 pages en 3,9 h = 6,6 p/min → lot 1 ≈ 90 h (fin 3-4/01). Décision roadmap
    30/12 : (a) lot 1 à --jobs 1 jusqu'au bout, pas de --jobs 2 ; puis (c) lot 2 resserré : BO cités par le guide et années
    des dispositifs d'abord, puis BO ar anciens sans couche texte. [ ] À la fin du lot 1 : chiffre final + proposition de
    périmètre du lot 2 à roadmap (liste des BO cités : clés bo-* des references.json → fichiers du corpus).
    (relais 118, 30/12 23 h 45) /tmp/ocr-maroc SUPPRIMÉ par un tiers (nettoyage de /tmp ?) ; le lot 1 tourne (bash lit
    lot.sh par son fd ; 105/500 OK, 0 erreur) ; son log n'est lisible que par /proc/1434423/fd/1. Tout est désormais dans
    ~/rendus-brouillons/ocr-maroc/ : lot.sh restauré, copie du log, lot2.sh prêt (`ppg-index ocr --list`, core#480
    fusionnée), listes lot2-candidats-strict.txt (BO cités, langue de la clé : 161 PDF, 8 440 p.) et
    lot2-candidats-autre-edition.txt (autre édition des mêmes numéros : 79 PDF, 4 064 p.). [ ] Lancer lot2.sh après le lot 1
    (commande en tête du script) ; reste du (c) : années des dispositifs, puis BO ar anciens.
    (relais 133, 31/12 21 h 10) PAUSE roadmap (l'auteur suspend tout hors chantier « qualité des données et humains dans la
    boucle ») : lot 1 ARRÊTÉ à 367/500 OK, 0 erreur (lot.sh tué avant l'indexation ; log copié dans
    ~/rendus-brouillons/ocr-maroc/lot1-copie.log). À la levée de la pause : relancer lot.sh (les ocr/*.txt écrits sont
    sautés ; vérifier que le dernier PDF en cours, bo_5522_fr suivant, n'a pas laissé de .txt partiel), puis l'indexation.
    (relais 133, 1/01 8 h 57) Pause levée : aucun .txt partiel ; lot 1 relancé pour les 133 restants (7 888 p.) :
    `ppg-long --memory-max 2G --wait 30 -- ~/rendus-brouillons/ocr-maroc/lot.sh 133`, log ~/rendus-brouillons/ocr-maroc/lot1-suite.log.
    Décision roadmap 30/12 (a) : l'OCR de fond ne compte pas comme « le » calcul lourd ; les rendus du guide passent à côté
    sous ppg-long (--wait si refus ou swap > 85 %) ; pas de --jobs 2 avant le chiffre du lot 1 ; BO > 400 p. plus tard.
DÉCISION (roadmap 30/12 17 h 20, mainteneur d'accord ; remplace Q357 b) : paliers de fusion openfisca/openfisca-morocco.
    Palier 1 (CI) : fusion par nous après CI verte + 48 h sans objection, relecture demandée.
    Palier 2 : 72 h + un rappel ; LIENS DIRECTS vers les pages du BO dans la description de PR.
    Palier 3 : relecture du mainteneur. Titre « [tier N] … » sur chaque PR. LegiMaroc : https://www.sgg.gov.ma/legimaroc/
    (avec www, script et notes alignés). Index de Riyad : https://journal.omg.ma (ouvert le 01/01).
(relais 118) ceq-maroc#16 FUSIONNÉE par l'auteur ; /tmp/ceq-maroc-comp16 retiré. CST PLF 2016 (RAMED 2014) : Wayback 429 encore.
(relais 118, 31/12) MOD-19 : #15, #17 (auteur), #18, #19 (roadmap, approuvées) FUSIONNÉES ; Q408-Q411, Q413-Q416 tranchées (reco) ;
(relais 119, 31/12) [x] ceq-maroc#20 FUSIONNÉE par l'auteur (07 h 56 UTC) ; worktree retiré. Q423 a, Q424 a, Q428 a tranchées.
    [x] Q428 a : benjello/ceq-maroc#22 FUSIONNÉE (auteur) (prestations AMO 2014 CNSS 2 447,9 + CNOPS 4 009,9 MDH, ACAPS 2023 ; docs/amo-2014-sources.md)
    « À relire », CI verte, NE PAS fusionner (Q339 a) ; Gini final 0,3504 → 0,3534 ; bénéficiaires CNSS × 2,1 → Q430 (reco a).
    #23 (doc : Q422-Q426, Q430 tranchées a) fusionnée ; #21 fusionnée (auteur) ; worktrees retirés. [x] Q427 a (auteur, 31/12 : loyer imputé gardé dans la
    base ; pas de variante b). MOD-19 « fait » au tableau roadmap (31/12).
(relais 120, 31/12) GUI-69 noyau (Q434 b ; Q436 a, Q437 a, Q439 a) : socle.toml [redistribution_core] = fiscalité,
    cotisations, prestations, compensation, retraites. ppg-core 9698ddd (thème clair/sombre Q441 a ; contraste 0 échec).
    core#503 (agreement.title_acts : premier acte du titre seulement) → texte 16/33 → 33/33 (seuil ASD rattaché au décret
    2-23-1068, `decrets-2023#2`). source_checks (Q435 b) : CGI 2026 DGI (IR 37 %, TVA 20/10 %), fiches ACAPS 2025 (CNSS
    11,89 % / 6,40 % ; CMR minimum 1 500 DH, annuité 2 %), note PLF 2027 (ASD naissance 2 000/1 000, plancher 500),
    BAM bulletin T1 2025 (compensation 25 470 MDH 2024). compensation.yml : 6 étapes lues au BO (1480/1941, 3388 bis/1977
    — effet 9/11/1977 —, 6184, 6222 dont arrêté conjoint 31-14 et arrêté 98-14, 6280, 6314, 6322) ; 7 entrées au registre.
    [x] Compensation (relais 124) : éditions ar des 7 BO lues sur l'image (1483/1941, 3388 bis/1977, 6182/2013 + erratum 6189,
        6222, 6276, 6314, 6321 bis/2014 ; note /tmp/comp-ar/note.md) ; titres ar des 11 textes, 11 entrées « texte du BO en arabe »,
        traductions ar des 6 étapes ; 7 clés au registre ; bo-6280/6314/6322 aux adresses officielles. Constats : 1941 ar = « صندوق تعديل
        الأسعار » ; BO fr 6314 renvoie à tort au BO ar 6310 ; visa « 28 safar » dans 4554.14 ar. [x] erratum du BO ar 6189 (relais 127) : le fr
        (BO 6184 p. 2294, image) dit déjà « le 16 de chaque mois à zéro heure » = ar corrigé ; aucun rectificatif fr (LegiMaroc plein texte) ; [ ] Restes : [x] visa de 4554-14 : le fr (BO 6322
        p. 114, image) dit « 8 safar 1436 », le « 28 » est propre à l'édition ar ; marges de l'art. 3 identiques ; [x] annexe 2 de 3086-14 complète (relais 127 : BO fr 6322 p. 216 et ar 6321 bis p. 8789, images : autobus urbains, taxis 1re et 2e catégorie, transport mixte ; versée au dispositif fr + ar) ; [x] annexes de 4554-14 (relais 129 : BO fr 6322 p. 115-118 / ar 6321 bis p. 8779-8782 ; annexes 1-2 lues sur l'image — reprise : cotation, fret, frais d'approche 1,8 % + 16,60 DH/t, parafiscal 0,25 %, stockage 150/110 DH/t ; vente : TIC, TVA 10 %, crédit de droit 0,41 %, coulage 0,5 % —, 3-4 = différentiels de transport par préfecture ; divergence « 0.41% de 1.2 » fr / « من 2+3 » ar ; versées à la nature fr + ar de fin-subvention-2015) ; [x] annexes de 3-01-14 (BO fr 6222 p. 271-272 / ar p. 186-187, images : péréquation, compte d'ajustement des prix et marge spéciale de stocks, absents en 2015 ; versées à la nature fr + ar) ;
        texte du 1/12/2015 (libéralisation, extrait de rapport seul) ; TODO de compensation/index.qmd à rafraîchir ;
        [x] bo-6280-2014, bo-6314-2014, bo-6322-2015 : adresses officielles (relais 124).
    retraites.yml : 15 étapes (1971-2025) lues sur l'image ; 14 entrées au registre. Niveaux du noyau : 5/5 au niveau 3
    (fr + ar) ; avant : cotisations 2, fiscalité 1, prestations 1, compensation 1, retraites 1. Style du noyau 18 → 9.
    [x] Retraites (relais 124) : éditions ar lues sur l'image (3389 bis, 4432, 4518, 5207 — loi 60-03, et non 5210 —, 6495 bis,
        6632 ; 7014 au relais 123) ; titres ar des 10 textes, 8 entrées « texte du BO en arabe », 7 clés au registre ; natures ar à relire
        (relecture-ar.md) ; [x] dates d'effet (relais 123) : loi 011-71 art. 61 → 1/1/1972 (BO ar 3087 bis p. 3403) ;
        dahir-loi 1-72-184 art. 87 → 1/10/1972 (BO ar 3121 p. 2188 ; texte fr au BO 3119 du 9/8/1972, non ouvert) ;
        décret 2-20-935 sans clause (art. 4 = exécution, BO ar 7014 p. 6286 ; titre ar repris, clé au registre) ; [x] décrets 2-77-551
        (BO 3389 bis), 2-92-926 (BO 4225 fr + ar), 2-12-359 (BO ar 6126), 2-18-625 (BO 6745) déjà lus et cités (note
        note-rcar-modificatifs.md, D1-D2, R1-R5 tous relus ; TODO périmé du chapitre retiré, relais 124) ; [x] art. 41 RCAR
        p. 1249 (image relue ; ar p. 3012 juste) ; [x] forfaits TNS 2021-2023 (relais 130) : le tableau citait les seules éditions ar ; éditions fr trouvées au BO 7358 du 5/12/2024 (traduction officielle, PDF natif, couche texte : 2-21-749, 750, 751, 970, 971, 1018, 1019, 1020, 2-22-139), clé bo-7358-2024 citée fr + ar à côté des éditions ar ; décret 2-22-190 (chauffeurs titulaires de la carte de conducteur professionnel autres que de taxi : 1 / 1,3) absent du tableau, ajouté (BO ar 7080 p. 2375, image ; fr 7358 p. 2928 ; clé bo-7080-2022-ar) ; à rapprocher de la loi 84-11 (santé, « décret du taux non repéré ») ; [x] éditions fr des autres décrets (relais 131, catalogue gazette.sqlite, plein texte) : traductions officielles aux BO fr 7336 (19/9/2024 : 2-19-769, 2-20-658), 7344 (17/10/2024 : 2-21-528, 2-22-910), 7350 (7/11/2024 : 2-19-719, 2-19-1023/1024, 2-20-659, 2-20-803, 2-21-368, 2-21-369, 2-21-290, 529, 530) et 7376 (6/2/2025 : 2-22-208, 337, 338, 858-861, 911, 2-23-562), citées fr + ar ; le guide omettait les décrets de 2019 (sages-femmes et kinésithérapeutes 1,75/2,75 ; adouls 1,9 ; BO ar 6823 p. 10033-10034, image) — « premiers décrets du 18/9/2020 » était faux — et ceux de 2021 (architectes 3/5,5/4, BO ar 6985 p. 3331 ; copistes 1,2/1,6 et traducteurs 1,75, BO ar 6991 p. 3744-3746, images), ajoutés ; divergence architectes : ancienneté depuis l'« autorisation » (fr) / « الشهادة » (ar) ; [ ] 2-21-752 (notaires) : aucune édition fr au corpus fr 2024-2026 ; [x] revalorisations CNSS (relais 131, CLOS) : LegiMaroc plein texte fr + ar (« augmentation des pensions », « الزيادة في المعاشات التي يصرفها الصندوق الوطني للضمان الاجتماعي », « معاشات الزمانة والشيخوخة ») et catalogue fr : seuls 2-78-624, 2-91-717, 2-07-235, 2-22-910 (+ minimums 2-96-318, 2-01-2847, 2-08-360, 2-11-342, 2-25-265), tous déjà au guide ; [x] lien 2-22-190 ↔ loi 84-11 (relais 131) : la loi 98-15 (art. 36-37, BO ar 6586 p. 3965 / fr 6662 p. 684, images) abroge la loi 84-11 à son entrée en vigueur par catégorie ; les décrets 2-21-1018 et 2-22-190 ne visent pas la 84-11 (BO fr 7358, couche texte) ; versé au volume cotisations fr + ar (le décret du taux de la 84-11 reste non repéré).
    [x] TVA/TIC (relais 121) : dispositifs tva, tic-boissons, tic-sucre, tic-tabacs, tic-carburants (marquage) ; étapes lues
        sur l'image (BO 5487 bis, 6736 bis, 6838 bis, 6944 bis, 7049 bis, 7154 bis, 7259 bis, 7465 bis, 7568 bis ar) ;
        fiscalité 37/37, niveau 3. [x] titres ar des LF lus sur l'image (relais 124 ; ar au n° ordinaire pour 2007 — 5487 — et 2024 — 7259 ;
        note /tmp/titres-ar/note.md ; 7568 bis ar absent de official-gazettes/pdf/ar/2026, seulement sous national-sources) ; [x] articles ar
        (traductions.ar.article) des 36 entrées LF et CNSS et entrées « texte du BO en arabe » des LF (relais 125 : pages ar lues sur l'image,
        chiffres concordants 2019-2026 ; clé bo-5487-2007-ar ; 8 clés ar au registre ; note /tmp/lf-ar/note.md) ; lettres des tableaux du
        dahir 1-77-340 à la forme du BO ar dans les champs ar (A = « أ », C = « ت », G = « ط », L = « ض » ; « الفصل » pour ses articles) ;
        [ ] reste : LF 2020 tableau H (liquides ; non cité au guide, facultatif) ; [x] BO fr 7568 bis (LF 2027, traduction officielle) versé au
        corpus (sources-morocco#17) et cité à côté de l'ar dans les deux chapitres et 6 dispositifs (clé bo-7568bis-2026-fr ; relais 125 ;
        note /tmp/lf27fr/note.md) : 36 citations concordantes ; « 2 - » doublé de l'art. 5-II = coquille de l'ar (le fr n'a que 1 et 2) ;
        enregistrement cité à la mauvaise page ar (9555-9556 → 9548) corrigé ; 99-B-1° « matériels et engins de pêche » ; « abattement » ;
        [x] art. 56-1 appliqué aux fuel oils au 1/10/2027 : lu aux deux éditions (fr p. 2009 ; ar p. 9540, point 2, image), repris à l'étape lf-2027-fuel-oils de tic-carburants et au chapitre fr + ar (relais 126) ; [x] LF 2027 TVA
        (art. 7 : 91-I-A-6°, 92-I-57°, 99-B-1°, étape lf-2027-listes de tva.yml, BO ar 7568 bis p. 9546-9547 lus sur l'image, relais 125 ;
        subdivisions du code à la forme du BO ar dans le chapitre ar : ألف، باء، جيم، زاي) ; [x] LF 2008-2023 (listes par taux) (relais 130, #300 : 12 étapes lf-AAAA-listes de tva.yml + liste datée au § sec-fiscalite-tva-taux fr + ar ; art. 99 lu sur l'image aux deux éditions ; LF 2011, 2012, 2018, 2019 sans art. 99 (couche texte/OCR fr) ; note /tmp/tvalf/note.md et /tmp/tvalf/ar/note-ar.md) ; [x] en-têtes fr des articles de LF lus sur l'image (relais 131) : « A compter du 1er janvier » en 2008 (5591 bis p. 1749), 2009 (5695 bis p. 1693), 2010 (5800 bis p. 1740), 2015 (6320 bis p. 4861), 2016 (6423 bis p. 4830) ; sans date en 2013 (6113 bis p. 3023), 2014 (6217 bis p. 2898), 2017 (6577 bis p. 680) ; versés aux entrées fr de tva.yml ; [x] clauses « dates d'effet » ar (relais 132) : 2013 en-tête art. 9-I sans date (BO ar 6113 p. 6693), art. 9-IV p. 6708-6709 (20 points) ; 2014 en-tête art. 4-I sans date (6217 bis p. 8062), art. 4-IV p. 8078 (10 points) ; 2017 en-tête art. 6-I sans date (6577 p. 3463), art. 6-V p. 3497-3499 (28 points) ; aucun point ne vise l'art. 99, images ; 2010 sans objet (en-tête daté « ابتداء من فاتح يناير 2010 », p. 6101) ; date retenue sans clause : 1/1 pour 2013 et 2014, date du BO (12/6/2017) pour 2017 ; [x] art. 91-I-C-7° et 8° ar (LF 2021) lus (BO ar 6944 bis p. 8374, image : « السخانات الشمسية », nature ar corrigée) ; 92-I-54° (LF 2022) non cité au guide, sans objet ; [x] LF 2018 et 2019 ar (relais 131) : 99 absent des listes de l'art. 8-I (BO ar 6633 p. 7343) et de l'art. 7-I (BO ar 6736 bis p. 9617), images ; art. 121 (TVA à l'importation, taux réduits) non suivi : facultatif (relais 132) — liste propre à l'importation, non un miroir de l'art. 99 (LF 2013 : 7 % sur maïs, orge, tourteaux, BO fr 6113 bis / ar 6113 p. 6699) ; le suivre = ouvrir un dispositif « TVA à l'importation », à faire seulement sur demande ; [x] LF 2022 boissons (relais 129 : art. 5-I, BO fr 7049 bis p. 2616, couche texte : « tableaux A, C, F, G, H, I, J et K », A, C et F réduits à des points de suite, seul G récrit → aucune quotité de boissons changée en 2022, conforme au dispositif) ; [x] cigarettes 2019-2022 (relais 125 : étapes lf-2019 — 462 DH / 25 % / 630, LF 2019 art. 5-I, BO 6736 bis fr p. 1967 /
        ar p. 9616, inchangé par les LF 2020 et 2021 — et lf-2022-2022 — 100 DH / 67 % / 710,2 au 1/1/2022, LF 2022 art. 5-I, BO 7049 bis fr p. 2616 /
        ar p. 10495 ; le « 58 % » de la LF 2021 art. 5-II est un plancher de recettes, pas une quotité ; note /tmp/tabacs/note.md) ;
        [x] cigarettes 2013-2018 (relais 126) : LF 2013 (BO fr 6113 bis p. 3021 / ar 6113 p. 6692, image : I-A tabac brun 217/25 %/265,
        I-B autres 214/50 %/500, calendrier I-B 2014 332/40 %/533 et 2015 462/25 %/567) ; LF 2017 (BO fr 6577 bis p. 679 / ar 6577 p. 3463,
        image : I-A 315/25 %/386 au 12/6/2017, date du BO faute de date d'effet ; 2018 388/476 ; 2019 prévu 462/567, remplacé par la ligne
        unique de la LF 2019 à 630) ; LF 2014-2016 et 2018 sans changement de la ligne I (texte OCR) ; [x] LF 2012 (relais 127 : BO fr 6048
        p. 1992 / ar 6048 p. 3157, images : cigarettes 61 % ad valorem seul, cigares 35 %, autres 65 % ; art. 14 du dahir abrogé ;
        effet au BO, 17/5/2012 ; étape lf-2012 + chapitre) ; LF 2011 (BO 5904 bis) : tableau C seul ; LF 2010 (BO 5800 bis p. 1739-1740,
        image) : art. 9 A et C seuls, plus marques fiscales des tabacs (art. 10-15) au 1/1/2011 ; [x] cigarettes avant le
        17/5/2012 (relais 128, #295 : LF 2003 art. 4-I crée le tableau G, 52 %, BO fr 5069 bis p. 6 / ar p. 6-7 ; décret 2-03-138,
        59,4 % HT, BO fr 5096 p. 268 / ar 5095 p. 1055, effet 31/3/2003 ; LF 2004 art. 5 cigares 15 %, autres 59,4 %, BO 5174 p. 6 ;
        LF 2008 art. 5 bis cigares 25 %, BO fr 5591 bis p. 1748 / ar 5591 p. 4608 ; LF 2005-2007, 2009-2011 sans tableau G ; aucun
        décret tabacs ratifié par les LF 2005-2013. ATTENTION : les BO fr 5487 bis, 5591 bis, 5695 bis ont une couche texte chiffrée
        (décalage de 29 : chr(ord(c)+29)) ; un grep direct n'y trouve rien) ; [ ] avant 2003 : redevance de 65 % du chiffre d'affaires
        de la Régie des tabacs (rapport BAM 2003, BO 5292 bis p. 234 ; texte primaire à trouver ; relais 129 : LegiMaroc plein texte « redevance Régie des tabacs » ne renvoie qu'aux états budgétaires des LF 1926-2005, texte primaire non trouvé) ; [x] contenu de
        l'art. 14 abrogé (relais 128 : rédaction de 1977 = complément de taxe sur la transformation des vins ordinaires, BO fr
        3389 bis, PDF p. 11, OCR ; la LF 2010 récrit les art. 10-12 et 15 (marques fiscales) et abroge 13 et 54 bis sans toucher
        14, BO 5800 bis p. 1740 ; reste à voir si l'art. 14 a été récrit entre 1977 et 2012 ; puis préciser dans la nature de
        lf-2012 de tic-tabacs que cette abrogation ne vise pas les tabacs ; FAIT relais 129, nature fr + ar) ; [x] affectation de 1,6 % au Fonds d'appui à la cohésion sociale : LF 2012 art. 18-II, BO fr 6048 p. 2001 / ar p. 3167-3168, images ; versée au chapitre fiscalité fr + ar, à la nature de lf-2012 et citée au volume prestations (relais 129) ; [x] sort de l'affectation : LF 2013 art. 25, 4,5 % du produit du tableau G (BO fr 6113 bis p. 3040 / ar 6113 p. 6715) ; LF 2016 art. 25, 5,4 % (fr 6423 bis p. 4858 / ar 6423 p. 10116), images, versés au chapitre ; LF 2022 art. 13 rappelle encore 5,4 % (texte, non versé) ; [x] LF 2025-2027 contrôlées au texte (relais 129) : LF 2025 art. 16 bis et LF 2027 art. 15 bis ne font que compléter le crédit (jeux de hasard ; prélèvement libératoire de 5 %), LF 2026 ne touche pas l'art. 18 : 5,4 % inchangé, non versé faute de lecture ar) ; [x] plancher de recettes (LF 2013 art. 5-III 53,6 %, p. 3022 / ar 6692 ;
        LF 2019 art. 5-II 58 %, p. 1968 / ar 9617 ; LF 2021 art. 5-II, p. 2045 / ar 8370 ; abrogé LF 2022 art. 5-II, p. 2617 / ar 10496 ; images)
        versé au chapitre fr + ar (relais 126) ; [x] décret 2-96-629
        (relais 123 : BO fr 4400 p. 443 / ar p. 1450 ; gasoil seul 242,2 DH/hl, pas de date d'effet ; versé fr + ar) ; [x] dahir
        1-77-340 d'origine (BO 3389 bis fr p. 1229 / ar p. 2986 : gasoil 16,40, supercarburant 47,00 DH/hl ; le « une seule
        modification » du Conseil ne tient pas, dit au chapitre) ; [x] 1991 et 1995 VERSÉS (PR #312, relais 134, images) : arrêté 268-91 (BO fr 4086 p. 93-94, effet 26/2/1991 : gasoil 64,05, super 130,38,
        autres 126,70 ; BO ar 4086 p. 269 : arrêté SANS tableau, renvoi à l'édition de traduction officielle) ; LF 1995 art. 10-II (BO fr 4287 bis
        p. 697-698 / ar p. 2259 : 222,20 / 376,40 / 357,20 au 1/1/1995) ; le 376,4 vient de la LF 1995. Continuité 1991-1996 établie par les
        articles d'homologation des LF (OCR, ~/rendus-brouillons/tic7796/ocr-lf) : LF 1992 (BO 4131 art. 2-II : 268-91 seul), LF 1993 (4183 bis : 1263/1264-92, A et F),
        LF 1994 (4243 bis : 827-93, huiles brutes), LF 1996 transitoire (4339 bis : 2-95-140, A et F) ; LF 1996-97 (4391 bis p. 341-342, image) :
        tableau C au 1/7/1996, gasoil et essences laissés « … » (inchangés), fuel oils 105,38/38,67/84,03, charbons 17,94 ; gaz « autres » 402 au
        1/7/1997. LF 1991 (4079) n'homologue que 1014-90 (huiles brutes) ; LF 1988 (3923 p. 4, image) : tableau C, huiles brutes 75,00 seules ;
        LF 1980 (3504 bis) : 1269-78, 777-79 ; LF 1982 (3609 bis) : 1019-80, 933-81, 1214/1215/1216-81. Pistes BO 3566 et 3973 : FAUSSES (rapports
        BAM). [ ] Reste 1977 → 1989 (gasoil 16,40 → 64,05 ; super 47,00 → 130,38) : ni dans les LF 1979-1991 lues EN ENTIER par OCR
        (3452 bis, 3478 bis, 3504 bis, 3557, 3609 bis, 3661 bis, 3691 bis, 3715, 3730 bis, 3766, 3818, 3870 bis, 3923, 3975, 4027, 4053, 4079 ;
        relais 134) ni dans les arrêtés TIC titrés (LegiMaroc) → autre véhicule (décret-loi, LF rectificatives 1980-1984 : 3512 bis, 3523 bis,
        3646 bis, 3664/3678/3680/3702 bis, 3746/3752 bis : lues par OCR au relais 135, ce NE sont PAS des LF rectificatives — constitution, chambre constitutionnelle, session parlementaire, etc. ; rien sur la TIC). Relais 135 : arrêtés TIC homologués lus (OCR + image) : 1269-78 (BO 3453 : tableaux A et F), 1019-80 (BO 3551 p. 823 : bières, A-II), 1214-81 / 1215-81 / 1216-81 (BO 3603 : A-II, A-I, D et E) ; 933-81 (alcools, ouvrages d'or) ; rectificatif BO 3483 p. 481 au tableau C d'origine : gaz liquéfié 4,60 / autres 2,00 seulement ; LegiMaroc (titres « modifiant la quotité », « 1-77-340 », 1978-1991) : aucun autre texte sur le tableau C avant 1014-90. [x] CLOS : voies accessibles épuisées ; le passage 1977 → 1991 reste non documenté (le chapitre le dit). [x] LF 1989 art. 43 lu sur l'image et versé fr + ar (relais 135) :
        Fonds spécial pour l'entretien routier au 1/1/1989, prélèvement sur les quotités du tableau C (18 DH/hl supercarburant et ordinaire, 10 DH/hl gasoil) ;
        BO fr 3975 p. 17 / ar 3974 p. 1267-1268 (« الصندوق الخاص بتعهد الطرق ») ; clés bo-3975-1989, bo-3974-1988-ar. [ ] Facultatif : recettes « taxe sur les produits pétroliers » 569 MDH (LF 1981) → 2 460 MDH (LF 1991) ; sort ultérieur du prélèvement. Faible enjeu.
        Autres restes : éditions ar de 1977 ; divergence fr 3,65 / ar 3,55 (huiles brutes « autres ») ; date d'effet du CGI 2007 (dispositions transitoires) ; chapitre :
        [x] LF 2026 art. 5 à la p. 3830 seule (corrigé, relais 124) ; LF 2027 carburéacteur/propane/butane non dits au BO ar.
    [ ] Source_checks : SSA SSPTW (403 / Wayback 429) non capturé ; un relecteur par chapitre reste à trouver (relations).
    [ ] Reports MOD-19 (réseau) : rapport Tayssir historique ; AF CNSS versées 2014 ; RAMED 2014 (CST PLF 2016, Wayback 429) ;
    loi de règlement 2014.
    worktrees retirés. [x] Pt 8 : benjello/ceq-maroc#20 (tableaux CEQ 2014, docs/tableaux-ceq-2014.md) « À relire », CI verte,
    assignée, NE PAS fusionner (Q339 a) ; questions Q422-Q426 (publiées) ; disponible = DAM, note HCP ENCDM 2014 reproduite
    (pauvreté 4,78/4,8 %, Gini 0,3955/39,5 %) ; source versée sources-morocco#15 (hcp.ma/file/229769). Worktree
    /tmp/ceq-maroc-tableaux à retirer après fusion. Suite possible : contributions marginales, dominance, scénario 2024 (lot 7).
    [x] Notes demandées par l'auteur (31/12) : benjello/ceq-maroc#21 (FUSIONNÉE) (docs/note-damp-revenu-disponible.md : DAM, loyer imputé 13,7 %,
    convention CEQ ; docs/etudes-anterieures-comparaison.md : DEPF-ONDH-AFD 2020 sur panel ONDH 2017, ERF 2023) « À relire », CI verte ;
    Q427 (loyer imputé hors base des salaires ?) et Q428 (AMO : prestations en nature ?) publiées ; sources-morocco#16 (AFD PR193, ERF)
    fusionnée. Worktree /tmp/ceq-maroc-notes à retirer après fusion. Pistes si l'auteur les retient : TIC, effets indirects (MCS),
    transferts scolaires ; dépenses AMO 2014 (Q428 a) : faites, #22. Document BM « capacités » non retrouvé.
[ ] (relais 117 bis, 30/12 nuit) MOD-19, trois PR ceq-maroc « À relire », CI verte, assignées, NE PAS fusionner (Q339 a) :
    #17 étape 3 transferts (Q405 a tranchée : calage Tayssir sur 490 MDH) ; #18 étape 4 en nature (crédits LF 2014, BO 6217 bis
    tableau B p. 2951 / C p. 2954 lus sur l'image ; questions Q408-Q411) ; #19 vieillissement 2014 → 2022 → 2024 (ENNVM EV 1 / Inég 2,
    IPC ; Gini 0,404 pour 0,405 publié ; questions Q413-Q416). Worktrees à retirer après fusion : /tmp/ceq-maroc-transferts,
    /tmp/ceq-maroc-nature, /tmp/ceq-maroc-vieillir, /tmp/ceq-maroc-recoup (#15). Accord roadmap : arrêt ici ; tableaux CEQ (pt 8) après
    les relectures de #15-#19.
    [ ] Reports : loi de règlement 2014 (Q408 c) ; dépense et bénéficiaires RAMED 2014 (rapport CST PLF 2016, Wayback
        web/20240619224259 …/Publication/db/2016/cst_fr.pdf : 429 le 30/12) ; effectifs scolaires MEN 2013-14 ; population par milieu
        2022/2024 (Q416 b) ; rapport historique Tayssir (MEF, site muet).
[ ] (relais 117, 30/12 nuit) MOD-19 repris à la demande de roadmap (tableau-nav) : benjello/ceq-maroc#17 OUVERTE (étape 3, transferts
    directs 2014 : Tayssir calé sur 490 MDH 2013-14, AF CNSS au barème openfisca 0.27.0 ; doc docs/transferts-2014-sources.md),
    CI verte, assignée, « À relire », NE PAS fusionner (Q339 a) ; worktree /tmp/ceq-maroc-transferts à retirer après fusion.
    #15 : « À relire » en 3 puces + assignée (recoup.py relancé : chiffres identiques) ; #16 : même format. Worktree /tmp/ceq-maroc-recoup
    (branche de #15) à retirer après fusion. Source : étude d'impact social Tayssir (MENPS/MEF 2024, Banque mondiale) versée au corpus
    (sources-morocco#14). Recette sources : `ppg-capture --corpus-root <worktree>/corpus --from-local …` écrit la provenance DANS le
    worktree (l'arbre principal reste propre) ; PDF copié dans l'arbre principal après fusion (corpus/** ignoré par git).
    [ ] Reports étape 3 : écart Tayssir (≈ 500 000 élèves imputés au barème × 10 mois contre 825 000 prévus ; 594 DH/élève/an) —
        choix de l'auteur ; rapport historique Tayssir du MEF (finances.gov.ma/Publication/db/2025/TAYSSIRrapport-cloture-programme.pdf,
        site muet, pas de capture) ; AF versées par la CNSS en 2014 (rapport annuel CNSS 2014) ; barème des AF du secteur public en 2014 ;
        transferts en nature (RAMED, éducation) puis sorties CEQ (lots 5-6 du plan) ; calage et vieillissement (lot 7).
    Contrôle 21 h : #252 toujours bloquée (prestations.contributives.* en 404 ; PyPI 0.27.0) ; réseau fermé (tax.gov.ma 403, finances.gov.ma muet).
[ ] (relais 116, 30/12 soir) Fusionnés : #260 (TIC malt/énergisantes), #261 (marquage carburants, art. 42 bis), #262 (LF 2027 : alcools ad valorem + minimum,
    post-mix ; LF 2025 ar clé bo-7362-2024-ar), #263 (dépenses fiscales 2011-2015, rapports PLF 2015/2016) ; sources-morocco #11, #12.
    Relations 30/12 19 h 30 : runners de l'org openfisca bloqués (pas l'hébergeur) ; ne rien relancer.
    Puis #265 (CGI 2009, 2013, 2020 consultés pour le tableau IS ; sources-morocco #13). Wayback : id_ et « available » rouverts, CDX 429.
[x] (relais 133, 1/01) #252 FUSIONNÉE (MOD-09) : openfisca-morocco 0.28.0 publiée (= main d1fda08) ; version_minimale 0.28.0 ; ppg-agreement
    avant = après (valeur 36/59, date 38/47, texte 33/33) ; ceq-maroc#24 fusionnée (renommage seul, valeurs 2014 identiques, 48 tests).
    [x] parameters.ma.tax-benefit.org en 0.28.0 depuis le 1/01 ~9 h 25 (deploy#192, label_ar retirés à la construction, MR !7 en attente) :
    21 chemins × fr/ar → 200 (contrôlé 1/01). core#508 : #308 fusionnée (ppg-core 70c61aa, fetch-depth: 0 ; golden sans « modifié depuis »).
    (historique) PR #252 (BROUILLON) : chemins OUT-03 appliqués au guide (dispositifs, tables, instantané, arbre, cliquet ; tableaux identiques).
    NE PAS fusionner avant que parameters.ma.tax-benefit.org serve les nouveaux chemins (404 le 30/12) : l'explorateur suit la version
    publiée ; OUT-03 est sur main (d1fda08) mais la version reste 0.27.0 ; les publications sont faites par le mainteneur. D'ici là, le job
    programmé `ppg-tables --check` (modèle @main) peut signaler une dérive : attendue, c'est #252.
    Validate YAML relancé le 30/12 17 h 22 UTC : job resté « queued » sans runner (pas un échec) ; à relire.
    Relations (30/12 19 h 30) : toute l'org GitHub openfisca sans runner depuis ~17 h 50 UTC (pas l'hébergeur) ; si encore bloqué le 31 au matin,
    roadmap/core voit avec un admin de l'org. Ne rien relancer.
[ ] (relais 115) Réponse à Riyad 2026-12-30-7 ENVOYÉE par l'auteur le 30/12 au soir (test d'index du 24/12 : ~/rendus-brouillons/index-bo-maroc/
    resume-test-2026-12-24.md ; clé GPG ; date de la prochaine version ; association). Attendus : fichiers git-crypt (à ranger HORS git),
    date de version (→ fusion de #252), réponse sur l'association.
[x] (relais 115) #281, #282 (OUT-03) et #283 (validate_yaml) FUSIONNÉES par le mainteneur le 30/12 vers 15 h (titres « [tier 3] »,
    coquille « openfisca-tunisia » dans les titres et le commit 8f51d28 : sans effet). Worktrees /tmp/ofma-out03-* et
    /tmp/ofma-validate-yaml retirés. Validate YAML en échec sur main (curl 22, 14 h UTC) : relancé le 30/12 18 h 30.
OCR lot 1 (relais 113) : 30 documents OK à 14 h 05 (3 h 37) sous charge machine 10-17 : cadence à mesurer à la fin du lot.

[x] Q385 a (core, roadmap 30/12) : bandeau de vérification branché (ppg-core 463df977 ; core#464 compte l'index.qmd écrit à la main comme chapitre du volume) :
    verification.yml vide (version 1), `verification: true` et page au menu fr/ar, ppg-structure, ppg-verification --write (24 chapitres × langue, tous « premier jet »).
    [x] Titres du récapitulatif (relais 115) : colonne « Volume » = book.title du volume (core#476, ppg-core 053dc58 ; morocco #255) ; « Présentation » reste
        le titre du chapitre d'entrée. verification.html / verification_files/ retirés de git (versionnés par erreur dans #245) et ignorés.
        Rendu des pages de tête seules : `ppg-assemble … --volumes .`.
[x] Citations ar : le séparateur « ؛ » entre clés cassait les citations multiples (seule la dernière clé rendue, locateurs perdus) ; remplacé par « ; » dans les crochets (fiscalité #244 : 24 ; autres volumes : 35, même PR que Q385).
    Règle : dans une citation multiple ar, séparer les clés par « ; » ASCII ; « ؛ » reste permis entre locateurs d'une même clé.

[x] Registre, veille, série ACAPS, script, agent sources-maroc et data/maroc repris de mena (sources-morocco#8, #9 ;
    mena#33) ; le guide lit morocco (#232).
[x] Purge des anciens chemins gelés FAITE le 30/12 (Q367 a, accord de l'auteur) : provenance.csv comparés (mêmes URL ; le
    nouveau contient tout), ppg-where, rm -rf de mena/corpus/maroc, mena/data/maroc, morocco/corpus/jo, official-gazettes/morocco
    et /tmp/pgs-morocco-avant-pull ; official-gazettes/ vide retiré (rmdir) ; mena/index.db purgé (plus de dossier maroc) ;
    MANIFEST annoté (benjello/machine-config#9) ; .gitignore et exclude d'index retirés (sources-morocco#10). Les BO se lisent
    désormais sous corpus/official-gazettes/pdf/. Note : l'arbre principal de machine-config garde des annotations egypt non commitées.

FUSIONNÉ (30/12, relais 115) — ex-EN ATTENTE mainteneur (relais 104) : OUT-03 = openfisca/openfisca-morocco#281 (variables, git mv) et #282 (paramètres, 365/451 feuilles renommées, table docs/api/correspondance-parametres-out03.csv, invariance 0 écart), CI verte, relecture MasterSwords1 demandée, palier 3. Q357 b : paliers de fusion proposés au mainteneur (mail relations du 29/12) ; d'ici sa réponse, relecture demandée sur chaque PR et aucune fusion par nous. [ ] Après fusion : mettre à jour le guide avec la table — dispositifs/{aide-sociale-directe,allocations-familiales,amo,impot-revenu}.yml (chemin:), data/arbre-modele.yml, data/instantane-tables.yml, tables/prestations_sociales.yml, tables/af_cnss_*.liens.yml, site/fr/prestations_sociales/index.qmd, verrous tables*.lock.yml ; puis retirer /tmp/ofma-out03-*. [ ] label_ar des 12 nouveaux index.yaml (locuteur). #275 et #276 fusionnées (29-30/12) ; worktrees retirés.

NOTE (relais 104, roadmap 29/12, décision de l'auteur) : le dépôt de travail du modèle est openfisca/openfisca-morocco (org openfisca), plus MasterSwords1/openfisca-morocco ; les mentions MasterSwords1/… plus bas sont de l'historique daté. Fusion par nous : seulement ce qui ne change aucun calcul ni aucune référence (doc, CI, libellés, métadonnées), et seulement si le mainteneur l'a accepté — accord NON trouvé par écrit le 30/12 (commentaires GitHub de décembre, réponse à Q152) ; #275, #276 et toute PR de modélisation attendent le mainteneur. #280 (libellés ar) fusionnée par lui le 29/12.

NOTE (relais 95, relations 29/12) : le mainteneur d'openfisca-morocco a répondu (Q152 a, non rouverte le 30/12) : signaler les PR par une demande de relecture GitHub ; aucun rythme imposé ; référence pour indexer la législation : LegiMaroc (https://www.sgg.gov.ma/legimaroc/) — à appliquer aux `reference` des paramètres portés au modèle ; AGENTS.md du dépôt proposé, accord à l'auteur (relations le soumet).

FAIT (relais 109, 30/12, TXT-02 roadmap) : loi 15-01 (kafala) déjà au corpus Maroc (corpus/official-gazettes : BO ar 5031 p. 2362-2366, fr 5036 p. 914-918, relues sur l'image) ; entrée au registre mena (PR benjello/policy-guides-sources-mena#31 fusionnée) ; [fait] envoyé. Arbre ~/data/policy-guides-sources/mena à tirer.

CLOS (relais 109, 29/12) : éditions fr des lois 60-22 (dahir 1.23.41) et 21-24 (dahir 1.24.34) : LegiMaroc n'indexe que les éditions ar (BO 7204, 7328) ; aucune édition fr repérée, citations ar seules maintenues.

FAIT (relais 102, 29/12) : loi 54-23, art. 19 lu sur l'image (BO ar 7478 p. 865, PDF p. 83) : vigueur 12 mois après le 1er du mois suivant la publication (29/1/2026), soit 1/2/2027 (déduit) ; divergence 1.25.68 / 1.26.01 levée : 1.25.68 promulgue la loi 52.23 (traducteurs assermentés), voisine au sommaire ; la loi 54-23 relève du dahir 1.26.01 (guide, amo.yml et references.json déjà conformes). note-amo-pensions.md corrigée.

CLOS (relais 102) : loi 54-23, éléments non repris (majorations de retard 3 % puis 0,5 %/mois, prestations préventives art. 8 bis/ter, anciens résistants art. 2) : hors champ des repères (pas de barème ménage ; préventives renvoyées à un texte réglementaire) ; non versés.

CLOS (relais 101, 29/12) : éditions ar des arrêtés 1947-1955 de la Caisse d'aide sociale — inexistantes. Les dix BO ar de même numéro (1835, 1903, 1913, 1980, 2019, 2081, 2120, 2170, 2175, 2228) OCRisés page à page (tesseract ara, /tmp/bo-ocr) : sommaires limités aux dahirs, arrêtés viziriels et avis ; aucun arrêté résidentiel ni du secrétaire général, aucune mention de la caisse ni des allocations. Les citations fr seules suffisent ; règle notée dans sources-bo.md. LegiMaroc encore en 429 (Retry-After 900 s) à 14 h 30.

FAIT (relais 100, 29/12, PR #193) : dahir n° 1-61-068 du 16/6/1961 portant dissolution de la Caisse d'aide sociale lu au BO fr 2539 p. 871-872 et ar p. 1576 (images ; clés bo-2539-1961, bo-2539-1961-ar) : dissolution « à compter du 31 mars 1961 », actif et passif dévolus à la CNSS, contrôle de deux ans, vigueur 1/4/1961 ; versé fr + ar (titre « 1959-1961 ») ; phrases périmées corrigées (« décret non lu »). [x] Arrêtés d'application de 1958 du 2-57-1386 : cherchés par LegiMaroc, ce sont ceux du 22/5 et du 9/7/1958 (BO 2390) et du 2/7/1959 (BO 2452), déjà cités : CLOS. [ ] Régimes AF tangérois et espagnol avant 1960 : rien au BO chérifien (LegiMaroc, « allocations familiales Tanger », « subsidio familiar ») sauf l'arrêté du 28/11/1958 (BO 2407 p. 2019) étendant aux agents non titulaires de l'ex-administration de Tanger et de l'ancienne zone espagnole le sursalaire familial des journaliers de l'État (fonction publique, non versé) ; les textes propres relèvent du Boletín Oficial de la Zona et du Bulletin de Tanger, hors SGG : piste longue. [x] Édition ar de l'arrêté du 15/1/1960 : BO ar 2471 du 4/3/1960 p. 778 (clé bo-2471-1960-ar ; la cotisation y est « واجب الانخراط »), citée fr + ar. [x] Cotisation du 1/7/1956 au 31/8/1957 : aucun texte aux sommaires de LegiMaroc (titres « caisse d'aide sociale » 1955-1957 : arrêtés du 2/2 et du 29/6/1955, décret 2-57-1307 seulement) : le « non trouvé » du guide tient ; le plein texte est trop bruité pour conclure davantage. [x] (CLOS relais 101 : inexistantes, voir CLOS en tête) Éditions ar des arrêtés 1947-1955 : les sommaires ar antérieurs à 1957 ne sont pas indexés par titre dans LegiMaroc (« الاعانة الاجتماعية », « المنح العائلية » : rien) ; à chercher page à page (pages --bo N --lang ar), sans boucle serrée. LegiMaroc limite le débit : un balayage de ~15 BO par --bo a déclenché HTTP 429 (Retry-After 900 s) ; `scripts/legimaroc.py` réessaie (15 s, 60 s) puis s'arrête en donnant le délai ; `pages --max` semble plafonné à 10 BO par l'API (à vérifier). [x] Assiette : arrêté du 14/11/1949 (BO 1937 p. 1515, image) VERSÉ fr + ar relais 103 (clé bo-1937-1949 : valeurs de l'arrêté SMIG du 16/7/1949, barème des ouvreuses de cinéma, abroge l'arrêté du 20/1/1948). [x] Ses modificatifs : VERSÉS fr + ar relais 104 (13/5/1952, BO 2067 p. 815 ; 25/1/1960, BO 2474 p. 696, ar BO 2493 p. 2366, arrêté 60.219 ; 30/3/1960, BO 2476 p. 759, vigueur avancée au 1/4/1960) ; divergence fr 4,33 / ar 4,83 (C, 2e zone) signalée au texte.

FAIT (relais 99, 29/12, LegiMaroc) : `scripts/legimaroc.py` (#190) ; décret 2-57-1386 (Caisse d'aide sociale) repéré par LegiMaroc et lu au BO ar 2365 du 21/2/1958 p. 426-430 (image ; clé bo-2365-1958-ar), versé fr + ar au § af-mise-en-place (affiliation, conditions, enfant unique, âges, allocation de couches, cotisation minimale 1 000 F, abrogation de l'arrêté du 15/7/1947). Édition fr : BO fr 2361 (24/1/1958), 404 sur sgg.gov.ma, Wayback hors service le 29/12. [ ] Clause « enfant unique » (art. 11) : cumul ou alternative, à trancher sur l'édition fr ou par un locuteur (relecture-ar.md) ; [x] (CLOS relais 100 : déjà cités, BO 2390 et 2452) arrêtés d'application de 1958 (montants, taux, plafond ; art. 9, 17, 18) à chercher par LegiMaroc. Suite (même PR) : extension à Tanger et à l'ancienne zone espagnole au 1/1/1960 (décret 2-59-2034, BO fr 2465 p. 177 / ar p. 273 ; arrêté du 15/1/1960, BO fr 2467 p. 292 : 9 %, plafond 50 000 F) versée fr + ar (clé bo-2467-1960) ; dahir 1-59-330 (secret professionnel opposé aux délégués de la caisse, BO fr 2463 p. 57) non versé ; arrêtés des 25/1 et 30/3/1960 (pourboires des ouvreuses, BO 2474 p. 696, 2476 p. 759) non versés (détail). [x] (FAIT relais 100 : BO ar 2471 p. 778) Édition ar de l'arrêté du 15/1/1960 non lue ; régimes AF tangérois et espagnol antérieurs à 1960 non cherchés. Parité : le contrôle « traduction » (blocking = new) compare les messages ; toute citation ajoutée sur une clé déjà divergente (fr `x` / ar `x-ar`) compte comme nouvelle ; résorbé ici pour le BO 2465 (les deux éditions citées dans les deux langues). [x] Signalé à core (#431, 29/12) : traiter `x-ar` comme édition de `x` dans le contrôle de parité (≈ 40 divergences héritées du volume prestations sont de ce type).

FAIT (relais 98, 29/12) : json-model 5.2.0 publiée (npm, MR !17) → LexImpact legislation-parameters-explorer!7 (labels-ar) monté à ^5.2.0 (lock viewer + éditeur), pipeline vert, sorti du brouillon (fusion LexImpact) ; openfisca/openfisca-morocco#280 remplace le brouillon #172 (fermé) : label_ar sur 584 nœuds, CSV 580 libellés (15 valide, 565 provisoire, dont 230 traduits le 29/12 par sous-agent), CI verte, relecture demandée à MasterSwords1 ; worktree /tmp/ofma-labels-ar à retirer après fusion. [ ] Relecture ar des libellés (issue #173, Q224 : humain) ; usage الدرجة / الصنف à unifier ; معاش / راتب الزمانة à aligner.

[x] (roadmap, audit 42001, 29/12 ; FAIT : #188 fusionnée, [fait] envoyé) Page À propos fr + ar : remplacer le lien github.com/…/core/…/politique-ia.md (404 pour le public) par https://public-policy-guides.github.io/ai-policy.fr.html (fr et ar) DÈS que le portail l'a publiée (404 à 12 h 30) ; une PR puis [fait] à roadmap. Bandeaux de vérification : aucun dans ce guide (ni _gen/verification.json ni filtre), montée ppg-core / ppg-verification --write sans objet.

FAIT (relais 98, 29/12, accord de l'auteur 12 h 35 relayé par roadmap) : gazette-ar-2026-12-29-arabic2.sqlite et gazette-ar-2026-12-29-sans-repli.sqlite supprimés (713 Mo) ; gazette-ar.sqlite intact (check --strict OK) ; [fait] envoyé à roadmap.

FAIT (relais 98, 29/12, LegiMaroc joignable) : LegiMaroc (https://www.sgg.gov.ma/legimaroc/) est un moteur plein texte des sommaires et pages du BO (fr 1912-2026, ar 1913-2026) ; API JSON (`api/session` → jeton, en-tête X-BO-Session ; `api/liste?q=`, `api/fulltext?q=&lang=&bo=`, User-Agent et Referer requis) ; script /tmp/lm.sh. Les `reference` des PR openfisca-morocco #275/#276 pointent déjà vers les PDF sgg.gov.ma qu'il indexe. Trouvailles : (a) édition fr du 2-07-235 (BO fr 5548 p. 985, lue sur l'image) ajoutée à #275 (commit 479f35a ; un push parti par erreur sur la branche de l'org openfisca a été aussitôt supprimé) ; (b) erratum BO ar 5271 p. 4024 à la loi 17-02 : seulement « art. 58 (3e alinéa) » → « 2e alinéa » à l'art. 1, sans effet sur les art. 60-61 de #275 ; édition fr de la loi 17-02 (BO fr 5266 p. 2057-2058) relue : art. 60 « pour l'ensemble des orphelins », art. 3 abrogeant l'art. 61, conforme à #275 ; (c) loi 05-89 en ar : BO ar 4026 p. 1775 (et non « absente »), lue et versée fr + ar (clé bo-4026-1989-ar ; report de la mise à la retraite faute d'années de service, art. 2 al. 2, ajouté aux deux langues ; termes forgés retirés, relecture-ar.md) ; (d) éditions fr 2013 (91-12, 2-13-437, 2-12-359) : CLOS, aucune (absentes de LegiMaroc ; BO fr 2013 impairs = 404). [x] Outil LegiMaroc : FAIT (relais 99) en script du pays, `scripts/legimaroc.py` (texte <n°> → éditions fr/ar, BO, date, URL ; pages <mots>), et non à core : source propre au Maroc (core-et-surcharges.md, « script propre à une source ou à un pays »).

FAIT (relais 97, roadmap G3 / core) : ppg-core monté sur 1e7a66d et `[traduction] blocking = "new"` (#182, CI verte) ; essai #183 (ancre cassée dans site/ar/retraites) en échec sur « traduction » seul (2 nouvelles sur 78), fermé ; comptes rendus à roadmap et core. Adaptateur public-policy-labs/morocco#5 (package-data reviewed.yml) relu (roue construite, fichier présent) — déjà fusionné par deploy. [ ] Relecture des libellés arabes des paramètres (#173) débloquée par openfisca-json-model!17 ; attendre la version npm (tiers).

FAIT (relais 97, GUI-22, PR retraites/rcar-assurance-volontaire) : décret 2-12-359 trouvé au BO ar 6126 p. 1721 (sommaire de quatre pages, 4e p. 1648, rubrique « نظام موظفي الإدارات العامة » ; lu sur l'image) : remplace les art. 7 (validation des services antérieurs) et 20 du 2-77-551 ; délai de demande d'assurance volontaire 3 mois (1977, BO fr 3389 bis p. 1253 / ar p. 3018, image) → 12 mois (2013) → 60 mois (2-20-935, BO ar 7014 p. 6284, image) ; le « 60 mois » attribué au 2-12-359 dans note-rcar-modificatifs.md venait du consolidé BDJ (corrigé) ; versé fr + ar au § RCAR (TODO retiré), clé bo-6126-2013-ar, golden recapturé (2 pages). [ ] openfisca-morocco 0.27.0 reste la dernière version PyPI malgré #266-#277 fusionnées : publication = mainteneur ; après publication, recapturer data/instantanes.yml et ppg-agreement --write-lock (worktrees /tmp/wt-lf-2027, /tmp/wt-af-cotis-1961, /tmp/wt-amo-pensions déjà retirés).

FAIT (relais 96, lisibilité, PR lisibilite/c6-scissions) : C6 ×6 levés (plan de l'architecte, /tmp/plan-c6.md) : AF de la CNSS en cinq ## (nouvelle ancre sec-prestations-sociales-af-regime-1959 ; sec-prestations-sociales-af-vue retirée, sans renvoi), barème IR en trois ## (sec-fiscalite-ir-salaires, ir-2027 promue), administration de la CNSS en trois ## (sec-caisses-cnss-2004, -2025), fr + ar ; titres et annonces ar forgés dans relecture-ar.md ; cliquet : il ne reste que C1 ×10 (core, faux positifs). Correctif : « loi n° 91-12 » (et non 12-91, RCAR 2013 ; BO ar 6156 : القانون رقم 91.12), fr et notes ; signalé par openfisca-morocco #276 (pension minimale RCAR, relecture demandée ; palier 1 200 DH daté du 1/9/2016, édition ar 6495 bis du 30/8/2016). ppg-core monté (core #415 : l'arabe sain n'est plus classé « charabia » ; corpus ar : 1 195 BO « non décodables » à requalifier par `ppg-corpus index --requalify`).

FAIT (relais 96, roadmap 29/12) : (1) Q280 a pris en compte : mode 1 (fr + ar dans le même commit, sans ppg-translate) pour toute modification ; mode 2 seulement pour un rattrapage déclaré. (2) Q308 a : page « À propos » fr + ar (#175, gabarit du socle, section remerciements retirée tant que la liste est vide ; golden complété ; prose ar forgée dans relecture-ar.md) ; trailer Assisted-by appliqué. (4) openfisca-morocco : #250/#251/#266/#267/#268 toutes fusionnées ; minimum_mensuel CNSS déjà corrigé en amont (500/600/1 000 aux bonnes dates, 2-25-265) ; PR #275 (revalorisation 4 % au 1/1/2006, 2-07-235 ; orphelins par catégorie et fin du plafond art. 61 au 8/11/2004, loi 17-02) : CI verte (suite complète), relecture demandée à MasterSwords1 le 29/12 ; cas mixte : lecture littérale (50 % pour l'ensemble des orphelins dès qu'il y a un orphelin de père et de mère, sinon 25 %), pratique CNSS non confirmée ; worktree /tmp/ofma-cnss-2006 à retirer après fusion ; plafond d'anticipation RCAR 24 % conforme (60 mois × 0,4 %, 2-92-926 cité). [x] Minimum RCAR : PR openfisca-morocco #276 (relais 96 ; CI verte, relecture demandée ; worktree /tmp/ofma-rcar-minimum à retirer après fusion). [ ] MOD-20 restes : CMR (non modélisée, gros chantier) ; [x] pension_nette_annuelle sans AMO : CLOS (relais 97) — choix documenté en amont (label « hors cotisations sociales, dont l'AMO », commentaire de formule, test_impot_pensions.py l. 164) : pas de PR ; non-salariés pensionnés (4,52 %, 2-18-623) : régime de retraite des indépendants trop récent pour compter des pensionnés, non porté (faible enjeu). [x] LegiMaroc injoignable le matin du 29/12 ; joignable à 12 h : indexation vérifiée (relais 98, ligne en tête). (5) verify-all : [x] FAIT (relais 97, 29/12) : `ppg-verify-all` complet, BILAN OK (387 s).

FAIT (lisibilité, branche lisibilite/c6-scissions) : C6 ×6 levés par scission de trois sections `##` (plan d'architecte /tmp/morocco-c6-plan.md), fr + ar, sans texte déplacé ni chiffre changé : prestations (AF en cinq `##` ; nouvelle ancre sec-prestations-sociales-af-regime-1959 ; sec-prestations-sociales-af-vue retirée, aucun renvoi ; renvoi 1963/1966 des réformes redirigé), fiscalité (IR en trois `##` ; nouvelle ancre sec-fiscalite-ir-salaires), caisses (CNSS tutelle en trois `##` ; nouvelles ancres sec-caisses-cnss-2004 et -2025) ; cliquet resserré (restent C1 ×10, faux positifs). Reste : [x] plans d'architecte alignés (FAIT relais 97, PR notes/plans-apres-c6 : AF fr + ar sans `vue`, mise en place 1942-1961, regime-1959 ajouté, titres du .qmd ; IR fr + ar : commentaire, id de section gardés pour les noms _gen/ ; impot-revenu.yml l. 3 ; ppg-generate : 0 bloc réécrit) ; [ ] (core, faible enjeu) le schéma Plan ne sait pas dire des sections `##` sœurs du titre du chapitre (ppg-scaffold rend chapitre `#`, sections `##`) : à signaler si un chapitre doit être réengendré ; [ ] relecture ar des titres et phrases d'annonce forgés (relecture-ar.md) ; [x] rendu et golden recapturés (vérifié relais 97 : golden/contenu.json dans le commit de #177).

FAIT (relais 95, lisibilité, PR #172 fusionnée) : D2 ×9 levés (lisibilite.lock.yml : plus aucun D2). Restent C6 ×6, C1 ×10 (faux positifs, core), D1 ×1 (note de source du tableau SMIG ar, prestations) : FAIT (relais 96, core #410 : notes de source arabes « المصدر: » exclues de D1 comme « Source : » ; cliquet resserré, D1 1 → 0).

## PROCHAINES ÉTAPES (pause du 2026-12-24, main 4dab6be ; consigne de Mahdi : reprendre par les tâches courtes)

FAIT (relais 86, MOD-21 roadmap) : calage macro de la TVA 2014 de ceq-maroc (PR ceq-maroc #9, #10) sur le TRE 2014 du HCP (B51_14, « TVA non déductible » 73 427 = TVA nette DGI) : TVA des ménages encadrée 25,7-49,0 Md DH (35-67 %), compatible avec l'intervalle ENCDM (23,4-39,9) ; aucun coefficient retenu. TRE 2014-2021 collectés au corpus sources-mena (Q163 a ; registre PR sources-mena #25). [ ] Estimation ponctuelle : TVA non déductible sur la CI (branches exonérées), FBCF des ménages et des APU — rapport sur les dépenses fiscales 2014-2015 (finances.gov.ma, connexion expirée) ; [ ] rapprochement rubriques ENCDM ↔ 29 produits du TRE.

FAIT côté morocco, EN ATTENTE mainteneur (relais 88, roadmap 27/12) : PR openfisca/openfisca-morocco #268 « LF 2027 » (constat 1 de raccord-modele.md ; worktree /tmp/wt-lf-2027 à retirer après fusion). Constats 2-3 (600 DH ASD, AMO TNS 2019) : expliqués par des choix de modélisation documentés, pas de PR. [ ] Après publication de #267/#268 : recapturer data/instantanes.yml, ppg-agreement --write-lock. [ ] LF 2027 non couvertes au modèle : retenue 247-XXXXVIII, abattement 247-XXXXIX, pensions 57-27°/58, autres articles IR.
FAIT côté morocco, EN ATTENTE mainteneur (relais 88, MOD-22 roadmap) : PR openfisca/openfisca-morocco #267 (worktree /tmp/wt-af-cotis-1961, à retirer après fusion) : taux de cotisation AF 8 % au 1961-04-01 (2-60-312, BO 2495 p. 1562, AF + maternité, plafond 500 DH non modélisé), 8 % sans plafond au 1966-01-01 (1008-65), 9,80 % au 1973-01-01 (2-72-543), 10 % au 1979-01-01 (2-78-623) ; valeurs seulement. [x] 1979-2002 : 10 % jusqu'au 28/2/1993 (aucun modificatif aux sommaires OCR 1979-1993, relais 103), puis 9,40/9,15/8,87 % (2-91-718), puis 7,50 % (2-01-2723) ; à porter au modèle si le mainteneur le souhaite.
FAIT (relais 88, SOC-14 roadmap) : raccord guide ↔ modèle (note docs/notes/raccord-modele.md) : `chemin:` sur 18 paramètres de dispositifs/*.yml (20 au total), data/instantanes_demandes.yml + data/instantanes.yml (openfisca-morocco 0.27.0, PyPI), agreement.lock.yml (valeur 36/59, date 38/47, texte 8/33), tables-couverture.lock.yml (couverture 3 → 21/358). [ ] Constats modèle (PR à openfisca/openfisca-morocco) : LF 2027 absente (barèmes 2027-2031, charges de famille 700, frais pro 45 %, fin du 25 %) ; date du 600 DH ASD (2026-12-07 guide / 2027-01-01 modèle) ; AMO TNS 2019-01-21 / 2019-01-01 ; valeurs 0 avant vigueur. [ ] Guide : AF 1979-1996 et IR 2007-2008 absents des paramètres des dispositifs ; 4 paramètres sans équivalent au modèle ; accord sur le texte non dépouillé ; cotisations-cnss et compensation sans paramètres ; RCAR (0 écart, comparé à part) non déclaré.
FAIT (relais 91, GUI-22) : #153 RCAR rectificatif BO 3403 (fr p. 150 / ar p. 160 ; art. 64 dahir, art. 8 décret ; divergence fr « sans préjudice » / ar « بصرف النظر عن » notée dans relecture-ar.md) et décrets 2-07-1238/1239 (placements, BO fr 5591 bis p. 1827 / ar 5591 p. 4698). Loi 05-89 ar : absente des sommaires ar 4026 et 4027, recherche close. [ ] Reste RCAR (faible enjeu) : [x] décret 2-12-359 (FAIT relais 97 : BO ar 6126 p. 1721) ; éditions fr 2013 ; erratum BO 6161 p. 4650. Revalorisations CNSS 1979-1993 : CLOS (relais 91, PR retraites/revalorisations-1979-1993) : sommaires BO fr 1979-1993 (pp. 1-2, 439 BO) OCRisés, aucun autre décret que 2-78-624 et 2-91-717 ; les trois modificatifs du 2-72-541 de la période (2-82-667 AF des enfants de pensionnés, 2-85-853 et 2-91-52 minimum allocation au décès) relus sur l'image, constat versé fr + ar. Limites notées en commentaire : sommaires de plus de deux pages, BO absents du corpus. /tmp/ocr-1979-93 conservé (OCR des sommaires, réutilisable).
FAIT (relais 90, GUI-22) : lot 4 #148 (décret 2-72-541 art. 13-19 non modifiés depuis 1973, recueil CNSS 2024 pp. 79-81 ; RCAR 1977 annexe I du 2-77-551 et art. 53-54, BO 3389 bis fr p. 1256-1257 / ar p. 3022-3023) ; lot 5 #149 (RCAR 1993 : dahir 1-93-272 BO fr 4220 p. 496-497 / ar p. 1644-1645, décret 2-92-926 BO fr 4225 p. 584-585 / ar p. 2070-2072 ; minimum 2013 : loi 91-12 BO ar 6156 p. 4390, décret 2-13-437 BO ar 6176 p. 5720 ; 96-15 au BO ar 6495 bis ; note docs/notes/note-rcar-modificatifs.md) ; lot 6 #151 (loi 05-89, BO fr 4027 p. 40) ; INF-28 #150 (descriptions d'agents). [ ] RCAR restes (faible enjeu) : rectificatif BO 3403 (art. 64) ; décret 2-07-1238 (art. 67, placements, BO 5591) ; décret 2-12-359 (assurance volontaire 60 mois ; BO ar 6126 annoncé, introuvable au sommaire) ; loi 05-89 en ar (BO 4026, page non repérée ; termes ar forgés, relecture-ar.md) ; éditions fr 2013 (loi 91-12, décret 2-13-437) ; erratum BO 6161 p. 4650 non relu. [ ] openfisca-morocco (après relecture des PR en attente) : minimum RCAR 1 000 DH (2012/2013) et plafond d'anticipation 24 % (1993) à vérifier au modèle. [x] (clos relais 91) Revalorisations CNSS 1979-1993 : recueil CNSS ne cite que 2-78-624 et 2-91-717 (déjà au texte) ; OCR des sommaires BO fr 1979-1993 en tâche de fond (/tmp/ocr-1979-93/run.sh, ppg-long.slice, reprend où il s'est arrêté, fait.log, « FINI » à la fin ; ≈ 1 min/BO, 107/≈410 au 27/12 vers 17 h) puis grep -i « revalori|pensions d'invalidité|vieillesse|sécurité sociale », lire les textes trouvés sur l'image, TODO l. ~259 de site/fr/retraites/index.qmd (et ar).
FAIT (relais 89, GUI-22) : B indépendants constaté fait (25/12), clos ; retraites lot 1 #144 (invalidité CNSS : définition art. 47-48, lois 17-02 et 84-17, décret 2-72-541 ; réparation du § orphelins/art. 61 tronqué par 20df639), lot 2 #145 (décret 2-20-935 au BO ar 7014), lot 3 #146 (minima CNSS 600 DH 2008 / 1 000 DH 2011, +4 % 2007, cotisations AF 6 % 2007 / 6,40 % 2009).
OUVERT (relais 89) — constat openfisca-morocco, À PORTER APRÈS relecture des PR #250/#251/#266/#267/#268 (consigne roadmap : pas de nouvelle PR avant) : `parameters/prestations_sociales/retraites/cnss.yaml`, `minimum_mensuel` : 500 daté 1996-10-14 (le décret 2-96-318 vaut au 1/1/1996, BO 4432 p. 750) ; 600 daté 2002-03-12 par inférence (le 2-01-2847 ajoute 100 DH à toutes les pensions au 1/7/2001, sans fixer de minimum) → 600 au 2008-07-01 (2-08-360, BO ar 5649 p. 2236) et 1 000 au 2011-07-01 (2-11-342, BO ar 5959 p. 3306) ; minimums 2025 par tranche (2-25-265) à vérifier ; revalorisation de 4 % au 2006-01-01 (2-07-235, BO ar 5542 p. 2307) absente ; la documentation décrit encore les orphelins à 50 %/25 % « par orphelin » et le plafond global de l'art. 61, abrogés par la loi 17-02 (BO ar 5263 p. 3879-3880).

FAIT (relais 92, 28/12) : arrêtés du 22/5/1958 (marins pêcheurs à la part 1,50/2,50 %) et du 9/7/1958 (employeurs 8 %, plafond 50 000 F, abroge le décret du 30/8/1957) lus au BO fr 2390 p. 1280 et BO ar 2390 p. 1882 (le 9/7 absent du BO ar), versés fr + ar au § af-mise-en-place (clés bo-2390-1958, bo-2390-1958-ar) ; « الولد الوحيد » aligné sur « الولد الفريد » (BO) ; erratum BO ar 6161 p. 4650 lu (1.03.52 → 1.13.52, 1.03.53 → 1.13.53) ; golden recapturé. FAIT (relais 92, suite) : cotisation employeurs de la Caisse d'aide sociale 1950-1958 versée fr + ar : 6 % (1/7/1953, BO 2120 p. 804 ; 20/5/1954, BO 2170 p. 725), 7 % (1/7/1954-30/6/1956, BO 2175 p. 928, BO 2228 p. 1004), 7,50 % (décret 2-57-1307, 1/9/1957, BO 2341 p. 1170), 8 % plafonné (9/7/1958). [ ] 1/7/1956-31/8/1957 sans texte ; arrêtés 1951-1952 non cherchés [FAIT (relais 95, vérifié : PR #165, ligne relais 94 ci-dessous ; BO fr 2006, 2019, 2081, 2086 cités dans site/fr/prestations_sociales/index.qmd)]. [ ] Décret 2-57-1386 : sommaires BO fr 1957-1958 OCRisés (/tmp/ocr-1957-58, FINI) sans trace ; BO fr 2361 absent (404) → indécidable sans ce numéro. Éditions fr 2013 RCAR : CLOS sans résultat — sommaires (pp. 1-3) des 26 BO fr 2013 du corpus OCRisés (/tmp/ocr-2013) : ni loi 91-12, ni 2-13-437, ni 2-12-359 ; le corpus fr 2013 n'a qu'environ un numéro sur deux (pairs) : indécidable sans collecte des autres. Édition fr de la loi 02-24 : absente des 30 BO fr 2025 du corpus (pdftotext ; seul BO 7370 cite le projet). Loi statistique : décret royal portant loi 370-67 lu au BO fr 2911 (14/8/1968, p. 832-833, image) → PR roadmap #83 (fiche données ; roadmap fusionne ; worktree /tmp/roadmap-loi-stat-ma à retirer après fusion) ; [ ] décret sur le COCOES (BO fr 2915, sept. 1968) non lu [FAIT (relais 95, vérifié : lu, décret royal 371-67, BO fr 2915 p. 931-932, porté dans la PR roadmap #83 ; ligne TXT-10 ci-dessous)]. AMO : édition fr du 2-14-707 lue (BO fr 6314 p. 4770-4771), note-amo-pensions.md. FAIT (relais 93, PR #160) : sommaires BO fr 1947-1949 OCRisés (/tmp/ocr-1947-49, FINI) ; arrêtés lus sur l'image et versés fr + ar : 15/7/1947 (BO 1812 p. 689-692, « prestations » des Marocains), 26/12/1947 (BO 1835 p. 1332-1334 : sursalaire familial des salariés marocains au 1/1/1948, 10 F/jour/enfant, cotisations 4 % + 4 %), 29/6/1948 (BO 1862 p. 735, Européens), 7/4/1949 (BO 1903 p. 495-496, 15 F), 14/5/1949 (BO 1908 p. 621), 21/6/1949 (BO 1913 p. 771-772, 20 F au 1/7/1949) ; la date d'ouverture d'un droit aux salariés marocains est établie (1/1/1948). Dahirs du 4/7/1949 (BO fr 1919 p. 965-966) et du 17/9/1949 (BO fr 1927 p. 1247) lus et versés (PR af/dahirs-1949). Rectificatif BO 1842 lu (OCR). [x] (CLOS relais 101 : inexistantes pour les arrêtés) éditions arabes 1947-1949.

FAIT (relais 94, lisibilité, PR lisibilite/af-reformes) : paragraphes longs du volume prestations découpés sans changement de texte (réformes 1972-2004, 1981, 1959, 1972, agents publics, salaire minimum), fr + ar ; D1 19 → 9 ; cliquet resserré ; golden identique. D1 restants traités (PR lisibilite/retraites-sante : retraites RCAR et revenus forfaitaires, santé Cour des comptes, 1959, SMIG ; D1 9 → 1, reste la note de source du tableau SMIG ar) ; D2 ×9 ; C6 ×6 ; C1 ×10 faux positifs (core). FAIT (relais 94, lisibilité, PR lisibilite/af-cotisation-tableau) : § af-mise-en-place : tableaux « Taux de la cotisation des employeurs à la Caisse d'aide sociale, 1950-1958 » (tbl-prestations-cas-cotisation) et « Allocation par enfant servie par la Caisse d'aide sociale aux salariés marocains, 1948-1958 » (tbl-prestations-cas-montants), listes (enfants ouvrant droit en 1960, relèvements 1966 et 1979, arrêtés de 1958), fr + ar ; D1 24 → 19, D2 du volume prestations 3 → 2 ; cliquet resserré ; aucun chiffre changé. FAIT (relais 93, 28/12) : GUI-30 lisibilité #162 (78 → 49 constats, médiane 74,5 → 92, cliquet lisibilite.lock.yml ; reports : C1 ×10 faux positifs sur les encadrés inclus, C6 ×6, D1 ×24, D2 ×9). INF-16 #163 (+ sources-mena #26, sources-morocco #4, machine-config #4, core #377) : mena/corpus/maroc → morocco/corpus/national-sources ; [ ] arbre principal de S/morocco non tirable (provenance.csv non suivi, identique) : accord requis ; [ ] index.db de mena à reconstruire. AF : #160/#161 (sursalaire familial 1947-1949, dahirs de 1949).
FAIT (relais 94, TXT-10, Q277 a / Q273 a) : corpus-fr.yml (clé morocco-fr, #164) ; 645 BO fr 2000-2026 hors bis adoptés (642 + 3 noms à %20 par --pattern '(?i)^bo_(?P<number>\d{4})') et indexés : 197 indexés, 448 à passer à l'OCR (378 scans, 5 non décodables, 65 décalés) ; catalogue construit : ~/data/policy-guides-sources/morocco/corpus/official-gazettes/gazette.sqlite (645 fascicules, 191 datés, 20 748 pages, 2 725 entrées de sommaire, 517 lignes de repli, 3 242 textes) ; `catalog --check --strict` OK (journal /tmp/txt10-catalog.log). OCR des sommaires (3 p.) des 448 fait le 28-29/12 (448 indexés, 0 illisible) et catalogue rebâti (immuable : nouveau fichier substitué, l'ancien gardé sous gazette-2026-12-28.sqlite) : 645 fascicules, 590 datés (191 avant), 17 311 pages (20 748 avant : seules les 3 pages de sommaire des 448 restent indexées), 3 301 entrées de sommaire, 375 lignes de repli, 3 676 textes ; `--check --strict` OK ; [ ] 79 « bis » : adopt ne sait pas les ranger (même numéro) → demande à core (suffixe ou décalage dans adopt) ; corpus-ar.yml écrit (clé morocco-ar, PR txt10/corpus-ar ; dry-run : 2 803 fascicules 2000-2026 + 5 noms irréguliers par --pattern, 178 bis/ter exclus) ; [x] FAIT (relais 97, 29/12) adopt --index du corpus ar : requalification (core #415) → indexe 790, non décodables 411, scans 1 602 ; 5 noms irréguliers adoptés par --pattern (2 808 fascicules) ; catalogue <destination>/gazette-ar.sqlite (2 808 fascicules, 72 417 pages, `--check --strict` OK) ; la couche texte écrit article + mim et lam-mim initial en ordre visuel (« املرسوم » : 20 915 pages contre 195) → core #417 (forme de recherche arabic-2, fusionnée, ppg-core monté) puis catalogue rebâti (« المرسوم » 14 → 1 410 pages sur 5 000 ; BO 7014 p. 94 trouvé par « التأمين الاختياري ») ; premier bâti gardé sous gazette-ar-2026-12-29-sans-repli.sqlite (inutile, suppression à l'accord de Mahdi). [x] Catalogue ar daté et sommaires lus (core #422, ppg-core 25065dd, relais 97) : rebâti (gazette-ar.sqlite ; précédent gardé sous gazette-ar-2026-12-29-arabic2.sqlite) : 800 BO datés, 26 642 entrées de sommaire (15 380 sûres), 2 008 lignes de repli, 28 650 textes ; check --strict OK ; contrôle : BO 7014 daté 2021-08-19 (= catalogue fr), décret 2.20.935 p. 6284 / PDF 94 « sûre ». Limites (core) : actes hors sommaire non listés en arabe, 3 couvertures illisibles. [ ] REPORTÉ (consigne roadmap du 29/12 : pas maintenant) OCR des 2 013 BO ar sans texte (scans 1 602 + non décodables 411) : `ppg-corpus ocr --manifest corpus-ar.yml --toc-pages 3 --jobs 1`, seul, long, puis catalogue rebâti sous un nouveau nom ; notices par texte à l'arrivée de la licence de l'index. COCOES : décret royal n° 371-67, BO fr 2915 p. 931-932, porté dans la PR roadmap #83.
FAIT (relais 94, AF 1951-1952, PR af/textes-1951-1952) : sommaires BO fr 1951, 1952, 1956 OCRisés (/tmp/ocr-1951-56, FINI) ; lus sur l'image et versés fr + ar : arrêtés résidentiels du 31/3/1951 (allocation aux femmes en couches, BO 2006 p. 497) et du 30/6/1951 (âge limite 12 ans, versement par les affiliés, BO 2019 p. 1072), arrêté du SG du 30/6/1951 (barème en 10 tranches, 150 à 2 600 F, BO 2019 p. 1073), arrêté résidentiel du 13/6/1952 (zone française, cotisation minimale 300 F/mois, BO 2081 p. 1266-1267), dahir du 18/8/1952 (BO 2086 p. 1431) ; note-af-1942-1961.md, relecture-ar.md. Taux de 5 % inchangé 1950-1953 (textes repérés). [ ] 1/7/1956-31/8/1957 : rien aux sommaires 1956 (pp. 1-2) ; arrêté du 13/5/1952 (assiette, pourboires des ouvreuses de cinéma, BO 2067 p. 815) lu, non versé (détail) ; éditions ar : dahirs du 4/7/1949 (BO ar 1919 p. 1384), du 17/9/1949 (BO ar 1927 p. 1813) et du 18/8/1952 (BO ar 2086 p. 6346-6347) lus et cités (PR af/editions-ar-1949-1952) ; [x] (CLOS relais 101 : inexistants) arrêtés 1947-1952 en ar non cherchés (absents du sommaire ar en 1950). [FAIT (relais 95, vérifié : OCR des 448 fait le 28-29/12, catalogue rebâti, 590 datés, PR #171 ; voir ligne TXT-10 ci-dessus)] OCR des sommaires (3 premières pages) des 448 BO fr non indexés (`ppg-corpus ocr --toc-pages 3 --jobs 1`, ppg-long, journal /tmp/txt10-ocr.log), puis `catalog --build` et `--check --strict`. Demande « bis » envoyée à core (walky wt_dgvw30dlcywm).

FAIT (relais 87, SOC-26 roadmap) : fiche données Maroc en fiche-donnees/1.1 (roadmap#51, fusionnée).
FAIT (relais 87, TXT-17 roadmap) : AF avant 1961, arrêtés du 4/10/1950 (BO fr 1980, p. 1266-1268, lus sur l'image, clé bo-1980-1950) versés fr + ar au § af-mise-en-place : droit ouvert à « tout travailleur au service d'un affilié » (art. 8 nouveau), enfant unique exclu sauf né avant le 1/10/1950, barème croissant avec le salaire (780 à 2 340 F, 7 tranches), cotisation 5 %, abrogation du « sursalaire familial » des travailleurs marocains (arrêté du 21/6/1949) ; golden ; note-af-1942-1961.md, relecture-ar.md.
FAIT (relais 87, TXT-17 suite) : dahir 1-57-257 lu au BO ar 2361 (p. 186-188, image ; clé bo-2361-1958-ar), versé fr + ar (texte institutionnel, aucun montant).
CLOS (TXT-17, relais 101 : décret 2-57-1386 trouvé au relais 99, BO ar 2365 ; « الولد الفريد » aligné le 28/12 ; éditions ar 1947-1955 inexistantes) — historique : décret 2-57-1386 non trouvé (absent du BO ar 2361 ; BO fr 2361 en 404 sur sgg.gov.ma ; OCR arabe inopérante : lire les sommaires 1958 sur l'image) ; arrêtés 1947-1949 : CLOS (relais 93, PR #160) ; arrêté du 9/7/1958 : CLOS (relais 92) ; p. 1 du BO 2356 et BO 2362 bis non lus ; « الولد الوحيد » du paragraphe 1947 à aligner sur « الولد الفريد » (relecture-ar).

FAIT (relais 86, GUI-42 roadmap) : annexe « Les prélèvements sur longue période » fr + ar du cadre (site/<l>/cadre/_annexe_prelevements.qmd, #sec-prelevements-long) : lecteur lire_prelevements_long + controler_prelevements_long (PIB des T115/B115 = T111/B111 à 2 M DH, 0 écart) → data/series/hcp-prelevements-long.csv ; tm.prelevements_long() ; catalogue ma.hcp_prelevements_long ; clés hcp-b98-t115, hcp-b07-b115, hcp-b115-2025, hcp-b98-t411, hcp-b411 ; D.2/PIB bases 1998 (1998-2011), 2007 (2007-2019), 2014 (2014-2024) ; D.5 et D.61 de l'économie totale (S.1) bases 1998 (1998-2011) et 2014 (2014-2020) ; constat : en base 2014, D.2 et D.5 de S.1 = S.13, D.61 de S.1 > S.13 d'≈ 1,6 pt de PIB. [ ] Base 2007 : comptes S.1/S.13 (B4xx) non collectés ; [ ] base 1998 : S.13 (T441 ?) non collecté ; [ ] avant 1998 : rien (rétropolations sans impôts) ; [ ] termes ar forgés (relecture-ar.md).

FAIT côté morocco, EN ATTENTE de fusion (relais 86, MOD-20 roadmap ; PR openfisca/openfisca-morocco #266, CI verte, fusion par le mainteneur comme #250/#251 — Q152 a ; après fusion et publication : prévenir deploy ; changement de comportement : cotisations_pensions a une formule, l'IR des pensions RCAR baisse, ex. 2024 : 5 440 → 4 576 ; [ ] pension_nette_annuelle ne retranche pas l'AMO ; [ ] TNS pensionnés 2-18-623 non modélisés) : cotisation AMO des pensionnés — juriste : note docs/notes/note-amo-pensions.md (BO 5344 p. 610-611 et BO ar 6310 p. 8008 lus sur l'image) : privé CNSS 4 % (2005-08-18) puis 4,52 % (2016-01-01), dû si pension ≥ 1 289 DH/mois (910 agricole) ; public (CMR, RCAR) 2,5 %, min 70, plafond 400 DH/mois, sans révision trouvée. Modèle : worktree /tmp/wt-amo-pensions (branche feat/amo-pensions d'openfisca/openfisca-morocco), sous-agent correcteur-openfisca → PR, puis prévenir deploy. [ ] Édition fr du 2-14-707 (BO fr 6314) non lue [FAIT (relais 95, vérifié : lue sur l'image, BO fr 6314 p. 4770-4771, docs/notes/note-amo-pensions.md l. 27)] ; [ ] art. 19 de la loi 54-23 (transfert CNOPS → CNSS, 1/2/2027 calculé) et numéro du dahir (1-26-01 ou 1.25.68) ; [ ] seuils 910/1 289 postérieurs à 2005 non cherchés ; [x] (CLOS relais 101 : rien sur les pensionnés, note-amo-pensions.md) décrets AMO Chamil 2022-2024 sur les pensionnés ; [ ] CMR non modélisé ; [ ] ppg-align guide ↔ modèle.

FAIT (relais 86) : openfisca-morocco #251 rebasée (conflit de docstring), MERGEABLE, en attente du mainteneur (Q152 a).

FAIT (relais 86) : § sec-cadre-pib passé au B111 DCN2022 (2014-2025, clé hcp-b111-2025) fr + ar : data/series/hcp-b111-ressources-emplois.csv lu dans hcp-cn-b14-dcn2022-b111.xlsx (catalogue ma.hcp_b111_ressources_emplois : URL DCN2022, caveat de révision) ; ancien tableur (DCN, 2014-2021, clé hcp-b111) cité pour la révision 2020-2021 (PIB 2021 : 1 284 154 → 1 276 563) ; § sec-cadre-pib-editions : « après 2021, ne paraît qu'en PDF » retiré (la dernière édition S1 = DCN2022 chaque année 2020-2025, vérifié) ; provenance PIB des 8 volumes « poids » → « comptes nationaux 2014-2025 … [@hcp-b111-2025] » (valeurs 2014-2019 identiques, ratios inchangés) ; golden recapturé (cadre fr/ar seulement). [ ] pib_composite() pourrait lire DCN2022 seul (mêmes valeurs) : non fait, sans effet.

FAIT (relais 85, RCAR) : XLSX « Évolution du salaire plafond du RCAR » récupéré par roadmap via une capture Wayback (data.gov.ma : port 443 fermé depuis le poste), collecté au corpus (${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/rcar-salaire-plafond-datagovma.xlsx, ppg-collect, SHA256 325df9a8…a024d754 ; registre : PR sources-mena #20) ; lecteur lire_rcar_plafond → data/series/rcar-salaire-plafond.csv (1978-2025, contrôle annuel = 12 × mensuel) ; catalogue ma.rcar_salaire_plafond ; clé rcar-salaire-plafond-datagovma-2025 ; § sec-retraites-rcar fr + ar : paragraphe et figure/tableau riche (slug rcar-salaire-plafond, figdata fr + ar) ; golden recapturé (retraites fr/ar). Comparaison openfisca-morocco (main 27/12) : 0 écart sur 48 années (annuel et mensuel ; 1983 = 42 000, question close). [ ] Termes ar forgés (relecture-ar.md, « Salaire plafond du RCAR ») ; [x] (FAIT relais 89 : clé bo-7014-2021-ar) édition ar du décret 2-20-935 (BO 7014) non lue.

FAIT (relais 85, SOC-21) : fiche données Maroc migrée au schéma fiche-donnees/1 (`check --strict` : 0 erreur, 0 avertissement) → PR roadmap #29 (roadmap fusionne ; worktree ~/projets/public-policy-guides/roadmap-fiche-ma, branche fiche-v1-ma, à retirer après fusion). Loi statistique relevée (page « Cadre juridique » du HCP) : décret royal portant loi n° 370-67 du 5/8/1968 (études statistiques) ; décrets 2-17-670 (2018) et 2-19-574 (2019) ; textes non lus. [x] FAIT (relais 95, vérifié : lu au BO fr 2911 p. 832-833, PR roadmap #83, ligne relais 92 en tête) Lire au BO le 370-67 (accès aux microdonnées, secret statistique) ; [ ] projets de loi 046.26 et 047.26 (réforme 2026 du système statistique, presse seulement) ; [ ] cadre régional (CESAO, UMA) non recherché. Signalé à roadmap : notice de métadonnées sans données sans `nature` propre (rangée en `derivee`).

[x] (roadmap → morocco, 27/12, SOC-21, pas urgent) MIGRER la fiche données (roadmap docs/notes/donnees/morocco/paysage-donnees-ma.yml) au schéma fiche-donnees/1 (core#275-279 ; convention core docs/conventions/fiche-donnees-pays.md) : worktree `git -C ~/projets/public-policy-guides/roadmap worktree add ~/projets/public-policy-guides/roadmap-fiche-ma -b fiche-v1-ma origin/main` ; `uv run --project ../core ppg-data-landscape migrate <fiche>` (diff, points manuels ; --write sur la branche) ; à la main : Q146 b (une entrée par SÉRIE avec editions[], chaque édition avec lignée et changements[]), faits propres sous propre:, catalogues internationaux par clé de ppg_core/data/catalogues-internationaux.yml, cle_manifeste, supprimer conditions_utilisation.typologie, loi statistique à relever ; `schema: fiche-donnees/1` quand `check --strict` passe ; NE PAS régénérer synthese.md ; PR roadmap (roadmap fusionne), retirer le worktree. Arbitrages : bm-microdata = interdite_sans_accord ; erf-oamdi = inconnue. Signaler ce que le schéma ne sait pas dire. (Remplace le point « lignee / conditions_utilisation » ci-dessous.)

FAIT (relais 84 bis) : UNdata SNA table 1.1 Maroc collecté (ppg-collect, 22 pages, morocco/corpus/national-sources/undata/ ; registre : PR sources-mena #18 fusionnée) ; séries SCN 1968 n° 10 (1960-1969) et n° 20 (1969-2005) lues (lire_undata_pib → data/series/undata-pib-scn68.csv ; catalogue ma.undata_pib_scn68 ; clé unsd-sna-ma) et ajoutées à l'annexe PIB long fr + ar ; normalisation étendue (série 20 1969-1979, série 10 1960-1968 ; ruptures +30,0 % en 1980, +13,0 % en 1969) ; WDI : 1960-1967 = série 10 + 13,4 % constant (raccord par coefficient), 1970-1979 = série 20 à 3 % près. [ ] Année de base des séries 10 et 20 non indiquée par UNdata (RappBase07 p. 7 : « comptes établis depuis les années 1970 et ceux de la base 1980 » en SCN 68 — série 20 = base 1980 probable, non vérifié).

FAIT (relais 84) : annexe « Le produit intérieur brut sur longue période » fr + ar du volume cadre (site/<l>/cadre/_annexe_pib.qmd, #sec-pib-long) : lecteurs scripts/series_ma.py (lire_pib_long, lire_wdi_pib, controler_pib_long → data/series/hcp-pib-long.csv : 5 séries HCP, base 2014 2014-2025 et rétropolée 1980-2014, base 2007 2007-2020 et rétropolée 1980-2012, base 1998 1998-2013 ; wdi-pib.csv 1960-2025) ; tm.pib_long(), tm.pib_normalisation() (= pib_composite() à l'unité sur 2014-2025) ; tm.figure(comparaison=…) ; catalogue ma.hcp_pib_long, ma.wdi_pib ; 8 clés (hcp-b111-2025, hcp-retro14-pib, hcp-b07-b111, hcp-retro07-pib, hcp-b98-t111, hcp-base2014, hcp-base2007, wb-wdi-pib-ma) ; python-calamine en dev (lecture .xls) ; golden recapturé. Constats : écarts base 2014/2007 8,2 % en 2014 (RappBase14 p. 29), 5,8-9,1 % sur 2014-2020, rétropolations 8,9-12,9 % ; base 2007/1998 5,1 % en 2007 (RappBase07 p. 35), 2,2-5,1 % ; WDI = base 2007 rétropolée 1980-1997, ≤ 1,3 % sous la base 2014 rétropolée 1998-2013, = base 2014 2014-2025, saut +38 % 1979-1980 (origine non documentée). Normalisation : base 2014 + rétropolation, aucune rupture depuis 1980. [ ] controle_de WDI → ma.hcp_pib_long retiré (cross-checks exige data/seriescache, absent au Maroc) : à rétablir avec socle.cache (même report que ma.pib-normalisation). [x] (relais 86) § sec-cadre-pib : passer le tableau B111 au fichier DCN2022 (2014-2025, clé hcp-b111-2025) et retirer « s'arrête à 2021 » ; pib_composite() pourrait lire la base 2014 DCN2022 (mêmes valeurs). [ ] Termes ar forgés (relecture-ar.md, « Annexe PIB long »). [x] Avant 1980 : UNdata 1.1 (504) collecté et lu (relais 84 bis).

FAIT (relais 83) : PIB long collecté (décision a de Mahdi) par le documentaliste, PR benjello/policy-guides-sources-mena #16 fusionnée (registre ; corpus gitignoré, fichiers + provenance.csv/capture.txt/SHA256SUMS sous ~/data/policy-guides-sources/morocco/corpus/national-sources/) : rétropolation base 2014 1980-2014 (hcp-cn-retro14-retro1pib14.xlsx, /DCN2022/ress/retro/), rétropolation base 2007 1980-2012 (hcp-cn-retro-retro1pib.xls), base 2007 B111-B118 2007-2020 (hcp-cn-b07-b111.xlsx…), base 1998 T111… 1998-2013 (hcp-cn-b98-t111.xlsx…), base 2014 DCN2022 2014-2025 (hcp-cn-b14-dcn2022-b111.xlsx), RappBase14.pdf, RappBase07.pdf, PACD.pdf, WDI NY.GDP.MKTP.CN/KN (json). [ ] Annexe PIB long fr/ar (modèle senegal _annexe_pib.qmd #100) : lecteurs dans scripts/series_ma.py (unités, années à vérifier), catalogue, figure toutes bases sans raccord, écarts sur années communes en note ; mettre à jour docs/notes/pib-long-maroc.md. [ ] Introuvables : WEO en monnaie nationale (DataMapper ne rend que NGDPD ; WEO*all.xls 404 ; essayer api.imf.org SDMX), UNdata 1.1 (504) non tenté, RappBase98.pdf 404, base 1980 sans trace. [ ] Non collectés : autres tableaux /DCN2022/ (B12x, secteurs, PIB régional).

FAIT (relais 82 bis) : § « Avant la CNSS : la Caisse d'aide sociale, 1942-1961 » fr + ar (§ af-mise-en-place) : textes relus sur l'image (BO fr 1539 p. 335-336, 1811 p. 661, 2452 p. 1772-1773 ; BO ar 2452 p. 3090, 3097-3098) ; corrections du rendu du juriste (700 F en 1947, 5 %, 780 F, pages) dans note-af-1942-1961.md ; dirham = 100 F au 19/10/1959 (dahir 1-59-363, BO fr 2451 bis p. 1764) → seuil 8 000 F (1959) = 80 DH (1963). Clés bo-1539-1942, bo-1811-1947, bo-2452-1959, bo-2451-bis-1959, bo-2452-1959-ar. [ ] Restes : dahir 1-57-257 et décret 2-57-1386 (BO fr 2361 et BO fr 1957 absents du corpus local) ; arrêté du 4/10/1950 ; texte ouvrant les AF aux salariés marocains ; « prestations » des Marocains (1942) ; éditions ar de 1942 et 1947 (non repérées par OCR dans BO ar 1539 et 1811) ; ligne(s) 1942-1959 dans le tableau des étapes (titre actuel : « CNSS »), à décider avec l'architecte.

[x] (fait par SOC-21, PR roadmap #29) (roadmap → morocco, 27/12, pas urgent) À la prochaine PR de la fiche données (roadmap, docs/notes/donnees/morocco/) : choisir entre `lignee` et `editions[].lignee` ; `conditions_utilisation` en liste ; relever la loi statistique. Vue transversale : `uv run python donnees.py` (roadmap#18), `--verifier`.

FAIT (relais 82) : PR #126 fusionnée (main ea8ebe4) : édition ar du décret 2-60-312 trouvée (BO ar 2500 du 23/9/1960 p. 2802-2803 ; plafond 500 DH ; daté 1/7/1960 en ar, divergence notée) ; intitulé ar du dahir 1.61.249 relevé. Worktree roadmap retiré (PR roadmap #15 fusionnée). Juriste : AF de la Caisse d'aide sociale 1942-1961 (note docs/notes/note-af-1942-1961.md, NON relue sur l'image). [ ] Relire sur l'image BO 1539 (1942), 1811 (1947), 2452 (1959) ; [ ] chercher dahir 1-57-257 et décret 2-57-1386 (OCR /tmp/ocr-1958 en tâche de fond ; BO 2361 non bis absent localement → collecte) ; [ ] arrêté du 4/10/1950 ; [ ] § antécédents fr + ar + étapes du dispositif.

FAIT (relais 81, roadmap Q134 a et Q135 d) : fiche données du Maroc dans roadmap privé (PR roadmap #15, fusion par roadmap ; worktree /tmp/roadmap-donnees-morocco à retirer après fusion) : paysage-donnees-ma.yml, généalogie ENCDM 2014 déplacée (retirée d'ici, historique conservé) ; AGENTS.md réduit aux renvois. [ ] Fiche données, reports : clause de redistribution des microdonnées HCP (indécidable : CGU « indicateurs » vs demande de citation), généalogie ENNVM 2007 et ENPSF, loi statistique, producteurs sectoriels (BAM, ministères), cadre régional.

FAIT (relais 81) : OCR des sommaires BO fr 1960-1963 terminé (/tmp/ocr-1960-61) ; dahir 1-61-249 (7/9/1963, effet 1/4/1961 : condition de salaire minimum à l'art. 39) et décret 2-62-221 (1962, fin du 9 % de Tanger) versés fr + ar ; aucun montant AF 1961-1963 trouvé (note-af-1960.md). [x] Intitulé ar du dahir 1.61.249 relevé (BO ar 2656 p. 2184, image ; clé bo-2656-1963-ar corrigée).

FAIT (relais 81) : textes AF de 1960 lus (note docs/notes/note-af-1960.md) : dahir 1-60-104 (25/6/1960, BO 2488) — les 108 jours, la résidence au Maroc et le versement au mari datent de 1960 et non de 1972 (correction fr + ar du tableau et du § af-mise-en-place) ; décret 2-60-319 (prestations, BO fr 2493 / ar 2495) ; décret 2-60-312 (cotisation AF 8 %, 9 % Tanger/zone nord, plafond 50 000 F) ; étapes dahir-1-60-104 et decret-2-60-319 au dispositif ; clés bo-2488-1960(-ar), bo-2493-1960, bo-2495-1960(-ar). [ ] Montant AF 1961-1963 : OCR des sommaires BO fr 1961-1963 en tâche de fond (/tmp/ocr-1960-61/run.sh, fait.log) puis grep ; [x] édition ar du 2-60-312 : BO ar 2500 (23/9/1960) p. 2802-2803, clé bo-2500-1960-ar, daté 1/7/1960 en ar (divergence notée) ; [ ] openfisca-morocco : cotisation AF 1961-1965 (8 % plafonnée à 50 000 F) et 1966-1972 (8 % sans plafond) à proposer en paramètres si utile.

FAIT (relais 81) : dahir 1-59-148 lu au BO fr 2465 et ar 2465 (image) : art. 20 (cotisation AF + maternité à la charge exclusive de l'employeur ; autres cotisations 2/3 employeur, 1/3 salarié — confirme l'inférence de note-af-1966-1978.md), art. 85 (vigueur au 1/4/1961, calculée ; le 31/3/1961 du 2-63-426 en est la veille), art. 86 (abroge le dahir 1-57-257 du 25/12/1957, Caisse d'aide sociale) ; intitulé ar officiel « في احداث نظام للضمان الاجتماعي » et terme « منح عائلية » (art. 1) ; § af-mise-en-place fr + ar, clé bo-2465-1960-ar, étape dahir-1-59-148 datée 1961-04-01 ; golden recapturé. [ ] Pistes : Caisse d'aide sociale (dahir 1-57-257, 1957) servait-elle des AF ? ; décret 2-60-312 (taux 1960) et 2-60-319 (prestations) au BO fr/ar 1960 (août-sept.).

FAIT (relais 80) : PR openfisca/openfisca-morocco #251 (AF 16 DH au 29/11/1963, date de publication du BO fr 2666, le 2-63-426 n'ayant pas de date d'effet ; 24 DH au 1/1/1966, 1007-65 ; salaire_minimum_mensuel 80 DH dès 1963 ; valeurs seulement, formules toujours à partir de 1979 ; pytest 680 ok, openfisca test 1059 ok) ; fusion par MasterSwords1. [x] Après fusion : ppg-tables (+ --capturer) — FAIT relais 102 : tbl-prestations-af commence au 29/11/1963 (16 DH) puis 1/1/1966 (24 DH), modèle @bc11ff3 ; instantané recapturé, TODO du qmd retiré, golden fr/prestations_sociales recapturé pour faire commencer tbl-prestations-af en 1963. FAIT (relais 80, décision Q117 a) : rapport d'activité DGI 2016 au corpus (~/data/policy-guides-sources/morocco/corpus/dgi/ra_dgi2016.pdf, ppg-collect, copie Wayback du 20/06/2024, original injoignable ; SHA256 c370e054…a56507 ; PR sources #3 fusionnée) ; roadmap prévenu. [ ] Clé de référence dgi-rapport-activite-2016 (à créer) quand le repère TVA 2014 entrera dans une page. OCR sommaires 1966-1978 : BO 2775 (981-65 : conseil d'administration CNSS, sans objet), 2806 (572-66 : indemnité journalière de maladie, sans objet), 2818 (convention franco-marocaine) vus ; OCR terminé (713 BO) : aucun modificatif du montant AF 1966-1978 ni du taux 1966-1972 (note-af-1966-1978.md, « Suite » ; indice fort, non preuve) ; § af-réformes inchangé (« aucun autre texte identifié »), TODO fr+ar mis à jour.

FAIT (relais 79) : openfisca-morocco 0.27.0 publiée (#239-#246) ; dépôt transféré à github.com/openfisca/openfisca-morocco (remote origin du clone local changé ; socle.toml et tables.yml pointent vers l'org) ; deploy et roadmap prévenus ; ceq-maroc monté (#6). tbl-prestations-af régénérée : commence en 1979 (paramètres de #241). [x] Restent : montants 1963 (16 DH) et 1966 (24 DH) à verser dans les paramètres (PR à openfisca/openfisca-morocco) puis ppg-tables (paramètres : PR #251, ligne relais 80 ; à vérifier : ppg-tables, la table site/fr/prestations_sociales/tables/af_cnss_evolution.md commence encore en 1979).
FAIT (relais 79) juriste-modif-af (note docs/notes/note-af-1966-1978.md) : 2-78-622 (BO 3469 p. 258, image) ne vise aucun modificatif du 2-63-426 (art. 3 « tel qu'il a été modifié », générique) ; 2-72-543 abroge le 1008-65 sans « tel que modifié » (indice d'absence de modificatif 1966-1972) ; 1008-65 art. 2 : 8 % sans partage employeur/salarié indiqué (art. 1 : 7,50 % = 5 + 2,50) ; le 2-60-312 avait été modifié avant 1966. Montant AF 1966-1978 et taux 1966-1972 : INDÉCIDABLES sans les sommaires. [ ] OCR en tâche de fond des p. 1-2 des 726 BO fr 1966-1978 (/tmp/ocr-sommaires-af/, script run.sh qui reprend où il s'est arrêté, fait.log ; ≈ 5 h, lancé le 26/12 vers 21 h 40) → grep « allocation », « sécurité sociale », « 2-63-426 », « 1008-65 », puis lire les textes trouvés sur l'image. [ ] Dahir 1-59-148 art. 19-20 (partage du 8 %) ; 2-60-312 et modificatifs 1960-1965 (BO 1960).
FAIT (relais 79) TVA ceq-maroc #7 : repère de calage = DGI, rapport d'activité 2016, « Indicateurs clés » p. 55 (copie Wayback, lu) : 2014, TVA intérieure nette 26 998 M DH (part État 18 899), TVA à l'importation 46 429, remboursements 5 404. [ ] Faire entrer le PDF au corpus (collecte, ~/data, accord) ; [ ] construire le calage (part des ménages dans l'assiette : comptes nationaux 2014 ; rapport DAM ENCDM / consommation des ménages).
[ ] (relais 79, signalé par deploy, lab-morocco 0.27.0 = 0 écart sur 297 cas) openfisca-morocco : AF mises à 0 pour un bénéficiaire de l'IPE et un retraité (remplit_condition_salaire_af exige un salaire) alors que l'art. 40 (loi 03-14, dès 2014-12) et l'art. 8 du 2-72-541 (réd. 2-82-667, 1983) les maintiennent → PR openfisca/openfisca-morocco #250 (fusion MasterSwords1 ; dispense dès 1983-01 pour pension vieillesse/invalidité CNSS, dès 2014-12 pour IPE ; [ ] non modélisés : rente AT/MP ≥ 70 %, enfants du travailleur ou pensionné décédé ; avant 1983 sans source). [ ] AMO sur les pensions absente du modèle (deploy) : sourcée côté guide (relais 101 ; seuil 2011 : décret 2-11-464, BO ar 5981 p. 4731 / fr 5984 p. 2207, versé fr + ar en santé, note-amo-pensions.md ; santé, tbl-sante-amo-cotisations — CNSS 4,52 % des pensions de base, décret 2-14-707 ; CNOPS 2,5 % borné 70-400 DH, décret 2-05-735 ; TNS 4,52 %, décret 2-18-623) ; PR modèle à porter quand les PR en relecture seront fusionnées. CLOS (relais 104, 30/12) : déjà modélisé en amont (amo.yaml, nœud pensions ; variables cotisation_amo_pension_cnss/_rcar), avec le décret 2-07-233 (seuil 500 DH, 1/8/2007) que le guide ignorait : guide corrigé (santé fr + ar, PR sante/amo-2-07-233 ; 1,85 % « en 2007 » était faux : 1,5 % en 2007, 1,85 % en 2016). Écarts de dates seuls (modèle 1/1/2006 et 1/10/2011 ; guide 18/8/2005 et 26/9/2011) : choix documentés de part et d'autre.

[x] FAIT (relais 85, voir plus haut) EN ATTENTE Mahdi (procédure détaillée en 5 étapes — réseau, curl, dépôt tel quel, contrôle `file`, signal — transmise à roadmap le 27/12 pour inscription comme tâche de Mahdi) (décision b, procédure notée le 27/12 ; data.gov.ma toujours en timeout d'ici, curl, web_fetch et API CKAN resource_show compris) — PROCÉDURE : (1) depuis une autre machine ou un autre réseau (partage de connexion du téléphone, VPN), ouvrir l'URL XLSX ci-dessous, ou la page du jeu sur data.gov.ma ; (2) déposer le fichier tel quel ici : ~/Téléchargements/evolution-du-salaire-plafond-du-rcar.xlsx (scp, clé USB ou courriel à soi-même) ; (3) dire à la session « XLSX RCAR déposé » ; elle calcule le SHA256, en tire site/fr/retraites/figdata/rcar-salaire-plafond.csv + .yml (provenance, SHA256), ajoute la clé et compare à openfisca. — Série RCAR salaire plafond 1978-2025 : seule source officielle repérée = jeu data.gov.ma « Évolution du salaire plafond du RCAR » (éditeur RCAR, ODbL, 15/10/2025 ; XLSX https://data.gov.ma/data/fr/dataset/d0aad243-3466-4f6f-bdd8-ef60be0803fe/resource/8cde71f5-77e1-4cab-8270-1a1e9bae45e0/download/evolution-du-salaire-plafond-du-rcar.xlsx) ; data.gov.ma en timeout depuis ce poste, XLSX absent de Wayback. À récupérer d'une autre machine → site/fr/retraites/figdata/rcar-salaire-plafond.csv(.yml, SHA256), clé proposée rcar-salaire-plafond-datagovma-2025 ; puis comparer à openfisca (salaire_plafond_annuel ; 1979-1981 = 36 000 selon issue #227, 1983 à vérifier). Décret 2-20-935 art. 36 (BO 7036 p. 2169, lu) : plafond « porté à la connaissance des intéressés » chaque 1er janvier → pas de texte annuel au BO.
FAIT (relais 78) : page ar des prestations — vocabulaire officiel des BO ar 2666 (1963), 3140 (1973) et 4159 (1992) lus sur l'image (note docs/notes/note-ar-af.md), citations de l'édition arabe ajoutées (bo-2666-1963-ar, bo-3140-1973-ar…), termes résolus marqués dans relecture-ar.md.
FAIT (relais 78) : décrets royaux 1007-65 (AF 16 → 24 DH au 1/1/1966) et 1008-65 (cotisation AF + maternité 8 % sans plafond ; autres 7,50 % plafonnés à 500 DH ; abroge 2-60-312) lus au BO fr 2778 (image ; note docs/notes/note-1008-65.md) ; l'inférence « 16 DH de 1963 à 1978 » est corrigée fr + ar ; clé bo-2778-1966. [ ] Restes : modificatifs 1966-1978 du 2-63-426 et 1966-1972 du 1008-65 (sommaires) ; partage employeur/salarié du 8 % à vérifier sur l'image ; décret 2-60-312 (1960) ; éditions ar BO 2666, 2778.
FAIT (relais 78) : § SMIG fr + ar — code du travail lu au BO ar 5167 sur l'image (art. 184, 356-358, 589 ; dahir 1.03.194 p. 3969 ; clé bo-5167-2003-ar ; « 191 h » = calcul, absent du code) ; barème de nourriture HCR 1989-1992 (décrets 2-89-447, 2-91-32, 2-92-486, BO 4012, 4084, 4159, lus sur l'image ; note docs/notes/note-avantages-nature.md) ; art. 40 : citation loi 03-14 (bo-6290-2014). [ ] Restes : BO 7383 (loi 02-24) à collecter pour l'art. 40 ; BO fr 5167 absent ; arrêté du 16/7/1949 et modificatifs hors 1989-1992 non lus ; éditions ar des BO 4012/4084/4159 (4084 → BO ar 4082) ; S.M.L. 1992 (2-92-316) à confirmer ; code du travail art. 360 non vu.
FAIT (relais 78) : Q87 a, état des lieux docs/notes/pib-long-maroc.md (une seule base locale, 2014 ; écarts = révisions d'édition, +0,005 à +1,52 % ; ratios tous en base 2014 via pib_composite(), sans rupture). [ ] DÉCIDÉ (Mahdi, 27/12, « je te suis » : accord ~/data) — collecter par le dépôt de sources (branche + PR, ppg-collect) : rétropolation HCP base 2014 1980-2013 (annoncée annuaire 2024 p. 632, fichier non localisé sur applications-web.hcp.ma/DCN), PIB bases 2007 et 1998, RappBase14.pdf, UNdata 1.1 (504)/WDI/WEO → puis annexe PIB long fr/ar (modèle senegal #100). [ ] Série cache ma.pib-normalisation déclarée serie_pib dans plan-macro.yml : DÉCIDÉ (Mahdi, 27/12) plus tard, avec la mise en place de socle.cache au Maroc (recommandation comptable-national). [ ] Cause de la révision −0,73 % du PIB 2021 (édition 2022) : documentaliste.
FAIT (relais 78) juriste-af-smig (note /tmp/note-af-smig-restes.md, à verser) : code du travail BO ar 5167 — art. 589 p. 4135 (image) entrée en vigueur six mois après publication ; art. 184 p. 4027 (OCR) 2 288 h/an ou 44 h/sem. hors agriculture (« 191 h » = 44×52/12, absent du code) ; art. 356-357 p. 4071 (OCR) SMIG par voie réglementaire. Art. 40 : dernière modification = loi 03-14 (BO ar 6290, p. 6811, image), rien après 2014 repéré. [ ] Relire 184, 356-357 sur l'image ; BO fr 5167 et BO 7383 (loi 02-24) absents du corpus → collecte ; décret AF agricoles (loi 26-79 art. 7) introuvable : sommaires fr 1993-2004, BO ar 1981-1995, visas du 2-08-358 ; durée du SMIG horaire avant 2004 (piste dahir 18/6/1936).
FAIT (relais 78) : AF 1963-1973 versées fr + ar (décret 2-63-426, BO 2666 ; décrets 2-72-541/543, BO 3140 ; clés bo-2666-1963, bo-3140-1973 ; golden recapturé ; sources-bo.md corrigé : collecte jusqu'à 1912). [ ] Restes : montants AF 1963-1996 à verser dans les paramètres puis ppg-tables (tbl-prestations-af commence en 2008) ; lignes 1963 et 1973 du registre engendré ; droit antérieur au 31/3/1961 et décret 2-60-319 (1960) non lus ; décret royal 1008-65 (taux avant 1973) introuvable aux BO 2775-2777 → chercher BO 2778+ ; éditions ar BO 2666, 3140, 4079-4095 et décrets 1994-2002 ; absence de modificatif 1964-1978 non vérifiée aux sommaires ; décret 2.08.357 (agricoles) lu partiellement ; clé pour le décret 2-79-692.
FAIT (relais 78) : ceq-maroc #5 — 45 rubriques TVA relues (docs/tva-2014-bornes-juriste.csv), 7 bornes resserrées (011, 753-759, 893), borne haute 7,38 → 7,27 % de la DAM ; 141/142 et 151/153/157/852 non retenus (prix non sourcé ; petits prestataires) ; garde-fou d'unité. [ ] Suite TVA : poids des sous-rubriques à 4 chiffres ou calage sur recettes TVA intérieure 2014 (source à trouver) ; réponse DGI 13/06/2014 (enseignement privé) à lire en source primaire.
[ ] Règle commune des modèles (roadmap, 26/12, issue de la Côte d'Ivoire) : REVENUS = entrées fournies par l'injecteur d'enquête ; IMPÔTS INDIRECTS (TVA, accises) = calculés par le cadre CEQ (ceq-maroc), pas par openfisca-morocco. Modèle : openfisca-cote-d-ivoire 2.4.0 (#123, tests/test_years.py avec OUTSIDE_MODEL = {impots_indirects}). À appliquer à openfisca-morocco #242 (test_years) quand on y retouche ; une variable de revenu sans formule pour certaines années se déclare en entrée.
FAIT (relais 76) : 5 BO ar 1987 (3870 bis à 3874) récupérés (relance des URLError, accord de l'auteur ; sources morocco PR #2) ; socle PR #222 (une relance remplace la ligne d'échec) ; ppg-core monté (09917bd). Restent au catalogue : 10 × 404, 1 non-pdf. openfisca-morocco #244 (titres des 13 nœuds sans description) et #245 (références datées : 7 → 2 ; [ ] reste la série RCAR des plafonds 1982-2025, sans référence annuelle, à son auteur).
[ ] Q87 a (roadmap, 26/12, tous pays) — séries longues du PIB : (1) affichage de toutes les séries rétropolées ensemble, sans raccord, écarts sur années communes en note (modèle senegal #100), EDEN/WDI/WEO en comparaison ; (2) ratios au PIB : normalisation PAR PÉRIODE (base officielle la plus récente couvrant l'année), ruptures marquées, aucun coefficient calculé ; (3) un relevé documentaire garde le PIB du même document. À appliquer quand le PIB long marocain sera traité. ÉTAT DES LIEUX (26/12) : docs/notes/pib-long-maroc.md — localement une seule base (2014, 2014-2025) ; rétropolation 1980-2013 annoncée (annuaire 2024 p. PDF 632), bases 2007/1998 et UNdata/WDI/WEO absentes du corpus → annexe non faite ; [ ] verser la rétropolation et les bases 2007/1998 au corpus (humain, ~/data) ; [ ] à trancher : série de cache ma.pib-normalisation en serie_pib de plan-macro.yml.
Séries EEP : plan-organismes.yml (forme retenue par roadmap, PR #104) → 0 avertissement.
FAIT (relais 75, 26/12) : #102 fusionnée ; nettoyage git : 57 branches locales et 65 branches distantes déjà fusionnées supprimées
(morocco : il ne reste que main) ; ceq-maroc et openfisca-morocco : aucune branche locale fusionnée. ppg-sanity : 0 erreur ; les
avertissements restants sont les faux positifs déjà signalés à roadmap (references.json vides par volume, « ligne 2008 » = ligne de barème,
dates d'effet futures, lien sante.gov.ma refusé), sauf 9 séries EEP non tracées (ma.eep_cmr_*, ma.eep_cnss_amo_*, ma.eep_cnss_rg_* :
cotisations, prestations, solde ; figures du volume caisses). [ ] À TRANCHER (comptable-national, pas urgent) : A. rattacher ces séries
dans plan-macro.yml (D.61/D.62 des caisses : demande un dispositif CNSS RG, que le plan écarte aujourd'hui) ; B. les déclarer
`controle_de` des agrégats D.61/D.62 du HCP (recoupement caisses ↔ comptes) ; C. demander au socle (roadmap) une catégorie « comptes
propres d'un organisme » que ppg-sanity reconnaîtrait. Recommandation : B si le recoupement est fait réellement, sinon C ; A plus tard,
quand le volume caisses aura son dispositif. openfisca-morocco : #211, #239 à #242 toujours ouvertes (MasterSwords1), pas de release ;
worktrees /tmp/wt-daf et /tmp/wt-years conservés jusqu'à fusion de #241 et #242.
DÉCISIONS de Mahdi du 26/12 (relais 74, recommandations suivies) : D-AF = B (paramètre de salaire minimum AF 1979-2008 + formule
datée, plafond 6 enfants) ; ceq-maroc reste PRIVÉ sous benjello jusqu'au premier résultat ; TVA lot 2 : part_formelle = 1 (borne haute,
dite) pour le premier résultat ; MANIFEST : retirer collecter.py des writers (transmis à roadmap, propriétaire du manifeste) ;
2-87-738 + 2-92-965 : section gouvernance à décider par l'architecte (volume caisses).
FAIT (relais 74) : Q62 test_years → openfisca-morocco PR #242 (fork) : IPE = 0 avant 2014-12 (débloque cotisations et IR 2007-2014),
ASD datée 2023-12 ; KNOWN_GAPS en cliquet (AMO < 2016, IS < 2023, retenue mensuelle < 2016, taxes locales < 2008, AF < 2008-07 fermée par
#241). ppg-core monté + ppg-sanity (PR #100) : faux positifs à signaler (references.json vides par volume ; « ligne 2008 » ; dates d'effet
légales). [x] ceq-maroc PR #2 fusionnée (table TVA 2014, tva.py, déciles xtile, tableau 5 : 0/63 hors tolérance), jeu figé régénéré.
Premier calcul (NON publiable) : TVA incluse / DAM de 3,7 % (D1) à 4,4 % (D9), 4,2 % (D10) ; 22,9 MMDH ; MAIS 25,9 % de la DAM en
rubriques « mixtes » sans taux. [ ] Lot 1 suite : répartir les 62 rubriques mixtes (nomenclature à 4 chiffres, parts à documenter) et
trancher les 55 indécidables (produits agricoles bruts, enseignement privé, cafés) ; ensuite calage sur les recettes de TVA intérieure 2014.
  DÉCIDÉ (Mahdi, 26/12) : méthode A (bornes). FAIT (relais 76) : ceq-maroc PR #3 (main 9145e90), `tva_par_menage_bornes` ; rubriques sans taux encadrées par 0-20 % tant que `taux_min`/`taux_max` ne sont pas renseignés ; premier intervalle : TVA incluse 4,17 à 8,49 % de la DAM (22,9 à 46,6 Md DH), détail par décile dans ceq-maroc docs/tva-2014-sources.md. FAIT aussi (relais 76, ceq-maroc #4) : méthode B, premier pas — bornes resserrées pour 19 rubriques d'après les notes de la table ; intervalle 4,26 à 7,38 % de la DAM (23,4 à 40,5 Md DH). [ ] Suite (méthode B) : 45 rubriques encore à [0 ; 20 %] ; resserrer rubrique par rubrique (notes de la table, sous-rubriques à 4 chiffres) ; recherche ralentie.
morocco PR #101 : rendu local de la page Contribuer retiré (commité par erreur dans #100 via git add -A) et ignoré.
[ ] AMO avant 2016 dans openfisca-morocco (historique 2005-2016 à sourcer ; recherche ralentie par l'auteur).
FAIT (relais 74) : D-AF option B → openfisca-morocco PR #241 (fork) : `salaire_minimum_mensuel` 80 DH au 1/1/1979 (2-78-622 art. 2,
BO 3469 p. 258, art. 4 effet 1/1/1979) puis 500 DH au 21/3/2002 (2-01-2722, BO 4988 p. 159, en vigueur à publication), lus sur image ;
formule datée ; plafond 6 enfants depuis 1979. CHOIX NOTÉS : non modélisés = 4 enfants non déclarés du régime antérieur (sous-estime les
familles > 6 enfants avant le texte de suppression, non identifié), réserve 1961, salaire moyen des saisonniers. PR sur main (l'historique
AF 1979-2008 y est depuis 0.25.0 ; pas d'empilement sur #211). MANIFEST collecter.py : transmis à roadmap (intercom 26/12).
[x] FAIT (relais 75) : section #sec-caisses-cnss-tutelle versée fr + ar (art. 1, 6-12, 29-30 du dahir d'origine lus : BO 3121 p. 1150-1153 / ar p. 2178-2182 ; 2-87-738 BO 3940 p. 152 / ar p. 415 ; 2-92-965 du 29/4/1993, BO 4203 p. 191 / ar p. 791 ; clés bo-3940-1988[-ar], bo-4203-1993-cnss[-ar]). CORRECTION : 2-87-738 art. 1 vise les art. 1, 6, 10, 12, 29 et 30 (et non 80 : lu sur l'image). Reste : rédactions postérieures des art. 6-12 (lois 17-02, 02-24), non lues.
[x] FAIT (relais 77, non commité) : #sec-caisses-cnss-tutelle prolongée fr + ar, 1977-2025 (dahir-loi 1-77-185 ; loi 17-02 art. 6, 7, 9 ; loi 02-24 art. 5, 6, 7, 8, 9, 12, 13, 14 ; décret 2.25.641 ; arrêté 2815.25), tableau étendu (tbl-caisses-cnss-tutelle, 1977-2025) ; réf. bo-3387-1977, bo-7458-2025-ar, bo-7468-2025-ar (fr + ar) ; relecture-ar.md complété. Texte plein des art. 6, 7, 9 attribué aux consolidés (ACAPS, Adala).
FAIT (relais 92) : (b) présidence → dahir 1-77-185 art. 1 par déduction (aucun texte propre, aucune délégation lue ; presse kech24 4/9/2026 : ministre de l'économie et des finances) ; (c) vigueur 1/4/2025 (BO 7383 du 3/3/2025), conditions de nomination 1/12/2025 (décret 2.25.641, BO 7458) ; réserve des art. 7-12 = transitoires des pensions ; (i) note de bo-7383-2025 complétée ; (a) édition fr de 02-24 absente du corpus fr 2025 et de sgg.gov.ma (7395-7405 en 404). Juriste du 28/12. [ ] Décision de délégation de la présidence ; loi 69-00 non lue.
[ ] CNSS gouvernance, restes [relais 95, vérifié : (b), (c), (i) FAITS, (a) absente du corpus, cf. ligne relais 92 ci-dessus ; (a) recherchée le 29/12 au catalogue fr rebâti (gazette.sqlite, 24 BO fr 2025 de 7366 à 7466 : titres « 02-24 », « 1-25-02 », « 2-25-641 », « 2815-25 », « sécurité sociale ») : absente des sommaires indexés ; restent (d)-(h)] : (a) édition fr de la loi 02-24 (BO fr 73xx, ~avril 2025) et éditions fr du décret 2.25.641 / arrêté 2815.25 ; (b) qui désigne le président du conseil depuis 02-24 (art. 8 muet ; 1-77-185 ?) ; (c) date d'entrée en vigueur de la gouvernance 02-24 (art. 14, « sous réserve des art. 7 à 12 ») ; (d) arrêté 2815.25 : noms complets des centrales et nombres à confirmer sur l'image p. 9968 ; (e) BO 3387 ar p. 2701 non lu ; (f) contexte des lois 17-02 et 02-24 (exposés des motifs) ; (g) termes ar à glossaire (وصاية الدولة, الإدارة, لجان متخصصة…) : terminologue ; (h) URL BO ar 7458/7468 non testées ; (i) note de bo-7383-2025 (« Article 53 nouveau » seul) à compléter (art. 1-6, 14).
FAIT le 2026-12-26 (relais 73) : openfisca-morocco #239 (dividendes 10 % 2007-2012 / 15 % au 1/1/2013, LF 115-12) et #240
(calendrier SMIG textile, suite de #229) ouvertes depuis le fork benjello (droits redescendus en lecture ; droits par l'org openfisca après
transfert ~28/12) ; guide PR #97 (textile 2011-2013) ; openfisca-data-manager PR #19 → **7.7.0 publiée** (MOD-19 étape 1 : Injector,
ColumnSpec, échantillon synthétique, point d'entrée `openfisca_data_manager.injectors`) ; note `encdm-2014-genealogie.md` (déplacée le 27/12 dans roadmap privé, docs/notes/donnees/morocco/, Q134 a) ;
**dépôt privé benjello/ceq-maroc** (MOD-19 étape 2) : injecteur `morocco:encdm:2014`, 383 totaux de la note technique HCP reproduits
à 1e-6, conservation 303 rubriques = DAM à 2 DH (arrondi), jeu figé écrit sous ~/data/morocco/hcp/derive/encdm-2014 (fiche.json, CI verte).
[ ] Signal relock (relais 76 : #239 à #243 toutes vertes — l'échec de #241/#242 était ruff format, corrigé et poussé sur le fork ; fusion laissée à MasterSwords1, qui fusionne et publie lui-même ; worktrees /tmp/wt-daf et /tmp/wt-years supprimés sur consigne, commits sur les PR du fork) : quand openfisca-morocco publie une release contenant #211 et #240 → prévenir deploy ET roadmap (deploy attend).
[x] Q60 (feu vert roadmap 26/12) : `ppg-move --apply` official-gazettes/morocco → policy-guides-sources/morocco/corpus/jo (12 734 fichiers,
32,34 Go, mêmes inodes ; df : +1 Mo) ; `--verify` : seul provenance.csv a un lien unique (réécrit par git au pull, même SHA256) ;
ppg-repath table : 0 missing ; chemins cités réécrits (sources-bo.md, notes documentation TNS, agents herites + ppg-agents) ; entrée
MANIFEST ajoutée, ancienne entrée marquée ANCIEN CHEMIN ; dépôt de sources morocco PR #1 (corpus/** ignoré, corpus/jo/provenance.csv
versionné). Ancien chemin GARDÉ : suppression après passe A vérifiée + accord de l'auteur. Les notes datées (backlog) gardent l'ancien chemin.
FAIT (INF-16, Q269 d, 28/12) : mena/corpus/maroc déplacé par ppg-move (liens durs, 422 fichiers) vers morocco/corpus/national-sources ; citations recâblées. [ ] 201 binaires non catalogués (lacune antérieure) ; ancien chemin gardé jusqu'à la passe A et l'accord de l'auteur ; aplatir le dépôt morocco actuel (PDF à la racine) vers corpus/<producteur>/. SHA256SUMS à supprimer après conversion
(Q83 a : ppg-catalog from-sha256sums, check propre, core#195 fusionnée ; accord par data-guard).
[x] mena : backlog + registre non commités (118e, CST PLF 2025) → PR mena #5 fusionnée, copie à jour (signalé par jordan).
[x] (relais 74, ceq-maroc PR #1) Lignage (lignage.py + LIGNAGE.md, check_steps/orphans en test) ; rubriques.csv (303 libellés,
nomenclature hcp.ma/file/231077, coupures de cellule recollées) ; 59 valeurs des tableaux 1, 3, 4 de hcp.ma/file/229767 reproduites à
l'arrondi : DAMP = Σ(DAM/taille × coef_indiv)/Σ coef_indiv ; coefficients budgétaires pondérés coef_indiv/taille sur toute la DAM, « autres »
= groupes 8+9 et résidu à 100 de la publication. Jeu figé régénéré (+ resultats_publies.csv, lignage.json).
[x] MOD-19 lot 1 FAIT (ceq-maroc main : src/ceq_maroc/incidence/tva_2014_rubriques.csv, docs/tva-2014-sources.md ; PR #2 et #3 fusionnées) ; la suite vit sous « Lot 1 suite ».
[ ] MOD-19 lot 2 compensation : note docs/notes/compensation-2014-unitaires.md (documentaliste, 26/12, versionnée) ; à valider avant tout calcul d'incidence de la compensation.
  EN RELECTURE (relais 110, 30/12, demande roadmap « étape 1 ») : benjello/ceq-maroc#11 (NE PAS fusionner : relecture de
  l'auteur, Q339 a) — TVA + compensation par décile de DAMP, format CEQ ; charges 2014 butane 13,5 (PLF 2024 p. 35, image),
  sucre 3,4 et FNBT 1,3 MMDH (PLF 2016 p. 24 et 29, d'après la note ci-dessus, texte). Reports :
  Relations (30/12, 07 h 26) : envoi DEPF 2027-01-14-2 SUSPENDU (date à décider par l'auteur) ; rien ne l'attend :
  MOD-19 et le lot 2 avancent, montants sucre/farine marqués « non vérifiés sur l'image » en attendant.
  [x] (relais 116, 30/12 soir) PLF 2016 p. 24 (PDF 27) et 29 (PDF 32) RELUES sur l'image : sucre 2014 consommation 3,4 / importation −0,2 / total 3,2 ;
      FNBT 1,3 (blé 0,5, magasinage 0,3, total 2,2) ; versé au corpus (sources-morocco #12) ; doc ceq-maroc#16 (À RELIRE, ne pas fusionner, Q339 a).
      Ancien libellé : relire PLF 2016 p. 24 et 29 sur l'image et le verser au corpus (finances.gov.ma 403, Wayback 429 le 30/12, réessayé 30/12 à 08 h : Wayback 429 sur les deux copies, chambredesrepresentants.ma 403) ;
  [ ] farine 013 : part de farine nationale par décile ; primes blé / sucre brut (pain, produits sucrés) non réparties ;
  [ ] dépense butane déclarée 28 % au-dessus de 79 DH/bonbonne à 40 DH : à expliquer ;
  [ ] part informelle de la TVA (borne haute aujourd'hui).
[x] MOD-19 étape 2 : benjello/ceq-maroc#14 FUSIONNÉE par l'auteur (30/12, 07:37Z) ; worktree /tmp/ceq-maroc-etape2 retiré. Reports ci-dessous. — IR salaires et
  pensions, cotisations CNSS/CMR/AMO salariales et patronales imputées depuis la DAM (parts égales entre percepteurs, brut par
  inversion ; IR et CNSS lus dans openfisca-morocco 0.27.0 ; statuts calés sur les cotisants ACAPS 2014 ; scénarios rang /
  uniforme). IR salaires 23,8 / 19,6 MMDH, 81-83 % au D10 ; doc ceq-maroc docs/directs-2014-sources.md. Reports :
  [x] retenue CMR 2014 = 10 % + 10 % (loi 60-03 : 8 % 2004, 9 % 2005, 10 % 2006 ; art. 16, 19, 24 bis — l'art. 11 définit
      l'assiette ; BO fr 5210 p. 716, ar 5207 p. 1877 ; 7 % en 1971, BO ar 3087 bis p. 3398 ; tout lu sur l'image) → guide
      § sec-retraites-cmr fr + ar (PR relais 112). Contribution de l'État avant 2004 : FAIT relais 114 (loi 19-97, BO fr 4518 p. 891-892 / ar p. 3743-3745,
      images : art. 24 bis = 7 % des émoluments de base, art. 11-3° primes permanentes, retenue supplémentaire 4 %, effet 1/6/1997 ;
      § sec-retraites-cmr fr + ar). [ ] Origine de l'art. 24 bis avant 1997 : non trouvée (LF 1990, BO 4027, OCR p. 3-30 : rien
      sur les pensions) ; à reporter dans ceq-maroc (CMR_2014 « vérifié ») avec le recoupement ;
  [x] minimum mensuel CNSS 2014 = 1 000 DH depuis le 1/7/2011 (décret 2-11-342, BO 5959 ; déjà au guide, volume retraites,
      § sec-retraites-cnss-revalorisation) : le seuil supposé par ceq-maroc est le bon ;
  [ ] IR salaires 2014 : aucune ventilation de l'IR par catégorie au guide ni au corpus (ra_dgi2016 muet) ; rapport d'activité
      DGI 2014 (tax.gov.ma : page anti-robot le 30/12 ; Wayback vide) et DGI 2015 (finances.gov.ma : délai dépassé) à réessayer ;
      Relais 116 : Wayback « available » vide pour finances.gov.ma/Publication/dgi/{2014,2015,2016}/ra_dgi{2013,2014,2015}.pdf ; CDX 429.
  [x] recoupement ACAPS 2014 (30/12, script /tmp/recoup-acaps/recoup.py, hors dépôt), imputé rang / uniforme contre ACAPS (MDH) :
      CNSS pensions (3,96 + 7,93 % plafonnés) 16 010 / 12 738 contre 19 444 ; CMR + RCAR 20 906 contre 18 151 (+15 % :
      assiette = brut entier, RCAR à 10 + 10 %) ; AMO CNSS 9 677 / 7 402 contre 4 442 (cotisations ; ressources totales
      6 571) ; CNOPS 5 061 contre 4 628. À expliquer : les assiettes implicites ACAPS se contredisent (AMO 4 442 / 4 % ≈
      111 MMDH non plafonnés, pensions 19 444 / 11,89 % ≈ 164 MMDH plafonnés) — majoration 1,5 % hors « cotisations » ?
      rapport annuel CNSS 2014 (masse salariale déclarée) à lire ; verser le recoupement à ceq-maroc docs/directs-2014-sources.md (PR, Q339 a) ;
  [ ] modèle (signalement, Q357 b) : AMO salariés absente avant 2016, pas de CMR ni de CNOPS, seuil AMO des pensions absent ;
  [ ] indépendants (IR professionnel, forfaits), militaires, CIMR ; variante d'incidence des charges patronales (étape 4).
FAIT le 2026-12-25 (session relais 59) : core PR #82 (surcharge [libelles.<langue>] avec trace) ; PR #58 (barème IR ar,
libellés du CGI) ; #59 (RCAR 1977 : dahir 1-77-216 + décret 2-77-551, fr + ar, vocabulaire du BO ar 3389 مكرر) ; #60 (art. 61
abrogé, loi 17-02) ; #61 (minima 1996/2002, loi 19-96, glossaire invalidite / pension-survivants / salaire-reference) ; #62
(revalorisation 1993, décret 2-91-717). Ticket openfisca-morocco #203 : ouvert, sans réponse (25/12).
FAIT le 2026-12-25 (relais 60) : AF art. 40 (loi 17-02) cité au BO, rédaction elliptique (fr : bo-5266-2004 p. 2057 ; ar :
bo-5263-2004-ar p. 3878 ; images lues) ; décret 2-91-718 (sec-cotisations-sociales-taux-1993, tbl-cotisations-taux-cnss-1993,
paliers 1993-1995, plafond 5 000 DH ; BO 4188 p. 46-47, image). Reste : taux entre 1972 (décret 2-72-543 modifié par 2-78-623) et 1993,
et de 1995 à 2002 (non cherchés).
FAIT le 2026-12-25 (relais 60, suite) : C (AF) — rédaction d'origine de l'art. 40-41 (dahir 1972, BO 3121 p. 1153-1154 / ar p. 2183-2184,
images) : 4 enfants non déclarés admis, pas d'interdiction du double versement ; art. 1 (p. 1150) : le dahir 1-59-148 du 31/12/1959 institue
le régime (texte de 1959 non lu ; BO fr 1960 accessibles sur sgg, numéro du BO non trouvé dans 2462-2464). B (TNS) — section
sec-retraites-tns fr + ar (loi 99-15 BO 6632, décrets 2-18-625, 2-21-928, 2-22-208 ; note docs/notes/documentation/retraites-tns.md).
Restes B : [x] décret 2-18-622 versé le 25/12 (relais 61 : art. 10-11, catégories ; il ne fixe AUCUN revenu forfaitaire ; annexe complétée par 2-21-930, cat. 15-19) — reste : revenus forfaitaires dans les décrets sectoriels 2-21-749, 2-21-751, 2-22-337, BO du 2-19-763, BO 6919/7050 ; décrets frères du 29/11/2021 (2-21-749 CPU, 2-21-751, 2-21-529,
2-21-530, 2-21-752, 2-21-929, 2-21-930) ; arrêtés des Finances (coefficients, valeur du point) ; loi modifiant la 99-15 (art. 14 al. 3 cité
par le 2-21-928, absent du texte de 2017) ; pages ar de la loi 99-15 (7204 et s., à reconfirmer).
Restes courts : modificatifs RCAR 1977-2021 ; terme ar « الأجرة المرجعية » (non sourcé).

FAIT le 2026-12-25 (relais 64, suite) : BO 3469 du 25/4/1979 (fr p. 258-259, ar p. 1202-1203, images ; OCR des sommaires 1978-79, sans
couche texte) : 2-78-622 (AF 36 DH/enfant au 1/1/1979, salaire ≥ 80 DH, réserve des droits au 31/3/1961, abroge 2-63-426 du 11/11/1963) ;
2-78-623 (cotisation AF 10 % au 1/1/1979) ; 2-78-624 (revalorisation des pensions au 1/7/1978 : 1,4 / 1,2 / 1,1 / 1,06) ; versés fr + ar
(AF : tableau des étapes + § 1972-2004 ; cotisations § taux-1993 ; retraites § revalorisation) ; réf. bo-3469-1979, bo-3469-1979-ar.
FAIT (même relais) : BO 3521 du 23/4/1980 (fr p. 272-273, ar p. 504-505 ; rectificatif BO 3525 fr p. 346, ar p. 646 ; images) : 2-79-691
(AF : part en espèces 36 DH + part en nature, aide sanitaire familiale 300-800 DH/an selon 1-6 enfants ; 80 DH ; abroge 2-78-622) ; 2-79-692
(plafond 3 000 DH, cotisations des art. 2-3 du 2-72-543) ; versés fr + ar ; réf. bo-3521-1980(-ar), bo-3525-1980(-ar). [x] 2-79-689 : SMIG
1,96 DH/h au 1/1/1980 (table SMIG du volume prestations commence en 2004 : série SMIG antérieure à construire ?).
FAIT (même relais) : figure F1 AF (montants par rang, courants 2008-2025, DH de 2025 2017-2025 ; tableaux_ma.af_montants_*) ; uv.lock :
ppg-core monté (core#108 ; ppg-agreement : non mesurable ici, pas de dispositifs/).
Restes : [x] décret 2-63-426 (1963) et texte de la condition de salaire d'avant 1979 (vérifié relais 102 : site/fr et ar/prestations_sociales, tableau des étapes, clé bo-2666-1963) ; [x] modifications du 2.79.691 1980-2008, sort de la
part en nature après 2008 (relire BO 5649 ar, texte image, couche texte inutilisable) (vérifié relais 102 : § « En juillet 2008 » de site/fr/prestations_sociales, part en nature disparue, bo-5649-2008) ; [x] (FAIT relais 103, PR cotisations/taux-1979-1993 : taux 1979-28/2/1993 reconstitués au volume cotisations fr + ar — AF 10 %, court terme 0,66 %, long terme 5,04 %, plafond 1 000 puis 3 000 DH par le 2-79-692 lu sur l'image BO 3521 p. 273, sans date d'effet ; indice, non preuve : seuls 2-78-623 et 2-79-692 modifient le 2-72-543 aux sommaires OCR 1979-1993) taux AF 1972 et 1979-1993 (à vérifier : 1972 versé, 2-72-543, bo-3140-1973 ; 1979-1993 : voir ligne « 1979-2002 aucun texte vérifié ») ;
[x] revalorisations 1979-1993 (CLOS relais 91, ligne RCAR ci-dessus ; vérifié relais 102) (dépouillement OCR des sommaires 1979-1992 lancé : /tmp/somm, script run.sh).

EN COURS (relais 64 → 65) : dépouillement OCR des sommaires BO fr 1980-1992 (/tmp/somm) → modificatifs 2-72-543, 2-79-691, revalorisations ;
repérés : BO 3572 (1981, loi 26-79 étendant le régime aux exploitations agricoles et forestières, dahir 1-81-178, p. 214), BO 3526 (1980, SMIG :
pourboires, avantages en nature, 2-79-513), BO 3623 (1982, 2-81-619, idem), BO 3627 (1982, 2-82-561 : revalorisation du SMIG, p. 288).
FAIT (relais 65) : BO 3670 (2/3/1983, fr p. 196-197, ar p. 360-361, images) : 2-82-667 récrit l'art. 8 al. 1 du 2-72-541 (AF pour enfants de
pensionnés invalidité/vieillesse, rente AT ≥ 70 %, travailleur ou pensionné décédé ; né ≤ 300 j ; effet 1/4/1983) ; toujours en vigueur (recueil
CNSS 2024 p. 79-80) ; versé fr + ar (tableau des étapes, étape 3 du calcul, § 1972-2004) ; réf. bo-3670-1983(-ar). Repéré au recueil : art. 12 du
2-72-541 modifié par 2-85-853 (19/1/1987) et 2-91-52 (BO 4088, 6/3/1991) — objet à lire.
FAIT (relais 66) : BO 3675 (6/4/1983, fr p. 241, ar p. 619-620, images) : 2-82-197 récrit l'art. 5 du 2-79-691 (saisonniers : droit toute
l'année si salaire mensuel moyen = 1/12 des salaires cotisés de l'année précédente ≥ seuil ; effet rétroactif 1/1/1982). ÉCART ENTRE ÉDITIONS :
seuil 84 DH en ar (« أربعة وثمانين »), 80 DH en fr — écrit tel quel dans les deux langues. Versé fr + ar (tableau des étapes, § 1972-2004).
Dépouillement des sommaires 1983-1986 (suite) : BO 3766 (2/1/1985, p. 36) loi 7-84 (dahir 1-84-195) : art. 76 du dahir 1-72-184,
prescription du recouvrement en 4 ans à compter du relevé de compte annuel ; remise des majorations de retard si apurement avant le
31/12/1985 ; effet 17/1/1985 — [x] versé (relais 70, § recouvrement) ; BO 3825 (1986, p. 86) : texte d'application de
l'art. 2 de la loi 7-84 (non lu). SMIG (décision 4 de Mahdi) : 2-83-604 (BO 3691 bis, 1983), 2-85-58 (BO 3768, 14/1/1985), 2-85-679
(BO 3801, 1/9/1985, p. 323). Conventions bilatérales (BO 3725, 3727, 3729 : avenant France 1965, Suède…) : hors champ pour l'instant.
Toujours aucun modificatif du 2-72-543 (taux) dans les sommaires 1980-1986.
FAIT (relais 69, PR #87, 08d87f1) : décret 2-85-853 (BO 3885 fr p. 112 / BO ar 3884 p. 355) : minimum allocation au décès 6 000 DH
au 1/5/1987 ; décret 2-91-51 (BO 4088 fr p. 105 ; éd. ar non trouvée dans BO ar 4086-4090) : AF 80 DH (trois premiers) / 36 DH au
1/1/1991 → ligne 2008 corrigée (80 → 200 DH) ; ppg-core 49caf11 (≥ e19a8a8, `ppg-collect --list`). Décisions de Mahdi du 25/12
(recommandations suivies) : 1 A encadré AF secteur public ; 2 déjà fait par roadmap (INF-10) ; 3 FAIT au socle (#157, `ppg-collect
--list`, appel dans le relais) — retrait de collecter.py des writers du MANIFEST : transmis à roadmap le 26/12 (voir tête) ; 4 A SMIG depuis 1980 ;
6 A historique AF dans openfisca-morocco (attendre le dépouillement 1993-2008, sinon la valeur 1991-2008 peut être fausse).
Repérages SMIG (sommaires) : BO 3471 (1979), 3691 bis (2-83-604), 3768 (2-85-58), 3801 (2-85-679), 3923 (2-87-764), 3992 (2-89-247),
4049 (2-90-349) ; avantages en nature : 4012 (2-89-447), 4084 (2-91-32), 4159 (2-92-486). Dahir 1-72-184 modifié : BO 3940
(décret 2-87-738), 4183-bis (loi 2-91) ; BO 4055 (loi 47-90, prescription des créances CNSS). Versés : 3940, 4183-bis (court terme), 4055 et les 13 décrets SMIG (relais 70, 24-26/12) ; [x] avantages en nature (4012, 4084, 4159) non versés (versés : § salaire minimum, docs/notes/note-avantages-nature.md, clés bo-4012-1989, bo-4084-1991-nature, bo-4159-1992 ; vérifié relais 102).
[x] (relais 73, PR smig-textile-2011) Guide, tableau SMIG : décret 2.11.247 art. 3 (BO ar 5959 p. 3306-3307, image lue 26/12) — SMIG textile et habillement 10,91 (1/7/2011),
11,17 (1/12/2011), 11,44 (1/7/2012), 11,70 (1/12/2012), 11,97 (1/7/2013), 12,24 (1/12/2013) ; à ajouter à la phrase sur le textile.
Relectures openfisca-morocco postées le 26/12 (demande roadmap ; rien fusionné) : #211 COMMENT (pension minimale CNSS modifiée : 500 DH 2002-2008,
1 000 DH 2011-2022 ; relock du lab), #219 REQUEST_CHANGES (référence dividendes déplacée ; dividendes à 10 % en 2007, CGI 73-II-B-2°, BO 5487 bis
p. 36 → valeur 15 % fausse 2007-2012), #220 #221 COMMENT, #228 #230 a posteriori, #229 correctif textile demandé. Suivre les réponses du contributeur.
[x] (relais 73) Hausse des dividendes à 15 % : LF 115-12 art. 7-I (73-II-B-2° abrogé, 66-I-A passé au C-3°, BO 6113 bis p. 3025) et 7-II-10 (produits versés dès le 1/1/2013, p. 3035), lu sur image. openfisca-morocco PR #239 (dividendes) et #240 (calendrier textile, suite de #229) ouvertes DEPUIS LE FORK benjello (droits redescendus en lecture ; roadmap : droits par l'org openfisca après transfert, ~28/12). Après fusion + release de #211 et #240 : prévenir deploy ET roadmap pour le relock du lab. Points des relectures non relus : voir les relectures sur GitHub.
Note d'options CNSS/DEPF/DGI : docs/notes/options-premiere-administration.md (reco DEPF), envoyée à roadmap.
FAIT (relais 72, suite, PR #95 a5cc0b3) : SMIG 1992 — décret 2.92.316 du 4/5/1992 (BO ar 4151 p. 585-586, image : 6,60 DH/h, 34,18 DH/j
payables en argent dans l'agriculture, effet 1/5/1992) ; ligne au tableau SMIG fr + ar ; édition fr non trouvée (fr 4149-4157 parcourus).
Repéré par le décret 2-92-486 du 26/6/1992 (BO fr 4159 p. 323 : valeur de la nourriture dans l'hôtellerie pour le calcul du salaire minimum,
barème en multiples du SMIG ; non versé). Étude Q26 de mutualisation CEQ : docs/notes/etude-mutualisation-ceq.md (reco B allégée ; résumé
envoyé à roadmap). Décisions roadmap : Q27 a (2014 : Tayssir, RAMED ; ASD et AMO Tadamon au lot 7), Q28 a (entrées sous
~/data/morocco/hcp/derive/encdm-2014/, écrivain ceq-maroc), Q29 b (HCP après le lot 2) ; Q26 en attente de l'auteur.
[x] openfisca-morocco : SMIG horaire 1979-2000 (14 décrets du tableau du volume) → PR #243 (fork, relais 76) ; SMIG mensuel toujours depuis 2004-07 (base 191 h du code du travail). [ ] Reste : durée de référence avant 2004 (48 h ?) à sourcer si un SMIG mensuel antérieur devient utile.
[x] Décret 2-92-486 (pourboires, avantages en nature, 1992) : à verser au § salaire minimum si utile (versé : site/fr et ar/prestations_sociales, bo-4159-1992 ; vérifié relais 102).
FAIT (relais 72, PR #94 02550b3) : BO 5248 (arrêté 1392-04 du 5/8/2004, p. 1973 / ar 5237 p. 3066 : SMIG 9,66 DH reporté au 1/1/2005 dans le
tourisme, textile, cuir, industries alimentaires ; phrase sous le tableau SMIG fr + ar) ; décret 2-93-1 (BO 4203 p. 191-192 / ar 4203 p. 792 :
régime étendu aux salariés de l'artisanat, AF comprises, au 1er jour du 13e mois après la publication du 19/5/1993 ; ligne au tableau des étapes
et § fr + ar). Repéré au même BO : décret 2-92-965 (p. 191 / ar p. 791-792) abroge les art. 1-2 du 2-87-738, attributions rendues au ministre
de l'emploi → à joindre à la décision 2-87-738 (gouvernance). Sommaires fr 1981-1992 (/tmp/somm) relus : aucun texte fixant la date des AF
agricoles (loi 26-79 art. 7) ; piste suivante : éd. ar 1981-1995 ou sommaires fr 1993-2004. MOD-19 : plan proposé à roadmap
(docs/notes/plan-mod19-incidence-ceq.md) ; décisions Q26-Q29 dans la file de l'auteur côté roadmap ; aucun calcul avant réponse, lot 0
(inventaire des entrées) possible en lecture seule.
FAIT (relais 71, PR #91 b977c3e, #92 3ad0068, #93 ; openfisca-morocco#226 fusionnée, v0.25.0 publiée par le CD) : sommaires BO fr 1993-2008
relevés (/tmp/somm ; le corpus fr est complet : l'édition de traduction ne paraît qu'un numéro sur 2 à 4, vérifié par 404 sur sgg.gov.ma) →
aucun modificatif du 2-79-691 en 2004-2008 ; 2-08-358/359 absents des sommaires fr 2008 ; note du tableau des étapes corrigée. Décret 2-04-789
(agents publics : enfants de 21 ans au plus au 1/1/2005, BO 5278 bis p. 2214 / ar 5278 p. 4257) → encadré. Décret 2-01-2723 lu sur l'image
(7,50 % AF ; 1 % CT 0,67+0,33 ; 11,89 % LT 7,93+3,96 ; plafond 6 000 DH ; effet 1/4/2002 calculé) → § cotisations 2002. Loi 20-02 (art. 19 :
pourboires dans l'assiette sauf hôtels et résidences touristiques classés ; BO 5030 p. 822 / ar 5029 p. 2266, « الحلوان » ; écart fr/ar
noté) → cotisations. Décret 2-96-319 cité sur BO 4418 p. 635 (effet 1/1/1996). Loi 26-79 (BO 3572 p. 217-218 — et non 214 — / ar p. 464-465 :
extension aux salariés agricoles ; AF à une date fixée par l'administration) → ligne du tableau + § réformes. Loi 19-96 : déjà au volume
retraites (survivants). openfisca-morocco : montants AF 1979-2008 dans cnss.yaml (36/54/80/100/150 ; 4-6 : 36 depuis 1979) ; condition de
salaire pré-2008 non modélisée (voir décision D-AF ci-dessous).
[x] (relais 78) Texte fixant la date d'application des AF aux salariés agricoles : décret 2.08.357 du 9/7/2008 (BO ar 5649 pp. 2234-2235, image) — 1/7/2008, cotisation de l'industrie et du commerce ; versé fr + ar (note docs/notes/note-af-agricoles.md). [ ] Absence d'acte antérieur non prouvée (sommaires fr 1993-2004, ar 1981-1995) ; BO fr 5649 absent.
FAIT (relais 70, PR #88 6122c3f, #89 d450fff, #90 1a39fd6) : encadré AF agents publics (décret 2-87-702 + arrêté 3-87-140, BO 3923 p. 52 —
et non 53 — / ar 3922 p. 1343 : 54/36 DH au 1/1/1988) ; SMIG/SMAG 1979-2000 (13 décrets lus BO fr : 2-79-216, 2-79-689, 2-82-561, 2-83-604,
2-85-58, 2-85-679, 2-87-764, 2-89-247, 2-90-349, 2-91-33, 2-94-343, 2-96-678, 2-00-525 ; montants vérifiés sur l'image ; éd. ar non lues) ;
AF : 100 DH au 1/7/1994 (2-94-529, BO 4268 p. 401-402), 150 DH au 1/7/1996 (2-96-808, BO 4436 p. 785-786), condition de salaire 500 DH au
21/3/2002 (2-01-2722, BO 4988 p. 159 ; réserve 1961 non reprise) ; § recouvrement des cotisations (lois 7-84 BO 3766 p. 36, effet 1/1/1985 —
et non 17/1 ; 1-86 BO 3825 p. 86, report au 30/9/1986 ; 47-90 BO 4055 p. 395, cotisation libératoire 0,50 %). Registre de traduction recalé.
Restes : [x] sommaires 2004-2008 (relais 71) ; [x] openfisca-morocco : historique
AF (36 DH 1979 ; 54 DH 1988 ; 80 DH 1991 ; 100 DH 1994 ; 150 DH 1996 ; 36 DH rangs 4-6 depuis 1979 ; condition 80 DH puis 500 DH 2002 —
structure différente de la part du SMIG 2008, à décider) ; [ ] éditions arabes des décrets AF/SMIG 1991-2002 ; [x] SMIG 1992 (2.92.316, relais 72 ; rien en 1993) ; [x] BO 5248 (2004, relais 72) ; [x] décret 2-01-2723 (relais 71) ;
[x] décret 2-87-738 (versé, relais 75) ; [x] loi 26-79 ; [x] loi 20-02 ; [x] décret 2-96-319 ;
[x] loi 19-96 (déjà au volume retraites).
FAIT (relais 68, PR #86, 609bc88) : ppg-core monté à a481a9b, structure fr régénérée (finances_locales), `ppg-deploy install`
(pages.yml : contrôle des PR), synthèse prestations_sociales régénérée (texte fondateur → dahir 1-59-148), golden recapturé ;
verify-all --tout vert. Reprise du dépouillement : décret 2-85-853 (BO 3885, sommaire p. 1 ; pas de couche texte, OCR page par page).
FAIT (relais 67, PR #85) : BO 3923 (6/1/1988, fr p. 46-47) / BO ar 3922 (30/12/1987, p. 1340), images : décret 2-87-745 récrit l'art. 2
du 2-79-691 : AU 1/1/1988, 54 DH par enfant dans la limite de trois enfants, 36 DH pour les suivants → le montant par rang date de 1988,
non de 2008 (corrigé fr + ar : tableau des étapes, § 1972-2004, § 2008, note, sources de la figure). Sommaire fr : « 2-87-145 » (coquille).
Repérés (sommaires 1987-1988) : [x] 2-85-853 (relais 69), 2-87-764 et 2-87-702 (relais 70) versés ; [x] 2-88-144 (BO 3933, 14/3/1988, pourboires et
avantages en nature ; FAIT relais 103 : BO fr p. 110 / ar p. 263, images, barème nourriture 898,99 … 2 117 DH, vigueur 1/4/1988 ; clés bo-3933-1988, bo-3933-1988-ar ; versé fr + ar) ; BO 3910 : convention bilatérale (hors champ). [x] Sommaires 1993-2008 relevés (relais 71).
FAIT le 2026-12-25 (relais 64) : [x] suite du 2-20-659 après juillet 2022 — recherche négative (pdftotext de la collecte ar BO 7053-7469,
sauf 7410 ; aucun texte modificatif ; note tns-forfaits § Reports). [x] montants en DH : durée 2 288 h (Code du travail art. 184, BO 5210
p. 621, image) × SMIG horaire du volume prestations → valeur de référence 33 885,28 DH (2020) à 41 000,96 DH (2026), fr + ar ; réf.
bo-5210-2004. Golden : identique.

FAIT le 2026-12-25 (relais 63) : PR tns-guides-huissiers — contrôle sur image des p. 9875-9881 (BO 7043 bis : tout confirmé ; décalage
PDF = imprimée − 9860, corrigé dans la note) ; décret 2-21-750 lu (p. 9882 : proroge jusqu'à juillet 2022 le forfait des guides
touristiques, abroge l'art. 8 du 2-20-659) ; BO 6919 (21/09/2020) lu sur image : 2-20-658 huissiers 1,9 × (art. 5, p. 4853), 2-20-659 guides
1,5 × jusqu'à juillet 2021 (art. 4-5, p. 4855) ; § sec-retraites-tns-forfaits fr + ar ; réf. bo-6919-2020. Repérage au sommaire des autres
décrets 98-15/99-15 (BO 7050, 7056, 7071, 7147 bis, 7260, 7292 : note § A ter) → délégué au documentaliste (note
`documentation/tns-forfaits-2021-2024.md`, à verser au chapitre). [ ] Suite du forfait des guides après juillet 2022 : non trouvée.
FAIT le 2026-12-25 (relais 63, suite) : PR #76 fusionnée ; PR tns-forfaits-2021-2024 — note du documentaliste (chiffres sur image ; p. 7686,
7690 et 153 recontrôlées) versée : 2-22-859 (25/11/2022) remplace 3,2/6 du 2-21-751 par 5 tranches 2-6 (déclarations dès le 1/1/2023 ;
attente 2 ×) et 2-22-858 (comptabilité) en prose ; tableau tbl-retraites-tns-forfaits fr + ar (vétérinaires, géomètres, taxis, agriculteurs,
artisans, artistes, sportifs, journalistes, préposés religieux) ; réf. bo-7050-2021, 7056-2022, 7071-2022, 7260-2023 ; golden recapturé.
Plans AF fr + ar réécrits au schéma Plan (en_bref, mise_en_place, calcul, reformes, comptes ; _gen inchangés).
Reports (note § Reports) : [x] suite du 2-20-659 après juillet 2022 (chercher dans toute la collecte ar 2022-2024) (recherche négative faite, ligne FAIT 2026-12-25 relais 64 ci-dessous ; vérifié relais 102) ; [ ] catégories sans
décret de forfait (15.1, 15.3, 26, 28, 30) ; [ ] annexe consolidée des catégories ; [ ] 2-21-1097, 2-23-1065, 2-24-365 (hors champ
présumé, NV) ; [ ] BO 7050 bis, 7147 ; [x] montants en DH (multiple × SMIG annuel) (versés : valeur de référence 33 885,28 à 41 000,96 DH, site/fr et ar/retraites, bo-5210-2004 ; vérifié relais 102) ; [ ] éditions fr ; [ ] vocabulaire ar du tableau
(titres des décrets au BO) à relire.

FAIT le 2026-12-25 (relais 62, suite) : PR #73 (AF réorganisées : 1959 loi fondatrice, 1972 étape, tableau des étapes ; SMIG en `##`
propre ; notes `documentation/tns-revenus-forfaitaires.md` et `af-secteur-public.md`) ; PR #74 (§ sec-retraites-tns-forfaits fr + ar :
revenus forfaitaires en multiples du SMIG annuel — 2-21-751 : 1 / 3,2 / 6 fois, BO 7043 bis p. 9873 ; 2-22-338 transitoire, BO 7102
p. 3815 ; 2-22-337 pêche 0,75 fois, p. 3814 ; CPU 2-21-749 : coefficient 1,57, p. 9871-9872 ; loi 31-21 art. 14, BO 7006 p. 5680 ;
décret 2-19-763, BO 6823 p. 10026-10027 ; pages contrôlées sur la couche texte page par page).
Restes B : [x] professions libérales (2-21-290, 2-21-528, 2-21-529, 2-21-530, 2-21-752, art. 4, p. 9875-9881) et loi 47-23 (art. 14
dernier alinéa, BO 7278 p. 1425) versées (PR tns-liberales) ; [x] contrôle sur image des p. 9875-9881 ; [x] décret 2-21-750 (p. 9882) ; [x] BO 6919 (2-20-658/659 ; 2-20-657 non lu) ; [ ] BO
7050, décrets 2-22-858 et 2-23-562 ; [x] montants en DH (fait, voir ligne ci-dessus ; vérifié relais 102) : revenu forfaitaire = multiple × SMIG annuel (table SMIG du volume des
prestations) — calcul possible, non fait ; [ ] arrêtés (coefficients, valeur du point).
AF secteur public (note `af-secteur-public.md`) : décret 2-58-1381 (BO 2407, 1958, lu sur la BDJ seulement), décret 2-22-613 (BO 7152
ar p. 7967 : 300 DH × 3 + 100 DH jusqu'à 6 enfants depuis 1/1/2023 = même barème que la CNSS). [ ] DÉCISION : faut-il une section
(ou un encadré de frontière) sur les AF des agents publics ? Options : A encadré de frontière dans la section AF (reco : peu coûteux,
chiffres déjà sourcés) ; B section `##` propre (exige BO 2407 et l'historique des montants) ; C rien. [ ] BO 2407 (1958) et BO 7102 fr
absents de la collecte (BO 2407 viendra avec la collecte avant 1987). MAJ relais 78 : BO 2407 PRÉSENT et lu sur l'image (pp. 2016-2017 : décret 2-58-1381 « prestations familiales » des fonctionnaires, militaires et agents de l'État, municipalités, EP ; 28 800 F/an/enfant sans rang, 6 enfants max., naissance 15 000 F, effet 1/10/1958 ; note docs/notes/documentation/af-secteur-public-bo-2407.md) ; décret 2.19.461 (BO ar 6790 p. 4603, image) : 300/36 DH depuis 1/7/2019 (note af-secteur-public-2026-12-26.md). L'option B devient faisable (reste : modificatifs 1959-2019, dépense via rapport RH du PLF). Recommandation inchangée : A maintenant, B si Mahdi veut l'historique.

FAIT le 2026-12-25 (relais 62) : PR #70 (glossaire TNS : revenu forfaitaire, auto-entrepreneur, pécule et régime par points provisoires ;
golden recapturé) et #72 (القنوة, نظام بالنقط ajoutés à relecture-ar.md). Ticket #203 : toujours 0 commentaire.

DÉCISIONS DE MAHDI du 2026-12-25, 2e lot (« tout me va sauf le nettoyage ») :
- [x] ~/data : manifeste copié, chmod a-w des fichiers bruts fait (core PR #102) ; corpus : ajouts sans accord → BO 2465 (1960) et
  3121 (1972) versés dans official-gazettes/morocco/pdf/fr/{1960,1972} + provenance.csv (SHA256) le 25/12.
- [ ] Nettoyage : jamais sans vérifier l'existence ailleurs, sinon arbitrage de Mahdi avec un avis (cf. core plan-sources-hors-data.md).
- AF (plan de l'architecte § 6, recommandations acceptées) : 1959 = loi fondatrice (rupture, lue le 25/12), 1972 = étape (refonte) ;
  [ ] SMIG en section `##` propre du volume des prestations (option a) ; [ ] AF du secteur public : demander au documentaliste (option b).
- Restent en attente : mail Riyad (à envoyer par Mahdi) ; relecteur ar ; collecte BO avant 1987 (« tout me va » : reprendre la collecte
  — [x] outil identifié le 25/12 (relais 62) : `~/rendus-brouillons/index-bo-maroc/pilote/collecter.py` (session « relations », liste
  `issues-complet.json` de l'index openmoroccangovernment, 12 744 adresses de 1912 à 2026 ; reprise automatique sur provenance.csv).
  Collecte avant 1987 DÉJÀ RELANCÉE par cette session (`--max-go 36`, en cours à 11 h : ar 1985) : ne pas la doubler. Reste ≈ 7 700 PDF
  (1912-1986), ≈ 17 Go ; disque ~/data à 94 % (63 Go libres le 25/12). [ ] Quand elle aura fini : `--reessayer-echecs` (5 URLError,
  6 × 404, 1 non-pdf) ; ajouter ar 7500 et fr 6577 bis (manques de l'index, cf. compte-rendu.md du pilote) ; l'outil n'est pas un
  rédacteur déclaré au manifeste (writers : ppg-corpus, ppg-collect) → à régulariser (monter au socle ou déclarer).).

DÉCISIONS DE MAHDI du 2026-12-25 (à appliquer) :
- [x] 2026-12-25 FAIT (core PR #82 : `[libelles.<langue>]` du socle.toml, trace `commun` + `source`, avertissement si le commun
  change ; clé facultative `taux_de_a`) ; `socle.toml` Maroc `[libelles.ar]` ; _gen ar régénérés, golden recapturé.
  Ancien : Barème IR ar : option A retenue (libellés propres au Maroc), MAIS dans un glossaire/table de libellés fr/ar PAR PAYS au socle
  (surcharge de `repere.LIBELLES`), en gardant la trace de l'écart avec le libellé commun (Tunisie) : on convergera peut-être,
  l'un des deux est peut-être faux. Pas de relecture lourde. Travail socle (../core) : mécanisme de surcharge + trace, puis
  libellés Maroc « الشريحة / معفاة / من … إلى » (CGI 2025 ar, art. 73-I, p. 120).
- [x] Signalement openfisca-morocco : ticket MasterSwords1/openfisca-morocco#203 ouvert le 2026-12-25 (plafond 6 000 DH et taux
  2002 = décret 2-01-2723, BO 4988, et non décret 2-02-175). Suivre la réponse.
- [x] Corpus : les sources législatives du pays vont dans ~/data/policy-guides-sources/ (pas avec les microdonnées). Constaté le
  2026-12-25 : la collecte `official-gazettes/morocco` (provenance.csv, 4 954 BO) contient déjà BO 7036, 7014, 5263 (ar), 4432,
  4988 ; elle s'est arrêtée en 1987 (ar) sur 5 échecs réseau → BO 3121 (1972) et 3389 bis (1977) manquent : à reprendre par
  la collecte (outil du dépôt de sources), pas par copie à la main. Lire désormais les BO dans cette collecte.
  Noté le 2026-12-25 dans `docs/notes/sources-bo.md` et transmis aux agents marocains `juriste` et `documentaliste`
  (héritages `.pi/agents/herites/*.md`, assemblés par `ppg-agents --configure .`). [ ] Outil qui a fait la collecte
  `official-gazettes/morocco` : identifié le 25/12 (voir le 2e lot ci-dessus).

En attente d'un tiers ou de Mahdi :
- [ ] Mail à Abderrahmane Riyad (PR #194, #195, ticket #196 d'openfisca-morocco) DÉPOSÉ dans Gmail le 24/12, à envoyer par
  Mahdi (`~/relations-donnees/brouillons/2026-12-24-1-abderrahmane-riyad-pr-194-195-196.txt`, consigné dans echanges.yml).
  Il demande s'il préfère que Mahdi fusionne lui-même quand la CI est verte. Selon la réponse : fusionner #194/#195 (ou attendre),
  ouvrir une PR pour #196, puis monter openfisca-morocco ici.
- [ ] Relecture humaine ar (§ sec-fiscalite-autres, sec-fiscalite-ir-indemnites, phrase art. 56/57-1° ajoutée le 24/12, définitions ar
  des 3 nouvelles entrées de glossaire, sigles TGR/SCRT/LF de la page ar fiscalité) : trouver un relecteur ; une liste de points
  précis peut être préparée.
- [x] Verser au corpus (sources-mena) : [x] note circulaire DGI n° 717 tome I (FAIT relais 102, corpus/dgi des sources du Maroc ; astuce : User-Agent de navigateur pour tax.gov.ma), [x] loi 15-01
  (kafala), [x] code du travail (indemnité de licenciement, heures sup, congés payés) — déjà au corpus des BO (5036 fr, 5031 ar, 5210 fr, 5167 ar), vérifié relais 102.

Tâches COURTES faisables en autonomie (à faire en premier) :
- [x] 2026-12-25 : liste de points pour le relecteur ar : `docs/notes/relecture-ar.md` (barème IR, passages faits main, termes non sourcés, sigles, glossaire).
- [x] 2026-12-25 : glossaire, `voir_aussi` de droits-enregistrement → droit-fixe-proportionnel, droits-timbre.
- [x] 2026-12-25 : barème IR ar joint à la liste ar (§ 1) : le CGI 2025 ar (art. 73-I, p. 120) dit « شريحة … معفاة » et « من … إلى » ; DÉCISION en attente (options A surcharge Maroc / B socle / C statu quo ; reco A). NB : A suppose une surcharge des libellés `repere.LIBELLES` par pays, inexistante au socle → report socle.
- [x] 2026-12-25 : titre ar du dahir 1.72.184 versé (`traductions.ar` du texte, BO ar 3121 p. 2178 lu sur l'image) ; overview ar régénéré (`ppg-volume-overview --manifest structure-ar.yml` : ppg-assemble ne le régénère PAS), golden recapturé.
- [x] (facultatif) CST du PLF 2026 p. 41 (FAPSCS, ASD, Tadamon) : FAIT relais 106 (30/12) — § financement versé au volume prestations (§ ASD) fr + ar : LF 2021 (loi 65-20) art. 15, BO fr 6944 bis p. 2062 / ar p. 8390 lus sur l'image (nom ar complet « صندوق دعم الحماية الاجتماعية والتماسك الاجتماعي », ancien « صندوق دعم التماسك الاجتماعي » ; débit « versements aux organismes de protection sociale ») ; CST PLF 2026 fr p. 41 relue sur l'image (recettes/dépenses 2022-2024, décaissements janv.-sept. 2025). Clés bo-6944bis-2020(-ar), mef-cst-plf2026. Rapport-CST_Ar.pdf toujours non capturé (Wayback 429, copie Chambre des représentants en 403) : inutile désormais pour le nom.

Tâches LONGUES (ensuite ; recommandation : A) :
- [x] 2026-12-25 A (partie CNSS + RCAR 2021) : § sec-retraites-cnss réorganisé fr + ar (PR retraites-calcul) ; restes listés sous « Règles de calcul des pensions CNSS » et « RCAR régime général » plus bas.
- A. (restes) Retraites : règles de calcul des pensions CNSS (dahir 1-72-184 art. 47-60, BO 3121) et RCAR (décret 2-77-551, BO 3389 bis ;
  2-20-935, BO 7036) : note documentaire bornée, puis rédaction fr + ar, PR.
- [x] B. Indépendants : décrets 2.18.623 (AMO 6,37 %), 2.18.625 (retraite 10 %), 2.21.928 (1,57 × AMO) — FAIT le 25/12 (sec-retraites-tns fr + ar ; constaté le 27/12, relais 89) ; restes B en tête du backlog (« Restes B »).
- [x] 2026-12-25 C (partie 1959) : dahir 1-59-148 trouvé au BO n° 2465 du 22/01/1960 (sgg bo_fr/1960, PDF image fr/es) : art. 1 p. 170
  (AF parmi les prestations de la CNSS), art. 39-41 p. 172-173 (6 mois d'assurance, enfant unique EXCLU, 6 enfants déclarés / 4 non
  déclarés, taux unique) ; 1972 n'exclut plus l'enfant unique (BO 3121 p. 1153, image). Versé fr + ar (clé bo-2465-1960). PDF dans /tmp
  seulement : à verser au corpus official-gazettes (décision « ajouts au corpus sans accord » en attente). Plan de l'architecte :
  docs/notes/documentation/allocations-familiales-ruptures.md (rédigé AVANT la lecture de 1959 : 1959 devient la loi fondatrice ; à
  reprendre par le redacteur ; 3 décisions au § 6 : classement de 1972, place du SMIG, AF du secteur public).
- D. EN ATTENTE : le registre sources-mena est sous ~/data. Décision de l'utilisateur (25/12) : ~/data = microdonnées et sorties de modèles
  seulement ; les sources sortiront de ~/data (plan core docs/notes/plan-sources-hors-data.md, core PR #96). D reprend après le déplacement,
  ou plus tôt si l'utilisateur classe les dépôts de sources comme dépôts voisins (§ 2 du plan).
  Options : (a) autoriser l'ajout de l'entrée hcp-ipc-2017 au registre, puis page SMIG/SMAG constant 2017-2025 (reco) ; (b) page sans
  entrée au registre (contraire à l'invariant des sources) ; (c) attendre un raccord HCP avant 2017. Ce qui ferait changer : un raccord publié.
- [x] 2026-12-25 D FAIT : entrée « HCP — IPC base 2017 » au registre sources-mena (benjello/policy-guides-sources-mena PR #2, par
  worktree + PR, règle « dépôts de sources = git/PR » du 25/12) ; figure fig-prestations-smig-constant fr + ar (SMIG/SMAG en DH de 2025
  et pouvoir d'achat 2017-2025 ; barème data/smig-smag.csv = tbl-prestations-smig ; tableaux_ma.smig_smag_constants). Reste : raccord
  avant 2017 (aucun raccord HCP publié trouvé ; ne rien chaîner soi-même) ; libellés ar à relire (relecture-ar.md).


## Présentations de volume (r. 34), édition arabe (2026-12-23)

Fait : 9 `index.qmd` ar repris (plan commenté traduit par `ppg-translate`, relu par le terminologue), 34 sujets
limitrophes et `policies` dans `structure-ar.yml`, titres ar des 6 dispositifs (glossaire), `[format]` mois et
`first_day` (« فاتح ») dans `socle.toml`. Reports :
- [ ] Encadrés « Dans les comptes » : fr seulement (`ppg-accounts-boxes` monolingue, report socle G5) ; en ar,
  les sections « في الحسابات » renvoient à la version française.
- [ ] Termes non sourcés laissés par la relecture : « الأنظمة الاستثنائية » (régimes dérogatoires, fiscalité),
  « السكان المسجلين » (population immatriculée, santé) ; corps de fiscalité, santé, consommation et caisses
  non relus phrase à phrase face au fr.
## Outil de repérage du BO : journal.openmoroccangovernment.site (2026-12-19)

- [ ] Utiliser ce site comme **moteur de repérage** du Bulletin officiel (pas comme source citée) : trouver n° de BO,
  position et pages d'un texte, puis citer et archiver le PDF officiel (sgg.gov.ma) dans
  `~/data/policy-guides-sources/morocco`. Vérifié le 19/12 par l'API publique sans clé
  (`https://api.journal.openmoroccangovernment.site`, JSON:API) : 4 901 numéros fr et 7 843 ar depuis 1912 ;
  `/entries?filter[textNumber]=…` (sommaire : type, n°, date, titre, pages imprimées ; filtres language, issue, type,
  title, textNumber, source), `/texts/<lang>/<n°>/<position>` (texte extrait), `/issues`, `/dataset` (instantané
  ndjson.gz ≈ 230 Mo, sha256, différences ; v20261211T013927Z). Témoin : dahir portant loi 1-72-184 (sécurité sociale)
  = BO fr 3121 pos. 2, p. 1150-1157 ; ar 3121 pos. 2 (`1.72.184`), p. 2178-2188. Numéro écrit `1-72-184` en fr,
  `1.72.184` en ar.
- Limites : projet tiers (dépôt GitHub privé ou absent), **licence du corpus non trouvée** ; entrées « identity-pending »
  et signalements de qualité ; couche AKN (544 textes récents) générée par LLM (glm-5.3-flash) : à ne pas utiliser ;
  pas de recherche plein texte (filtre `title` sans résultat sur « sécurité sociale »).
- [ ] (Plus tard, si l'auteur confirme une licence ouverte) rapprocher le corpus avec `sources/registre.yml` pour repérer
  les références manquantes.
- Auteur identifié (22/12) : Abderrahmane Riyad (MasterSwords1), mainteneur d'openfisca-morocco.

## Pistes de sources données par Abderrahmane Riyad (mail du 23/12/2026) — À TESTER

- [ ] **Legimaroc** (`https://www.sgg.gov.ma/legimaroc/`), source officielle du SGG pour **repérer** les numéros et pages
  du BO. Pratique d'openfisca-morocco (ajoutée à leur politique de sources) : on cite le **PDF direct du BO**, l'OCR
  de Legimaroc ne sert que d'aide au repérage. À tester : recherche d'un texte témoin (dahir 1-72-184, BO 3121),
  couverture (années, fr/ar), liens vers les PDF officiels, possibilité d'interroger sans navigateur ; comparer avec
  journal.openmoroccangovernment.site (section précédente).
  - 2026-12-25 : testé sans navigateur. `http://www.sgg.gov.ma/legimaroc/` répond (l'https de sgg.gov.ma, non : délai), page « Bulletin officiel — Recherche plein texte » (sommaires + pages, lien vers le PDF officiel). API JS (`api/fulltext`, `api/sommaire`, `api/liste`, `api/suggest`) protégée par un jeton « anti-aspiration » (`api/session`, en-tête X-BO-Session) ; `api/session` en curl → 500. Conclusion : outil de repérage **au navigateur seulement** (ne pas contourner le jeton) ; pour l'automatique, garder l'API du journal openmoroccangovernment. PDF officiels : motif `http://www.sgg.gov.ma/BO/bo_<fr|ar>/<année>/BO_<n°>_<fr|ar>.pdf` (vérifié sur BO ar 3121).
- [ ] **openfisca-morocco ≥ 0.20.0 sur PyPI** (0.20.1 publiée) : `metadata.reference` des paramètres devient un
  dictionnaire **indexé par dates** (au lieu d'une liste) : les références BO par période de chaque paramètre. À tester :
  les lire pour alimenter/contrôler `sources/registre.yml` et les citations datées du guide (et adapter tout code qui
  lisait une liste, p. ex. `/parameter/{id}`).
  - 2026-12-25 : fait pour 0.20.1 : `scripts/references_openfisca.py` → `docs/notes/revue-openfisca/references-openfisca-morocco-0.20.1.csv` (476 références datées ; 383 vers des PDF du BO sur sgg.gov.ma, 44 Cour des comptes, 21 ANSS, 15 cnss.ma, 10 rcar.ma). Sert d'**aide au repérage** des BO (URL exactes, p. ex. `bo_fr/1977/bo_3389-bis_fr.pdf`), jamais de source citée. [x] 2026-12-30 (relais 111) : rapprochement avec `dispositifs/*.yml` et les references.json fait → `docs/notes/revue-openfisca/rapprochement-bo-0.20.1.md` (14 BO du modèle absents du guide, dont 9 sujets couverts sous une autre source ; 24 BO des dispositifs sans lien dans le modèle, à confronter paramètre par paramètre sur la version courante avant tout signalement). [ ] Pistes facultatives (sujets non traités) : TIC gasoil (LF 42-94, décret 2-96-629), date d'origine du minimum de 3 000 DH de la cotisation minimale (LF 2014, BO 6217 bis ; montant déjà cité d'après le CGI 2026), TVA avant 2007 (LF 2004, BO 5174), droits d'enregistrement immobiliers (4 % LF 2012, 5 % terrains nus LF 2017, conservation foncière 1,5 % décret 2-16-375) — hors périmètre décidé le 24/12 (donations, successions) ; DÉCIDÉ 30/12 (l'auteur suit la reco) : ne pas élargir pour l'instant, à rouvrir si le lab ou la CEQ en a besoin ; heures sup. (décret 2-04-570, code du travail, hors champ fiscal) ; NB : ils datent le plafond CNSS 6 000 DH du décret 2-02-175 du 11/07/2002 (href cnss.ma), nous du décret 2-01-2723 du 12/03/2002, art. 4 (BO 4988, lu sur l'image, statut verifie) → leur référence est probablement erronée ; à signaler à openfisca-morocco (envoi à un tiers : accord de Mahdi, à joindre au prochain échange avec A. Riyad).
- [x] (relais 98 : remplacée par #280, json-model 5.2.0) **Libellés arabes des paramètres** : PR brouillon #172 d'openfisca-morocco, en attente de `label_ar` dans
  `@tax-benefit/openfisca-json-model` ; utile au vocabulaire arabe (`vocabulaire-ar.md`) une fois relue.
- Il accepte nos tableaux CSV (`revue-openfisca/`) pour recouper l'historique des paramètres ; Mahdi a les droits
  d'écriture sur openfisca-morocco (collaborateur).

## Ouverture du dépôt (2026-12-12, ppg-init ; rien de commité)

- [x] Squelette amorcé (`ppg-init`, fr + ar, 9 volumes), `ppg-agents --configure .`,
  rendu fr (9 volumes) et ar (accueil seul, volumes renvoyés à l'édition française).
- [x] Premières pages, chiffres lus dans le corpus de sources-mena (statut `verifie` du
  registre) par `scripts/series_ma.py` → `data/series/*.csv`, contrôles comptables à 0 écart,
  chiffres-témoins dans `tests/test_series.py` :
  `cadre` (PIB, B111 2014-2021), `fiscalite` (BMSFP brut 2024-2025 ; SCRT net 2020-2024,
  séparés), `cotisations_sociales` (D.61 de S.13 par édition du HCP), `prestations_sociales`
  (D.62 de S.13), `caisses` (ACAPS, régimes de base 2012-2023), `compensation` (D.31 de S.13,
  2014-2020).
- [ ] **Relecture humaine** des pages et du manifeste ; écrire l'objet de l'accueil
  (`site.objet`) ; réécrire les chapôs génériques.
- [ ] **Vocabulaire arabe marocain**. Les titres de `structure-ar.yml` sont tunisiens. À relire
  sur pièce (BO arabe, PLF arabe), sans rien inventer. Propositions à vérifier : compensation
  « الدعم » → « المقاصة » (Caisse de compensation : « صندوق المقاصة ») ; fiscalité « الجباية »
  ou « الضرائب » ; titre du site « الملخّص الاجتماعي والجبائي في المغرب ».
  2026-12-13 : relevé dans `docs/notes/vocabulaire-ar.md` (statuts verifie / annonce), soumis à
  l'humain. 2026-12-13 (84e session) : colonne « Proposé » appliquée à `structure-ar.yml`
  (المقاصة ; III. الضرائب والاشتراكات والخدمات الاجتماعية ; الخدمات الاجتماعية ; مستوى المعيشة),
  accueil arabe restructuré et rendu. Reste : relecture par un locuteur ; passer les
  attestations `annonce` → `verifie` (finances.gov.ma, cnss.ma depuis le réseau de l'humain).
- [ ] Accueil : `lang` et `dir` absents (HTML en `lang="en"`). Lacune du socle, notée dans son
  backlog.
- [x] Champ de la ligne CNSS du tableau 10 ACAPS : trois branches du régime général (Rapport PS
  2023, p. 5, note 5) ; CNSS-LT = branche long terme. Encadré de `caisses` réécrit le 2026-12-12.
- [x] Révision de D.61 2022 (82 449 → 89 830 entre secteurs 2022 et provisoires 2024) : cause. CLOS relais 109 : le rapport
      secteurs 2023 ne donne aucun motif (texte relu) ; localisée au § sec-cotisations-sociales-d61 fr + ar (D.12 par employeur :
      S.11 30 450 → 35 553, S.13 25 331 → 27 288, S.14 944 → 1 432 ; 2021 : D.61 S.13 76 536 → 80 159). Cause = question au HCP (humain).
- [x] Comptes 2022-2025 de B111 (PIB) en PDF seulement : 2026-12-13, comptes de production et
      d'exploitation de S.1, éditions secteurs 2022-2025 (`hcp-s1-production-exploitation-pdf.csv`,
      `ma.hcp_s1_editions`, 6 identités contrôlées, écart 0) → cadre (PIB par édition), cotisations
      (D.12 par édition). Emplois du PIB : FAIT le 2026-12-13 (84e) — `lire_emplois_pdf`,
      `controler_emplois` (PIB = P.3 + P.51 + P.52 + P.53 + P.6 − P.7, écart 0, 12 colonnes),
      `hcp-emplois-pib-pdf.csv`, `ma.hcp_emplois_editions`, section cadre « Les emplois du PIB de
      2020 à 2025 », 3 tests figés. Page arabe : faite le 2026-12-13 (86e, voir ci-dessous).
- [ ] **Pages arabes des volumes** (86e session, 2026-12-13). `cadre` FAIT : `site/ar/cadre/index.qmd`
      (traduction de la page fr), `edition: fr` retiré de `structure-ar.yml` (+ chapitres, annexe
      glossaire), fichiers de volume (precis-ar.csl, rtl.scss, legendes.scss, references.json) copiés
      des assets du socle ; `tableaux_ma` : langue tirée du dossier `site/<langue>/`, libellés des
      tableaux et figures par `data/libelles-ar.yml` (formes HCP vérifiées, `vocabulaire-ar.md`),
      `titre_ar`/`unite_ar`/`perimetre_ar` du catalogue ajoutés à la provenance (ignorés par
      `socle.serie`), police Noto Naskh Arabic versionnée dans `scripts/fonts/` (OFL, copie du précis tunisien, rendu CI) ; `tests/test_langues.py` ; parité
      `ppg-translate parity` : 0 divergence. `compensation` FAIT (87e session) : vocabulaire du
      « تقرير حول المقاصة » arabe (PLF 2027, vérifié), `*_ar` des 3 séries, figures en arabe ;
      a_verifier : SCRT arabe (aucune édition arabe trouvée, forme de presse « وضعية تحملات وموارد
      الخزينة »), D.3/D.39, « حساب تخصيص المداخيل الأولية » (`vocabulaire-ar.md`). `caisses` FAIT (87e) : formes ACAPS RA 2023 ar et fiches EEP ar,
      `*_ar` des 10 séries ; a_verifier : allocations familiales, branche court terme, pensions
      civiles et militaires, titre arabe du rapport PS. `fiscalite` FAIT (88e) : formes de
      l'Annuaire statistique 2024 (tableaux 21-3, 21-4), libellés des deux tableaux de recettes
      écrits en arabe dans la page, `*_ar` des 2 séries ; a_verifier : « المداخيل الجبائية »,
      TVA « في الداخل », remboursements/dégrèvements, D.5 ; annonce (presse) : BMSFP, DTFE,
      TVA à l'importation, TIC tabacs et énergie (le BMSFP arabe de la TGR les trancherait).
      `cotisations_sociales` et `prestations_sociales` FAITS (88e) : formes de l'Annuaire 22-14
      (« المساهمات والتعويضات الاجتماعية », D.62) ; cadre corrigé en conséquence ; a_verifier : D.12,
      salaires bruts, sociétés non financières. `retraites`, `sante` et `consommation` FAITS (2026-12-14, voir ci-dessous) : tous les volumes ont leur page arabe ; `site/ar/references.json` est une COPIE de
      `site/fr/references.json` (à resynchroniser à chaque ajout de référence ; lacune socle ?) ;
      l'arabe n'a pas le filtre d'insécables (`filtres: []`) : espaces des milliers écrits en
      U+00A0 dans le .qmd, sinon l'ordre bidi inverse les groupes ;
      termes « حساب التوزيع الثانوي للدخل », « باقي العالم », « الاستغلال » a_verifier.
- [ ] Rendre les pages au navigateur et les relire (tableaux larges de `cadre` et `caisses`).
- [x] Publication (2026-12-12) : https://benjello.github.io/reperes-socio-fiscaux-maroc/ (fr, ar :
      HTTP 200). Dépôt public benjello/reperes-socio-fiscaux-maroc, `ppg-deploy publish --execute`
      (clé « CI repère maroc (lecture) » sur le socle, secret, Pages), run 48952204330 vert.
- [x] Volumes vides (retraites, santé, consommation) : laissés en ligne avec leur TODO (décision
      humaine du 2026-12-13), pas de retrait du manifeste.
- [x] Rédiger retraites, santé, consommation (fr) depuis les notes documentaires (fait le
      2026-12-14, sources-mena 92e ; non commité) : loi 71-14, 72-14, 95-15, 96-15 relues sur l'image
      (BO 6496 p. 1380-1384) ; series_ma.py `lire_cns`/`controler_cns` (tab. 2.2, 4.1, 4.2 ;
      4.1 vérifié sur l'image, écart d'une personne imprimé au total des ayants droit) et
      `lire_ennvm`/`controler_ennvm` (SD 01, SD 12) → data/series/ms-cns-2022.csv,
      hcp-ennvm-2022-structure.csv ; tableaux_ma `cns`, `ennvm` ; catalog ma.ms_cns_2022,
      ma.hcp_ennvm_structure ; 9 références (site/fr et site/ar/references.json) ; 8 témoins.
- [x] 2026-12-14 : effectifs des régimes de retraite 2012-2023 (ACAPS PS 2023, tab. 1-4, p. 24-25,
      colonnes relues sur l'image) : `data/series/acaps-effectifs-retraite.csv` (552 valeurs, figé depuis
      la série contrôlée de sources-mena `maroc-acaps-effectifs-retraite.csv`, commit 7ebd4a7) ;
      `series_ma.py` `lire_acaps_effectifs`/`controler_acaps_effectifs` (0 écart hors 2 écarts du
      document) ; `tableaux_ma.acaps_effectifs` ; catalog ma.acaps_effectifs_retraite ; §
      sec-retraites-effectifs fr + ar (4 tableaux, 1 figure) ; 10 libellés ar ; 6 témoins (65 passed).
- [x] 2026-12-14 : AMO de base par régime 2012-2023 (ACAPS PS 2023, tab. 30-40, p. 32-35, toutes
      valeurs confrontées à l'image) : `series_ma.py` `lire_acaps_amo` (colonnes rattachées par
      position) / `controler_acaps_amo` (solde technique = cotisations − prestations et frais ; solde
      global = ressources − dépenses ; total = Σ régimes ; 0 écart hors AMO-TNS 2022, écart du document
      2 467,7 / 2 467,0) → `data/series/acaps-amo-regimes.csv` (281 valeurs) ; `tableaux_ma.acaps_amo` ;
      catalog ma.acaps_amo_regimes ; § sec-sante-acaps-regimes fr + ar (4 tableaux, 1 figure) ; 4
      libellés ar (noms des régimes lus sur l'image du RA ACAPS 2023 ar p. 57 : CNOPS désormais
      verifie) ; 4 témoins (69 passed). Reports : tab. 26-29 [FAIT 2026-12-14] et 41-44 (réserves)
      non repris ; « المخصص لاحتياطي الأمان » a_verifier.
- [x] 2026-12-14 : effectifs et couverture de l'AMO 2012-2023 (ACAPS PS 2023, tab. 26-29, p. 31-32,
      relus sur l'image) : `series_ma.lire_acaps_amo_effectifs` / `controler_acaps_amo_effectifs` (totaux =
      Σ ; ayants droit = conjoints + enfants ; bénéficiaires = assurés + ayants droit pour CNOPS, TNS,
      CNSS + Étudiants et total ; écarts du document 2019-2021 : 44 558, 48 860, 55 914 ; 2012-2018 :
      excédent d'étudiants assurés compté à la CNSS) → `data/series/acaps-amo-effectifs.csv` (218 valeurs) ;
      `tableaux_ma.acaps_amo_effectifs` ; catalog ma.acaps_amo_effectifs ; § sec-sante-acaps-effectifs fr +
      ar (4 tableaux, 1 figure) ; 8 témoins (81 passed). Reports : tab. 41-44 (réserves) ; « المؤمَّنون »,
      « نسبة التغطية » a_verifier ; contradiction apparente à relire : la page dit (p. 5, notes 3-4) que le
      rapport ne tient pas compte des effectifs de l'AMO-TNS, alors que le cahier (tab. 26-29) les imprime
      pour 2023 (3 302 935, inclus dans les 16,4 millions) — relire les notes 3-4 de la p. 5.
      [FAIT 2026-12-14 : note 3 périmée ; p. 15 : +38,0 % « à la suite de l'intégration des données du
      régime AMO-TNS » (3,3 M, 20,1 %) ; phrase de § sec-sante-acaps fr + ar récrite.]
- [x] 2026-12-14 : réserves de l'AMO 2012-2023 (ACAPS PS 2023, tab. 41-44, p. 36, relus sur l'image) :
      `series_ma.lire_acaps_amo_reserves` / `controler_acaps_amo_reserves` (techniques = PPAP + sécurité ;
      total = excédents + techniques ; 0 écart) → `data/series/acaps-amo-reserves.csv` (175 valeurs) ;
      `tableaux_ma.acaps_amo_reserves` ; catalog ma.acaps_amo_reserves ; § sec-sante-acaps-reserves fr + ar
      (2 tableaux, 1 figure) ; rupture 2022 (note 20, circulaire PS/9/21) ; agrégats p. 16 (54,4 Md ; 50,9 Md ;
      93,6 %) ; « الاحتياطيات التقنية » lu sur l'image du RA ACAPS 2023 ar p. 58 (verifie ; montants 2023
      recoupés). 10 témoins (91 passed). Reports : développement du sigle PPAP non trouvé dans le rapport
      (non écrit) ; vocabulaire ar a_verifier : « احتياطي الأمان », « الفوائض المتراكمة / غير المخصصة »,
      « التوظيفات المخصصة », « سندات ذات فائدة » ; texte de la circulaire PS/9/21 non lu.
- [x] 2026-12-14 : régimes complémentaires (ACAPS PS 2023, tab. 5-6, p. 25, relus sur l'image ; écart du
      document tab. 6 total 2017 176 106 / Σ 176 123) : § sec-retraites-complementaires fr + ar (2 tableaux),
      libellés ar CIMR et RCAR-RC lus sur l'image du RA ACAPS 2023 ar p. 57 (tableau 16) → verifie ;
      4 témoins (73 passed). ATTAKMILI absent du cahier statistique.
- [x] 2026-12-14 : RCAR-RG 2021 expliqué (loi 01.21, cadres des AREF à la CMR-RPC ; réf. acaps-ps-2021 p. 13 n. 6) ;
      orphelins CNSS 2019 : « élargissement probable, non documenté » (réf. acaps-dps-2017 p. 13 n. 9) ;
      § sec-retraites-effectifs fr + ar. Piste restante : rapports démographiques CNSS 2019-2021 (cnss.ma).
- [ ] Effectifs retraite, report :
      onglet Sources des pages arabes : `nom` de la source en français (pas de `nom_ar` au catalogue,
      toutes séries ; report socle).
- [ ] Suites des trois volumes (TODO dans les pages) : taux CNSS long terme 11,89 % [FAIT 2026-12-14 sur le recueil CNSS p. 73 ; image du BO 4988 non ouverte] ; loi
      02-24 art. 12-14 (âges) [FAIT 2026-12-14 : art. 7, 13, 14 dans § sec-retraites-cnss fr + ar, art. 13-14 relus
      sur l'image du BO 7383 p. 1529 ; art. 7-12 à effet du 1/1/2023 ; vocabulaire arabe repris du texte ; âge
      légal de 60 ans de l'art. 53 du dahir de 1972 non lu, non affirmé] ; paramètres RCAR, CIMR ; écart fiche ACAPS CMR « 26 ans » / loi
      « 24 ans » (la page suit la loi) ; ENNVM EV 1-5 et Inég 1-2 ; textes AMO au BO (65-00,
      98-15, 09-21, 27-22) ; glossaire
      [FAIT 2026-12-14 : 18 entrées (10 valide, 8 provisoire), agent terminologue vérifié, 44 ancres #g-
      fr + ar dans 5 volumes ; 2 définitions fr corrigées (pension minimale, plafond). Reports : termes ar
      provisoire à attester (أمو تضامن, أمو الشامل, الحد الأدنى للمعاش, المعاش النسبي, « سقف الاشتراك » forgé
      par l'agent, نسبة التغطية, المؤشر الديموغرافي, الخُمس ; BO ar 6496 et 7204 à ouvrir) ; notions écartées :
      solde technique, indice de Gini ; volumes cadre, caisses, compensation, fiscalité sans entrées
      (FAIT le 2026-12-14 : +12 entrées, 24 ancres fr + ar, voir ci-dessous) ;
      _glossaire.qmd de ces volumes à régénérer au prochain rendu] ; pages arabes des trois volumes.
- [x] 2026-12-14 : réponse sources-mena wt_0w9ey7aomp87 (à wt_6asawk38xuj8) versée : aide spéciale de l'art. 16
      (décret 2-25-1064, BO 7468 : 500 DH/mois, compte CDG, 10 000 DH minimum à la majorité, vigueur 3 mois après
      le 25/12/2025, date du 25/3/2026 déduite) ; ASD ~4 M ménages, > 41,82 MMDH déc. 2023-août 2025 (EEP PLF 2026
      p. 45) ; § ASD fr + ar, dispositif, réf. bo-7468-2025. Reports : dépenses annuelles 2024-2025 (annonces :
      note de présentation PLF 2026, rapport DB 2025 à capturer par sources-mena) ; BO fr 7253 introuvable ;
      harmoniser ديسمبر / دجنبر dans les pages arabes (décision humaine).
- [x] 2026-12-14 : montants ASD vérifiés (wt_zgpz4tk8it0p) : note PLF 2026 p. 94 (44,6 MMDH dus déc. 2023-sept. 2025,
      détail ; 19,2 MMDH janv.-sept. 2025 ; 26 puis 29 MMDH/an) et note PLF 2027 p. 50 (fin sept. 2026 : > 4 M
      ménages, 61 % enfance, 5,77 M enfants, > 71 MMDH ; rentrée 670/739/740 M DH ; aide spéciale 36 M DH en 2026) ;
      réf. mef-note-plf2026, mef-note-plf2027 ; remplace le 41,82 MMDH de l'EEP (prestations_sociales fr + ar).
      Reports : dépense de 2024 seule non trouvée (RA-DB 2025) ; registre sources-mena à compléter pour la note
      PLF 2027 (signalé wt_zl3xwzp60ahi) ; dispositifs/aide-sociale-directe.yml sans montants agrégés ;
      سبتمبر (1) / شتنبر à harmoniser dans prestations_sociales ar (avec ديسمبر / دجنبر).
- [x] 2026-12-14 : lignée AF, art. 40 du dahir 1-72-184 (message sources-mena) : loi 03-14 ajoutée
      (dispositifs/allocations-familiales.yml, § AF fr + ar, référence adala-dahir-1-72-184-2025) ; note 34 et
      limite de six enfants relues dans la couche texte d'Adala p. 27 ; BO 6290 p. 6810 non ouvert.
- [x] 2026-12-14 : ENNVM EV 4 (groupes, national) et EV 5 (groupes et sous-groupes par milieu, 2014-2019-2022) :
      lecteur étendu, contrôles (EV 4 = EV 5 national ; Σ sous-groupes = groupe ; Σ groupes = non alimentaire ;
      EV 5 = EV 3 ; accroissement avec tolérance d'arrondi des niveaux) ; 2 écarts du document (EV 4 / EV 5,
      0,1 point : soins médicaux, loisirs et culture) ; csv 888 valeurs ; `tableaux_ma.ennvm_croissance_groupes` ;
      § sec-consommation-evolution fr + ar (+1 tableau) ; 107 passed ; « التغير الإجمالي » a_verifier (forgé).
      Report : EV 5 par milieu non présenté en tableau (données au csv).
- [x] 2026-12-14 (relais 7) : messages sources-mena wt_7b3jgnafqt7i et wt_cdo8ukrdf34f versés, relus par pdftotext :
      décret 2.26.838 du 25/11/2026 (BO ar 7567 du 7/12/2026, p. 8986) : plancher et aide forfaitaire 600 DH,
      sans date d'effet (date du 7/12/2026 retenue = publication, commentée) ; étape au dispositif ASD,
      § ASD fr + ar, réf. bo-7567-2026. Cour des comptes, rapport 2025-2026 (BO 7567 bis, p. 9171-9172) :
      liquidé 24,216 / 24,821 MMDH (2024 / 2025, = forfait + enfance + naissance ; rentrée à part), bénéficiaires,
      dus MEF 24,891 / 25,521 / 18,175 (janv.-août 2026) ; réf. cdc-rapport-2025-2026. Le report « dépense de
      2024 » est levé.
- [x] 2026-12-14 (relais 8) : loi 41.26 (dahir 1.26.23 du 25/6/2026, BO ar 7523 du 6/7/2026, p. 4200-4201) et
      décret 2.26.434 (23/7/2026, BO ar 7530 du 30/7/2026, p. 4852), message wt_x4p5fuhhknls, relus par
      pdftotext : art. 16 bis / 16 ter de la loi 58-23 (prime exceptionnelle), durée 12 mois ; étape loi-41-26
      du dispositif ASD (date d'effet 30/7/2026 déduite de l'art. 3) + paramètre duree-prime-exceptionnelle ;
      § ASD fr + ar ; réf. bo-7523-2026, bo-7530-2026. Report : montant de la prime = aides perdues, pas de
      chiffre de bénéficiaires ni de coût.
- [x] 2026-12-14 (relais 8) : Cour des comptes 2025-2026 (message wt_om8tpwvm5e7j), relu par pdftotext :
      AMO 2024-2025 (BO p. 9165, 9166, 9168) → santé § sec-sante-cdc fr + ar ; CMR pensions civiles déficit
      technique 9,8 / 7,2 / 5,4 MMDH (2023-2025), réserves épuisées vers 2030 (BO p. 9301) → retraites
      § projections fr + ar.
- [x] 2026-12-15 : VERSÉ dans fiscalité § sec-fiscalite-ir (voir ci-dessous). Cour des comptes 2025-2026, fiscalité (PDF p. 124-126, BO p. 9190-9192) : charges de famille IR
      500 puis 600 DH/personne (plafond 3 600) en LF 2026 ; PLF 2027 frais professionnels 45 % plafonnés à
      35 000 DH. À verser avec le chapitre du barème IR (fiscalité n'a pas encore de § IR) ; relire alors la LF
      2026 au BO plutôt que la Cour.
- [x] 2026-12-15 : LF 2027 VOTÉE (loi 60.26, BO ar 7568 bis) versée dans fiscalité § sec-fiscalite-ir-2027 fr + ar (barèmes 2027-2031, frais pro 45 %, charges de famille 2027) ; art. 57-27° (pensions des contrats collectifs de retraite complémentaire, BO p. 9543, 9567) ajouté au § pensions fr + ar. [x] 2026-12-15 (relais 23) : art. 247-XXXXVIII (G 30 % → 28/26/24/22 %, 2027-2030 ; G abrogé en 2031, renvois au F 20 %, BO p. 9544-9545, 9555, 9567) et 247-XXXXIX (réduction 50 % de la base RNS/CPU/auto-entrepreneur pour le CA encaissé par paiement électronique, 2027-2031) versés § sec-fiscalite-ir-2027 fr + ar ; TVA 91-I-A-6° (préparations de viande), 92-I-57° (Fonds d'Héritage FIFA), 99-B-1° (pêche, importation par des commerçants) versés § sec-fiscalite-tva-taux fr + ar (p. 9546-9547, 9564) ; vocabulaire-ar § « LF 2027 ». [ ] Reste : relire l'édition fr du BO 7568 bis à sa parution (toujours absente le 2026-12-15, relais 26-27 : dernier BO fr 7562 du 19/11/2026) (traductions fr de 91-I-A-6° et 99-B-1° à confronter ; nom « Fonds d'Héritage » pris au PLF fr). Ancien point : PLF 2027 (projet NON voté, morocco/corpus/national-sources/mef-corps-plf2027-fr.pdf) : barème IR art. 73-I cible au
      1/1/2031 (0 ≤ 60 000 DH, 10 % ≤ 150 000, 20 % ≤ 500 000, 30 % au-delà ; PDF p. 9, vigueur p. 25 § 6) et
      transitoire art. 247-XXXXVII 2027-2030 (p. 14-15). À verser dans fiscalité seulement après publication
      de la loi de finances 2027 au BO (attendue fin décembre 2026) ; relire alors le texte voté.
      Revu le 2026-12-14 (relais 9) : registre sources-mena toujours au stade du projet → rien versé.
- [x] 2026-12-14 : glossaire des volumes cadre, caisses, compensation, fiscalité (agent terminologue, vérifié) :
      +12 entrées (30 au total) : pib, revenu-disponible-brut, acaps, cnss, cmr, solde-technique,
      charge-compensation, subvention-produits, tva, ir (valide) ; scrt, recettes-fiscales (provisoire : termes
      ar « وضعية تحملات وموارد الخزينة » repris de la presse, « المداخيل الجبائية » sans source officielle ouverte) ;
      24 ancres #g- (fr + ar) ; locator de cnss corrigé. Reports : définitions tirées des pages et des sources
      citées, PDF non rouverts ; notions écartées faute de source dans le dépôt : indice de Gini, dépense fiscale,
      TOFE / solde budgétaire ; Caisse de compensation (seulement dans un TODO de la page) ; IS (hors prose).
- [x] 2026-12-14 : ENNVM évolution 2014-2022 (EV 1-3) et concentration 2001-2022 (Inég 1-2), tableur HCP :
      `series_ma.lire_ennvm_evolution` / `lire_ennvm_inegalites` + contrôles (Σ groupes = total ; EV 3 = EV 1 ;
      accroissement = rapport des niveaux ; Σ classes = 100 ; 0 écart, perturbation détectée) →
      `data/series/hcp-ennvm-evolution.csv` (288), `hcp-ennvm-inegalites.csv` (204) ; `tableaux_ma.ennvm_evolution`,
      `ennvm_croissance`, `ennvm_inegalites` ; catalog ma.hcp_ennvm_evolution, ma.hcp_ennvm_inegalites ;
      § sec-consommation-evolution fr + ar (3 tableaux) et § sec-consommation-inegalites (+2 tableaux) ;
      10 témoins (101 passed). Écart 38,2 % / 33,4 % d'alimentation TRANCHÉ (ancienne nomenclature, note 2).
      Libellés ar de l'ancienne nomenclature : 8 lus dans la note arabe HCP (verifie), 5 composés + « nominal /
      réel », « العُشر », « كتلة النفقات » a_verifier. Reports : EV 4-5 (accroissements par groupe) FAIT le 2026-12-14 (voir ci-dessous) ;
      croissance par quintile de la note arabe (+1,1 %/an pour les 20 % les moins aisés) non reprise.
- [x] 2026-12-14 (session Maroc, non commité) : `dispositifs/amo.yml` (11 étapes, 3 paramètres) et
      `dispositifs/aide-sociale-directe.yml` (5 étapes, 9 paramètres), validés par `socle.dispositif`,
      `tests/test_dispositifs.py`. Valeurs relues sur l'image par la session : BO 5344 p. 610-611,
      BO 6310 p. 8008, BO 6745 p. 151, BO 7147 bis p. 7679, 7681, 7691, BO 7253 p. 10223-10224 et
      10237-10239, BO 7258 p. 11291, BO 7321 p. 4864, recueils CNSS (sécurité sociale p. 73 ; AMO
      p. 79, 81). Versés : santé § « Les régimes de l'AMO et leurs cotisations » (2 tableaux) ;
      retraites : 2-22-910 (+5 % au 1/1/2020, minimum 100 DH) et 11,89 % (TODO retiré) ;
      prestations § « L'aide sociale directe » (fr et ar) ; cotisations § « Les taux du régime
      général de la CNSS » (fr et ar ; 11,89 % cité sur le recueil CNSS 2024, p. 73). 13 références
      (site/fr et site/ar). `ppg-verify-all` OK, parité 0, 57 tests.
- [x] 2026-12-14 — Allocations familiales de la CNSS versées au volume prestations (fr et ar,
      § sec-prestations-sociales-af, tbl-prestations-af) ; dispositifs/allocations-familiales.yml
      (3 étapes, 3 paramètres) ; test test_af_montants ; références bo-5649-2008, bo-6808-2019,
      bo-7453-2025. Relus sur l'image : 2.08.358 (BO 5649 p. 2235 : 200 / 36 DH, droit si salaire
      ≥ 60 % du SMIG/SMAG, saisonniers : moyenne sur 6 mois, effet 1/7/2008, abroge 2.79.691) ;
      2.19.750 (BO 6808 p. 5929 : 300 DH × 3, effet 1/7/2019) ; 2.23.715 (BO 7453 p. 8357 : 100 DH
      par enfant suivant, effet 1/1/2023). Parité 0, rendu du volume propre.
- [x] 2026-12-14 : AF, limite de six enfants et conditions (108 jours sur 6 mois, enfant résidant,
      versement au mari, garde, pas de double versement) : dahir 1-72-184 art. 40 (loi 17-02), lu
      dans la consolidation ACAPS 2014 (PDF p. 8-9, couche texte) ; § AF fr et ar, étape
      dahir-1-72-184-art-40 d'allocations-familiales.yml, note docs/notes/documentation/
      allocations-familiales.md, clé acaps-dahir-1-72-184 versée par ppg-bibliography.
- [x] AF : modifications de l'art. 40 après 2014 — CLOS (relais 104, 30/12) : aucune. Consolidé Adala du 3/3/2025 (note 34 : dernière modification par la loi 03-14) ; LegiMaroc (« 1-72-184 », « 1.72.184 ») ne donne ensuite que la loi 02-24 (BO 7383, art. 6-14 et 76) et le décret 2.25.266 du 24/4/2025 (BO ar 7399 p. 2390, image), qui ne modifie aucun article : il désigne « l'administration » des art. 3, 7, 10, 12, 16 ter, 20, 29, 30, 40, 41, 44 et 68 (tutelle CNSS, et finances) et renvoie à des arrêtés pour l'art. 6 (emprunts) et l'art. 19 (al. 3 et dernier : éléments de salaire exclus de l'assiette, conditions et plafonds d'exonération ; jours de cotisation et marins pêcheurs). [x] Arrêté d'application de l'art. 19 : FAIT relais 104 (volume cotisations fr + ar : loi 02-24 art. 19, BO ar 7383 p. 1524 ; décret 2.25.266 ; arrêtés 1314.25 et 1315.25, BO ar 7443 p. 7324-7333 ; erratum BO ar 7464 p. 9245 ; note /tmp/assiette-cnss/note.md). [x] Rubriques 27-44 et formule NG relues sur l'image (relais 105, p. 7330-7333 : chiffres de la note confirmés ; NG = Σ_{i=1}^{n} Gi / (S × H)) et versées fr + ar (rubriques 31, 36, 37, 39, 40, 42 ; art. 2-4, 6-7 du 1315.25). [ ] Restes : date d'application effective (circulaire CNSS) : PISTE (relais 105) — la presse (Le Matin, Medias24, Maroc Hebdo, oct. 2025) et l'extrait de recherche du rapport annuel CNSS 2025 donnent une application « à compter du 1er octobre 2025 » annoncée par la CNSS ; communiqué CNSS du 16/10/2025 : https://cnss.ma/sites/default/files/2026-03/communiqu%C3%A9%20nouvelle%20assiette%20de%20cotisation%20vf.pdf ; rapport : https://www.cnss.ma/sites/default/files/2026-09/rapportannuel2025_2.pdf ; cnss.ma injoignable le 30/12 (curl, web_fetch), pas d'archive Wayback ; réessayé relais 106 (30/12, plus tard) : toujours injoignable (timeout), toujours sans archive : NON LU, à lire puis verser fr + ar (et au corpus) ; éditions fr ; [x] loi 84-11 (chauffeurs, BO ar 5998 p. 5627-5628, images) VERSÉE fr + ar relais 105 (clé bo-5998-2011 ; application subordonnée aussi à la publication des décrets d'application, art. 2) ; [ ] décret fixant le taux des conducteurs professionnels non repéré (LegiMaroc « السائق المهني » : seulement 2.21.1018 et 2.22.190, AMO, non lus ; sommaires « النقل الطرقي » 2011-2021 : aucun décret, arrêtés seulement ; plein texte « بطاقة السائق المهني » : 18 BO, 6324 PDF p. 28 (2015) lu : délégation de signature du ministère des transports, sans rapport ; 6490 PDF p. 23 (2016) lu : code de la route (loi 52-05 modifiée), sans rapport ; décret probablement jamais pris, non prouvé) ; pas d'édition fr indexée ; base des exclusions avant 2025 (circulaires CNSS) ; [x] BO de la loi 17-02 FAIT 2026-12-25 (fr p. 2057, ar p. 3878, elliptique : seule la phrase garde/double versement imprimée en entier) et texte arabe
      du dahir non ouverts (vocabulaire arabe du § = traduction de travail, à relire) ; date d'effet
      de la rédaction de 2004 non relevée (d'où aucun paramètre « nombre maximal d'enfants »).
- [ ] Socle (à signaler à socle-socio-fiscal) : ppg-bibliography réécrit references.json avec
      indent=1 (diff de tout le fichier) ; rétabli ici à indent=2 à la main. Proposer de garder
      l'indentation existante. Le modèle Parametre n'a pas de date d'effet « non relevée ».
- [x] 2026-12-14, d'après le relevé de sources-mena (2026-12-14) : loi 27-22 (p. 7673-7677,
      art. 7 vigueur à publication) et décret 2-22-797 art. 17 et 20 (p. 7680, relu sur l'image :
      RAMED → Tadamon d'office au 1/12/2022, 2-08-177 abrogé) versés à amo.yml et sante (fr) ;
      AMO Chamil : effet 1/1/2024 écrit comme DÉDUIT (loi 60-22 art. 17) ; taux 70/90 % datés
      de 2005 (2-09-299 et 2-14-706 ne touchent que l'art. 1). Reste : BO 5542 (2-07-233), humain.
- [ ] Suites AMO / ASD : loi 65-00 ([x] art. 45-48 lus sur l'image fr p. 1339-1340 et ar p. 3455, versés au volume santé fr + ar relais 106, clé bo-5058-2002-ar ; [x] art. 106-113, 147-148 lus sur l'image fr p. 1346-1347, 1350 et ar p. 3463-3464, 3467, versés au volume santé fr + ar relais 107 (29/12) ; visa des décrets de 2005 (art. 46-48, 106, 107, 148) relu sur l'image BO 5344 p. 610 ; divergence art. 147 al. 2 (délai de 12 mois en ar seulement) dite dans le texte)
      ; [x] loi 60-22 lue sur l'image en entier (BO ar 7204 p. 5156-5158, relais 107, 29/12) et versée fr + ar (art. 3-7, 11-13, 16 : éligibilité, effet de l'immatriculation, stage, majoration 1 %/mois plafonnée à un mois de cotisation par an, amende 200-2 000 DH) ; loi 21-24 (BO ar 7328 p. 5364-5365, image ; clé bo-7328-2024 ; dispense de stage des anciens Tadamon, effet au 1/1/2024, art. 14 bis) versée fr + ar et à amo.yml ; [ ] éditions fr des lois 60-22 et 21-24 non repérées (corpus fr 2023 : 30 BO seulement) ; [x] revenus forfaitaires du
      BO 7043 bis : CLOS relais 106 (30/12) — déjà versés au volume retraites (§ sec-retraites-tns-forfaits, clé
      bo-7043bis-2021, lus sur l'image) ; relus sur l'image par le juriste (/tmp/bo7043/note.md, mêmes multiples) ;
      renvoi ajouté au volume santé fr + ar (même assiette AMO et retraite) ; image du BO 4988 (taux CNSS) ;
      éditions françaises des BO arabes ; texte réglementaire fixant l'aide aux enfants en
      institution (loi 58-23 art. 16 relu sur l'image le 2026-12-14, p. 10225 : montant renvoyé à un
      texte réglementaire, absent du décret 2-23-1067 ; écrit fr + ar, étape loi-58-23-art-16 dans
      aide-sociale-directe.yml, test) ; bénéficiaires et dépenses de l'ASD (demandés à sources-mena,
      wt_6asawk38xuj8, 2026-12-14 ; wt_5gs2zex1z5jp et wt_3okgslfyv4mq annulés, restés en boîte) ; blocs engendrés
      (`ppg-generate`, plans `docs/notes/*-plan.yml`) non posés : tableaux écrits à la main ;
      étape « revenus-forfaitaires » d'amo.yml reprise des lectures sur l'image de sources-mena
      (95e-96e), non refaites ici. Allocations familiales CNSS (2.19.750, 2.23.715) toujours à
      verser (prestations).
- [x] 2026-12-14 : pages arabes `site/ar/sante/index.qmd` et `site/ar/retraites/index.qmd`
      (traductions des pages fr ; `structure-ar.yml` : `edition: fr` → chapitres ; rendu par
      ppg-assemble, contrôles OK, parité 8 paires 0). Termes : BO arabes 7147 bis, 7204, 7258,
      7383, 7399 et ACAPS RA 2023 ar (corpus sources-mena) ; 32 libellés des tableaux des comptes
      de la santé ajoutés à `data/libelles-ar.yml` (pas d'édition arabe : a_verifier). Voir
      `docs/notes/vocabulaire-ar.md` § Santé et retraites.
- [ ] Vocabulaire arabe santé / retraites a_verifier : ~~CNOPS~~ et ~~tarif national de référence~~ (lus au BO ar 5344 le 2026-12-24 : « التعريفة المرجعية الوطنية »), libellés des comptes de la
      santé ; termes de la loi 71-14 et 72-14 (BO 6496 arabe non ouvert : « حد السن »,
      « الاقتطاع », « الأجرة المرجعية », « الحد الأدنى للمعاش ») ; CIMR « الصندوق المهني المغربي
      للتقاعد », « المجلس الأعلى للحسابات ». Relecture par un locuteur.
- [x] 2026-12-14 : page arabe `site/ar/consommation/index.qmd` (structure-ar.yml sans plus aucun
      `edition: fr`) ; 18 libellés ENNVM dans `data/libelles-ar.yml` ; `*_ar` de ma.hcp_ennvm_structure et
      ma.ms_cns_2022 dans `catalog.yml` ; espaces des milliers en U+00A0 dans les trois nouvelles pages.
      Contrôles OK, 59 passed, parité 9 paires 0.
- [x] (2026-12-14 : FAIT par sources-mena, wt_nb183sz7zmnw ; écart expliqué : 38,2 % = COICOP 01 + 11 (restauration,
      4,8 %, 982 DH) ; § sec-consommation-evolution fr + ar) Verser au corpus sources-mena la note arabe ENNVM 2022/2023 (https://www.hcp.ma/file/243293/,
      .docx, SHA-256 2db353f76135ddd3a9bac7b8c25c33db5df9cb09db904452dbca91e4c5658c5c) ; écart
      « النفقات الغذائية » 38,2 % (note) / 33,4 % (SD 01, groupe 1) à expliquer.
- [ ] Report socle : `ppg-structure` / `ppg-assemble` n'amorcent pas `rtl.scss`,
      `legendes.scss`, `precis-ar.csl`, `references.json` d'un nouveau volume arabe (copiés à la main
      depuis `site/ar/prestations_sociales/`, le 2026-12-14) ; `ppg-render` écrit `guide-ar.csl`
      alors que les `_quarto.yml` citent `precis-ar.csl`.
- [x] 2026-12-24 (relais 53, PR #39) Golden de contenu capturé (golden/contenu.json, 45 pages) ; vérifié identique en CI (déploiement de main).
- [x] CI : actions montées (checkout@v7, setup-uv@v10.4.2, ssh-agent@v0.10.0), constaté le 2026-12-24.
- [ ] Bascule temporaire éventuelle du socle en path editable : non faite (socle tiré par git).

## Figures et tableaux riches (relevé du 2026-12-12)
- [x] Les 6 pages fr (cadre, fiscalité ×2, cotisations, prestations, caisses ×2, compensation)
      passent par le composant riche (`tableaux_ma.riche` → `quarto.figure_tabs`) ; provenance
      par `catalog.yml` (6 séries, `figtools_riche.charger_catalogue`) ; figures (`tm.figure`,
      `quarto.figure_series`) pour compensation, cotisations, prestations et caisses ; tableau seul
      pour cadre et fiscalité. Lignes « Source » déplacées dans le composant (`sources_md`,
      `note_lecture`). Rendu local vérifié (socle local en surcouche `uv run --with-editable`),
      `ppg-verify-all` : tableaux_riches 0, BILAN OK (2026-12-12, non commité).
- [ ] **Ne pas commiter avant le socle** : la migration exige `quarto.figure_tabs(None, df)` et
      `quarto.figure_series`, non encore poussés. Ordre : commit et push du socle, puis
      `uv lock --upgrade-package socle-socio-fiscal`, rendu, commit du Maroc.
- [x] 2026-12-24 (PR #40) Graduations de l'axe des valeurs avec séparateur de milliers : `tableaux_ma.graduation` (socle.format.number, espace insécable).
- [ ] Même constat pour le dépôt Égypte (0 figure riche).

- [ ] Page ar fiscalité (constat 2026-12-24) : la retraduction du 22/12 (22a30a9) a remis des sigles latins dans le texte arabe (TGR, SCRT, « LF 2025 » en en-tête et note de lecture, là où l'ancienne page disait الخزينة العامة للمملكة, وضعية تحملات وموارد الخزينة, « ق.م 2025 ») ; libellé « Impôt » → الضريبة rétabli par data/libelles-ar.yml. À relire par un locuteur (choix sigle / nom développé).

### Figures « Ce que pèse … » des volumes (relais 52, 2026-12-24)

- [x] FAIT (PR #33-#37, fr + ar, verify-all OK) sur le motif des finances locales (dernière édition par année, PIB composite `tableaux_ma.pib_composite`) : fiscalité (recettes brutes BMSFP 2019-2025 et nettes SCRT 2020-2024, IS/IR/TVA/TIC nets, % PIB) ; compensation (charge SCRT 2019-2024, % PIB et % recettes fiscales nettes SCRT) ; cotisations sociales (D.61 reçues par S.13, 2014-2025) ; prestations sociales (D.62 versées par S.13, 2014-2025) ; caisses (cotisations et prestations ACAPS, total des régimes de base, 2014-2023) ; santé (cotisations et prestations de l'AMO de base, somme des quatre régimes ACAPS, recoupée au solde technique total imprimé, 2014-2023).
- [x] 2026-12-24 (relais 53, PR #43, décisions utilisateur) Trois TODO « Ce que pèse » soldées : retraites → renvoi au volume des caisses (fr + ar) ; cadre → figure « Ce que prélèvent les administrations publiques » (D.2 + D.5 + D.61 reçus par S.13, % du PIB, 2014-2025 ; D.2 relevé dans les comptes du HCP, data/series/hcp-s13-affectation-primaire-pdf.csv) ; consommation → TODO retirée. Termes ar D.2 et « الاقتطاعات » a_verifier (vocabulaire-ar.md).

## Chiffres vérifiés à verser (sources-mena, 2026-12-12)

- [x] Prestations : montants CNSS en vigueur — AF 300 DH × 3 enfants (décret 2.19.750, BO ar 6808, (vérifié relais 102 : décrets 2.19.750 et 2.23.715 dans site/fr/prestations_sociales, 2-25-265 / bo-7399-2025 dans site/fr/retraites)
      1/7/2019), 100 DH du 4e au 6e (2.23.715, BO ar 7453, 1/1/2023) ; pension minimale invalidité
      1 000 DH, vieillesse 600-1 000 DH selon les jours (2.25.265, BO ar 7399, 1/1/2023). Détail et
      fichiers : `sources-mena/sources/registre.yml`, entrée ACAPS.
- [x] 2026-12-13 : FAIT — page caisses, section « Les comptes de la CMR et de la CNSS,
      2015-2024 » : 9 relevés `data/releves/ma-eep-*.yml` (socle.releves, lecture image, dernière
      édition par année), caches `data/seriescache/`, catalogue `ma.eep_*`, références
      `mef-eep-plf2019…2026`, test « solde = cotisations − prestations ». Une fiche relue sur
      l'image (PLF 2022 p. 138) : conforme. Restes : écarts AMO/CMR 2024 ; page arabe.
- [x] Caisses : série cotisations / prestations / solde technique 2021-2024, CMR et CNSS (RG, AMO),
      rapport EEP annexé aux PLF 2025-2026, annexe 11 (registre sources-mena, entrée EEP) → catalog.yml.
      2026-12-13 : série étendue à 2015-2024 (PLF 2019, 2021-2026). Prendre l'édition la plus récente
      (N-1 provisoire, 2017 très révisé). Ne pas enchaîner avec l'ACAPS : CMR entière (EEP) contre
      CMR-RPC (ACAPS) ; prestations CNSS d'un autre agrégat (cotisations RG, elles, concordent).
- [x] 2026-12-13 : FAIT — page compensation : charge SCRT 2019-2024 par édition
      (`ma.mef_scrt_compensation`) et charge par produit (`ma.mef_compensation_produits`), lues par
      `series_ma.py` (graphiques : étiquettes rattachées aux années ; contrôles = totaux écrits),
      tests figés. Restes : restitutions blé tendre importé et transport routier (non ventilés ;
      loi de règlement 2023 lue le 2026-12-13 : chapitre seulement, piste fermée, registre
      sources-mena), avant 2012 (produits pétroliers), page arabe.
- [x] Compensation : charge de la Caisse de compensation par produit (butane 2012-2025, sucre
      consommation et importation 2020-2025, blé tendre/farine 2020-2025, milliards de DH), rapports
      sur la compensation annexés aux PLF 2026-2027 (registre sources-mena, entrée « Rapport sur la
      compensation », 2026-12-13) → catalog.yml et page compensation, après le push du socle. Champ
      différent de D.31 (HCP) : deux séries côte à côte, sans les enchaîner.

## Revue d'openfisca-morocco (2026-12-14)

Note : docs/notes/revue-openfisca-morocco-2026-12-14.md.
- [x] Ticket publié 2026-12-14 : https://github.com/MasterSwords1/openfisca-morocco/issues/131 (offre de PR). [x] 2026-12-15 : réponses du mainteneur (3 commentaires), corrections fusionnées (PR #135-#138, v0.18.35), ticket FERMÉ (« rouvrir si nouvelle preuve »). Détail : revue-openfisca-morocco-2026-12-14.md § « Réponse du mainteneur ». Plus de PR à préparer de notre côté.
  [x] 2026-12-24 (décision utilisateur) : SMIG déjà corrigé chez eux (décrets cités) ; barème 2009 signalé dans le ticket MasterSwords1/openfisca-morocco#196. (Ancien : DÉCISION : signaler par un commentaire (réouverture) que nous avons lu les décrets SMIG 2.11.247 (BO ar 5959 p. 3306, image) et 2.19.424 (BO ar 6790 p. 4597, image), qu'ils gardent « unverified » ; et le barème 2009 / charges de famille 2009 (BO 5695 bis p. 4562-4563), non repris. Recommandé : un seul commentaire court avec ces trois références.
  [x] Code du travail en vigueur le 8 juin 2004 (art. 589, six mois après le BO 5167 du 8/12/2003), selon le mainteneur : à lire nous-mêmes au BO 5167 avant de le citer dans § sec-prestations-sociales-smig. (lu : art. 589 au BO ar 5167 p. 4135, clé bo-5167-2003-ar citée dans site/fr et ar/prestations_sociales ; vérifié relais 102)
- [x] Limites d'âge des AF (décret 2-72-541 art. 6) : versées (recueil CNSS p. 79), § AF fr + ar, 2026-12-14.
- [x] Aide de rentrée ASD : le décret 2-24-706 ne fixe pas de limite de six enfants (image relue) ; à signaler dans le ticket.
- [x] 2026-12-15 SMIG / SMAG 2004-2026 versés : § sec-prestations-sociales-smig, tbl-prestations-smig, fr + ar (9 décrets ; 2004, 2008 relus sur l'image, 2011 et 2019 au registre sources-mena lus sur l'image, autres en couche texte ; textile 2008-2011, tourisme 2023, art. 1 de 2004 en note) ; clés bo-5219-2004, bo-5959-2011, bo-6272-2014, bo-6790-2019, bo-7125-2022, bo-7240-2023, bo-7367-2025, bo-7469-2025 ; bo-5649-2008 étendue (décrets 2.08.374, 2.08.292, p. 2233-2234). Non fait : durée légale du travail (code du travail art. 184, BO 5167, OCR) et SMIG mensuel — non calculés.
- [x] 2026-12-15 Loi 37.25 (art. 6 al. 1 de la loi 65-00 : enfants déclarés chez l'organisme du père ou de la mère, accord des conjoints ; BO ar 7433 p. 6756, couche texte relue) : santé § intro fr + ar, clé bo-7433-2025. Ancienne rédaction de l'art. 6 non lue.
- [ ] Pistes openfisca-morocco pour un futur § législation IR / TVA / IS du volume fiscalité (rien repris) :
      barème IR 2010 (LF, BO fr 5800 bis) et 2025 (LF, BO fr 7362 bis : seuil 40 000, 37 % au sommet),
      frais professionnels, charges de famille, revenus catégoriels (dividendes 11,25 % 2026, 10 % 2027) ;
      TVA (BO 5382 bis 2006, OCR dans leur docs/evidence) ; IS, cotisation minimale. À faire lire au BO
      par sources-mena avant tout versement ; décider d'abord si le recueil documente la législation fiscale.
- [x] 2026-12-15 : revue des sources de TOUS les paramètres d'openfisca-morocco FAITE (synthèse dans revue-openfisca-morocco-2026-12-14.md). [x] Commentaire publié sur issues/131 le 2026-12-15 (issuecomment-7725182898). [ ] Catalogues JSON TVA non audités.
- [ ] DÉCIDÉ (utilisateur, 2026-12-14) : OUTIL MAROC POUR LES SOURCES = catalogue du BO marocain + recherche et serveur MCP comme pour la Tunisie (modèle JORT tunisien : catalogue SQLite + profil
      maroc.json pour ~/projets/jort-comptoir). Porté par sources-mena / socle, pas par cette session. Demande
      envoyée : wt_pg4xj45c51d6 (en file). Session Maroc : tester le catalogue quand il existera ; sources-mena note l'outil (wt_5woob2zwnd2j, wt_uwzh6rq3uisj) : attendre leur signal.
- [ ] Sources de la revue openfisca à cataloguer (registre sources-mena) : liste docs/notes/revue-openfisca/sources-a-cataloguer.csv
      (18 textes au 2026-12-14 ; à compléter avec les lots irpro et is_tva_enr), PDF dans ${POLICY_GUIDES_SOURCES}/morocco/
      (SHA256SUMS). Transmis : wt_7582orhw29xg. Lacunes : BO 5800 bis, 5695 bis, 5959, 6790 non obtenus.
- [x] 2026-12-15 : § sec-fiscalite-ir fr + ar (décision « A ») : barème 73-I 2025 (LF 60-24 art. 8, BO 7362 p. 2982,
      effet p. 2994), charges de famille 74-I 360/2 160 → 500/3 000 → 600/3 600 (BO 7362 p. 2982 ; LF 50-25, BO 7465 bis
      p. 3831, 3833 ; Cour des comptes p. 9190), frais professionnels 59-I 35 %/25 %, 78 000, plafond 35 000 (LF 50-22,
      BO 7154 bis p. 2155, 2170), pensions de base 57-27° (BO 7362 p. 2980, 2993), encadré PLF 2027 (Cour p. 9190-9191).
      Réf. bo-7154bis-2022, bo-7362-2024, bo-7465bis-2025 (site/{fr,ar}/references.json). Vocabulaire ar : CGI 2025 ar.
      [x] Frais professionnels LF 2010 (20 %, 30 000 DH) : BO 5800 bis p. 1741, versé. Le CGI 2026 (p. 98, note 335) rattache 20 % à la LF 40-08 (2009) puis la LF 2023 : aucune LF intermédiaire citée. [x] 2026-12-15 (relais 25, message wt_6xj178bjkw16) : LF 2009 (loi 40-08, BO ar 5695 bis) relue sur l'image : barème 73-I 2009 (28 000 ; 12/24/34/38/40 %, p. 4562), frais pro 20 % plafond 28 000 (59-I, p. 4562), charges de famille 360/2 160 (74-I, p. 4563), effet 1/1/2009 (p. 4577) ; versé fiscalité fr + ar (§ sec-fiscalite-ir, famille, frais), clé bo-5695bis-2008. [ ] Barème 2008 (CGI 2007 / LF 2008 BO fr 5591 bis, « barème non modifié ») non versé. [x] openfisca « TVA 6 % » : étiquette erronée de notre relevé ; le paramètre est enregistrement.fonds_commerce 6 % = art. 133-I-A, BO fr 5591 bis p. 1757 (OCR tesseract PDF p. 13 ; art. 99 TVA p. 1755 : 10 % et 14 %, pas de 6 %) ; sources-a-cataloguer.csv corrigé. [ ] Pour issues/131 (PR) : charges de famille et frais pro 20 % d'openfisca datés 2010 citent « BO 5695 bis p. 1695 » : page réelle 4562-4563, effet 1/1/2009 (barème 2009 et plafond 28 000 absents du modèle) ; ir.csv mis à jour (lignes 2010 du barème, charges de famille, frais pro). [ ] ANAM AMO 2021 (chiffres clés) au registre sources-mena : à examiner pour le volume santé.
      [x] 2026-12-15 Glossaire (terminologue) : barème progressif, taux marginal, charges de famille, frais professionnels (4 entrées valide, ancres fr + ar ; termes ar sondés dans le CGI arabe 2025, art. 73-74). Commité (960def6).
      [x] Clés dgi-cgi-2025-ar, dgi-cgi-2026, bo-7259bis-2023, mef-depenses-fiscales-plf2026 créées (2026-12-15). [ ] Remplir source_traduction des 4 entrées du glossaire IR (dgi-cgi-2025-ar). « Revenu net imposable » : pas d'entrée (non employé).
      [x] LF 2027 au BO : remplacer l'encadré PLF par le texte voté (barème transitoire art. 247-XXXXVII).
- [x] 2026-12-15 Mois en arabe harmonisés sur la forme du BO (دجنبر, شتنبر, غشت, نونبر, يوليوز ; 27 remplacements, pages ar + glossaire ; accord utilisateur).
- [x] 2026-12-15 : volume fiscalité fr développé (rédacteur) d'après docs/notes/documentation/fiscalite.md : Présentation,
      § 2026 (tbl-fiscalite-2026), IS (taux 19-I, calendrier 247-XXXVII-A + retenue dividendes, cotisation minimale),
      TVA (art. 98 abrogé, 99 réécrit, calendrier 247-XXXXI), lignée IR (CGI 2007, LF 2010 / 2009, bornes 30 000 DH et 38 %,
      dialogue social 29 avril 2024), dépenses fiscales (méthode, T4 par impôt 2024-2025, mesures de tête, effets des réformes).
      [x] 2026-12-15 Porté en arabe (site/ar/fiscalite/index.qmd, 299 l., mêmes ids et clés ; vocabulaire lu dans le CGI ar 2025,
          relevé docs/notes/vocabulaire-ar.md § « Fiscalité développée » ; citations du MEF paraphrasées). Commité (960def6).
      [ ] Relecture par un locuteur : formes a_verifier (النظام الجبائي المرجعي, الخسارة الأولية في المداخيل, [مؤسسات التمويل الأصغر : remplacé par « مؤسسات التمويلات الصغيرة » du BO ar 7465 bis p. 9674, 30/12],
          المنتجات المحتوية على السكر, abréviations ض.ق.م/ض.ش/ض.د/ر.د.ا) ; rapport arabe sur les dépenses fiscales : REÇU (wt_ihzmg1omn8rm), clé mef-depenses-fiscales-plf2026-ar ; النظام الضريبي المرجعي, الخسائر الحاصلة مباشرة في الموارد الجبائية, الرسوم الداخلية على الاستهلاك verifie et corrigés (page ar, glossaire, vocabulaire) ; depense-fiscale → valide. Restent a_verifier : microfinance, produits sucrés, abréviations, بعديًّا.
      [x] 2026-12-15 Barème LF 2010 lu sur l'image (BO 5800 bis, p. 1742 ; wt_d5qdp2ygjxz2) : tbl-fiscalite-bareme-2010 fr + ar, clé bo-5800bis-2009 (sans URL) ; discordance tranchée (LF 2010).
      [x] 2026-12-15 Barème 2010-2022 identique dans les éditions CGI 2010, 2011, 2012, 2014, 2015, 2017, 2018, 2019, 2021, 2022 (script pdftotext) : phrase + clés, fr + ar. [ ] (ancien) Barème 2011-2024 inchangé : affirmé d'après cdc / note PLF 2026 ; indice : le CGI 2026 (p. 119, notes 416-417) ne cite que les LF 2010 et 2025 pour l'art. 73-I. Lecture des LF 2011-2024 non demandée (coût élevé, indice concordant) — à relancer si besoin. N° de l'article de la LF (7, d'après le CGI) non relu au BO. [x] Frais pro LF 2010 (art. 59-I-A : 20 %, plafond 30 000 DH) lus sur l'image p. 1741, versés § sec-fiscalite-ir-frais fr + ar.
      [x] 2026-12-15 Taux IS / TVA / cotisation minimale 2007-2022 : § sec-fiscalite-is-histoire + tbl-fiscalite-is-histoire fr + ar,
          phrases TVA (4 taux 2007-2023) et cotisation minimale (0,50/0,75/0,60/0,40 %) ; CGI 2007 décodé (BO 5487 bis p. 19, 49-50, 69).
          Relevé : docs/notes/fiscalite-taux-is-tva-2007-2023.csv (chercheur-sources) ; éditions CGI 2008-2022 (copies IA) dans
          ${POLICY_GUIDES_SOURCES}/morocco (capture-notes-is-tva-histo.txt) ; clés dgi-cgi-2008…2022, bo-5487bis-2007, bo-7049bis-2021 (fr = ar).
          [ ] Restes : LF 2020 RELUE au BO 6838 bis (30/12, fr + ar, IS et cotisation minimale) ; LF 2016 RELUE au BO 6423 bis fr (image, p. 4830-4831, 4847 ; le 6422 bis est le rapport BAM ; édition ar non repérée) ; LF 2018 RELUE au BO 6633 bis fr (image, p. 1461, 1464, 1484 ; « taux progressifs » dans la loi même) ; éditions ar des LF 2016 et 2018 TROUVÉES (relais 113) aux numéros ordinaires 6423 (p. 10085, 10103) et 6633 (p. 7347, 7373), citées fr + ar ; LF 2019 (BO 6736 bis, image) art. 19 et 144 RELUS 30/12 (fr p. 1968, 1970,
              1975 ; ar p. 9620, 9627 ; effet 1/1/2019, art. 7-I) et cités fr + ar ; art. 144 au BO 7049 bis RELU 30/12 (fr p. 2620, effet p. 2629 ; ar p. 10499) et cité fr + ar ; éditions CGI 2009, 2013, 2020 OBTENUES (relais 116, Wayback ; sources-morocco #13 ; art. 19-I conforme au tableau IS,
              cité) ; 2016 et 2023 non obtenues (noms inconnus, CDX 429) ; sens de « taux proportionnels » / « progressifs » (2016-2017 et 2022 / 2018-2021) non expliqué faute de texte
              qui le définisse ; n° de BO 6422 bis, 6640 bis, 6840 bis : CLOS 30/12 (relais 113) — numéros devinés, cités nulle part : LF 2016 = 6423 bis, LF 2018 = 6633 bis, LF 2020 = 6838 bis ; signaler les captures à sources-mena (registre).
              [x] Relais 113 (30/12) : LF 2008 (BO fr 5591 bis p. 1749, 1751, 1762-1763, police décalée +29 ; ar au numéro ORDINAIRE 5591 p. 4611, 4624 — le 5591 bis ar est le rapport BAM), LF 2013 (fr 6113 bis p. 3023, 3034 ; ar 6113 ordinaire p. 6694, 6708 ; pas de 6113 bis ar) et LF 2014 (minimum de cotisation 3 000 DH, fr 6217 bis p. 2898, 2903 ; ar 6217 bis p. 8062, 8070) relues sur l'image et citées fr + ar ; TODO l. 55 réduit aux TIC et aux dépenses fiscales. Règle : avant 2014, chercher l'édition ar d'une LF au numéro ordinaire de même n°.
      [x] Cotisation minimale : écart « progressive 2023-2026 » (note PLF 2026) / 0,25 % d'emblée (LF 2023) — CLOS 30/12 : le guide suit la loi (BO 7154 bis p. 2164-2165, 2170, aucun calendrier à l'art. 247-XXXVII) et cite la note comme telle ; rien d'autre à lire.
      [x] LF 2026 (IS microfinance, TVA pâtes) relus au BO 7465 bis (fr p. 3832-3834, 3841 ; ar p. 9674, 9676-9677, images) et cités fr + ar (30/12) ; les pâtes courtes non cuites et non farcies passent à l'exonération sans droit à déduction.
      [~] TVA eau : 7 % lu au CGI 2022 (p. 170) et au CGI 2007 ; CGI 2023 non obtenu ; liste complète des exonérations (art. 91-94).
      [x] TIC (relais 114, 30/12, PR fiscalite/tic-quotites) : § sec-fiscalite-autres-tic fr + ar — carburants 242,2 / 376,4 DH/hl, seule hausse décret 2-96-629 (1996), poids 26 % / 36 % (avis Conseil de la concurrence A/3/22, BO 7140 bis fr p. 1889-1890, 1928 / ar p. 7127, 7165, images ; clés bo-7140bis-2022(-ar)) ; cigarettes 2023-2031 (LF 2022 art. 5-III, BO 7049 bis fr p. 2617 / ar p. 10496 ; LF 2027 art. 5, BO ar 7568 bis p. 9538-9539, images ; calendrier en prose : un tableau nouveau dépassait le cliquet « serie » du volume).
      [x] TIC produits sucrés et boissons (relais 115, PR #253) : LF 2023 tableau L (BO 7154 bis fr p. 2149 / ar p. 8215) ; LF 2024 tableaux A et L, deux étapes 2024/2025, marques fiscales au 1/1/2026 (BO 7259 bis fr p. 2926-2927 / ar ordinaire 7259 p. 11396-11398), images ; clés bo-7154bis-2022-ar, bo-7259-2023-ar.
      [x] TIC boissons 2019-2024 (relais 115, #257) : LF 2019 (BO 6736 bis fr p. 1967 / ar p. 9616 : 45 / 15 DH/hl), LF 2020 (BO 6838 bis fr p. 2401-2402 / ar p. 11093 : 30/40/45 et 10/12,5/15 ; bières 1 000, vins 800), abrogation du I-b par la LF 2023 ; images.
      [x] Alcools (relais 115) : LF 2021 (BO 6944 bis fr p. 2044-2045 / ar p. 8369) bières 1 150, vins 850, spiritueux 18 000 ; LF 2024 1 550 / 1 150 / 25 500.
      [x] (relais 116, #260) boissons au malt (124,50) et énergisantes (600 DH/hl) reprises fr + ar, LF 2019-2024 lues sur l'image (2025-2027 vérifiées ensuite : inchangées ; LF 2027 ar p. 9538 : alcools en ad valorem 10/10/20 % avec minimum 1 705 / 1 265 / 28 050, sirops « post-mix » 200/100 DH/hl, repris au guide, relais 116 ; limonades d)/e) « abrogé » dans la rédaction LF 2024, non reprises).
      [x] (relais 116) marquage des carburants (art. 42 bis : LF 2024 fr p. 2927 / ar 7259 p. 11398 ; LF 2026 fr p. 3830-3831 / ar p. 9671 ; LF 2027 ar p. 9539-9540) repris fr + ar au § carburants.
      [ ] TIC, restes : consolidé ADII du dahir 1-77-340 (douane.gov.ma rouvert le 30/12 soir mais page « Nos textes législatifs et réglementaires » EN MAINTENANCE) ; édition fr de la LF 2027 absente du corpus ; terme ar « الضرائب » (BO) / « الرسوم » (glossaire) à trancher (relecture-ar.md). Loi-cadre 69-19 non lue (omise).
      [ ] Dépenses fiscales : série longue depuis 2006 (courant et constant) ; tableau 8 (mesures supprimées) à définir ;
          Relais 114 (30/12) : URL repérées — finances.gov.ma/Publication/db/<année>/dep_fisc_fr.pdf (2016 : capture Wayback
          20240619231845), synthèses db/2015/synthese_dep_fisc2016fr.pdf, db/2017/synthese_rapport_dep_fiscalesplf17.pdf ; rapport
          sur chambredesrepresentants.ma ; finances.gov.ma muet, tax.gov.ma 403, Wayback 429 (CDX et id_) : collecte à réessayer.
          Réessayé relais 115 (30/12 18 h 40) : finances.gov.ma muet, tax.gov.ma 403, Wayback CDX 429 (« bot », code N3) : inchangé.
          Relais 116 (30/12 soir) : Wayback id_ rouvert (CDX toujours 429). Rapports PLF 2015 (db/2014) et PLF 2016 (db/2016) versés
          (sources-morocco #11) et repris au § sec-fiscalite-depenses-2011-2015 fr + ar (2011-2015). Captures db/2013, db/2017, db/2019
          tronquées à 1 Mio DANS l'archive (reprise impossible). Autres années : noms de fichiers inconnus sans CDX ; à réessayer.
          ratio « autour de 2 % » du PIB non repris (base du PIB non dite) ; annonce 5,2 + 1 Md DH (note PLF 2026, PDF 142) non reprise.
      [x] Bibliographie : clé du CGI 2007 (bo-5487bis-2007) créée, TODO retirés (fr + ar). [ ] pages imprimées de mef-note-plf2026 (cité en pages PDF 99, 127, 128).
      [x] 2026-12-15 Glossaire : impot-societes, cotisation-minimale (valide), depense-fiscale (provisoire : terme ar « annonce »), ancres fr + ar ;
          source_traduction (CGI ar 2025) posée pour bareme-progressif, charges-famille, frais-professionnels ; taux-marginal : fait (mef-note-plf2026-ar).
      [x] 2026-12-15 Glossaire : droit-deduction, retenue-source (valide ; CGI fr 2026 / ar 2025), taux-reduit, tic (provisoire), ancres fr + ar
          (TODO du chapitre fiscalité). Commité (960def6).
          [ ] taux-reduit : aucun texte ne définit la notion (définition tirée de l'usage du rapport, p. 48) ; le CGI range le 10 % sous « Taux normal » (art. 99).
          [x] 2026-12-15 Clé mef-note-plf2026-ar créée (fr = ar ; copie IA 20260610190846, SHA-256 identique au corpus ; pages imprimées = PDF − 10) ;
              source_traduction posée pour tic (p. 130, variante p. 135) et taux-marginal (p. 92, 120 : « سعر الضريبة الهامشي »). Commité (960def6).
          [ ] tic : énumération des produits (tabacs, boissons) à sonder dans le dahir 1-77-340 ; statut reste provisoire.
          [ ] Reste : régime fiscal de référence (pas d'entrée).

### Mise à jour sur openfisca-morocco 0.19.2 (2026-12-23, PR #164, #167, #168 fusionnées)
- [x] Tableaux régénérés sur main (9b13185, 0.19.2) : af_cnss_evolution gagne le 1/7/2008 (200 / 36 DH) ; valeurs 2008, 2019, 2023 = dispositif allocations-familiales.yml. Instantané capturé ; version_minimale 0.19.2.
- [x] Explorateur de paramètres public déclaré (`[modele] explorateur` = parameters.ma.tax-benefit.org, `/ar` ; HTTP 200 vérifié) : fichiers `*.liens.yml` écrits.
- [x] Job programmé : `[modele] installation` = git+…@main (PyPI s'arrête à 0.18.19) ; workflow régénéré. Aucune modification du socle nécessaire.
- [x] 2026-12-23 (décision B) : tableau des AF du livre fr remplacé par le tableau engendré (`vues.table("af_cnss_evolution", …, links=True)`, onglet « Base législative » vers l'explorateur ; label tbl-prestations-af conservé). Édition ar : garde `_gen/af-textes-tableau-valeurs.md` (tables en fr seulement ; arabe possible après #172, label_ar).
- [ ] Non repris dans le guide (loi déjà documentée) : condition de 60 % du SMIG (#168), exclusions de l'art. 7 de la loi 58-23 (#164) : à rattacher aux tableaux si l'on étend les specs (ASD).
- [x] 2026-12-23 (option A) : PR #171 (références datées) rebasée sur 0.19.2 et poussée (57840f8) ; conflit cnss.yaml résolu : références datées 2008-07-01 / 2019-07-01 / 2023-01-01, décrets 2-19-750 et 2-23-715 cités au BO (6808 p. 5929, 7453 p. 8357, PDF sgg.gov.ma, HTTP 200) ; make test 840 passed ; CI verte, MERGEABLE ; commentaire issuecomment-7960239202.
- [x] 2026-12-23 : titres courts poussés dans #171 (9e3e32d : « Décret n° 2-19-750 du 29 août 2019, art. 1 et 2 (BO n° 6808, p. 5929) », etc.), make test 840 passed.
- [x] 2026-12-23 (option A, #171 fusionnée) : `citations` retirées de af_cnss_evolution (l'état af_cnss_etat les garde) ; `version_minimale` 0.23.0 ; `ppg-tables --sans-depot` puis `--capturer` (modèle 0.23.0 installé @main) ; valeurs inchangées (200/36, 300/36, 300/100) ; colonne « Texte » = titres datés du modèle en liens vers les PDF du BO (3 × HTTP 200). `--verifier` OK, pytest 120 passed. COMMITÉ (632f5cf), PR public-policy-guides/morocco#10 FUSIONNÉE (6b5f704).
- [x] Colonne « Texte » en liens (non plus `[@clé]`) : sans perte bibliographique, bo-5649-2008, bo-6808-2019 et bo-7453-2025 restent cités ailleurs dans site/fr (3-4 fichiers chacun).
- [x] 2026-12-23 : #170 et #171 fusionnées (avec 12 autres PR, main = 0.23.0). Reste ouverte : #172 (label_ar : tableaux en arabe).
- [x] Nouveautés d'openfisca-morocco 0.20-0.23 : #186, #193, #187 et #185 traitées (sous-points ci-dessous) ; #180 CLOS relais 107 (29/12) : rien à verser — cotisation minimale 2023 déjà lue au BO 7154 bis (§ sec-fiscalite-is-cotisation), 2-01-2723 déjà au volume cotisations (BO 4988), SMIG déjà cité BO par BO (1979-2025) ; taxe d'assurance, timbre, plafond des heures sup (2-04-570) : URL du modèle seulement, aucune valeur nouvelle pour le guide.
  - [x] 2026-12-24 (#186 versé) : § sec-prestations-sociales-court-terme fr + ar (IJ maladie et maternité, allocation au décès ; règles en vigueur d'après ACAPS 2014 et Adala 2025 ; paramètres 1972, 1992, 2004 lus sur l'image des BO fr 3121 p. 1153, 4183 bis p. 678, 5266 p. 2056 ; minimum décès 10 000 DH, BO 4088 p. 106, confirmé par le recueil CNSS 2024 p. 80) ; tbl-prestations-court-terme ; 4 clés bo-3121-1972, bo-4088-1991, bo-4183bis-1992, bo-5266-2004 ; vocabulaire-ar § « Prestations de court terme ». PR morocco#16 FUSIONNÉE.
  - [x] 2026-12-24 (#185) : trajectoire IS 2023-2026 du modèle (taux_normal_tranche_1, tranche_3, taux_eleve, taux_financier) = tbl-fiscalite-is-calendrier du guide, déjà lue au BO 7154 bis : rien à verser.
  - [ ] Écarts du modèle relevés au BO, PR MasterSwords1/openfisca-morocco#194 (FUSIONNÉE, constaté le 26/12) : délai de carence IJM (0 de 1992 à 2004, 3 depuis la loi 17-02 ; la référence de 1972 était fausse), durée de maternité 70 j (1972) et 84 j (1992). Non corrigé : taux IJM 1972 (1/2 pendant 26 semaines puis 2/3 ; un seul taux ne peut l'encoder).
  - [x] 2026-12-24 #193 : § « Le remboursement des soins » du volume santé fr + ar (loi 65-00 art. 7-12, BO fr 5058 p. 1335-1336 et ar p. 3451 ; décrets 2-05-736 CNOPS et 2-05-737 CNSS, BO fr 5344 p. 612-613 et ar p. 2315-2316, images) = paramètres du modèle (70 % / 90 %). Report : taux de la CNOPS après 2005 non recherchés.
    - [x] 2026-12-24 Taux CNOPS après 2005 : aucun décret modificatif dans le corpus sources-mena (index plein texte index.db, recherche « 2.05.736 / 2-05-736 », « modifiant le décret ») ; le rapport global AMO 2021 de l'ANAM (édité en 2023, p. 60) renvoie encore aux décrets de 2005 (70 % à 100 %). Versé fr + ar : phrase ANAM + reste à charge 34,6 % (CNSS 37,8 ; CNOPS 31,5 ; p. 13 et 60), sous-estimation (hors prestations facturées, TNR de 2006 désuète). Clé anam-rag-2021 (fr + ar). Vocabulaire-ar § « Reste à charge selon l'ANAM » (3 termes a_verifier). Indécidable en l'état : une modification postérieure à 2021 (ou non citée par l'ANAM) n'est pas exclue ; à vérifier si un décret modificatif du 2-05-736 apparaît au registre.
  - [x] 2026-12-24 #187 : décision utilisateur « on couvre la fiscalité locale » → chantier « Volume finances locales » ci-dessous.

### Volume « Les finances locales » (chantier ouvert le 2026-12-24, branche `finances-locales`, poussée ; PR à ouvrir le 24/12)
- [x] Structure : volume `finances_locales` (catalogue du socle, précédent tunisien) ajouté à structure-fr.yml et structure-ar.yml après fiscalité ; dossiers site/{fr,ar}/finances_locales (.gitignore, references.json vide) ; index.qmd À ÉCRIRE ; ppg-structure à lancer.
- [x] Note documentaire : docs/notes/documentation/finances-locales.md (passe 1 : loi 47-06 relue sur l'image du BO 5584, lois 07-20 et 14-25, vocabulaire ar restitué) ; passe 2 (loi 05-10, BO 5822 p. 239 scanné ; contrôles image BO 7014/7418) ajoutée en § 10 par un second agent.
- [x] Rendement : TROUVÉ dans le Bulletin mensuel de statistiques des finances locales (BMSFL) de la TGR, p. 4 « Ressources des collectivités territoriales » : décembre 2020, 2021, 2023 (copies IA) et octobre 2026 (adresse live réutilisée). Relevé data/series/tgr-bmsfl-ressources.csv (2019-2023, 18 lignes ; contrôles : impôts directs + indirects = recettes fiscales ; fiscales + non fiscales = total, 0 écart). Calcul du guide : taxes propres ≈ 25-29 % des recettes, transferts (TVA, IS/IR régions, assurances) 49-55 %, part de TVA 37-45 %. Révision : 2020 = 37 350 MDH (éd. déc. 2020) puis 36 889 (éd. déc. 2021) : citer l'édition. MANQUENT les bulletins de décembre 2024 et 2025 (identifiants WCM inconnus, CDX sans copie).
  - [x] 2026-12-24 (relais 48, PR #24) : bulletin de DÉCEMBRE 2024 trouvé (WCM db322e9a-…, adresse live ; .scratch-sources/bmsfl-2024-12.pdf, SHA256SUMS) ; p. 4 confrontée à l'image ; contrôles 0 écart. Série étendue à 2024 et 2023 relu dans cette édition (révision : total 45 768 → 46 232 MDH) ; prose fr/ar, fourchettes recalculées (transferts 48,7-55,1 %, TVA 37,1-44,5 %, taxes propres 24,5-30,5 %), références fr/ar tgr-bmsfl-2024-12, catalogue ; ppg-verify-all OK, assemblages fr/ar OK. Décembre 2025 : toujours introuvable (l'identifiant cf1736ad « Décembre 2025 » sert le dernier bulletin, octobre 2026).
- [x] Références fr + ar versées : bo-5584-2007, bo-5822-2010, bo-6948-2020, bo-7014-2021, bo-7412-2025, bo-7418-2025, tgr-bmsfl-2020-12, -2021-12, -2023-12, -2026-10.
- [x] PDF des sources de .scratch-sources/ (15) versés le 24/12 dans ~/data/policy-guides-sources/morocco (accord de l'utilisateur), SHA256SUMS vérifié (44 PDF, empreintes des CGI ajoutées), README à jour, commit d25456e poussé ; dossier inclus dans la sauvegarde restic (inclusions-A.txt). .scratch-sources/ peut être gardé comme copie de travail.
- [x] 2026-12-24 (relais 46) : site/fr/finances_locales/index.qmd rédigé (redacteur ; chiffres contrôlés contre la note et la série ; 41 814 MDH relu au bulletin d'oct. 2026, p. 2 imprimée, + comparaison oct. 2025 36 635, +14,1 %) ; rendement en tableaux riches (série data/series/tgr-bmsfl-ressources.csv, catalogue ma.tgr_bmsfl_ressources) ; glossaire : 18 entrées fr+ar (5 valide, 13 provisoire), vocabulaire-ar § « Finances locales » ; port ar (site/ar/finances_locales/index.qmd, identifiants, clés et nombres identiques au fr ; parité sans divergence) ; cliquet des tableaux bruts consigné pour le barème TH et la répartition (fr) et la répartition (ar) — tableaux juridiques, pas des séries ; ppg-verify-all OK ; assemblages fr et ar OK.
- [ ] (Décision 24/12 : publier en l'état avec avertissement « مصطلحات قيد المراجعة » en tête du volume ar — FAIT, divergence de parité fr/ar attendue ; relecture par un locuteur dès que possible) Termes arabes non attestés employés dans l'ar du volume (à relire par un locuteur, puis à verser à vocabulaire-ar.md) : القيمة الكرائية, تخفيض (abattement), عن طريق الجداول, الأوامر بالمداخيل, لجنة الإحصاء, شسيع المداخيل ; anciens impôts (ضريبة البتانتا, الضريبة الحضرية, العُشر الإضافي) ; intitulés de taxes non relevés dans les BO lus (lotissement, débits de boissons, transport public, carrières, coupes de bois, ports, contrôle technique, contrats d'assurance) ; الرسوم الذاتية, حصص ضرائب الدولة المحوّلة, النشرة الشهرية لإحصائيات المالية المحلية. Formes ar « provisoire » du glossaire à confirmer sur l'image (BO ar 6948, 7412 ; BO 5583 ar à océriser).
- [x] 2026-12-24 (relais 49) Texte coordonné de la loi 47-06 trouvé (Adala fr consolidé au 3/7/2025 ; SGG ar au 28/8/2025 ; TGR fr 2021) et versé fr + ar (PR #26) : 17 taxes maintenues ; droit minimum TP après 07-20 ; barème art. 54 et nouveaux permis ; art. 73-b inchangé ; TNB 2021-juin 2025 (TGR seul). Note § 11.
- [x] 2026-12-24 (relais 51) FAIT : figure fr+ar « Ce que pèsent les finances locales » (dernière édition par année, PIB composite ; décisions utilisateur) ; BMSFP 2020-2022 versés au corpus ; series_ma.py étendu ; note § 13. Reste : dénominateur « dépenses » (non relevé). (Relais 50 : BMSFP déc. 2020-2024 relevés et contrôlés + PIB HCP 2019-2025 relevé, note finances-locales § 13 ; PDF dans .scratch-sources/ ; BLOQUÉ sur DÉCISIONS : versement au corpus ~/data et convention de millésime/série PIB, voir relais) Figure « Ce que pèsent les finances locales » : un seul dénominateur au même stade dans le dépôt (recettes fiscales de l'État 2024, BMSFP déc. 2025 = 314 478 MDH ; les collectivités ont 43 399 MDH de recettes fiscales, dont 20 608 MDH de part de TVA, soit un transfert de l'État) ; il manque les BMSFP de décembre 2020 à 2024 (État 2019-2023) et une série du PIB. Attention au double compte des transferts.
- [ ] TODO du volume (commentaires dans index.qmd) : [FAIT 24/12 relais 50 : numérotation 6-I-A — les exonérations 05-10 (TP 25°, TNB 17°) sont retirées des listes par la loi 07-20, note § 12, fr+ar] ; seconde source pour l'art. 45 de 2021 à 2025 (texte coordonné de la DGCT, déc. 2024) — Internet Archive hors ligne le 24/12, réessayer ; protectorat et loi 30-89 ; arrêtés fiscaux locaux ; arrêtés transitoires 07-20 et percepteurs communaux 14-25 ; série BMSFL avant 2019 et décembre 2025 ; dénominateurs (dépense de l'État, PIB) pour la figure « Ce que pèsent les finances locales ».
- [x] Note § 10 (passe 2) : loi 05-10 = article unique, deux exonérations (logement social : TP art. 6-I-A-25°, TNB art. 41-17°), au 1er janvier 2010 (BO 5822 p. 239, image) ; la phrase TGR sur édilité/patente/taxe urbaine décrit la loi 47-06, pas la 05-10. Contrôles image faits (07-20 art. 6, 9-II, 10, 11, 54, 73, 93 ; 14-25 art. 45 ; 47-06 art. 6-II, 7-I, 71). Nomenclature des professions : annexe au BO 5584, p. 1289 s.
- [ ] Reports de la note (§ 9) : texte consolidé de 47-06 (Adala/SGG) ; nomenclature des professions (C1-C3) ; textes d'application (arrêtés transitoires, percepteurs communaux) ; passages ÉLIDÉS dans les BO (droit minimum 9-II, barème construction 54, art. 73-b) → texte coordonné requis ; antécédents (lois 30-89, 37-89, patente 1961, travaux parlementaires) ; BO 5583 ar à océriser ; formes arabes à confirmer sur l'image.
- [x] 2026-12-24 (relais 46) Confronter openfisca-morocco (taxes_locales) : PR MasterSwords1/openfisca-morocco#195 (0.23.1, CI verte, NON fusionnée, laissée au mainteneur) : taxe de séjour art. 73-d riads 10-25 DH ; art. 71 réécrit (seuls les moins de 12 ans exonérés, BO 7014 p. 1197, relu) → anciens exonérés rattachés à 73-g (2-5 DH, lecture à confirmer) ; TNB art. 45 (14-25) au 2025-06-12 (BO ar 7412) au lieu du 3/7 ; lien BO 7418 réparé ; folios corrigés. Conformes : TH, franchises 200 DH (2021), taux TP, TSC, débits de boissons. Indécidables (pointillés) : droit minimum TP 9-II hors 2 cases, 73-b hôtels par étoiles → TRANCHÉS le 24/12 (relais 49) par la version consolidée d'Adala (p. 14 et 45) : valeurs du modèle conformes ; commentaires mis à jour dans #195 (commit e9bdcd7, commentaires seulement). Worktree ~/projets/openfisca-morocco-taxes-locales à retirer après fusion.
- [x] Décision 24/12 : ATTENDRE le mainteneur pour openfisca#195 (relancer si sans réponse au-delà d'environ un mois). Ancienne question : fusionner nous-mêmes openfisca#195 (autorisé, CI verte) ou attendre le mainteneur (reco : attendre, interprétation 73-g ; précédent #194).
- [x] 2026-12-24 : copies locales d'openfisca-morocco nettoyées : copie principale sur main (0.23.0) ; worktrees -af2008, -refs, -main retirés ; branches fix/163-asd-article-7 et explorer-units-index supprimées (tête identique ou contenue dans la PR fusionnée). Gardé : worktree -labels-ar (#172 ouverte).
- [x] 2026-12-24 (accord) : branches locales af-2008-07-01 et references-datees d'openfisca-morocco supprimées.
- [ ] 2026-12-24 : l'explorateur en ligne affiche TOUJOURS l'ancien déploiement (montant_enfants_1_a_3 : seulement 2019-07-01, référence non datée « 0001-01-01 ») alors que main est en 0.23.0. Retard CONFIRMÉ par l'utilisateur (24/12) : il ne connaît aucune valeur avant le 1/7/2019 (les dates sont « en vigueur à la date », la référence 0001-01-01 n'est pas en cause). Nos liens « Base législative » y renvoient. VÉRIFIÉ SEUL le 24/12 par `uv run ppg-explorer` (socle 2b47a4e : commit embarqué dans les pages de l'explorateur, `commit:"…"`, comparé à la tête de main par l'API GitHub) : déployé 2771ede (21/12, 0.19.0) ; tête 635af03 (0.23.0) ; 13 commits et 52 fichiers de paramètres de retard. Revérifier par la même commande (`--check` : code 1 tant que des paramètres manquent). Revérifié le 24/12 (relais 44) : toujours ✗ (2771ede, 13 commits de retard). Signalé à Emmanuel par l'utilisateur le 24/12 : attendre le redéploiement, puis `uv run ppg-explorer` (attendu : « ✓ à jour »). Signalement à un tiers : seulement sur accord.

### Nouveautés d'openfisca-morocco du 14-15/12/2026 à récupérer (revue 2026-12-15, 17 commits après c341164)
Rien versé : chaque valeur à relire sur la source primaire avant versement.
- [x] 2026-12-24 Indemnité pour perte d'emploi : § sec-prestations-sociales-ipe fr + ar (loi 03-14, art. 46 bis à 46 quinquies — et non « sexies » —, lue sur l'image du BO ar 6290 p. 6811-6812, = Adala 2025 p. 29-30 ; art. 20, 64, 75, 77 ; cotisation 0,57 % décret 2-14-14, BO 6317 ; bénéficiaires CdC 2025-2026 p. 9172) ; clés bo-6290-2014, bo-6317-2014 ajoutées à l'ar ; vocabulaire-ar § « Indemnité pour perte d'emploi ». Restent : édition fr du BO 6290 (le « BO 6292, p. 4086 » d'openfisca et Natlex = probablement l'édition fr, non ouverte) ; décret 2-14-540 cité par openfisca, non trouvé au corpus (folio à vérifier, objet inconnu) ; SMIG mensuel plafond non calculé dans le texte.
  - [x] (26/12, relecture openfisca#211 : 2-14-540 est fantôme ; le décret IPE est le 2-14-14, BO ar 6317 p. 8410 ; BO fr 6292 au corpus) 2026-12-24 (relais 44) : BO fr 6292 et décret 2-14-540 revérifiés absents du corpus (index.db plein texte, registre, entrée du décret 2-14-540) ; une recherche web rapide n'identifie pas le décret 2-14-540. Message à sources-mena (sujet « IPE pieces manquantes au corpus ») NON ENVOYÉ : aucune session sources-mena ouverte (`collie walky who --all`). À envoyer à l'ouverture d'une session sources-mena.
- [x] Règles de calcul des pensions CNSS (dahir 1-72-184 art. 47-60, BO 3121) : invalidité 1 080 j dont 108 sur 12 mois, 50 % + 1 %/216 j au-delà de 3 240 j, plafond 70 %, majoration 10 % (art. 52) ; survivants 50 % conjoint(s), 25/50 % orphelin ; minimum 500 DH (1996, BO 4432) puis 600 DH (2002, décret 2-01-2847, BO 4988). Le § sec-retraites-cnss n'a que la loi 02-24. Source : recueil CNSS. (fait : tbl-retraites-cnss-regles dans site/fr et ar/retraites, voir sous-puces ; vérifié relais 102)
  - [x] 2026-12-25 (fr) : § sec-retraites-cnss réorganisé (### vieillesse, invalidité, survivants, revalorisation, réforme de 2025 ; tbl-retraites-cnss-regles), d'après docs/notes/documentation/retraites-calcul.md ; clés bo-3121-1972-ar, adala-dahir-1-72-184-2025, acaps-dahir-1-72-184. [x] Restent : version ar (faite : site/ar/retraites contient tbl-retraites-cnss-regles ; vérifié relais 102) ; [x] art. 61 TRANCHÉ 2026-12-25 (abrogé par l'art. 3 de la loi 17-02, BO ar 5263 p. 3880, image ; clé bo-5263-2004-ar ; art. 60 réécrit p. 3879) ; [x] minima FAIT 2026-12-25 (loi 18-96 + décret 2-96-318 : 500 DH au 1/1/1996, BO 4432 p. 750 ; décret 2-01-2847 : +100 DH sur toutes les pensions au 1/7/2001, pas de nouveau minimum — le « 600 DH » du recueil est une inférence, BO 4988 p. 158-159 ; loi 19-96 : cercle des survivants 1996, p. 751 ; images lues) ; [x] décret 2-91-717 FAIT 2026-12-25 (BO fr 4188 p. 46, téléchargé dans /tmp — absent de la collecte fr, présent en ar : +10 % et +200 DH, par tiers) ; [ ] série des revalorisations : 1979-1993 non cherchée ; [x] 2002-2020 FAIT 2026-12-27 (relais 89) : le recueil CNSS 2024 ne cite que 2-07-235 (+4 % au 1/1/2006, BO ar 5542 p. 2307) et 2-22-910, plus les minima 600 DH au 1/7/2008 (2-08-360, BO ar 5649 p. 2236) et 1 000 DH au 1/7/2011 (2-11-342, BO ar 5959 p. 3306), lus sur l'image, versés fr + ar ; au passage cotisation AF 6 % en 2007 (2-07-234, BO 5542 p. 2306-2307) et 6,40 % au 1/1/2009 (2-08-359, BO 5649 p. 2235-2236) versés au volume cotisations ; [x] décret 2-91-718 FAIT 2026-12-25 (volume cotisations, sec-cotisations-sociales-taux-1993) ; [x] décret 2-72-541 (art. 49) et définition de l'invalidité FAITS 2026-12-27 (relais 89, fr + ar) : art. 47-48 du dahir (BO fr 3121 p. 1154, image), « médecin traitant » de la loi 17-02 (BO fr 5266 p. 2057 / ar 5263 p. 3879), retour au médecin de la CNSS par la loi 84-17 (BO ar 6746 p. 208-209, clé bo-6746-2019-ar), décret 2-72-541 chap. IV art. 13-19 (BO fr 3140 p. 60, ar p. 72-73) ; [ ] modificatifs du 2-72-541 après 1973 non cherchés ; [x] paragraphe orphelins/art. 61 corrompu par 20df639 (fr + ar) réparé le 27/12 ; [x] glossaire FAIT 2026-12-25 (invalidite, pension-survivants, salaire-reference provisoire : terme ar « الأجرة المرجعية » non sourcé).
- [x] 2026-12-24 Signalé dans openfisca-morocco#196 (avec l'historique de l'abattement art. 60-I, faux chez eux : 70 % dès 2010) ; suivre la réponse. (Ancien : retour à openfisca : leur retraites/cnss.yaml ignore la loi 02-24 (1 320 j, pension proportionnelle) et le décret 2-25-265 (minimums 600-1 000 DH, BO 7399), que nous avons lus.
- [x] FAIT (relais 95, vérifié : décrets 2-77-551 et 2-20-935 lus et cités, clés bo-3389bis-1977, bo-7014-2021-ar, bo-7036-2021 dans site/{fr,ar}/retraites/index.qmd ; sous-puces ci-dessous) RCAR régime général (TODO de tête du chapitre retraites) : décret 2-77-551 (BO 3389 bis : 2 %/an, 3 ans min., 55/60 ans, -0,5 %/mois d'anticipation, pécule 4,75 %) ; décret 2-20-935 (BO 7036, art. 2 et 35 : salaire moyen 9 000 DH, revalorisation aux 2/3 du salaire moyen, 2021). PDF absents du corpus → demander à sources-mena.
  - [x] 2026-12-25 (PR rcar-1977) : dahir 1-77-216 lu sur l'image (fr pp. 1246-1248 ; ar pp. 3007-3012) et décret 2-77-551 de 1977 (0,4 %, 9 000 DH, réversion) ; tbl-retraites-rcar-regles fr + ar ; clés bo-3389bis-1977 (fr) et bo-3389bis-1977-ar. [ ] Restent : modificatifs du dahir et du décret entre 1977 et 2021 (rien ne dit que 2 %/60 % valent encore) ; [x] décret 2-20-935 ar (BO 7014, 19/8/2021, p. 6284-6286, couche texte) lu le 27/12 (relais 89) et cité à côté du BO fr 7036, fr + ar (clé bo-7014-2021-ar) ; concordant ; annexe 1 du décret (âges des services actifs).
  - [x] 2026-12-25 (fr) : § sec-retraites-rcar (sous l'architecture) : art. 33-35, 44 du décret 2-77-551 modifié par le décret 2-20-935 (BO 7036, statut T) ; aucun chiffre OCR de 1977. [ ] Restent : taux d'annuité et salaire de référence (dahir portant loi 1-77-216, BO 3389 bis PDF 20-31) ; relecture sur l'image des valeurs de 1977 ; version ar.
- [x] 2026-12-25 Indépendants, retraite : sec-retraites-tns (restes en tête du backlog). Ancien point : décret 2.18.623 (AMO 6,37 %, BO 6745 p. 151, PDF ar au corpus), 2.18.625 (retraite 10 %, loi 99-15, p. 153), 2.21.928 (retraite = 1,57 × AMO, modifié par 2.22.208). Volumes santé / cotisations.
- [x] 2026-12-24 (PR #41) Abattement sur pensions, art. 60-I : versé fr + ar dans § sec-fiscalite-ir-pensions d'après les éditions du CGI (40 % 2008-2012 ; 55 %/40 % à 168 000 DH, édition 2014, renvoi aux LF 2013 et 2014 ; 60 % LF 2020 ; 70 % LF 2023). L'ancienne mention « LF 2016, BO 6423 bis » était erronée. Reste : lire les LF elles-mêmes au BO (LF 2013 art. 9, LF 2014 art. 4, LF 2020 art. 6, LF 2023 art. 6) pour citer la loi plutôt que le code.
- [x] FAIT 2026-12-24 (relais 55, PR #45 fusionnée, déploiement vert) : périmètre élargi, fr + ar. Fiscalité : § sec-fiscalite-autres (droits d'enregistrement sur donations 1,5 % famille / 3-6 % hors famille, actes après décès — le CGI ne connaît pas de droit de succession —, timbre : véhicules 5-20 % puis 5/12/18/25 % LF 2027, quittances 0,25 %, droits fixes ; TCA 7/10/14 %, prévisions LF 2026) et § sec-fiscalite-ir-indemnites (art. 56-57 : heures sup et congés payés non nommés ; indemnités de licenciement plafonnées à 1 MDH depuis LF 2023 ; LF 2027 art. 56 et 57-1° au 1/1/2030). Glossaire : entrée droits-enregistrement (provisoire). Golden recapturé. Reports :
  [x] (FAIT relais 102, NC 717, voir plus bas) Doctrine DGI (note circulaire) sur l'imposition des heures supplémentaires et de l'indemnité de congés payés : non cherchée ; termes ar « الساعات الإضافية » et « العطلة المؤدى عنها » employés sans source officielle lue (Code du travail, loi 65-99, BO ar 5167 sans couche texte) → relecture humaine.
  [ ] Taux de 4 % (locaux construits, art. 133-I-F) appliqué aux donations hors famille : non tranché, laissé hors du texte.
  [ ] Droits de donation/succession avant 2008 (code de l'enregistrement) et TCA avant 2019 : rien au corpus.
  [x] FAIT 2026-12-24 (relais 56) : date d'effet art. 56 LF 2027 lue sur image (BO 7568 bis, § IV « تاريخ دخول حيز التطبيق », pp. 9566-9567, points 1-26 ; page imprimée = PDF + 9528) : l'art. 56 n'y figure pas (aucune date particulière ; application au 1/1/2027 par défaut = inférence, non écrite) ; ancien 57-1° maintenu pour les revenus acquis jusqu'au 31/12/2029 (point 6) → ajouté fr + ar. « صندوق الإرث » = Fonds d'héritage (legacy fund) de la Coupe du monde FIFA 2030 (art. 247 quater, définitions pp. 9563-9564), SANS lien avec les successions ; exonéré IS, TVA intérieure et import, enregistrement (art. 129), timbre (art. 250-I-11°/12°, 260-17°), TCA (art. 282-14°) ; déjà décrit correctement au § TVA (p. 9564). Rien à ajouter au § sec-fiscalite-autres (niche).
  [x] (FAIT relais 102, TXT-02 : NC 717 t. I versée au corpus des sources du Maroc, corpus/dgi, PR sources-morocco #5 ; lue p. 352 (image) et 493 : indemnités de congé payé et pour travaux supplémentaires dans le revenu brut imposable, congé payé « Imposable / Déductible » en annexe IV ; versé fr + ar au § sec-fiscalite-ir-indemnites, clé dgi-nc-717-2011 ; ar forgé dans relecture-ar.md) Doctrine DGI heures sup / congés payés : source primaire = note circulaire n° 717 (avril 2011, tome I, IR), URL https://www.tax.gov.ma/wps/wcm/connect/dcbfed88-0f50-42c6-a723-264590cb960c/note_circulaire_717_tome1.pdf?MOD=AJPERES — téléchargement refusé (le portail renvoie du HTML, 2 essais) ; seulement des sources secondaires (tax-news, actionfinance) → indécidable en l'état ; à verser au corpus par sources-mena (téléchargement navigateur).
  [x] FAIT 2026-12-24 (relais 56, PR #47) : glossaire droits-timbre, taxe-contrats-assurances, droit-fixe-proportionnel (CGI 2026 fr art. 133, 135, 249, 252, 280-284, pages vérifiées sur le PDF ; termes ar du CGI 2025 ar), ancrés fr + ar ; golden recapturé (glossaires du volume ; prestations/retraites : seul mots_prose dérive, empreintes inchangées).
  [ ] (kafala et indemnité de licenciement FAITES relais 102 : entrées kafala (loi 15-01 art. 2, BO fr 5036 p. 915 / ar 5031 p. 2362, images) et indemnite-licenciement (code du travail art. 52-53, BO fr 5210 p. 609 / ar 5167 p. 3992, images), ancrées au volume fiscalité fr + ar ; inventaire après décès FAIT relais 104 : entrée inventaire-deces, provisoire — loi 58-25 art. 300, BO ar 7485 p. 1262-1263, et code de 1974 art. 241, BO fr 3230 bis p. 1320 / ar p. 2764 ; [ ] édition fr officielle de la loi 58-25 à repérer — LegiMaroc 30/12 (relais 105) : « 58-25 », « 58.25 », « 1-26-07 » ne donnent que le BO ar 7485 ; aucune édition fr indexée, à reprendre plus tard) Glossaire, notions NON créées faute de définition sourcée : kafala (loi 15-01 absente du corpus), inventaire après décès (CGI : assiette et taux seulement), indemnité de licenciement (code du travail absent du corpus) → verser loi 15-01 et code du travail au corpus (sources-mena). Sigle « TCA » absent du CGI : non retenu. Définitions ar des 3 entrées rédigées par l'agent, terme ar TCA lu sur texte extrait sans hamza → relecture humaine ar. voir_aussi de droits-enregistrement non relié aux nouvelles entrées (mineur).
  [ ] Relecture ar du § sec-fiscalite-autres et sec-fiscalite-ir-indemnites (rédigés à la main).
  (Décision d'origine : DÉCIDÉ 2026-12-24 (« oui si possible ») : étendre le périmètre. Taxes locales : déjà couvertes (volume finances_locales). À faire : note documentaire (CGI 2026 au corpus) puis section du volume fiscalité, fr + ar, sur droits d'enregistrement (donations, successions), droits de timbre, taxe sur les contrats d'assurance, régime IR des heures supplémentaires et congés payés. (Ancien : hors périmètre actuel : taxes locales (habitation, services communaux, professionnelle, TNB), droits de timbre et taxe sur les contrats d'assurance, enregistrement des donations et successions, heures supplémentaires et congés payés.

## Passage au socle des tableaux et blocs (2026-12-15, décision : « utiliser le socle au maximum ou l'améliorer »)

- [x] Taux des dispositifs en fraction (convention du socle) : AF seuil-salaire 0.60, AMO 0.05/0.0585/0.0637 ; tests adaptés.
- [x] Registre : étapes AF dans l'ordre chronologique, date_effet 2014-12-01 (loi 03-14) ; AMO : couverture-cnss (état 2024) en fin de liste.
- [x] AF : aucune rupture classée — [x] 2026-12-25 rédaction de 1972 lue (art. 40-41) et dahir 1-59-148 lu (BO 2465) ; [x] 2026-12-25 classement tranché (Mahdi, Q1) : 1959 rupture, 1972 étape (dispositifs/allocations-familiales.yml, registre retitré 1959-2025) ; § sec-prestations-sociales-af réorganisé fr + ar selon le plan architecte (vue d'ensemble, mise en place, conditions et montant, réformes), SMIG sorti en `##` (Q2).
  - [ ] AF : ancres de ligne `#r-<id>` dans le registre engendré, pour lier les dates de la prose (r. 18a) ; TODO caché dans § sec-prestations-sociales-af-reformes.
  - [x] AF : figure riche F1 (2026-12-25, fig. prestations-af-montants, data/af-montants.csv ; reste : marquer les réformes) ; [ ] poids (dépense, bénéficiaires : F3, F4) ; décret 2.79.691 (1980) ; décrets 2-72-541 et 2-72-543 dans leur rédaction de 1972 ; date d'effet et alinéa des 4 enfants non déclarés (loi 17-02) ; antécédent avant 1959 (plan architecte § 5).
  - [x] AF : plan YAML `prestations_sociales-af-plan.yml` (et -ar) réécrit au schéma `Plan` le 2026-12-25 (relais 63).
  - [ ] AF du secteur public (Q3) : documentaliste ; aucune mention dans le texte faute de section « sujets limitrophes » propre.
- [x] dispositifs/impot-revenu.yml : barèmes 2009, 2010, 2025, 2027-2031 ; charges de famille 2009-2027 ; frais professionnels 2009-2027 ; test test_impot_revenu.
- [x] Plans des blocs engendrés : docs/notes/{prestations_sociales-af,prestations_sociales-asd,sante-amo,fiscalite-ir}-plan.yml ; registres repliés inclus (site/fr/{prestations_sociales,sante,fiscalite}/_gen/).
- [x] Socle (agent socle-blocs, NON COMMITÉ) : garde-fou % > 1 ; LIBELLES ar ; mois surchargeables (clé de plan `mois`) ; bloc `tableau_valeurs` (orientation, dates, format_date, libelles, unite, entete, barèmes) ; `traductions: {ar: {champ: …}}` sur dispositif/étape/texte/paramètre. Ajouts de la session : clés `etapes` en année seule ; `Texte.cle` (rendu « @cle » (citation) à la place de jo). Socle : 914 passed.
- [x] Tableaux fr remplacés par des blocs engendrés : tbl-prestations-af, tbl-prestations-asd, tbl-fiscalite-bareme-2010, tbl-fiscalite-ir-bareme, tbl-fiscalite-ir-famille, tbl-fiscalite-ir-2027 ; `cle:` posée sur 39 textes des 4 dispositifs ; ASD : valeurs rattachées à decrets-2023#1. Assembler fr exit 0 ; ppg-verify-all OK avec `--with-editable` (socle publié le 2026-12-15 : OK sans --with-editable).
- [ ] Restent faits main (hétérogènes) : tbl-sante-amo-cotisations (texte), tbl-sante-chamil (barème par indice : paramètre `bareme` à créer dans amo.yml), tbl-prestations-smig (pas de dispositif SMIG), tbl-retraites-*, tbl-fiscalite-is-*, tbl-fiscalite-tva-*.
- [x] Socle (agent socle-libelles) : socle.libelles (langue par chemin, libellés traduits data/libelles-<lang>.yml, variantes _ar du catalogue) et socle.tableaux (tableau_riche), tests test_libelles.py ; tableaux_ma.py délègue au socle avec REPLI local (try/except ImportError).
- [x] 2026-12-24 (PR #39) FAIT : bloc REPLI supprimé. (Ancien : après publication du socle et `ppg-upgrade` : supprimer le bloc REPLI de scripts/tableaux_ma.py ; mettre à jour README et migration-tunisie-vers-socle.md du socle.
- [x] Édition arabe (2026-12-15) : `traductions: {ar: {titre, article}}` sur les textes datant les valeurs (AF 3 décrets, ASD 2.23.1067, IR 7 lois de finances ; titres repris des lignes « المصدر » faites main) ; plans docs/notes/{prestations_sociales-af,prestations_sociales-asd,fiscalite-ir}-ar-plan.yml (mois BO, `premier_jour: {ar: فاتح}`) ; 6 tableaux de site/ar remplacés par des includes _gen/ (notes de lecture conservées). Registres ar NON repris (nature/période non traduites). Contrôles : 108 passed, ppg-verify-all OK (--with-editable), assembler ar prestations_sociales,fiscalite exit 0, citations résolues.
- [x] Registres arabes (AF, ASD, AMO, IR), 2026-12-15 : `traductions: {ar: {periode, nature}}` sur les 32 étapes, `{titre, article}` (et `jo` sans clé) sur tous les textes ; titres officiels lus au BO ar (couche texte ou image) ou dans les recueils CNSS / consolidé Adala (commentaire de source au-dessus de chaque bloc) ; plans ar AF, ASD, IR complétés, `docs/notes/sante-amo-ar-plan.yml` créé ; 4 includes ar. 0 marqueur « traduction manquante » ; ppg-verify-all OK ; 108 passed ; assembler ar prestations_sociales,sante,fiscalite exit 0. Doublon « art. 16, art. 16 » du texte ASD loi-58-23-art-16 corrigé (fr + ar).
- [x] Décret 2.14.707 : titre arabe complet relu sur l'image du BO ar 6310, p. 8008 (2026-12-15), versé dans amo.yml ; il confirme la date du 2.05.734 (11 جمادى الآخرة 1426 / 18 juillet 2005) mais nomme ce décret « بتحديد نسب الاشتراك » là où le recueil CNSS (titre du 2.05.734, amo.yml, étape du 2.05.734) porte « نسبة » : à trancher sur le BO ar 5344 (absent).
- [x] FAIT relais 107 (29/12) : titres relus sur l'image — 2.05.734/2.05.735 BO ar 5344 p. 2313-2314, 2.07.233 BO ar 5542 p. 2307, loi-cadre 09.21 BO ar 6975 p. 2178 (« القانون - الإطار ») ; amo.yml corrigé, registre régénéré. Titres arabes des registres à vérifier sur le BO : décret 2.05.735 (CNOPS, BO 5344 absent du corpus : titre traduit, sans date hégirienne) ; 2.07.233 (BO 5542 absent) : date lue dans la couche texte corrompue du recueil AMO CNSS, « بتغيير المرسوم رقم 2.05.734 » traduit ; loi-cadre 09.21 (BO ar 6975 absent, titre lu dans le recueil CNSS des professionnels). Demandés à sources-mena le 2026-12-15 (wt_xdftpyvfpoi4, avec BO 5801 et 6310 p. 8007).
- [x] Termes arabes forgés des registres versés dans docs/notes/vocabulaire-ar.md § « Registres arabes des dispositifs » (a_verifier, relecture par un locuteur).
- [x] Nature ASD : identifiant technique « (étape decret-2-25-1064) » retiré (fr + ar). La mention « [relevé de sources-mena, 2026-12-14] » (amo.yml, étape couverture-cnss) est gardée : elle signale une affirmation non relue par la session ; la remplacer par une clé quand les décrets 2-09-299 (BO 5801) et 2-14-706 (BO 6310) auront été ouverts.
- [ ] Socle (à proposer, ne pas toucher tant que l'autre session a des modifs en cours) : la portée « étape de la rupture de {cible} » prend la PÉRIODE de la rupture (« étape de la rupture de depuis décembre 2023 », « مرحلة من قطيعة منذ دجنبر 2023 ») ; prendre plutôt un libellé court de la rupture (titre du premier texte ou champ dédié).
- [ ] Barème IR ar : le socle rend « 10 % فيما يفوق 30 000 » et « معفى » ; l'ancien tableau fait main disait « من 30 001 إلى 50 000 » et « معفاة » : forme à relire par un locuteur.
- [x] DÉPENDANCE (2026-12-15, accord utilisateur) : socle commité et poussé (02bc0fb), uv.lock du Maroc mis à jour ; ppg-verify-all OK sans `--with-editable`. Rappel : le Maroc installe le socle depuis git (branche main) ; toute nouveauté du socle demande commit + push puis `uv lock --upgrade-package socle-socio-fiscal`. Test local : `uv run --with-editable ../../socle-socio-fiscal …`.


## Messages sources-mena relus (2026-12-15, `collie walky inbox --all`)
- [x] wt_qnlos0q3l3ak (1) loi 54.23 (BO ar 7478, p. 859-865) : VERSÉE — étape `loi-54-23` de dispositifs/amo.yml (art. 73, 5, 13, 18, 19 relus dans la couche texte ; effet 1/2/2027 déduit), clé bo-7478-2026 (fr + ar), § santé (Cour des comptes) fr + ar. Non repris (non relu ici) : majorations de retard 3 % puis 0,5 %/mois, prestations préventives (art. 8 bis/ter), anciens résistants (art. 2) — à verser après lecture sur l'image si utile. CLOS relais 102 : voir la ligne de tête.
- [x] wt_qnlos0q3l3ak (2) arrêtés 230.26 (coefficients de réévaluation, profits fonciers, art. 65-II) et 231.26 (taux des comptes courants d'associés 2026 = 2,15 %), BO ar 7486 p. 1355-1356 : hors IR des personnes, facultatif (fiscalité). CLOS relais 108 (29/12) : hors champ actuel — le volume fiscalité ne traite ni profits fonciers ni comptes courants ; à reprendre seulement si une telle section est créée.
- [x] wt_qnlos0q3l3ak (3) / wt_eh8qmva475ux : exécution LF 2024 (Cour des comptes, BO 7567 bis p. 9329-9332 : IR 60,1, IS 73,5, TVA ≈ 102,1 MMDH, compensation 24,5 MMDH ; compensation par produit, FAPSCS 31 960,1 MDH ; cdc-relf-2024-ar.pdf) : à relire avant versement (volumes fiscalité, compensation). VERSÉ relais 108 (#224) : rapport ar p. 40 et tab. 72 p. 81 relus sur l'image ; ventilation 2024 de la compensation (24 525 MDH : butane ≈ 15 000, sucre ≈ 3 830, farine ≈ 2 030, sucre brut importé ≈ 1 650, accompagnement 1 796) au § sec-compensation-produits, rapprochée de la SCRT et du rapport sur la compensation (sucre et farine discordants) ; FAPSCS 31 960,1 MDH (20,1 % des CAS) au volume prestations ; clés cdc-relf-2024(-synthese). Recettes 2024 (tab. 11 p. 19, image ; source de la Cour : projet de loi de règlement) versées au § sec-fiscalite-deux-champs (#225) : montants proches du bulletin brut de la TGR, non de la SCRT nette. Dépenses fiscales par mesure PLF 2026 (sources-mena/data/maroc/depenses-fiscales-plf2026-{ir,tva}.csv) : facultatif.
- [x] wt_3cu27zhwvkpn (LF 2027 votée) : déjà versée (relais 22-23).
- [ ] (2026-12-18, IPC pour SMIG/SMAG en monnaie constante ; commité depuis, bf1bbbb) `ma.ipc` ajouté (catalog.yml, scripts/series_ma.py → data/series/hcp-ipc-2017.csv ; HCP base 2017, 2017-2025, corpus hcp-ipc-2017-grandes-divisions.xlsx). Reste : (1) entrée au registre sources-mena (`sources/registre.yml`, déjà modifié par une autre session : non touché) ; (2) profondeur avant 2017 : IPC base 2006 et ICV base 1989 non raccordés, aucun raccord publié par le HCP trouvé (chercher sur bds.hcp.ma ou l'annuaire statistique un tableau de raccord) ; (3) module `scripts/` du type `dinars_constants` (Tunisie) quand une page SMIG/SMAG en monnaie constante existera.

## Reports du socle (20/12/2026, session policy-lab-deploy ; détail : socle-socio-fiscal/docs/notes/backlog.md, D3 et D12)

- [x] 2026-12-24 (PR #39) FAIT : figdata ar régénérées et commitées. (Ancien : régénérer et commiter une fois les `site/ar/*/figdata/` : ils portent l'en-tête FRANÇAIS d'avant les libellés arabes du socle ; chaque rendu local le traduit et change la date `generated:` (96 fichiers lors de la nuit du 20/12). Une fois régénérés, ils restent stables (vérifié sur `cadre-emplois-editions`).
- [x] 2026-12-24 (PR #39) FAIT. (Ancien : capturer un golden (`uv run ppg-golden capture`, puis commiter `golden/contenu.json`) : sans lui la CI saute le garde-fou de contenu, et `ppg-doctor` passera ce contrôle en `fail` (D12 b).
- [x] 2026-12-24 (PR #39) FAIT : `/.claude/` retiré du .gitignore ; aucun `.claude/agents/` engendré ici (`ppg-agents --check` : 0 écart), reprise.md et settings.local.json restent ignorés. (Ancien : la ligne `/.claude/` a été retirée du gabarit du socle (les variantes `.claude/agents/` engendrées par `ppg-agents` sont suivies dans CI, ML, SN, TN). La retirer ici aussi et commiter `.claude/agents/` (garder `.claude/settings.local.json` ignoré), ou dire pourquoi ce guide fait exception.

- Nettoyage du backlog 2026-12-26 : 24 lignes retirées (MOD-19 lots 0-1, choix ceq-maroc privé tranché en tête, D-AF, décret 2-87-738, revue openfisca « en cours », barème 2010 lu, explorateur et CST en double, titre ar du dahir 1-72-184, restes 1983-1992 faits) ; 8 resserrées ; 0 renvoyée ; à l'humain : fusion de openfisca-morocco #239-#242 (ouvertes), relecteur ar, accord pour signaler l'explorateur.
- Nettoyage du backlog 2026-12-29 (relais 95) : 0 ligne retirée (historique gardé) ; 8 cases cochées ou annotées FAIT (COCOES, 2-14-707 fr, arrêtés 1951-1952, OCR des 448, 370-67, RCAR régime général, CNSS gouvernance b/c/i) + ligne lisibilité en tête ; 1 annotée « en cours » (adopt --index ar) ; 0 renvoyée ; douteux laissés : voir compte rendu.
