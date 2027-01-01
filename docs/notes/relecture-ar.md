# Points précis pour le relecteur arabe (préparé le 2026-12-25)

Objet : ce qu'un locuteur arabe (de préférence marocain, familier du vocabulaire fiscal et social officiel) doit
relire en priorité. Chaque point dit **où** (fichier, section), **quoi**, **ce qui est déjà sourcé** et **la question**.
Les pages se lisent sur le site rendu (édition ar) ou dans `site/ar/<volume>/index.qmd`. Référence de vocabulaire :
`docs/notes/vocabulaire-ar.md`. Source ar principale : CGI 2025 ar (`dgi-cgi-2025-ar`, corpus sources-mena
`morocco/corpus/national-sources/dgi-cgi-2025-ar.pdf` ; page imprimée = page PDF + 1).

## 1. Barème de l'IR (tableaux engendrés par le socle) — décision de forme

**Tranché le 2026-12-25 (Mahdi) : option A appliquée** — `socle.toml` `[libelles.ar]` : « الشريحة n », « معفاة إلى غاية … »,
« t % من … إلى … » (dernière tranche : « فيما يفوق »). L'écart au libellé commun est tracé (`commun`). Reste au relecteur :
seulement confirmer la forme ; texte ci-dessous conservé pour mémoire.

Où : `site/ar/fiscalite/_gen/ir-bareme-2010.md`, `ir-bareme-2025.md`, `ir-bareme-2027.md` (§ sec-fiscalite-ir,
sec-fiscalite-ir-bareme, sec-fiscalite-ir-2027). Libellés tirés de `ppg_core/repere.py` (`LIBELLES["ar"]`), communs
à tous les pays arabophones (Tunisie comprise).

Forme actuelle : en-tête « الشريحة », lignes « الشطر 1… », cellules « معفى إلى حدود 40 000 », « 10 % فيما يفوق 40 000 ».

Forme du CGI ar (art. 73-I, PDF p. 119, imprimée p. 120 ; lue sur la couche texte le 2026-12-25) :
« شريحة الدخل إلى غاية 40 000 درهم معفاة من الضريبة » ; « 10 % بالنسبة لشريحة الدخل من 40 001 إلى 60 000 درهم » ;
« 37 % بالنسبة لما زاد على ذلك ».

Écarts : (a) deux mots pour « tranche » dans le même tableau (الشريحة / الشطر) — le CGI marocain dit « شريحة » ;
(b) « معفى » (masculin) alors que « شريحة » appelle « معفاة » ; (c) présentation « au-delà de » (فيما يفوق) au lieu de
« de … à … » (من … إلى …) du CGI — équivalente en droit, mais pas la forme du texte.
Question : retenir le vocabulaire du CGI (« شريحة », « معفاة », « إلى غاية ») ? Options :
- A. Surcharge marocaine des libellés (seul le Maroc change) — sans effet sur la Tunisie ;
- B. Changer `LIBELLES["ar"]` au socle — à faire seulement si le relecteur tunisien confirme « شريحة » en Tunisie ;
- C. Laisser tel quel (compréhensible, mais incohérent en (a)).
Recommandation : A pour (a) et (b) dès maintenant ; (c) seulement si le relecteur le demande.

## 2. Passages rédigés à la main, à relire phrase à phrase face au français

- § sec-fiscalite-autres (« الضرائب الأخرى للدولة », sous-sections التسجيل / التمبر / عقود التأمين).
- § sec-fiscalite-ir-indemnites (« تعويضات الأجراء »), en particulier la phrase sur les art. 56 et 57-1° de la LF 2027
  (ajoutée le 2026-12-24 ; BO ar 7568 bis, p. 9543 et 9566-9567) : « ويوضح قانون المالية رقم 60-26 … ».
  Vérifier : « 60-26 » (le BO ar écrit-il « 60.26 » ?), « فاتح يناير 2030 », « الجاري بها العمل ».
- Corps des volumes fiscalité, santé, consommation, caisses : jamais relus phrase à phrase face au français.

## 3. Termes non sourcés

| Terme | Où | Sens voulu | Question |
|---|---|---|---|
| الأنظمة الاستثنائية | fiscalité, § presentation (l. 5) et § sec-fiscalite-depenses-reformes | régimes dérogatoires | forme usuelle au Maroc ? (le rapport ar sur les dépenses fiscales n'a pas été dépouillé) |
| الأجرة المرجعية | retraites, § sec-retraites-cnss (l. 159) ; glossaire `salaire-reference` | salaire de référence (CNSS : « معدل الأجرة الشهرية », art. 50 et 55 du dahir 1-72-184) | forme de la page ; non attestée dans un texte officiel ar (CNSS) ; vocabulaire-ar : a_verifier |
| السكان المسجلين | santé, § sec-sante-cdc | population immatriculée (AMO) | « المسجلين » ou « المؤمَّنين » / « المنخرطين » ? |

## 4. Sigles laissés en caractères latins dans la page ar de fiscalité

« TGR », « SCRT », « LF 2025 » (colonne de tableau) dans `site/ar/fiscalite/index.qmd` (§ sec-fiscalite-deux-champs,
sec-fiscalite-bmsfp, sec-fiscalite-scrt). Les noms développés sont donnés à la première occurrence (« الخزينة العامة
للمملكة (TGR) », « وضعية تحملات وموارد الخزينة (SCRT) »). Question : garder les sigles latins (usage des publications
ar marocaines ?) ou écrire le nom développé / « ق.م. 2025 » ?

## 5. Glossaire : définitions arabes rédigées par l'agent

Termes sourcés au CGI 2025 ar (vérifiés le 2026-12-25 sur la couche texte, hamza comprise) ; **définitions** à relire :
- `droits-timbre` — « واجبات التمبر » (art. 249, p. 485) ;
- `taxe-contrats-assurances` — « الرسم على عقود التأمين » (art. 280, p. 515) ;
- `droit-fixe-proportionnel` — « الواجبات النسبية والواجب الثابت » (art. 133 et 135, p. 255, 261).
Fichier : `glossaire.yml` (champ `ar.definition`).

## 6. Titres de textes juridiques en arabe

Les titres ar des textes (`traductions.ar.titre` dans `dispositifs/*.yml`) sont lus aux BO arabes ; à signaler seulement
s'il y a une faute de recopie. Dernier ajouté : dahir portant loi 1.72.184 (BO ar 3121, p. 2178, lu sur l'image le
2026-12-25).

## 7. Volume retraites : règles de calcul CNSS et RCAR (ajouté le 2026-12-25)

Où : `site/ar/retraites/index.qmd`, § sec-retraites-cnss (vieillesse, invalidité, survivants, revalorisation, 2025) et
§ sec-retraites-rcar. Termes du dahir 1.72.184 repris du BO ar 3121 et du consolidé Adala (معاش/راتب الشيخوخة، الزمانة،
المتوفى عنهم، التمرين، معدل الأجرة الشهرية…) : sourcés. Choix : « معاش » (comme la loi 02-24 et le reste du volume)
plutôt que « راتب » (dahir de 1972).

Non attestés (traduction descriptive) — à relire :
- RCAR (décret 2-20-935 lu en fr seulement ; texte ar au BO ar 7014, non lu) : متوسط الأجرة السنوية للنظام (salaire annuel
  moyen du régime), الخاضعون للنظام, مدد الخدمة, نسبة إعادة التقدير السنوية, متوسط أجرة المسار المهني (salaire moyen de
  carrière), التعجيل / التأجيل (anticipation / ajournement), السن العادية, السنة التي تُستحق فيها الحقوق.
- CNSS : مساعدة دائمة من شخص آخر (tierce personne), استرجاع الاشتراكات, التنسيق بين الأنظمة, طور التدريب المهني, الأولاد
  المعاقون (à aligner sur la loi 07-92), المعاشات المصفّاة, الواقعة المنشئة للحق (en-tête du tableau), الصيغة المحيَّنة.
- Paraphrases à remplacer par le libellé d'Adala (p. 31-32, 40, 42) : art. 49 (« مؤقت في جميع الأحوال »), art. 69 مكرر,
  art. 77 مكرر.

## 5. Retraites, § sec-retraites-rcar (2026-12-25) : vocabulaire du BO ar 3389 مكرر (1977)

Termes repris du texte ar officiel (BO ar 3389 مكرر, OCR tesseract relu sur l'extrait, pp. 3007-3020) : « معاش التقاعد العادي
الإجمالي », « معاش التقاعد النسبي الإجمالي », « الأجرة المتوسطة للحياة العملية » (salaire moyen de carrière), « الخدمات المنجزة
بالمكتب » / « المصالح العاملة » (services sédentaires / actifs), « معاش الزمانة », « الراتب المحوَّل » (réversion), « الإيراد العمري
القابل للتحويل », « تكوين رؤوس الأموال », « الدفتر الفردي ». NB : « الأجرة المتوسطة للحياة العملية » remplace aussi, dans le
paragraphe sur 2021, « متوسط أجرة المسار المهني » (non sourcé) ; le décret 2-20-935 ar (BO 7014) n'a pas été lu et peut dire autrement.
À relire : le tableau tbl-retraites-rcar-regles ar face au fr.

## SMIG/SMAG en dirhams constants (2026-12-25, § sec-prestations-sociales-smig, fig-prestations-smig-constant)

Paragraphe ar traduit du fr (non relu) et libellés : « بالأسعار الجارية » (forme du HCP, vocabulaire-ar.md) ; « بأسعار 2025 »
(dirhams de 2025, forgé) ; « القدرة الشرائية (رقم استدلالي، 100 سنة 2017) » (forgé ; « رقم استدلالي » = forme du HCP pour l'IPC).

## Glossaire des travailleurs non salariés (2026-12-25, PR #70, § sec-retraites-tns)

Entrées `pecule` et `regime-par-points` au statut **provisoire** (glossaire.yml) :
- « القنوة » (pécule, loi 99-15 art. 36-37) : forme de la note documentaire, **non lue sur le texte arabe officiel** de la loi
  99-15 (BO ar 6632) ; à confirmer, ou remplacer par le terme du BO ar.
- « نظام بالنقط » (régime par points) : intitulé de la page ar, absent des textes lus ; « نقط التقاعد » et « قيمة اقتناء النقطة »
  sont attestés. Phrase d'introduction ajoutée dans § sec-retraites-tns-points (« ويقوم النظام بالنقط على ما يلي: فكل… ») : à
  relire pour le style.
Entrées `revenu-forfaitaire` (« الدخل الجزافي ») et `auto-entrepreneur` (« المقاول الذاتي ») : sourcées sur le BO ar (décrets
2-18-625 et 2-21-928), relecture de forme seulement.

## Allocations familiales : réorganisation (2026-12-25, § sec-prestations-sociales-af et sec-prestations-sociales-smig)

Phrases ar **nouvelles** (traduites du fr par la session, non relues) : 1ᵉʳ paragraphe, dernière phrase (« وقد أحدثت الدولة… ») ;
§ « نظرة عامة » en entier (paragraphe d'ouverture, tableau « القانون المؤسِّس وأهم المراحل », note, trois points en gras — sauf la
fin du troisième, reprise —, paragraphe du plan) ; § « الإرساء » : début du 2ᵉ paragraphe (« وأصبح ظهير 1972… وتتضمن صيغته
الأصلية… ») retouché, fin du 3ᵉ (« وتحتفظ بسقف… » et les deux décrets de 1972) ; § « الشروط والمبلغ » : phrase d'ouverture, titres
des cinq étapes, étape 4, encadré de la formule, phrase sur le non-cumul avec le DSA ; § « الإصلاحات » : paragraphes « بين 1972
و2004 », « سنة 2004 » (sauf la citation du BO, reprise), « في يوليوز 2008 », « سنة 2014 » (1ʳᵉ phrase), « بين 2008 و2023 » (1ʳᵉ
et 2ᵉ phrases) ; titre de l'encadré replié et ses deux phrases sur les consolidés et la rédaction de 1972 ; § SMIG : 1ʳᵉ phrase
(« يُعدّ الحد الأدنى القانوني للأجر مرجعًا… »). Plan du volume : les deux puces af et smig. Titres forgés : « نظرة عامة »,
« الإرساء، 1959-1972 », « الشروط والمبلغ الجاري بهما العمل », « الإصلاحات، من 1972 إلى 2023 ».
Dispositif `allocations-familiales.yml` : traductions ar des étapes dahir-1-59-148 et dahir-1-72-184-redaction-1972 (période,
nature) ; **titre ar du dahir de 1959 forgé** (« بإحداث نظام للضمان الاجتماعي »), non lu au BO ar. **Résolu le 2026-12-27** : intitulé officiel lu au BO ar 2465 p. 262 (image) : « ظهير شريف رقم 1.59.148 في احداث نظام للضمان الاجتماعي » ; l'art. 1 nomme l'allocation « منح عائلية » (et non « التعويضات العائلية », terme des textes de 1972 et suivants) ; titre de la clé `bo-2465-1960-ar` aligné. Traduction ar de l'étape dahir-1-59-148 alignée (`dispositifs/allocations-familiales.yml`).
Coquilles corrigées dans des phrases reprises : « ويُُموَّل » → « ويُموَّل » ; « لـلـ صندوق » → « للصندوق ».

## Revenus forfaitaires des travailleurs non salariés (2026-12-25, relais 62, § sec-retraites-tns-forfaits)

Deux paragraphes ar traduits du fr ; vocabulaire repris du BO ar (7006, 7043 مكرر, 7102, couche texte) : « الدخل الجزافي »,
« القيمة الناتجة عن ضرب الحد الأدنى القانوني للأجر في النشاطات غير الفلاحية », « نظام النتيجة الصافية المبسطة / الحقيقية »,
« أرباب قوارب الصيد التقليدي », « بإرجاع مبلغ فارق الاشتراكات ». Forgés (à relire) : titre « المداخيل الجزافية », « قيمة مرجعية »,
« الحد الأدنى السنوي للأجر », « الواجب التكميلي » (forme du décret 2-21-749 non relue : « الواجبات التكميلية » ailleurs dans la page).
Ajout (même jour) : phrase ar des professions libérales (termes repris de la liste du décret 2-21-528,
BO 7043 مكرر p. 9876 : القوابل، المروضون الطبيون، النظاراتيون، صناع رمامات الأسنان، المختصون في الحمية والتغذية…) ; loi 47-23 : forme du BO reprise.

Ajout (26/12/2026, relais 75) — caisses, section « إدارة الصندوق الوطني للضمان الاجتماعي والوصاية عليه » (#sec-caisses-cnss-tutelle).
Termes repris des textes arabes officiels : « مؤسسة عمومية موضوعة تحت الوصاية الإدارية للوزير المكلف بالشغل », « مجلس إداري »,
« لجنة للتسيير والدراسة », « المتصرف ممثل الوزارة المكلفة بالمالية » (dahir 1-72-184, BO ar 3121 p. 2178-2180) ; « السلطة الحكومية التي
يفوض إليها ذلك », « عضو مجلس الإدارة الذي يمثل الوزير المكلف بالمالية » (décret 2.87.738, BO ar 3940 p. 415) ; « ويمارس الوزير المكلف
بالتشغيل من الآن فصاعدا الاختصاصات والصلاحيات » (décret 2.92.965, BO ar 4203 p. 791). Lus par OCR, puis contrôlés à l'image pour les
passages cités. Forgés (à relire) : le titre de la section, « وتتمثل الوصاية في بعض الصلاحيات », la légende du tableau et l'en-tête
« الفصول المعنية ».

Ajout (26/12/2026, relais 77) — caisses, § « إدارة الصندوق الوطني للضمان الاجتماعي والوصاية عليه » (#sec-caisses-cnss-tutelle), suite 1977-2025.
Termes repris des textes arabes officiels (note /tmp/note-cnss-art6-12.md §5, lus sur l'image) : « وصاية الدولة », « المراقبة المالية للدولة على
المنشآت العامة » (consolidé Adala, art. 6 ; elliptique au BO ar 7383 p. 1522), « الإدارة » (loi 02.24, art. 5, BO ar 7383 p. 1527), « المنظمات الأكثر
تمثيلا », « لجان متخصصة » (art. 8 nouveau, BO ar 7383 p. 1526), citation « يعهد للصندوق بتدبير أنظمة أخرى للحماية الاجتماعية … يصادق عليها المجلس
الإداري » (BO ar 7383 p. 1522). Comité : la page garde « لجنة التسيير والدراسة » (BO ar 3121, 1972) ; la note écrit « لجنة التدبير والدراسات » pour la
rédaction postérieure : laquelle retenir ? Forgés ou traduits du fr (à relire face au BO) : « منسوخة ضمنيا » (traduction de l'ACAPS fr
« implicitement abrogé ») ; « بمقرر للإدارة » (déchéance, art. 7) ; « مع مراعاة التشريع الجاري به العمل » (art. 8) ; « مع مراعاة الفصول 7 إلى 12 » (art. 14
de 02.24) ; « النظام الأساسي للمستخدمين », « الهيكل التنظيمي », « إعادة الجدولة » (art. 9 et 13) ; noms des fédérations de chambres (« جامعة غرف
الفلاحة… ») traduits du fr de la note, non relus sur l'arrêté 2815.25 (BO ar 7468 p. 9968) ; sigles UMT, UGTM, CDT, CGEM laissés en latin ; titre du
dahir-loi 1.77.185 traduit (BO ar 3387 p. 2701 non lu) ; « السلطة الحكومية المفوضة », légende du tableau, toutes les phrases de liaison.

Ajout (26/12/2026, relais 78) — prestations sociales, AF CNSS 1963-1973 (#sec-prestations-sociales-af-mise-en-place, tableau des étapes,
#sec-prestations-sociales-af-reformes, #sec-prestations-sociales-af-calcul). Les éditions arabes du décret 2.63.426 (BO ar 2666, 1963) et des
décrets 2.72.541 et 2.72.543 (BO ar 3140, 1973) ne sont pas lues : tout le texte ajouté est traduit du BO fr, à relire face à ces BO ar.
Termes repris de la page ou de textes ar déjà lus : « المقدار الشهري للتعويض العائلي », « لا يخول الحق في التعويض إلا إذا قبض المؤمن له في
الشهر أجرة تعادل ثمانين درهمًا على الأقل », « الحقوق المكتسبة في 31 مارس 1961 » (formules du 2.78.622, BO ar 3469 p. 1202) ; « مجموع الأجرة
الشهرية » (2.78.623) ; « القسط العيني », « الإعانة الصحية العائلية » (2.79.691) ; « كما غُيّر وتُمّم » (registre). Forgés, à relire : « بموجب
التشريع الجاري به العمل آنذاك » (fr « en application de la législation en vigueur », 2.63.426 art. 2) ; « المرسوم الملكي رقم 1008.65 » (graphie
du numéro) ; « عن رئيس المجلس وبتفويض منه، من طرف المدير العام للديوان الملكي أحمد رضا كديرة » (formule de signature et graphie du nom) ;
« الأولاد الذين يخولون الحق وحدود السن » ; « حصة للأجير » (part salariale) ; « التعويضات القصيرة الأمد / الطويلة الأمد » (repris du titre de
section de la page) ; « السقف الشهري » ; « شرط الأجرة (أقدم نص محدد) » (cellule « Ce qui y naît ») ; « لم تُقارن حرفيًا ».

Ajout (27/12/2026) — prestations sociales, salaire minimum et code du travail (#sec-prestations-sociales-smig, 3e phrase et suivantes) ; art. 40
après 2014 (#sec-prestations-sociales-af-reformes, « سنة 2014 »). Lu sur l'image du BO ar 5167 (p. 3969, 4027, 4071, 4135) et repris mot pour
mot : intitulé du dahir 1.03.194 ; « يسري مفعول … بعد انصرام أجل ستة أشهر من تاريخ نشره » (art. 589) ; « مدة الشغل العادية المقررة للأجراء في
2288 ساعة في السنة أو 44 ساعة في الأسبوع » (art. 184) ; « بنص تنظيمي », « الحلوان », « مكملات الأجر مادية كانت أو عينية », « الفوائد العينية »
(art. 356-357) ; définition de l'art. 358 (« القيمة الدنيا المستحقة للأجير… »). Forgés, à relire : « بحساب المدة من تاريخ إلى تاريخ » (fr « de date
à date ») ; « حساب أُجري هنا » ; « حاصل ضرب الأجر عن الساعة في مدة لا تنص عليها المدونة » ; « ولم يُرصد أي تعديل لاحق للفصل » ; « فهامش النص
المدمج … لا يذكر سوى القانون رقم 03.14 » ; « ويستند هذا الحد إلى مدونة الشغل » ; graphie « 65.99 » (BO ar) au lieu de « 65-99 » ailleurs sur la page.

Ajout (27/12/2026) — prestations sociales, avantages en nature 1989-1992 (#sec-prestations-sociales-smig, paragraphe « وقبل مدونة الشغل »).
Éditions arabes des BO 4012, 4082/4084 et 4159 non lues : paragraphe traduit du BO fr, à relire face à elles. Termes repris du BO ar 5167
(art. 357) : « الحلوان », « مكملات الأجر … العينية », « الفوائد العينية ». Forgés, à relire : intitulé de l'arrêté de 1949 (« قرار … يحدد قيمة الحلوان
والمزايا العينية التي تتقاضاها بعض فئات العمال والتي تدخل في حساب الحد الأدنى للأجر ») ; « تغذية مستخدمي الفنادق والمقاهي والمطاعم » ;
« أجر أساسي » ; « شريحة الأجر الشهري النقدي » ; « باستثناء المنح والتعويضات » ; « تاريخًا خاصًا لسريان مفعوله » ; graphie des numéros (2.89.447,
2.91.32, 2.92.486).

Ajout (28/12/2026) — prestations sociales, AF des salariés agricoles (#sec-prestations-sociales-af-reformes, fin du paragraphe « سنة 1981 » ;
ligne 2008 de @tbl-prestations-af-etapes). Lu sur l'image du BO ar 5649 (p. 2234-2235) et repris mot pour mot : intitulé du décret 2.08.357
(« يقضي باستفادة الأجراء العاملين بمؤسسات الاستغلال الفلاحية والغابوية والمرافق التابعة لها من التعويضات العائلية ») ; « ولاسيما الفصل السابع منه »
(visa) ; « ابتداء من فاتح يوليوز 2008 » (art. 1 ; le BO écrit « يوليو ») ; « نفس اشتراك … المحدد بالنسبة لأرباب العمل بالمنشآت الصناعية والتجارية
عملا بالفصلين 19 و20 » (art. 2) ; « طبقا للمقتضيات التنظيمية السارية المفعول على أجراء القطاع الصناعي والتجاري » (art. 3). Forgés, à relire :
« وقد حُدد هذا التاريخ بعد سبع وعشرين سنة » ; « ولا يحدد المرسوم نسبة خاصة بالفلاحة » ; « ولا يستند مرسوم 2008 إلى أي نص سابق صادر لتطبيق
الفصل السابع » ; « خضع الأجراء الفلاحيون للنظام منذ 1981 دون أن يخول لهم ذلك الحق » ; cellules du tableau (« تعويضات عائلية منصوص عليها في
قانون 1981 دون تاريخ للعمل بها », « التعويضات العائلية للأجراء الفلاحيين »).

Ajout (28/12/2026) — prestations sociales, décrets royaux 1007-65 et 1008-65 (BO fr 2778, 26/1/1966 ; édition arabe non lue) :
ligne 1966 de @tbl-prestations-af-etapes, #sec-prestations-sociales-af-mise-en-place (paragraphe 1963-1966 et paragraphe des cotisations de 1973),
note du tableau, « مبالغ ثابتة لفترات طويلة », paragraphe « بين 1972 و2004 ». Traduits du BO fr, forgés, à relire face à l'édition arabe :
« المرسومان الملكيان رقم 1007.65 ورقم 1008.65 » (graphie des numéros) ; « التعويضات اليومية عن الأمومة » ; « مجموع الأجرة الشهرية الإجمالية »
(fr « rémunération brute mensuelle totale ») ; « منحة الوفاة » (fr « allocation décès ») ; « معاشات الزمانة والشيخوخة والمتوفى عنهم » ;
« يُحتسب على الأجرة في حدود 500 درهم في الشهر » (plafond) ; « في صيغته الناتجة عن » ; « يفرد … اشتراكًا للتعويضات العائلية وحدها ».
« نسب المرسوم رقم 2.60.312 الصادر في 5 غشت 1960، المنسوخ » (cellule « قبل ← بعد », ligne 1966) : forgé, à relire.

Résolution (relais suivant, d'après docs/notes/note-ar-af.md, lu sur l'image) — prestations sociales, AF CNSS 1963-1973 et nourriture 1992.
Citations de l'édition arabe ajoutées (clés bo-2666-1963-ar, bo-3140-1973-ar, bo-4159-1992-ar) à côté de l'édition fr. **RÉSOLUS** (pris du BO ar) :
- « بموجب التشريع الجاري به العمل آنذاك » → « طبقا للتشريع المعمول به » ; « لا يخول الحق في التعويض إلا إذا تقاضى المؤمن له أجرة في الشهر تعادل
  على الأقل ثمانين درهما » ; « يُعترف به للمستفيدين الذين يتقاضون أقل من ثمانين درهما » ; intitulé « المرسوم رقم 2.63.426 بتحديد مقدار التعويض
  العائلي الممنوح من طرف الصندوق الوطني للضمان الاجتماعي » ; « عن كل طفل يخول الحق في التعويض » ; date « 23 جمادى الثانية 1383 » (BO ar 2666, p. 2690).
- « عن رئيس المجلس وبتفويض منه… » → « عن رئيس الحكومة وبتفويض منه، المدير العام للديوان الملكي: أحمد رضا كديرة » (BO ar 2666, p. 2690).
- Intitulés « بشأن التعويضات التي يدفعها الصندوق الوطني للضمان الاجتماعي » (2.72.541, p. 71) et « بتحديد مقدار واجبات الاشتراك المفروضة على
  المؤجرين والمأجورين والمقرر دفعها الى الصندوق الوطني للضمان الاجتماعي » (2.72.543, p. 73) ; « الباب الثاني : التعويضات العائلية » ; « مقيما في
  التراب المغربي » ; « يتابع تدريبا مهنيا » ; « يتابع دراسته في المغرب أو في الخارج » (p. 71) ; « 30 محرم 1380 » (2.60.319, art. 20, p. 73) (BO ar 3140).
- « مجموع الأجرة الشهرية » → « مجموع الأجرة الشهرية الإجمالية التي يتقاضاها كل مأجور » ; « واجب الاشتراك … قصد تسديد النفقات المتعلقة
  بالتعويضات العائلية » ; « حصة للأجير » → « ما يتحمله المأجور منه » (le texte dit « المؤجر / المأجور ») ; « السقف الشهري » → « الحد الأقصى البالغ ألف
  درهم » (art. 4 : « في حدود مبلغ أقصاه ألف درهم ») ; « التعويضات القصيرة الأمد / الطويلة الأمد » confirmé ; « المرسوم الملكي رقم 1008.65 »
  graphie confirmée, date « 8 رمضان 1385 » (BO ar 3140, p. 73).
- Intitulé de l'arrêté de 1949 → « القرار الصادر في 19 من رمضان 1368 (16 يوليو 1949) بتحديد قيمة الوهبات والمنافع العينية الممنوحة لبعض فئات الشغالين
  والداخلة في تقدير الأجرة الدنيا » ; « تقدر قيمة التغذية فيما يخص المستخدمين بالفنادق والمقاهي والمطاعم باعتبار الأجرة الأساسية » ; « الأجرة الدنيا
  القانونية في الساعة » ; « الأجور الشهرية المدفوعة نقدا للمستخدم باستثناء جميع المكافآت والتعويضات » ; graphie « 2.92.486 » (BO ar 4159, p. 899).
Restent forgés, à relire : « الأولاد الذين يخولون الحق وحدود السن » (cellule) ; « شرط الأجرة (أقدم نص محدد) » ; « لم تُقارن حرفيًا » ; l'art. 7 de
2.72.541 (bint/okht) et les art. 8-10 (BO ar 3140 p. 72 non lue) ; tout le bloc 1007-65/1008-65 (BO ar 2778 non lu) sauf la graphie 1008.65 ;
graphies 2.89.447 et 2.91.32 (BO ar 4012, 4084 non lus). Mention ar « صدر النص بالفرنسية في عدد 2665 » (BO ar 2666) non vérifiée.

## Dahir 1-59-148, art. 1, 20, 85, 86 (2026-12-27, § af-mise-en-place)

Phrase ar ajoutée après les art. 39 à 41, vocabulaire repris du BO ar 2465 lu sur l'image (p. 265 et 271) : citation de l'art. 20
« المتعلق بالمنح العائلية والتعويضات اليومية الممنوحة في حالة الأمومة » ; « ثلثين يتحملهما المشغلون وثلث يتحمله الأجراء » (texte :
« بنسبة ثلثين (2/3) يتحملها المشغلون وثلث (1/3) يتحمله الاجراء ») ; citation de l'art. 85 ; « صندوق الإعانة الاجتماعية » (art. 86).
Forgés, à relire : « فيسري إذن ابتداء من فاتح أبريل 1961 », « هو اليوم السابق لدخوله حيز التنفيذ », « تحت اسم «منح عائلية» ».

## Textes de 1960 (2026-12-27, § af-mise-en-place, tableau des étapes)

Trois paragraphes ar et trois lignes du tableau ajoutés ; vocabulaire repris du BO ar 2488 (p. 2044, dahir 1.60.104 : « القاطن
بالمغرب », « مائة وثمانية ايام متوالية كانت أم غير متوالية أثناء مدة التسجيل التي مقدارها ستة أشهر مدنية », « الولد الفريد »,
« لا تدفع الا للزوج وحده », « مقتضيات الجزئين الثاني والثالث ») et du BO ar 2495 (p. 2508-2509, décret 2.60.319 : « الإعانات »,
« المنح العائلية », « لا يستحق عن الولد الفريد اية منحة », « الأولاد اليتامى فاقدو الأب والأم », « للتمهين »). Le décret 2-60-312
: édition ar trouvée le 27/12 (BO ar 2500 p. 2802-2803, image) ; paragraphe réécrit sur ses termes (« مقادير الاشتراكات », « بصفة انتقالية »,
« اقصى الاجور الشهرية », « على كاهل المؤاجر », « 500 درهم ») ; « المنطقة السابقة للحماية الإسبانية » est celui du BO. Forgés aussi : « التعويض ابتداء من الولد الأول », « حدود سن الولد », « الاشتراك على عاتق
المشغل » (colonne « ce qui y naît ») ; phrases de liaison « وقد عُدِّل النظام قبل أن يدخل حيز التنفيذ », « ولا يحدد المرسوم أي مبلغ ».

## Dahir 1.61.249 et décret 2.62.221 (2026-12-27)
Ligne de tableau et phrase ar sur le dahir 1.61.249 : citation du BO ar 2656 p. 2185 (image). Phrase sur le 2.62.221 traduite du fr
(édition ar non cherchée ; forgé : « النسبة الانتقالية »). Titre ar de la clé bo-2656-1963-ar : relevé sur l'image le 27/12 (BO ar 2656 p. 2184), plus forgé.

## Caisse d'aide sociale, 1942-1961 (2026-12-27, § af-mise-en-place, paragraphes « قبل الصندوق الوطني »)
Repris du BO ar 2452 (p. 3090, 3097-3098, image) : « صندوق المساعدة الاجتماعية » (dahir 1.59.186, décret 2.58.1243) et
« صندوق الاعانة الاجتماعية » (arrêté de 1959 ; aussi BO ar 2465 art. 86) — le BO emploie les deux noms ; le titre du § retient
« صندوق الإعانة الاجتماعية ». Citations : « المنح العائلية », « المنحة المالية العائلية », « غير الولد الفريد كيفما كان مبلغ الاجور
أو المرتبات... », « ستة اطفال على الاكثر », « وينقسم الدرهم الى مائة فرنك ».
Forgés (textes de 1942 et 1947 non repérés dans les BO ar 1539 et 1811, traduits du fr) : « صندوقًا للإعانة الاجتماعية »,
« مؤسسة ذات منفعة عامة », « الفرنسيين أو من في حكمهم », « الصناع التقليديين », « المنطقة الفرنسية من الإيالة الشريفة »,
« ممتلكاتها فيما وراء البحار », « الكاتب العام للحماية », « في انتظار تحديد نسبة المقاصة », « إعانات » (pour « prestations »),
« قرار الإقامة العامة ».

## Caisse d'aide sociale, arrêtés du 4/10/1950 (2026-12-27, TXT-17, § af-mise-en-place)
Textes absents du sommaire du BO ar 1980 (p. 1, image) : tout est traduit du fr (BO fr 1980, p. 1266-1268). Repris du BO ar
2452 : « الولد الفريد », « غير الولد الفريد », « صندوق الإعانة الاجتماعية ». Forgés : « المحدد لكيفيات تطبيق », « المنح والإعانات »
(« allocations et prestations »), « كل عامل في خدمة مشغل منخرط », « تراب الحماية », « الولد الفريد لا يخول الحق في أية منحة »,
« يتيم الأب أو الأم », « الأجر الإضافي العائلي » (« sursalaire familial »), « شرائح ». Le paragraphe de 1947 emploie
« الولد الوحيد » (forgé) : aligné sur « الولد الفريد » du BO (BO ar 2452, 2465) le 2026-12-28, dans toute la page ar des
prestations et le dispositif (allocations-familiales.yml).

## Caisse d'aide sociale, arrêtés de 1947-1949 (2026-12-28, TXT-17, § af-mise-en-place)
Textes lus au BO fr seulement (1812, 1835, 1862, 1903, 1908, 1913) ; éditions arabes non cherchées : tout est traduit du fr. Forgés :
« أجر إضافي عائلي » (déjà employé pour « sursalaire familial »), « تعويضات عائلية » (« prestations familiales », intitulé des
sections), « أعماله ذات النفع الجماعي » (« œuvres d'intérêt collectif »), « مدير الشغل والشؤون الاجتماعية » (« directeur du
travail et des questions sociales »), « يتكفلون به وحدهم تكفلًا فعليًا » (« à leur charge exclusive et effective »),
« اشتراك إضافي » (« cotisation supplémentaire »), « الاشتراك العام » (« cotisation générale »), « بصرف النظر عن جميع
المقتضيات المخالفة » (« nonobstant toutes dispositions contraires », dahir du 4/7/1949 ; « بصرف النظر عن » repris du BO ar 3403).

## Dahir 1.57.257 (2026-12-27, TXT-17, § af-mise-en-place)
Repris du BO ar 2361 (p. 186-188, image) : citations entre guillemets verbatim (« المتعلقان بتطبيقه » tel quel au BO). Rédigé
(non tiré du BO) : le liant des phrases, « ولا يحدد الظهير مقدار المنح ولا نسبة الاشتراكات », « النشرة الفرنسية ».

## Annexe PIB long du cadre (2026-12-27, site/ar/cadre/_annexe_pib.qmd, data/libelles-ar.yml)
Repris : « سنة الأساس » (ASM, pages ar du cadre) ; « نظام المحاسبة الوطنية لسنة 2008 » (communiqué du HCP relayé par la presse,
27/12, non lu sur un document du HCP). Forgés : « محتسبة بأثر رجعي » / « أعادت احتساب الحسابات بأثر رجعي » (rétropolation ;
terme du HCP en arabe non trouvé), « سلاسل غير مربوطة » / « دون ربط » (sans raccord), « معامل ربط » (coefficient de raccord),
« انقطاع في سنة الأساس » (rupture de base), « خدمات الوساطة المالية المقيسة بصورة غير مباشرة » (SIFIM, forme du SCN arabe
présumée, non vérifiée), « مؤشرات التنمية العالمية » (WDI, nom arabe usuel de la Banque mondiale, non vérifié).
Ajout (relais 84 bis, séries SCN 1968) : forgés « نظام 1968 » (forme courte), « شعبة الإحصاء في الأمم المتحدة » (UNSD),
« الحسابات الرسمية التي أحالها المغرب », « ربط بمعامل » (raccord par coefficient), « السلسلة 10 / 20 ».

## Salaire plafond du RCAR (2026-12-27, site/ar/retraites/index.qmd § sec-retraites-rcar, data/libelles-ar.yml)
Repris de la source (en-têtes bilingues du XLSX du RCAR, data.gov.ma) : « سقف الاجرة السنوي (بالدرهم) », « سقف الاجرة الشهري
(بالدرهم) » (hamza ajoutée : « الأجرة »). Forgés : « يُبلَّغ إلى علم المعنيين بالأمر » (porté à la connaissance des intéressés,
décret 2-20-935 art. 36 : édition arabe, BO 7014, non lue), « البوابة الوطنية للبيانات المفتوحة » (portail data.gov.ma),
« تطور سقف الأجرة » (titre du jeu ; titre arabe du jeu non vu).

## Annexe prélèvements long du cadre (2026-12-27, site/ar/cadre/_annexe_prelevements.qmd)
Repris des pages ar du cadre : « الضرائب على الإنتاج والواردات », « الضرائب الجارية على الدخل والممتلكات », « المساهمات الاجتماعية »,
« حساب التوزيع الثانوي للدخل ». Forgés : « الاقتطاعات على المدى الطويل » (titre), « سنةَ أساسٍ بسنةِ أساس » (base par base),
« الناتج الداخلي الإجمالي حسب المقاربات الثلاث » (PIB selon les trois approches ; intitulé arabe du tableau HCP non vu),
« مقاربة الدخل / مقاربة الإنتاج », « الاقتصاد الوطني (S.1) » (économie totale ; terme HCP arabe non vérifié).

## Retraites CNSS, invalidité (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-cnss-invalidite)
Repris des BO ar lus sur l'image : « يظن أنها مستمرة », « عاجزا عجزا تاما عن مزاولة أي عمل يدر عليه نفعا », « الطبيب المعين من قبل
الصندوق … أو طبيب مقبول لديه » (BO 6746, loi 84.17), « الطبيب المعالج » (BO 5263, loi 17.02), décret 2.72.541 art. 13-19 (BO 3140,
p. 72-73 : « يقدر العجز الكلي عن العمل », « وهن في الجسم قبل الأوان », « المحكمة الاجتماعية »). Forgé : « مجموعة هيئة مراقبة التأمينات »
(recueil ACAPS de 2014) ; rendu de l'énumération de 1972 de l'art. 48 (« السل والسرطان وشلل الأطفال والمرض العقلي », lue en fr seulement).

## Retraites CNSS, modificatifs du décret 2-72-541 (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-cnss-invalidite)
Repris du recueil CNSS ar (2024, p. 80) : « الإعانة الممنوحة عن الوفاة ». Forgé : « مجموعة النصوص التي نشرها الصندوق … المحيَّنة في نونبر 2024 »
(désignation du recueil), « دون إحالة على أي نص مغيِّر ».

## RCAR 1977, annexe I et art. 53-54 du décret 2-77-551 (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-rcar)
Repris du BO ar 3389 bis lu sur l'image (p. 3022-3023) : « صندوق مخاطر الشيخوخة », « صندوق معاشات الزمانة والوفاة », « صندوق الموازنة »,
« المساهمات القابلة للتغيير المخفضة بنسبة واحد في المائة », « الملحق I », « الخدمات بالمناصب العاملة », « الخدمات في المناصب المزاولة بالمكتب »,
« السن التي يمكن أن يحصل فيها على راتب التقاعد العادي », « المدة الفعلية للخدمات اللازمة ». Forgé : « الخدمات بالمكتب » (abrégé), la phrase
de synthèse « تقدِّم بشهرين و12 يوما السن… ».

## RCAR, modificatifs de 1993, 2013 et 2016 (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-rcar)
Repris des BO ar lus sur l'image : BO 4220 p. 1644-1645 (« السن التي يشرع عند بلوغها في الانتفاع بمعاش التقاعد », « الخدمات المسماة
«بالخدمات المتعبة» » — le BO de 1977 disait « المناصب العاملة » —, « خدمات يعتد بها في حساب معاش التقاعد », « التعويضات العائلية », الفصل 33
المكرر) ; BO 4225 p. 2071-2072 (« الاستفادة المبكرة », « متوسط الأجرة السنوية المقررة في النظام », « صندوق الزمانة والوفاة », « صندوق
التعويضات العائلية », « صندوق الموازنة ») ; BO 6156 p. 4390 (« مدة الخدمة الفعلية الصحيحة أو الممكن تصحيحها », « وضعية مزاولة النشاط ») ;
BO 6176 p. 5720. Forgé : phrases de liaison (« ويعود الحد الأدنى لمعاش النظام إلى سنة 2013 », « يُعمل بكل منهما ابتداء من… »).

## RCAR, loi 05-89 (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-rcar)
Rendu de l'arabe sur l'édition fr seulement (BO fr 4027 p. 40) : le texte original (BO ar 4026, page non repérée au sommaire) n'a pas été lu ;
« حد سن المستخدمين », « الأعمار المعترف بمعادلتها » sont forgés, à aligner sur le BO ar 4026.
RÉSOLU (2026-12-29) : texte original lu sur l'image au BO ar 4026 p. 1775 (repéré par LegiMaroc) ; phrase réécrite sur ses
termes (« يحال إلى التقاعد ... عند بلوغهم سن الستين أو السن التي يحق لهم عند بلوغها الحصول على راتب تقاعد بمقتضى الفصل 19 »,
« عند انقضاء أجل أقصاه 6 أشهر », « ترجأ إحالتهم », « فاتح الشهر التالي لتاريخ نشره », « تنسخ أحكام الفصل 34 ») ; termes forgés
retirés. Forgé restant : liaisons (« ويقضي ... بأن »). Remarque : l'ar dit « l'âge ouvrant droit à pension en vertu du
fasl 19 » là où le fr dit « âges reconnus équivalents pour les emplois dits actifs » ; chaque édition suit son texte.

## RCAR, rectificatif de 1978 et placements de 2007 (2026-12-27, site/ar/retraites/index.qmd, § sec-retraites-rcar)
Repris des BO ar lus sur l'image : BO 3403 p. 160 (« استدراك », « فيما يخص الأعوان المرسمين التابعين للمؤسسات العمومية »,
« بصرف النظر عن المقتضيات المتعلقة بالمقدار الأقصى المنصوص عليه في الفصل 17 », ancien « بالرغم عن المقدار الأقصى المحدد في الفصل 17 ») ;
BO 5591 p. 4698 (art. 67 : énumération reprise, « نسبة 50 في المائة من قيمتها المقدرة », « بإذن من الوزير المكلف بالمالية »,
« صندوق الإيداع والتدبير »). Forgé : phrases de liaison. À signaler au relecteur : en fr, le rectificatif remplace « nonobstant » par
« sans préjudice des dispositions relatives au plafonnement » ; en ar, « بصرف النظر عن » (« indépendamment de ») paraît garder le sens
de « nonobstant » : les deux éditions semblent diverger sur le sens.

- 2026-12-28, retraites, § sec-retraites-cnss-revalorisation (paragraphe « وبين هذين المرسومين ») : constat d'absence de
revalorisation CNSS 1979-1993. Repris des textes : titres des décrets 2.72.541 et 2.82.667 (« بشأن التعويضات التي يدفعها
الصندوق الوطني للضمان الاجتماعي », BO ar 3670), « التعويضات العائلية », « منحة الوفاة » (termes déjà employés au volume
prestations sociales). Forgé : « مرسوم ... بالزيادة في رواتب » pour « décret de revalorisation des pensions » (le titre ar du
2.78.624 n'a pas été relu sur l'image), phrase de liaison.

## Caisse d'aide sociale, taux de cotisation 1958 (2026-12-28, § af-mise-en-place)

Repris du BO ar 2390 (p. 1882, image) : « المرسوم الصادر في 2 جمادى الثانية 1377 الموافق لـ 25 دجنبر 1957 بشأن تحديد كيفيات
تطبيق الظهير الشريف », « مقدار الاشتراك الواجب دفعه الى صندوق الاعانة الاجتماعية من لدن البحارة الصيادين بالحصة », « القوارب »,
« سفن معدة لصيد السردين واخرى مجهزة باحبال طافية بها صنانير » (arrêté du 22/5/1958). L'arrêté du 9/7/1958 (employeurs, 8 %,
plafond 50 000 F) est absent du sommaire du BO ar 2390 : sa phrase est traduite du fr (BO fr 2390 p. 1280). Forgés : « نسبة
الاشتراك الواجب على المشغلين دفعه », « سقف للأجور الشهرية المعتمدة في حساب الاشتراكات », « القراران المحددان للنسب ».
Suite (même jour, cotisation 1950-1957) : arrêtés de 1953, 1954, 1955 et décret 2-57-1307 lus au BO fr seulement (2120, 2170,
2175, 2228, 2341) ; éditions ar non cherchées. Forgés : « اشتراك المشغلين », « الكاتب العام للحماية », « بعد استشارة المجلس
الإداري للصندوق », « أُبقي عليها », « فصل فريد » (repris du BO ar 2390 pour « article unique »).

## Caisse d'aide sociale, textes de 1951-1952 (2026-12-28, § af-mise-en-place)

Textes lus au BO fr seulement (2006, 2019, 2081, 2086) ; éditions ar non cherchées. Forgés : « منحة للنساء النفساوات »
(allocation aux femmes en couches), « الأجر المدفوع للعامل خلال الشهر من طرف كل واحد من مشغليه », « المنطقة الفرنسية للحماية »,
« لدى مشغل واحد أو أكثر من المشغلين المنخرطين أو المعفيين من الانخراط », « يجعل استخلاص الاشتراكات شهريًا », « فهارس الجريدة الرسمية »
(sommaires). Repris des paragraphes voisins : « الولد الفريد », « الكاتب العام للحماية », « المجلس الإداري للصندوق ».

## Éditions arabes des dahirs de 1949 et 1952 (2026-12-28, § af-mise-en-place)

Lus sur l'image : BO ar 1919 p. 1384 (dahir du 4/7/1949), BO ar 1927 p. 1813 (dahir du 17/9/1949), BO ar 2086 p. 6346-6347
(dahir du 18/8/1952). Repris : titres ar des trois dahirs ; « يحكم بغرامة يتراوح قدرها بين 2000 فرنك الى 12.000 على كل عامل ادلى
عمدا بتصريحات غير صحيحة تتعلق بحالته العائلية » ; « يمكن الزام المواجرين المنخرطين بان يدفعوا المنح العائلية الى مستاجريهم
المنتفعين بهذه المنح ويكون دفعهم هذا لحساب الصندوق ». Le BO de 1952 dit « المواجرين » / « المستاجرين » (employeurs /
salariés) là où le texte du guide emploie « المشغلين » / « المستخدمين » : à harmoniser par un relecteur. Dahir du 4/7/1949 : la
fin du فصل فريد (« وذلك من غير الاولاد الذين هم تحت نفقة … ») est d'une lecture incertaine, non citée. Arrêtés résidentiels et du
SG de 1950-1952 : non cherchés en ar (absents du sommaire ar en 1950).

## Page « À propos » (relais 96, 29/12/2026)

site/ar/a-propos.qmd : texte commun repris du gabarit du socle (premier jet, Q308 a) ; prose propre au Maroc forgée (objet du guide : « منذ عهد الحماية »، « الجريدة الرسمية » ; langues de contribution) : à relire.

## Scission des sections C6 (lisibilité, branche lisibilite/c6-scissions)

Titres ar forgés (proposés par l'architecte, à relire) : prestations « الإرساء: صندوق الإعانة الاجتماعية، 1942-1961 », « نظام الضمان الاجتماعي، من ظهير 1959 إلى ظهير 1972 », « التعويضات العائلية اليوم: الشروط والمبلغ », « إصلاحات التعويضات العائلية، من 1972 إلى 2023 » ; fiscalité « الضريبة على الدخل للأجراء والمتقاعدين », « قانون المالية لسنة 2027 والضريبة على الدخل » ; caisses « إدارة الصندوق الوطني للضمان الاجتماعي والوصاية عليه، 1972-1993 », « المجلس الإداري للصندوق الوطني للضمان الاجتماعي في القانون رقم 17.02، 2004-2025 », « إدارة الصندوق الوطني للضمان الاجتماعي في القانون رقم 02.24، 2025 ». Usage de « الإرساء » et graphie « 17.02 / 02.24 » à confirmer.
Phrases forgées : annonce de § af-regime-1959 (« يتولى الصندوق الوطني للضمان الاجتماعي، المُحدَث بظهير 1959، أداء المنح العائلية ابتداء من فاتح أبريل 1961 بدلًا من صندوق الإعانة الاجتماعية… », reprise de l'ouverture de § af-mise-en-place) ; annonce de § fiscalite-ir-salaires (« يخضع دخل الأجراء والمتقاعدين لقواعد خاصة به… »، « ضريبة هؤلاء الملزمين ») ; « وتسير الأقسام الموالية وفق الترتيب التالي » (§ af) ; « ويتعلق التعديلان الكبيران لظهير 1972 » (§ caisses-cnss-2004) ; phrases ajoutées aux puces du plan des volumes prestations, fiscalité et caisses (« وتفصّل ذلك أربعة أقسام… »، « وللقواعد الخاصة بالأجراء والمتقاعدين قسمها… »، « … قسم خاص بكل منهما »).

## Décret 2.57.1386 (BO ar 2365), prestations, § af-mise-en-place (2026-12-29)

Citations recopiées de l'image (p. 426-430). Phrases de liaison forgées, à relire : « وكان نصه بالفرنسية قد صدر في العدد
2361 … وهذه النشرة غير متاحة » ; « ولا يتبين من النص هل هما شرطان مجتمعان أم استثناءان » (art. 11, enfant unique) ;
« ويحيل المرسوم، كما يحيل الظهير، على قرارات وزير الشغل والشؤون الاجتماعية في تقدير الاعانات وفي أقصى مبلغ الأجرة
المعتمد وفي مقدار الاشتراكات » ; « الصيادون بالمساهمة » (BO : « الصيادين بالمساهمة ») ; « الولد المزاول لدروس الصناعة »
(BO : « الولد المزاول لدروس الصناعة طبق الشروط المقررة … »). Question : la clause « enfant unique » de l'art. 11 se
lit-elle en arabe comme deux conditions cumulées ou comme deux exceptions ?

## Décret 2.59.2034 et arrêté du 15/1/1960 (Tanger, ancienne zone espagnole), § af-mise-en-place (2026-12-29)

Citations du BO ar 2465 p. 273 (image). Forgé, à relire : « ولم يكن النظام يشمل آنذاك إلا المنطقة الفرنسية السابقة » ;
« ويسمي النص العربي لهذا المرسوم الصندوقَ «صندوق التعاون الاجتماعي»… » ; phrase sur l'arrêté du 15/1/1960 (édition ar non
lue : « سقف شهري », « هذين الإقليمين », « يفوق بنقطة واحدة »). Question : le BO ar nomme la caisse « صندوق التعاون
الاجتماعي » dans le 2.59.2034 et « صندوق الاعانة الاجتماعية » ailleurs ; le guide garde la seconde hors citation.


## Santé, cotisation AMO des pensionnés de la CNSS (relais 101, 29/12/2026)

Citations du BO ar 5981 p. 4731 (image, décret 2.11.464) : « يساوي أو يفوق المبلغ الأدنى الشهري لرواتب الزمانة أو
الشيخوخة الذي يصرفه الصندوق الوطني للضمان الاجتماعي », « نفس نسبة الاشتراك على المعاشات المؤداة لذوي الحقوق »,
« كيفما كان مبلغ المعاش ». Forgé, à relire (édition ar de 2005, BO 5344 ar, non lue) : « 910 دراهم في الشهر في قطاع
الفلاحة و1 289 درهمًا في القطاعات الأخرى », « دون تاريخ نفاذ خاص به », « ويبقى شرط 2011 قائمًا ».

## Fiscalité, doctrine DGI sur les heures supplémentaires et les congés payés (relais 102, 29/12/2026)

Source en français seulement (note circulaire DGI n° 717, tome I, avril 2011, p. 352 et 493 : « indemnités … de congé
payé », « indemnités pour travaux supplémentaires », annexe IV « Imposable / Déductible »). Forgé, à relire (§
sec-fiscalite-ir-indemnites ar) : « مذكرتها الدورية رقم 717 » (intitulé ar officiel de la note non lu), « التعويضات «عن
العطلة المؤدى عنها» و«عن الأشغال الإضافية» », « خاضعًا للضريبة … وقابلًا للخصم », « وهذا التفسير الإداري ليس نصًا منشورًا
في الجريدة الرسمية ».

## Prestations, assiette de la Caisse d'aide sociale (arrêté du 14/11/1949, relais 103, 29/12/2026)

Arrêté directorial du Protectorat, sans édition arabe (BO fr 1937 p. 1515). Repris du BO ar (titre du décret 2.88.144,
BO ar 3933 p. 263) : « الوهبات والمنافع العينية », « تقدير الأجرة الدنيا ». Forgé, à relire : « قرار مدير الشغل »,
« الصنف أ … ج », « المنطقة الأولى … الرابعة », « وعاء الاشتراك ». Relais 104 (30/12) : « المرشدات في قاعات السينما » remplacé
par le terme du BO ar 2493 p. 2366 (arrêté 60.219 de 1960) : « معينات المقاعد (الفاتحات) بالمؤسسات السينمائية » ; le BO y dit
« الصنف أ أو ما فوقه », « الصنف ج أو دونه » (repris) et « الحلوان والمنافع العرضية » pour pourboires et avantages en nature (non
repris : le guide garde « الوهبات والمنافع العينية » du décret 2.88.144). Forgé, à relire : « وقد رُفع هذا الجدول مرتين »,
« فقدّمه … إلى فاتح أبريل 1960 », « وتختلف النشرتان في رقم واحد ».

## Cotisations, assiette CNSS 2025 (loi 02-24, arrêtés 1314.25 et 1315.25, relais 104, 30/12/2026)

Repris du BO ar 7383 p. 1524 (art. 19), 7399 p. 2390 et 7443 p. 7326-7333 : citations entre guillemets, intitulés des rubriques
(« التعويض عن النقل صوب المقر الاعتيادي للعمل », « التعويض عن التمثيل », « التعويض عن الفصل والضرر », « مكافأة القفة »…). Forgé, à
relire : « وصحح استدراكٌ صياغة بندين … دون تغيير أي رقم », « ولم يُعثر على نص منشور قبل 2025 يحدد هذه الاستثناءات ».

## Prestations, financement de l'aide sociale directe (FAPSCS, relais 106, 30/12/2026)

Repris du BO ar 6944 bis p. 8390 (LF 2021, art. 15, lu sur l'image) : « حساب مرصد لأمور خصوصية », « صندوق دعم التماسك
الاجتماعي », « صندوق دعم الحماية الاجتماعية والتماسك الاجتماعي », « المبالغ المدفوعة لفائدة منظمات الحماية الاجتماعية برسم
المساهمة في تمويل الحماية الاجتماعية ». Forgé (traduit du rapport CST fr, PLF 2026, § 2.2.8 ; édition ar non lue), à relire :
« برنامج «تيسير» », « مبادرة «مليون محفظة» », « الدعم المدرسي » (aide à la scolarité), « مع احتساب الرصيد المرحل ».

## Santé, renvoi aux revenus forfaitaires des non-salariés (relais 106, 30/12/2026)

Phrase de renvoi au volume des retraites (§ sec-retraites-tns-forfaits), forgée, à relire : « أما المضاعفات المحددة فئةً فئةً
منذ سنة 2020 … فمفصلة في مجلد التقاعد », « للاشتراك … الأساس نفسه ». Termes repris du BO ar 7043 bis (« المساهمة المهنية
الموحدة », « المقاولين الذاتيين »).

## Santé, loi 65-00 art. 46-48 (assiette et taux, relais 106, 30/12/2026)

Repris du BO ar 5058 p. 3455 (lu sur l'image) : citations entre guillemets ; « وعاء », « معاش التقاعد التكميلي », « الاحتياطي
الأمني », « الفرقاء الاجتماعيين ». Forgé, à relire : « ويضع القانون كذلك قواعد الاشتراكات ».

## Santé, loi 65-00 art. 106-113, 147-148 (financement, régime transitoire, entrée en vigueur ; relais 107, 29/12/2026)

Repris du BO ar 5058 p. 3463-3464 et 3467 (lus sur l'image) : citations entre guillemets ; « طرائق التمويل », « رجال التأطير
والصف بالقوات المساعدة », « النظام الجماعي لمنح رواتب التقاعد », « واجب الاشتراك », « من المنبع », « مساهمة أرباب العمل »,
« في انتظار تنصيب الوكالة الوطنية للتأمين الصحي ». Forgé, à relire : phrases de liaison (« يحدد القانون الوعاء في قسم خاص »,
« وتستند مراسيم نسب الاشتراك الصادرة سنة 2005 إلى المواد … », « وهو أجل لا يرد في النسخة الفرنسية »).
Divergence fr/ar signalée dans le texte : art. 147 al. 2, délai de 12 mois présent en ar (p. 3467), absent en fr (p. 1350).

## Santé, loi 60-22 (art. 3-16) et loi 21-24 (relais 107, 29/12/2026)

Repris du BO ar 7204 p. 5157-5158 et du BO ar 7328 p. 5364-5365 (lus sur l'image) : citations entre guillemets ; « منظومة
استهداف المستفيدين من برامج الدعم الاجتماعي », « مستويات التنقيط », « مدة تدريب », « مادة 14 مكررة », « في وضعية سليمة ».
Forgé, à relire : phrases de liaison et paraphrases hors guillemets (art. 4, 9, 11 de la loi 60-22 ; art. 3 et 4 de la loi 21-24).

## Compensation et FAPSCS, exécution de la LF 2024 (relais 108, 29/12/2026)

Repris du rapport ar de la Cour des comptes (cdc-relf-2024, p. 40 et tableau 72 p. 81, lus sur l'image) : « دعم أثمنة
الاستهلاك والإجراءات المواكبة », « فصل التكاليف المشتركة للتسيير », « الاعتمادات النهائية / المفتوحة », intitulés des
dotations par produit et des mesures d'accompagnement, « الالتزامات بالنفقات », « النفقات المأمور بصرفها المؤشر عليها » ; tableau 11 p. 19 (fiscalité) : « المداخيل الجبائية », « مشروع قانون التصفية ».
Forgé, à relire : « المكتب الوطني المهني للحبوب والقطاني » (nom de l'ONICL, repris de l'usage, absent des pages lues ;
la synthèse citée est en français), phrases de comparaison avec la SCRT et le rapport sur la compensation.

Relais 109 (cotisations, § sec-cotisations-sociales-d61) : forgé, à relire : « الإدارات العمومية بصفتها مشغّلة », « الأسر بصفتها
مشغّلة » (administrations publiques et ménages en tant qu'employeurs, D.12 par secteur), phrase sur la révision de 2021.

Relais 112 (retraites, § sec-retraites-cmr, taux avant 2016) : vocabulaire repris des BO ar lus sur l'image (3087 مكرر
p. 3398 : « اقتطاعا قدره 7 % … مبلغ المرتب الأساسي » ; 5207 p. 1877 : « الاقتطاع من أجل معاش التقاعد »، « نسبة مساهمات
الدولة والجماعات المحلية والمؤسسات العمومية المعنية »). Forgé, à relire : « وهذه النسب البالغة 10 % هي التي رفعها القانون رقم 71.14 ».

Relais 112 (fiscalité, LF 2026) : citations du BO ar 7465 bis lues sur l'image (p. 9674 : « مؤسسات التمويلات الصغيرة … جمعيات
التمويلات الصغيرة » ; p. 9676-9677 : « العجائن الغذائية قصيرة الشكل غير المطبوخة وغير المحشوة »). Forgé, à relire : « العجائن
الغذائية غير القصيرة الشكل » (dans l'énumération des produits à 10 %), « ولا يبقي في سعر 10 % إلا ».

Relais 112 (fiscalité, LF 2019) : citation du BO ar 6736 مكرر p. 9620 (« على الشريحة التي يفوق فيها مبلغ الربح الصافي 1.000.000
درهم ») et énumération reprise de la même page ; p. 9627 : « سعر الحد الأدنى للضريبة »، « المنتجات النفطية »، « الكهرباء »، « الأدوية »،
« بالنسبة للمهن » (images). Forgé, à relire : « مع الإبقاء على 0,25 % بالنسبة لبعض العمليات ».

Relais 112 (fiscalité, LF 2022) : citation du BO ar 7049 مكرر p. 10499 (« يخفض هذا السعر إلى 0,40% بالنسبة للمنشآت التي تصرح بحصيلة
جارية إيجابية دون احتساب الاهتلاك », image). Forgé, à relire : « ويبقي … على سعر 0,50 % ».

Relais 112 (fiscalité, LF 2020) : citations du BO ar 6838 مكرر p. 11096 (« يخفض سعر الجدول من 31% إلى 28% … ») et p. 11105
(« غير أنه يرفع هذا السعر إلى 0,60 % … »), images. Forgé, à relire : « ثم يحدده … في 0,50 % »، « بالنسبة للإقرارات المودعة ».

Relais 112 (fiscalité, LF 2016 et 2018) : éditions ar non repérées au corpus ; seule l'édition fr est citée. Forgé, à relire :
« بأربعة أسعار: 10 % إلى غاية 300 000 درهم … و31 % لما يفوق ذلك »، « ويصفها بأنها «تصاعدية» » (traduction de « aux taux progressifs »).

Relais 113 (fiscalité, LF 2008, BO ar 5591 p. 4611, 4624, images) : repris du BO « بالنسبة للسنوات المحاسبية المفتوحة ابتداء من
فاتح يناير 2008 » (8-III-3). Forgé, à relire (8-IV non lu en ar) : « وتظلّ المنشآت المشار إليها في المادة 9 من قانون المالية لسنة 2004
خاضعة لأسعار السنة المحاسبية 2007 ».
LF 2013 (BO ar 6113 p. 6694, 6708, images) : « على الأرباح المحققة برسم السنوات المحاسبية المفتوحة ابتداء من فاتح يناير 2013 » repris du BO (IV-2) ; seul « يطبّق » est ajouté.
LF 2014 (BO ar 6217 bis p. 8062, 8070, images) : forgé, à relire : « ويرجع الحد الأدنى البالغ 3 000 درهم بالنسبة للشركات إلى قانون المالية … الذي رفعه إلى هذا المبلغ بعد أن كان 1 500 درهم في مدونة 2007، وبقي الحد الأدنى … مطبقا على الخاضعين للضريبة على الدخل ».
Relais 113 (LF 2016 et 2018, éditions ar trouvées aux numéros ordinaires 6423 p. 10085 et 6633 p. 7347, images) : « بالأسعار النسبية التالية » (2016) et « بالأسعار التصاعدية التالية » (2018) repris du BO ; « بأربعة أسعار » remplacé ; la mention « «تصاعدية» » du relais 112 est confirmée par le BO.

Relais 114 (fiscalité, § sec-fiscalite-autres-tic) : repris du BO, sur l'image — « الضرائب الداخلية على الاستهلاك » (titre de
l'art. 5 de la LF 2027, BO ar 7568 مكرر p. 9538 ; « الضريبة الداخلية على الاستهلاك », BO ar 7049 مكرر p. 10496 et avis ر/3/22, BO ar
7140 مكرر p. 7127), « المقدار العيني », « المقدار القيمي لثمن البيع للعموم خارج الضريبة على القيمة المضافة وخارج المقدار العيني »,
« المبلغ الأدنى للتحصيل », « لكل 1000 سيجارة » (tableaux de 10496 et 9539), « الغازوال », « البنزين », « درهم للهكتولتر »
(7127). Écart à trancher : le glossaire (tic) a pour terme principal « الرسوم الداخلية على الاستهلاك » (note PLF 2026 p. 130) ; le
BO dit « الضرائب » — la section nouvelle suit le BO, le § sec-fiscalite-2026 garde « الرسوم ». Forgé, à relire : « طريقتي الفرض »،
« مبلغ ثابت حسب الحجم »، « ولم يرصد الدليل أي تعديل »، « السطر I من الجدول «ط» ».

Relais 114 (retraites, loi 19.97, BO ar 4518 p. 3743-3745, images) : repris du BO « الفصل 24 ـ 2 » (= art. 24 bis fr),
« مساهمات في معاشات التقاعد المستحقة لموظفيها ومستخدميها »، « 7 % من عناصر الأجرة كما هي محددة في الفصل 11 »، « التعويضات والمكافآت
الدائمة التي يتمتع بها الموظف أو المستخدم بحكم وضعيته النظامية »، « اقتطاعًا إضافيًا عن كل سنة من الخدمات السابقة الصحيحة أو التي
طلبوا تصحيحها »، « 4 % من نصف مبلغ »، « في أقساط شهرية موزعة على مدة لا تتجاوز عشر سنوات تبتدئ من فاتح يناير 2000 »، « يدخل هذا
القانون حيز التنفيذ من فاتح يونيو 1997 ». Forgé : liaison « الذي غيّر القانون نفسه بنده 3 ».

Relais 115 (fiscalité, § sec-fiscalite-autres-tic, produits sucrés et boissons) : repris du BO ar, sur l'image — tableau
« ض » « الضرائب الداخلية على الاستهلاك المطبقة على المنتجات المحتوية على السكر » (BO 7154 bis p. 8215 ; BO 7259 p. 11397),
« السكر المضاف »، « بسكويت »، « حلويات »، « شوكولاتة »، « لبن رائب «زبادي» على شكل مشروب »، « حلوى لبنية »، « حليب مركز »،
« مربى وخبيص »، « مصنوعات سكرية صلبة »، « محضرات أساسها … البن »، « بالتنفيش أو التحميص »، « بقسماط أو خبز محمص »،
« حساء ومرق ومحضرات إعدادها »، « سوائل سكرية »، « علامات جبائية » (p. 11398), « الجعة »، « الخمور »، « الكحول الصافي »،
« الليموناضا » (p. 11396). NOUVEL ÉCART : le tableau « أ » de la LF 2024 (BO 7259 p. 11396) est titré
« المكوس الداخلية على استهلاك المشروبات » (« المكوس », non « الضرائب ») ; le guide garde « الضرائب » (titre de l'article 5).
Forgé, à relire : « صنفًا رابع عشر »، « تتضاعف المقادير في أغلب الحالات »، « ترتفع المقادير بالنصف »، « فيما فوق »،
« الجعات غير الخالية من الكحول »، « لغير المحتوية على سكر ».

Relais 115 (fiscalité, TIC boissons 2019-2020) : repris du BO ar, sur l'image — « محتوية على سكر »، « بإضافة 5 غرامات أو أقل من السكر في كل 100 ملل »
(BO 6736 مكرر p. 9616 ; BO 6838 مكرر p. 11093), « الجعة »، « الخمور »، « تنسخ ب) من 1 من الجدول أ » (BO 7154 مكرر p. 8215). Forgé, à relire :
« مقدارًا موحدًا »، « جعله … متدرجًا »، « سطر المشروبات ».

Relais 115 (fiscalité, TIC alcools 2020-2024) : repris du BO ar 6944 مكرر p. 8369, sur l'image — « جعة بدون كحول »، « جعات أخرى »، « الخمور »،
« الكحول الإيثيلي »، « الكحول الصافي ». Forgé, à relire : « الجعات الأخرى غير الخالية من الكحول »، « حسب الهكتولتر من الكحول الصافي ».

Relais 116 (fiscalité, TIC boissons au malt et énergisantes) : repris du BO ar sur l'image — « مشروب مستخلصات الملت »، « المشروبات المقوية »
(BO 6736 مكرر p. 9616, 2019), « المشروبات المنبهة » (BO 6838 مكرر p. 11093, 2020). Divergence : l'édition ar de la LF 2020 porte « 14,5 غرام … 32 غرام »
pour 100 ml, l'édition fr 14,5 mg et 32 mg ; dite dans le texte. Forgé, à relire : « مشروبين غير كحوليين »، « منقوطين ».

Relais 116 (fiscalité, marquage des carburants, art. 42 مكرر) : repris du BO ar sur l'image — « علامة جبائية »، « الغازوال والوقود الممتاز »،
« بنزين النفاثات والفيول وال والبروبان المسيل التجاري والبوتان المسيل التجاري » (BO 7259 p. 11398 ; 7465 مكرر p. 9671 ; 7568 مكرر p. 9539-9540 ;
le BO 7568 مكرر écrit « يوليو », harmonisé en « يوليوز »). Forgé, à relire : « ولا تغير العلامة المقدار؛ وإنما تفيد في مراقبة … ».
« الضرائب الداخلية على استهلاك المشروبات » (intertitre, forgé sur le BO « المكوس الداخلية على استهلاك المشروبات » ; même question « المكوس »/« الضرائب » que ci-dessus).

Relais 116 (fiscalité, LF 2027 tableau « أ ») : repris du BO ar 7568 مكرر p. 9538 sur l'image — « شراب (أشربة) ومركزات مسماة post-mix »،
« المقدار القيمي »، « المبلغ الأدنى للتحصيل »، « القيمة في الجمرك »، « الثمن المطبق … عند الخروج من المعمل »، « مياه الحياة ». Forgé, à relire :
« غيّر … طريقة الفرض »، « أصبح المقدار قيميًا »، « وتركتهما صيغة سنة 2024 منقوطين ». LF 2025 : BO ar 7362 p. 9779 (clé bo-7362-2024-ar).

## Dispositif retraites (dispositifs/retraites.yml, GUI-69, 2026-12-31)

Où : `dispositifs/retraites.yml`, champs `traductions.ar` (periode, nature, titre, article) des 15 étapes.
- **Titres lus sur l'édition arabe, sur l'image** : loi 011.71 (BO 3087 مكرر, p. 3396), décrets 2.08.360 (BO 5649, p. 2236), 2.11.342 (BO 5959, p. 3306),
  2.13.437 (BO 6176, p. 5720), 2.25.265 (BO 7399, p. 2389), loi 91.12 (BO 6156, p. 4390), loi 02.24 (BO 7383, p. 1522), dahir-loi 1.72.184 (BO 3121 ; titre repris de cotisations-cnss.yml).
  Le BO 6156 imprime « 1.03.52 » pour le dahir de la loi 91.12 (apparente coquille pour 1.13.52) : reproduit tel quel avec « [كذا] ».
- **Titres non lus en arabe** (la source conservée est l'édition fr de traduction officielle ; l'édition ar existe, non ouverte) : dahir-loi 1-77-216 (BO 3389 bis), loi 18-96 et décret 2-96-318 (BO 4432),
  loi 19-97 (BO 4518), loi 60-03 (BO 5210), lois 71-14, 72-14, 96-15 (BO 6496), loi 99-15 (BO 6632), décret 2-20-935 (BO 7036). Le titre fr est gardé dans `traductions.ar.titre`, à remplacer par le titre ar
  (éditions ar à ouvrir : BO 3389 bis ar, 4432 ar, 4518 ar, 5207 ar, 6495 مكرر ar, 6632 ar, 7014 ar).
- **Périodes et natures en arabe : rédigées pour ce dossier** (traduction du texte français des étapes, avec les termes lus dans les BO ar quand ils y figurent : « راتب الزمانة أو الشيخوخة »,
  « المبلغ الأدنى »، « الفصل 35 المكرر »). Forgé, à relire : « القسط السنوي القابل للتصفية » (repris de l'art. 9 de la loi 011.71), « أجرة المرجع » (pour « salaire de référence »),
  « الدخل الجزافي » (pour « revenu forfaitaire »), « نظام المعاشات للعاملين غير الأجراء ».
Question au relecteur : confirmer ces termes et remplacer les titres fr par les titres des éditions ar listées.

## Dispositifs TVA et TIC (dispositifs/tva.yml, tic-boissons.yml, tic-sucre.yml, tic-tabacs.yml, tic-carburants.yml, GUI-69, 2026-12-31)

Où : champs `traductions.ar` (titre du dispositif, periode, nature) de chaque étape ; **aucun titre ar de texte** (`textes[].traductions`) : les textes sont lus sur les éditions fr
(BO 5487 bis, 6736 bis, 6838 bis, 6944 bis, 7049 bis, 7154 bis, 7259 bis, 7465 bis), sauf la loi de finances 2027 (BO 7568 bis, édition ar, p. 9538-9540), dont le titre ar
(« قانون المالية رقم 60.26 للسنة المالية 2027 ») n'a pas été relu sur l'image. Les éditions ar de 6736 bis, 6838 bis, 6944 bis, 7049 bis, 7154 bis, 7259 bis, 7465 bis sont à ouvrir.
- **Périodes et natures en arabe : rédigées pour ce dossier**, à partir des textes fr (sauf TIC 2027, lu sur l'image ar). Termes forgés à relire : « الوكلاء المحصلون » (agents démarcheurs),
  « التصفية الذاتية » (autoliquidation), « المقدار القيمي / النوعي » (quotité ad valorem / spécifique, termes lus au BO ar 7568 bis), « مشروب مستخلص الشعير » (boisson aux extraits de malt),
  « الكيروزين الخاص بالطائرات » (carburéacteur), « الوسم » (marquage), « العلامات الجبائية » (marques fiscales), « الأشربة » (sirops), « معجون الدهن » (pâte à tartiner),
  « الحلويات الصناعية والبسكويت », « حبوب الفطور » (céréales de petit déjeuner), « المربى والمرملاد ».
- Les lettres des lignes (أ…ح) de l'article 247-XXXXI en arabe sont celles de l'ordre A à H du texte fr, non relues dans l'édition ar.
Question au relecteur : confirmer ces termes et fournir les titres des éditions ar.

Ajout (2026-12-31, fiscalité, § sec-fiscalite-autres-tic) : décret 2.96.629 lu sur l'image du BO ar 4400, p. 1450. Le titre dit
« مقادير الضرائب الداخلية على الاستهلاك », l'intitulé de l'annexe « المكوس الداخلية على الاستهلاك المفروضة على بعض منتجات الطاقة والزفت » :
les deux termes coexistent dans le même texte (pièce pour le choix « الضرائب » / « الرسوم » en attente). Lus aussi : « زيوت ثقيلة »، « غازوال »، « هكتولتر ».

## Dispositif compensation (dispositifs/compensation.yml, 2026-12-31, relais 124)

Où : `traductions.ar` (periode, nature) des six étapes ; titres ar des onze textes (`textes[].traductions.ar.titre`), **recopiés de l'image** des éditions ar
(BO ar 1483/1941 p. 507 ; 3388 bis/1977 p. 2849 ; 6182/2013 p. 5874 ; 6222/2014 p. 184 et 188 ; 6276/2014 p. 6077 ; 6314/2014 p. 8230 ; 6321 bis/2014 p. 8777, 8778, 8789).
Lecture : /tmp/comp-ar/note.md (juriste), trois pages recontrôlées par la session (507, 188, 8777).
- **Titre de l'institution en 1941** : l'édition ar dit « صندوق تعديل الأسعار » (non « صندوق المقاصة ») ; le dahir de 1977 (art. 17) l'appelle « صندوق للمقاصة ». La nature ar le dit.
- **Termes lus au BO** (non forgés) : « نظام المقايسة (الجزئية) »، « الدعم الأحادي »، « الأسعار القصوى للشراء / للبيع »، « الوقود الممتاز »، « الغازوال »، « الفيول رقم 2 »،
  « هوامش التوزيع بالجملة »، « هوامش البيع بالتقسيط »، « المحروقات السائلة والغازية »، « الدقيق الوطني للقمح الطري »، « لجنة الأسعار المشتركة بين الوزارات »، « تثبيت الأثمان ».
- **Rédigé pour ce dossier**, à relire : les natures elles-mêmes (traduction des natures fr) ; « عتبة قدرها 2,5 % » ; « مصدر ميزانياتي لا قانوني » ; « التحرير الكلي لأسعار المحروقات ».
- Graphie : les titres gardent l'orthographe imprimée (« احداث »، « الاسعار » sans hamza en 1941 et 1977 ; « سبتمبر » au titre de 1977, « شتنبر » au sommaire).
Question au relecteur : confirmer les termes rédigés.

## Dispositif retraites : titres ar des textes (2026-12-31, relais 124)

Les titres ar de dix textes de `dispositifs/retraites.yml` (jusqu'ici le titre fr recopié) sont remplacés par les titres **lus sur l'image** des éditions ar :
BO ar 3389 bis p. 3007 (1.77.216, « باحداث » sans hamza, tel qu'imprimé) ; 4432 p. 2559 (18.96, 2.96.318) ; 4518 p. 3743 (1.97.167) ; **5207** p. 1877 (60.03 ; le
BO 5210 est l'édition de traduction) ; 6495 bis p. 6442, 6445, 6446 (1.16.109, 1.16.110, 1.16.112) ; 6632 p. 7224 (1.17.109). Lecture : /tmp/retr-ar/note.md (juriste),
titres recontrôlés sur l'image par la session ; une coquille de transcription du juriste corrigée (« المحدث بموجبه نظام للمعاشات المدنية », 60.03). Le titre de la clé
bo-6495bis-2016-ar est rectifié (« المغير والمتمم بموجبه الظهير الشريف … الصادر في 20 من شوال 1397 »). Rien de forgé dans ce lot.

## Titres ar des lois de finances (TVA/TIC) et des textes CNSS (2026-12-31, relais 124)

`traductions.ar.titre` posé sur 36 entrées (tva, tic-*, cotisations-cnss) : titres **lus sur l'image** des éditions ar (LF : titre de la loi, « قانون المالية رقم … للسنة
المالية … » ; CNSS : titre du décret ou du dahir), relevé du juriste (/tmp/titres-ar/note.md), trois titres recontrôlés par la session (1.18.104, 2.07.234, 2.14.14).
Variantes imprimées gardées telles quelles (« يقضي » / « القاضي » ; « الصادر » / « بتاريخ ») ; « قانون الماليةرقم » sans espace dans les dahirs 2026 et 2027 n'est pas repris
(seul le titre de la loi, correctement espacé, est cité). Rien de forgé.

## Listes de TVA 2008-2023 (article 99 du CGI) (2026-12-31, relais 130)

Douze étapes `lf-AAAA-listes` de `dispositifs/tva.yml` et la liste datée du § sec-fiscalite-tva-taux (chapitre ar). Termes **repris du BO ar** (images) : les alinéas
ajoutés, lus dans chaque loi (« الكسب »، « غاز النفط والهيدروكاربورات الغازية الأخرى »، « المرابحة »، « إجارة منتهية بالتمليك »، « السلم »، « الاستصناع »،
« المسخنات الشمسية » en 2014-2015 et « السخانات الشمسية » en 2022, tels qu'imprimés) ; les alinéas abrogés, que les lois ne nomment pas (« (تنسخ) »), pris dans la liste du
code de 2007 (BO ar 5487 p. 57-58, image : « عمليات الإيجار التمويلي »، « عمليات مقاولات الأشغال العقارية »، « الشحوم الغذائية … والمرغرين والشحوم المذوبة »،
« السيارة النفعية الخفيفة الاقتصادية »، « الدراجة النارية الاقتصادية »، « القرض العقاري والقرض الخاص بالبناء والقرض الفندقي »). La nature ar de l'étape cgi-2007 disait
« أشغال الأعمال العقارية » : remplacé par la forme du BO, « عمليات مقاولات الأشغال العقارية ». Forgé (phrases de liaison, à relire) : « يُعرف البند المقصود بموضعه من
القائمة السابقة »، « تُجمع بنود الفنادق والمطاعم في عبارة … ». Les noms ar des professions de l'article 89-I-12° ne sont pas donnés (non lus au BO ar).

## Revenus forfaitaires des non-salariés, décrets 2019-2021 (2026-12-31, relais 131)

§ sec-retraites-tns-forfaits et tbl-retraites-tns-forfaits (chapitre ar). Termes **repris du BO ar** (images) : « القوابل والمروضين الطبيين » et « لمدة خمس (5)
سنوات أو أقل » / « تفوق خمس (5) سنوات » (2.19.719, BO 6823 p. 10033) ; « العدول » (2.19.769, p. 10034) ; « المهندسين المعماريين », « أقل من 13 سنة »,
« من 13 سنة إلى غاية 37 سنة كاملة », « أكثر من 37 سنة », « الشهادة المشار إليها في المادة 4 من القانون السالف الذكر رقم 016.89 » (2.20.803, BO 6985 p. 3331) ;
« النساخ المشتغلين بمراكز القضاة المقيمين » / « بالمحاكم الابتدائية » (2.21.368, BO 6991 p. 3744) ; « التراجمة المقبولين لدى المحاكم » (2.21.369, p. 3746).
Forgé (à relire) : « نشرة الترجمة الرسمية بالفرنسية » pour l'édition de traduction officielle ; « تُحتسب الأقدمية … من الحصول على الإذن » (l'édition fr dit
« autorisation prévue à l'article 4 », l'édition ar « الشهادة ») ; « ومددت مراسيم أخرى، من 2021 إلى 2023، النظام إلى أصناف جديدة ».

## Abrogation de la loi 84.11 par la loi 98.15 (2026-12-31, relais 131)

§ des conducteurs professionnels (chapitre ar des cotisations). Termes **repris du BO ar** 6586 p. 3965 (image) : « تنسخ ابتداء من تاريخ دخول هذا القانون حيز
التنفيذ »، « حسب كل صنف »، « ابتداء من فاتح الشهر الموالي للشهر الذي تنشر فيه بالجريدة الرسمية، النصوص التنظيمية اللازمة لتطبيقه ». Forgé (à relire) :
« الخاص بالعمال غير الأجراء » (raccourci du titre de la loi) ; « (جزء التقاعد) ».

## TVA, LF 2021 : art. 91-I-جيم-7° et 8° (2026-12-31, relais 131)

Lu sur l'image (BO ar 6944 bis p. 8374) : « الألواح الشمسية (Panneaux photovoltaïques) » et « السخانات الشمسية » (et non « المسخنات », forme des lois de
2014-2015 reprise pour l'alinéa abrogé du taux de 10 %). Nature ar de lf-2021-listes et puce 2021 du § sec-fiscalite-tva-taux alignées. Forgé : « يخرج بند … ».

## TIC carburants 1991 et 1995 (2027-01-01, relais 134)

Lu sur l'image : BO ar 4086 p. 269 (arrêté 268.91, titre « بتغيير مبالغ الرسوم الداخلية على الاستهلاك المفروضة على بعض المنتجات البترولية وعلى بعض
المواد الهيدروكربونية الأخرى » ; l'arrêté vise « الجدول (ج) » ; tableau non publié en arabe, note (1) de renvoi à l'édition de traduction officielle) ;
BO ar 4287 bis p. 2259 (LF 1995, art. 10-II : « وقود ممتاز ولو بغير رصاص », « غيره », « غزوال »). Forgé : « الأنواع الأخرى من البنزين » (1991, faute de
tableau arabe) ; « نصان وسيطان ».

## Fonds spécial pour l'entretien routier (2027-01-01, relais 135)

Lu sur l'image : BO ar 3974 p. 1267-1268 (LF 1989, art. 43 : « حساب مرصود لأمور خصوصية يسمى « الصندوق الخاص بتعهد الطرق » », « البنزين الممتاز »,
« البنزين العادي », « الغازوال »). Forgé : « غير أنه رصد تخصيصًا لجزء منها ».
