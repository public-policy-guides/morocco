# Vocabulaire arabe marocain des titres (relevé du 2026-12-13, à relire par un locuteur)

Les titres de `structure-ar.yml` viennent du socle (formes tunisiennes). Relevé des usages
officiels marocains. Statuts (convention de sources-mena) : `verifie` = lu dans un document du
corpus ; `annonce` = extrait de moteur de recherche (titre ou résumé d'une page officielle), page
non ouverte : finances.gov.ma et cnss.ma ne répondent pas depuis la machine de travail (délai
dépassé, 2026-12-13) et n'ont pas de copie à l'Internet Archive. **Colonne « Proposé » appliquée
à `structure-ar.yml` le 2026-12-13** (interprétation retenue en l'absence de choix écrit ; à
confirmer par un locuteur).

| Titre fr | Actuel (tunisien) | Proposé (Maroc) | Attestation | Statut |
|---|---|---|---|---|
| La compensation | الدعم | المقاصة | « صندوق المقاصة » (Caisse de compensation), rapport EEP annexé au PLF 2026, édition arabe (corpus sources-mena, `mef-rapport-eep-plf2026-ar.pdf`) ; « تقرير حول المقاصة » = Rapport sur la compensation (pages PLF 2024, 2025, 2027 et liste des publications de finances.gov.ma/ar) | verifie (صندوق المقاصة) ; annonce (titre du rapport) |
| III. Impôts, cotisations et prestations | الأداءات والاشتراكات والمنافع | الضرائب والاشتراكات والخدمات الاجتماعية | voir les trois lignes suivantes | — |
| La fiscalité | الجباية | الجباية (inchangé) ou الضرائب | « المديرية العامة للضرائب » (DGI), « المدونة العامة للضرائب » (CGI) (tax.gov.ma) ; adjectif « الجبائية » : « تقرير حول النفقات الجبائية » (rapport sur les dépenses fiscales, PLF 2026-2027, finances.gov.ma/ar). « الأداءات » n'est attesté nulle part au sens d'« impôts » ; « الاقتطاعات الإجبارية » = prélèvements obligatoires (budget citoyen 2019, finances.gov.ma) | annonce |
| Les cotisations sociales | الاشتراكات الاجتماعية | الاشتراكات الاجتماعية (inchangé) | « أداء اشتراكاتكم الاجتماعية » (cnss.ma/ar) ; fiche bilingue CMR du rapport EEP PLF 2026 ar (corpus) : « Cotisations et contributions » = « الاشتراكات والمساهمات » | verifie (fiche EEP) ; annonce (cnss.ma) |
| Les prestations sociales | المنافع الاجتماعية | الخدمات الاجتماعية | fiche bilingue CMR du rapport EEP PLF 2026 ar (corpus) : « Pensions et prestations » = « المعاشات والخدمات », « Solde technique » = « الناتج التقني » ; cnss.ma/ar : « يتميز كل صنف من الأصناف الكبرى من الخدمات الاجتماعية بنسبة اشتراك خاصة بها » (page « أداء اشتراكاتكم الاجتماعية ») ; rubrique « التعويضات و الخدمات الاجتماعية » (chemin d'URL de la page « معاش العجز ») ; « التعويضات العائلية » = allocations familiales | verifie (الخدمات = prestations, fiche EEP) ; annonce (cnss.ma) |
| Les caisses de sécurité sociale | صناديق الضمان الاجتماعي | صناديق الضمان الاجتماعي (inchangé ; variante : هيئات الاحتياط الاجتماعي) | « الصندوق الوطني للضمان الاجتماعي » (CNSS) ; « الاحتياط الاجتماعي » = prévoyance sociale (ACAPS, « هيئة مراقبة التأمينات والاحتياط الاجتماعي ») | annonce |
| Les retraites | التقاعد | التقاعد (inchangé) | « الصندوق المغربي للتقاعد » (CMR) ; « إصلاح قطاع التقاعد » (acaps.ma/ar) | annonce |
| La consommation et le niveau de vie | الاستهلاك ومستوى العيش | الاستهلاك ومستوى المعيشة | HCP : « البحث الوطني حول مستوى معيشة الأسر » (enquête nationale sur le niveau de vie des ménages, 2022/2023 ; reprise par la presse) | annonce |
| Titre du site | الملخّص الاجتماعي والجبائي في المغرب | inchangé (choix éditorial) | — | — |

Non relevés : « I. الإطار », « II. مداخيل العمل والنشاط », « IV. الصحة والتربية », « V. الاستهلاك
والادّخار » (formes générales, sans terme institutionnel propre au Maroc).

Pour passer `annonce` → `verifie` : ouvrir les pages depuis un réseau qui atteint finances.gov.ma
et cnss.ma (ordinateur de l'humain), ou lire l'édition arabe du Rapport sur la compensation et du
rapport EEP (couche texte à reprendre par OCR : pdftotext rend mal les ligatures arabes).

## Comptes nationaux (pages arabes, relevé du 2026-12-13)

Formes imprimées par le HCP, appliquées dans `data/libelles-ar.yml` (tableaux et figures) et
`site/ar/cadre/index.qmd`. Documents ouverts : Annuaire statistique du Maroc 2024, bilingue
(https://www.hcp.ma/file/247383/, tableaux 22-2, 22-3, 22-12, p. PDF 634-651, 692 ; copie au
corpus ${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/hcp-annuaire-statistique-2024.pdf, capturée le 2026-12-13) ; note arabe
des comptes des secteurs institutionnels 2023 (https://www.hcp.ma/attachment/2675851/) ; note arabe
des comptes provisoires 2023 (https://www.hcp.ma/attachment/2602354/) ; note arabe 2025
(https://www.hcp.ma/attachment/2936980/).

| Français | Retenu | Variantes HCP | Statut |
|---|---|---|---|
| Produit intérieur brut | الناتج الداخلي الإجمالي | الناتج الداخلي الخام (définition de l'Annuaire) ; jamais « المحلي » | verifie |
| Importations / exportations de biens et services | الواردات / الصادرات من السلع والخدمات | واردات / صادرات السلع والخدمات (texte) | verifie |
| Dépenses de consommation finale (ménages, APU, ISBL) | نفقات الاستهلاك النهائي للأسر / للإدارات العمومية / للمؤسسات غير الهادفة للربح في خدمة الأسر | « الغير الهادفة » ; la note 2023 omet « النهائي » pour les ISBL | verifie |
| Formation brute de capital fixe | إجمالي تكوين رأس المال الثابت | التكوين الإجمالي للرأسمال الثابت (data.gov.ma, note 2023 texte) | verifie |
| Variation de stocks | التغير في المخزونات | التغير في المخزون (notes) | verifie |
| Objets de valeur | صافي المقتنيات من النفائس | صافي إقتناء النفائس (note 2023) | verifie |
| Revenu disponible brut des ménages | الدخل المتاح الإجمالي للأسر | إجمالي الدخل المتاح للأسر (note 2023) | verifie |
| Ressources et emplois de biens et services | موارد واستخدامات السلع والخدمات | — | verifie |
| Comptes des secteurs institutionnels | الحسابات الوطنية للقطاعات المؤسساتية | — | verifie |
| Économie totale | الاقتصاد الوطني | équivalence de traduction de l'Annuaire (p. 635), pas de forme littérale | verifie (indirect) |
| Compte de distribution secondaire du revenu | حساب التوزيع الثانوي للدخل | HCP : « حسابات توزيع واستعمال الدخل » (comptes d'affectation et d'utilisation) | a_verifier (forme ESCWA) |
| Semi-définitif / provisoire | أرقام شبه نهائية / أرقام مؤقتة | معطيات شبه نهائية | verifie |
| Prix courants ; base 2014 ; millions de dirhams | بالأسعار الجارية ؛ سنة الأساس 2014 ؛ بمليون درهم | — | verifie |
| Reste du monde ; compte d'exploitation | باقي العالم ؛ الاستغلال | — | a_verifier (non relevés) |
| Édition (d'une publication) | الطبعة | — | choix éditorial |

## Compensation (page arabe, relevé du 2026-12-13)

Appliqué dans `data/libelles-ar.yml`, `catalog.yml` (`*_ar`) et `site/ar/compensation/index.qmd`.
Document ouvert : « تقرير حول المقاصة », PLF 2027, version arabe, 73 p.
(https://web.archive.org/web/20261024011749id_/https://www.finances.gov.ma/Publication/db/2027/Rapport-Compensation_Ar.pdf,
copie `${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/mef-rapport-compensation-plf2027-ar.pdf`). Versions arabes 2024 et 2026
dans l'archive (non ouvertes). Aucune édition arabe de la SCRT trouvée (site ni archive).

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Rapport sur la compensation | التقرير حول المقاصة | titre du rapport | verifie |
| Projet de loi de finances | مشروع قانون المالية | en-tête p. 6 du rapport | verifie |
| Caisse de compensation | صندوق المقاصة | rapport (« المصدر : صندوق المقاصة ») ; rapport EEP PLF 2026 ar p. 139 | verifie |
| Charge de compensation | نفقات المقاصة | table des matières (« تطور نفقات المقاصة الخاصة بالمواد المدعمة ») | verifie |
| Gaz butane ; bonbonne de 12 kg | غاز البوتان ; قنينة غاز البوتان من فئة 12 كلغ | rapport | verifie |
| Sucre (consommation) ; sucre brut | السكر المكرر ; السكر الخام | rapport (« دعم استهلاك السكر المكرر », « الواردات من السكر الخام ») | verifie |
| Subvention forfaitaire | دعم جزافي | rapport (3,67 دراهم للكيلوغرام) | verifie |
| Blé tendre et farine nationale de blé tendre | القمح اللين والدقيق الوطني للقمح اللين | rapport, titre II.3 | verifie |
| ONICL | المكتب الوطني المهني للحبوب والقطاني | rapport p. PDF 65 (imprimée 59), lue sur l'image | verifie |
| Mois : décembre, mai, avril | دجنبر، ماي، أبريل | rapport (formes marocaines) | verifie |
| Subventions sur les produits (D.31) | الإعانات المتعلقة بالمنتجات | ASM 2024, glossaire du PIB | verifie |
| SCRT | وضعية تحملات وموارد الخزينة ; abrégé « وضعية الخزينة » dans les en-têtes | presse reprenant le ministère | annonce |
| Dépenses ordinaires | النفقات العادية | presse | annonce |
| Subventions (D.3) ; autres subventions sur la production (D.39) | الإعانات ; إعانات أخرى على الإنتاج | non lus chez le HCP (il publie des impôts nets des subventions) | a_verifier |
| Compte d'affectation des revenus primaires | حساب تخصيص المداخيل الأولية | non trouvé dans les documents HCP lus | a_verifier |

## Caisses (page arabe, relevé du 2026-12-13)

Appliqué dans `data/libelles-ar.yml`, `catalog.yml` (`*_ar` de ma.acaps_regimes_base et des 9 relevés
EEP) et `site/ar/caisses/index.qmd`. Documents ouverts : ACAPS, rapport annuel 2023 arabe, p. PDF 58
(imprimée 70), lue sur l'image (https://www.acaps.ma/sites/default/files/2024-12/acaps_ra2023_ar-compressed_0.pdf,
copie `${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/acaps-ra2023-ar.pdf`) ; rapport EEP PLF 2026 arabe, fiches CMR et CNSS
p. PDF 166-167. Aucun rapport arabe « prévoyance sociale » de l'ACAPS trouvé.

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| ACAPS ; prévoyance sociale | هيئة مراقبة التأمينات والاحتياط الاجتماعي ; الاحتياط الاجتماعي | RA 2023 | verifie |
| CNSS ; CMR | الصندوق الوطني للضمان الاجتماعي ; الصندوق المغربي للتقاعد | RA 2023, EEP | verifie |
| CMR-RPC ; RCAR-RG | الصندوق المغربي للتقاعد – نظام المعاشات المدنية ; النظام الجماعي لمنح رواتب التقاعد – النظام العام | RA 2023 p. 70 | verifie |
| Régimes de base ; internes ; complémentaires | الأنظمة الأساسية ; الداخلية ; التكميلية | RA 2023 p. 70 | verifie |
| Branche long terme (CNSS) | التعويضات الطويلة الأمد | RA 2023 p. 70 | verifie |
| AMO ; régime général (CNSS) | التأمين الإجباري الأساسي عن المرض ; النظام العام | RA 2023 ; EEP (« الاجباري », sans « الأساسي ») | verifie |
| Cotisations et contributions ; pensions et prestations ; solde technique (fiches EEP) | الاشتراكات والمساهمات ; المعاشات والخدمات ; الناتج التقني | EEP p. 166 (lu après normalisation NFKC) | verifie |
| Cotisations ; prestations ; solde technique (ACAPS) | الاشتراكات ; التعويضات والمصاريف ; الرصيد التقني | RA 2023 p. 70 ; la page dit « التعويضات » pour prestations | verifie |
| Fiche signalétique ; EEP | بطاقة وصفية ; المؤسسات والمقاولات العمومية | EEP p. 166 | verifie |
| Allocations familiales | التعويضات العائلية | une occurrence RA 2023, page non relevée | a_verifier |
| Branche court terme ; survivants | التعويضات القصيرة الأمد ; المتوفّى عنهم | formés par analogie | a_verifier |
| Pensions civiles et militaires | المعاشات المدنية والعسكرية | non lu | a_verifier |
| Rapport sur la prévoyance sociale (titre) | التقرير حول الاحتياط الاجتماعي | pas d'édition arabe trouvée | a_verifier |

## Fiscalité (page arabe, relevé du 2026-12-13)

Appliqué dans `site/ar/fiscalite/index.qmd` (libellés des tableaux de recettes écrits en arabe dans la
page) et `catalog.yml` (`*_ar` de ma.tgr_bmsfp_recettes_brutes et ma.mef_scrt_recettes_nettes).
Document ouvert : Annuaire statistique du Maroc 2024, bilingue (https://www.hcp.ma/file/247383/),
tableaux 21-3 et 21-4, p. PDF 622-623 (imprimées 621-622), lues sur l'image. Aucun bulletin arabe
de la TGR ni édition arabe de la SCRT ouverts (tgr.gov.ma injoignable).

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Impôts directs (et taxes assimilées) ; indirects | الضرائب المباشرة (والرسوم المماثلة) ; الضرائب غير المباشرة | Annuaire 21-3 | verifie |
| IS ; IR ; TVA | الضريبة على الشركات ; الضريبة على الدخل ; الضريبة على القيمة المضافة | Annuaire 21-3, EEP PLF 2026 ar p. PDF 46 | verifie |
| Droits de douane ; d'importation | الرسوم الجمركية ; رسوم الاستيراد | Annuaire 21-3 | verifie |
| Taxe intérieure de consommation | رسوم داخلية على الاستهلاك (page : الرسوم الداخلية على الاستهلاك) | rapport arabe dépenses fiscales PLF 2026, sommaire § 3.5 (p. 41) ; Annuaire 21-3 ; presse TGR : « الضريبة الداخلية على الاستهلاك » | verifie |
| Droits d'enregistrement et de timbre | رسوم التسجيل والتمبر | Annuaire 21-3 (BO : « التنبر » ?) | verifie |
| Taxe professionnelle ; taxe d'habitation | الضريبة المهنية (Annuaire) / الرسم المهني (loi 47-06) ; رسم السكن | Annuaire, loi 47-06 art. 1 | verifie |
| Trésorerie générale du Royaume | الخزينة العامة للمملكة | BO ar 7453 | verifie |
| Loi de finances | قانون المالية (page : « ق.م 2025 » = prévision LF) | EEP PLF 2026 ar | verifie |
| BMSFP | النشرة الشهرية لإحصائيات المالية العمومية | presse (Maroc24, thepress.ma) | annonce |
| DTFE ; SCRT | مديرية الخزينة والمالية الخارجية ; وضعية تحملات وموارد الخزينة | extrait finances.gov.ma/ar ; presse | annonce |
| TVA à l'importation ; TIC tabacs ; produits énergétiques | عند الاستيراد ; التبغ المصنّع ; المنتجات الطاقية | presse (communiqués TGR repris) | annonce |
| Recettes fiscales ; TVA à l'intérieur | المداخيل الجبائية ; في الداخل | non lu dans un document officiel | a_verifier |
| Remboursements, dégrèvements et restitutions | الاسترجاعات والإعفاءات والإرجاعات الضريبية | paraphrase, non lue | a_verifier |
| Majorations de retard | الزيادات عن التأخير | lu dans la loi 02-24 (CNSS), pas en fiscalité | a_verifier |
| Impôts courants sur le revenu et le patrimoine (D.5) | الضرائب الجارية على الدخل والممتلكات | forme du SCN 2008 ; le HCP dit « الضرائب على الدخل » | a_verifier |
| Impôts sur la production et les importations (D.2) | الضرائب على الإنتاج والواردات | forme du SCN 2008 (relais 53, figure du cadre) | a_verifier |
| Prélèvements (des administrations publiques) | الاقتطاعات | forme forgée (relais 53) | a_verifier |

## Cotisations et prestations (pages arabes, relevé du 2026-12-13)

Appliqué dans `site/ar/cotisations_sociales/`, `site/ar/prestations_sociales/`, `data/libelles-ar.yml`
(« Provisoires 2024 »), `catalog.yml` (`*_ar` de ma.hcp_s13_editions) et corrigé dans `site/ar/cadre`
(« الإعانات الاجتماعية » → « التعويضات الاجتماعية », « الاشتراكات » → « المساهمات » au sens des comptes
nationaux). Document ouvert : Annuaire statistique du Maroc 2024, tableau 22-14 (compte extérieur des
revenus primaires et des transferts courants), p. PDF 644, lu sur l'image ; p. PDF 632 (sources).
Hors comptes nationaux (textes CNSS, ACAPS, titre du volume), « الاشتراكات » reste la forme retenue.

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Cotisations et prestations sociales (comptes nationaux) | المساهمات والتعويضات الاجتماعية | Annuaire 22-14 | verifie |
| Prestations sociales autres que transferts sociaux en nature (D.62) | التعويضات الاجتماعية غير التحويلات الاجتماعية العينية | Annuaire 22-14 | verifie |
| Sociétés financières | الشركات المالية | Annuaire p. 632 (« قطاع الشركات المالية ») | verifie |
| Comptes nationaux provisoires | الحسابات الوطنية المؤقتة | note arabe des comptes provisoires 2023 (hcp.ma/attachment/2602354) | verifie (titre) |
| Sociétés non financières | الشركات غير المالية | par analogie | a_verifier |
| Cotisations sociales à la charge des employeurs (D.12) | المساهمات الاجتماعية على عاتق المشغّلين | non lu (SCN arabe : « مساهمات أرباب العمل الاجتماعية ») | a_verifier |
| Salaires bruts | الأجور الإجمالية | non lu ; l'Annuaire dit « الأجور » (chapitre emploi) | a_verifier |

## Santé et retraites (pages arabes, relevé du 2026-12-14)

Appliqué dans `site/ar/sante/`, `site/ar/retraites/` et `data/libelles-ar.yml` (section Santé).
Documents ouverts (couche texte, corpus `${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/`) : BO arabes 7147 bis (loi 27-22,
décrets 2-22-797 et 2-22-910), 7204 (loi 60-22), 7258 (décret 2-23-690), 7383 (loi 02-24), 7399
(décret 2-25-265) ; ACAPS RA 2023 arabe ; recueil AMO de la CNSS 2024 (arabe).

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Personnes (in)capables de cotiser | الأشخاص (غير) القادرين على تحمل واجبات الاشتراك | BO 7147 bis, 7204, 7258 | verifie |
| … n'exerçant aucune activité | الذين لا يزاولون أي نشاط مأجور أو غير مأجور | BO 7204 | verifie |
| RAMED | نظام المساعدة الطبية | BO 7147 bis | verifie |
| Registre social unifié | السجل الاجتماعي الموحد | BO 7147 bis | verifie |
| Revenu forfaitaire ; résultat net réel | الدخل الجزافي ; نظام النتيجة الصافية الحقيقية | BO 7147 bis | verifie |
| Salaire minimum légal | الحد الأدنى القانوني للأجر | BO 7147 bis | verifie |
| Code de la couverture médicale de base | مدونة التغطية الصحية الأساسية | recueil AMO CNSS 2024 | verifie |
| Mutuelles | التعاضديات | ACAPS RA 2023 | verifie |
| Jours d'assurance ; pension de vieillesse | يوما من التأمين ; معاش الشيخوخة | BO 7383 | verifie |
| Pensions d'invalidité et de vieillesse | رواتب الزمانة والشيخوخة | BO 7399 | verifie |
| Hausse des pensions servies par la CNSS | الزيادة في المعاشات التي يصرفها الصندوق الوطني للضمان الاجتماعي | BO 7147 bis (2-22-910) | verifie |
| AMO Tadamon ; AMO Chamil | أمو تضامن ; أمو الشامل | usage courant ; « الشامل » non trouvé dans la couche texte | a_verifier |
| CNOPS | الصندوق الوطني لمنظمات الاحتياط الاجتماعي | RA ACAPS 2023 ar, p. PDF 57 (image, 2026-12-14) | verifie |
| AMO-CNSS ; AMO-TNS ; AMO-CNOPS ; AMO-Étudiants | الصندوق الوطني للضمان الاجتماعي-النظام الخاص بأجراء القطاع الخاص ; …-نظام العمال غير الأجراء ; الصندوق الوطني لمنظمات الاحتياط الاجتماعي - النظام الخاص بأجراء القطاع العام ; … - النظام الخاص بالطلبة | RA ACAPS 2023 ar, p. PDF 57 (image) | verifie |
| Solde financier ; solde global ; charges techniques d'exploitation | الرصيد المالي ; الرصيد الإجمالي ; التكاليف التقنية للاستغلال | RA ACAPS 2023 ar, couche texte (glyphes « م »/« ال » corrigés) | verifie |
| Dotation à la réserve de sécurité | المخصص لاحتياطي الأمان | non lu | a_verifier |
| Réserves techniques ; réserves | الاحتياطيات التقنية ; الاحتياطيات | RA ACAPS 2023 ar, p. PDF 58 (image, 2026-12-14) | verifie |
| Réserve de sécurité | احتياطي الأمان | non lu (proposition) | a_verifier |
| Excédents cumulés ; excédents non affectés | الفوائض المتراكمة ; الفوائض غير المخصصة | non lu (proposition) | a_verifier |
| Placements affectés ; titres de taux | التوظيفات المخصصة ; سندات ذات فائدة | non lu (proposition) | a_verifier |
| Tarif national de référence | التعريفة المرجعية الوطنية (ordre du BO) | BO ar 5344 p. 2315-2316 (décrets 2.05.736, 2.05.737, image, 2026-12-24) ; loi 65.00 art. 12, BO ar 5058 p. 3451 | verifie |
| Limite d'âge ; retenue ; salaire de référence ; pension minimale ; pension proportionnelle | حد السن ; الاقتطاع ; الأجرة المرجعية ; الحد الأدنى للمعاش ; المعاش النسبي | BO 6496 arabe non ouvert | a_verifier |
| CIMR ; RCAR, régime complémentaire | الصندوق المهني المغربي للتقاعد ; النظام الجماعي لمنح رواتب التقاعد – النظام التكميلي | RA ACAPS 2023 ar, p. PDF 57, tableau 16, « الأنظمة التكميلية » (image, 2026-12-14) | verifie |
| Cour des comptes | المجلس الأعلى للحسابات | non lu | a_verifier |
| Assurés (AMO) ; taux de couverture de la population | المؤمَّنون ; نسبة تغطية السكان | « المؤمَّنين » déjà employé page santé ; le RA ACAPS 2023 ar, p. PDF 57, tableau 16, porte « المساهمون » et « المستفيدون » pour l'AMO (image) ; « المؤمَّنون » et « نسبة التغطية » non lus (2026-12-14) | a_verifier |
| Rapport démographique ; taux de préfinancement | المؤشر الديموغرافي ; نسبة التمويل المسبق | « المؤشرات الديموغرافية » (pluriel, intitulé) lu dans le RA ACAPS 2023 ar, p. PDF 57 (image) ; graphie « ديموغرافي » adoptée le 2026-12-14 ; le singulier « المؤشر الديموغرافي » et « نسبة التمويل المسبق » non lus | a_verifier |
| Actifs cotisants ; retraités ; total ; régimes de base, complémentaires | المساهمون النشيطون ; المتقاعدون ; المجموع ; الأنظمة الأساسية، التكميلية | RA ACAPS 2023 ar, p. PDF 57, tableau 16 (image ; NB : « المتقاعدون » y porte 1 420 757, total des bénéficiaires) | verifie |
| Population active occupée ; salarié ; secteur public, privé | السكان النشيطون المشتغلون ; المستأجر ; القطاع العام، الخاص | Annuaire statistique 2024 (bilingue), définitions « Emploi et salaires », couche texte | verifie |
| Non-salariés ; salariés du secteur privé | العمال غير الأجراء ; أجراء القطاع الخاص | rapport EEP PLF 2026 ar (couche texte) ; « الأشخاص غير الأجراء » : titre de la loi 98-15 (recueils CNSS ar) | verifie |
| Salariés du secteur public ; actifs couverts ; évasion sociale | أجراء القطاع العام ; المشمولون بالتغطية ; التهرب الاجتماعي | formés par analogie, non lus | a_verifier |
| Libellés des comptes nationaux de la santé 2022 | voir `data/libelles-ar.yml` | pas d'édition arabe | a_verifier |

## Consommation (page arabe, relevé du 2026-12-14)

Appliqué dans `site/ar/consommation/`, `data/libelles-ar.yml` (section Consommation) et `catalog.yml`
(`*_ar` de ma.hcp_ennvm_structure ; aussi ma.ms_cns_2022). Documents ouverts : note arabe du HCP sur
les principaux résultats de l'ENNVM 2022/2023 (https://www.hcp.ma/file/243293/, fichier .docx de
6,5 k caractères, SHA-256 2db353f7…c5658c5c, lu le 2026-12-14 ; copie dans /tmp seulement, à verser
au corpus par sources-mena) ; Annuaire statistique du Maroc 2024, IPC par groupe (couche texte,
p. de la table « الرقم الاستدلالي للأثمان عند الاستهلاك »).

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| ENNVM | البحث الوطني حول مستوى معيشة الأسر | note arabe HCP | verifie |
| DAMP | متوسط النفقة السنوية للفرد | note arabe HCP | verifie |
| Indice de Gini ; milieu urbain / rural | مؤشر جيني ; الوسط الحضري / القروي | note arabe HCP | verifie |
| Revenu annuel moyen des ménages ; salaires ; transferts publics et privés | متوسط الدخل السنوي للأسر ; الأجور ; التحويلات العمومية والخاصة | note arabe HCP | verifie |
| Groupes 1, 3, 4, 5, 6, 7, 10 | formes de l'IPC (المواد الغذائية والمشروبات غير الكحولية…) | Annuaire 2024 | verifie |
| Groupes 2, 8, 9, 11 à 14 (COICOP 2018) | voir `data/libelles-ar.yml` | pas de tabulation arabe | a_verifier |
| Quintile ; coefficients budgétaires | الخُمس ; حصص الميزانية | la note dit « حصة … من إجمالي ميزانية الأسر » | a_verifier |
| Emploi indépendant ; activités de location | الشغل المستقل ; أنشطة الكراء | non lus | a_verifier |

NB : la note arabe donne pour les « النفقات الغذائية » 38,2 % en 2022, la page (tableau SD 01,
groupe 1) 33,4 % : TRANCHÉ le 2026-12-14 : 38,2 % est la part de l'alimentation dans l'ancienne nomenclature
analytique (tableau EV 2, note 2 du tableur), 33,4 % celle du groupe 1 de la COICOP 2022.

Évolution 2014-2022 (tab. EV 1-3) et inégalités (Inég 1-2), 2026-12-14 :

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Alimentation ; habitation et énergie ; hygiène ; soins médicaux ; transport ; communication ; équipements ménagers ; loisirs et culture | النفقات الغذائية ; السكن والطاقة ; الوقاية ; الرعاية الصحية ; النقل ; التواصل ; التجهيزات المنزلية ; الترفيه والثقافة | note arabe HCP | verifie |
| National (milieu) | المستوى الوطني | note arabe HCP (« على المستوى الوطني ») | verifie |
| Habillement ; hygiène et soins médicaux ; enseignement, culture et loisirs ; transport et communication ; autres biens et services | الملابس ; الوقاية والرعاية الصحية ; التعليم والثقافة والترفيه ; النقل والتواصل ; سلع وخدمات أخرى | composés des formes ci-dessus, non lus | a_verifier |
| En termes nominaux / réels ; % par an | بالقيمة الاسمية / بالقيمة الحقيقية ; % سنويًا | non lus | a_verifier |
| Accroissement total (ENNVM, EV 4) | التغير الإجمالي | note arabe ENNVM 2022/2023 : « ارتفعت ... بمعدل سنوي » (pas de terme neutre ; certains groupes reculent) ; forgé | a_verifier |
| Décile ; masse des dépenses | العُشر ; كتلة النفقات | non lus | a_verifier |

## Fiscalité développée : IS, TVA, dépenses fiscales (page arabe, relevé du 2026-12-15)

Lu dans المدونة العامة للضرائب 2025 en arabe (corpus sources-mena `dgi-cgi-2025-ar.pdf`, texte pdftotext ;
pages imprimées) et la note de présentation du PLF 2026 en arabe (`plf2026-note-presentation-ar.pdf`).

| Français | Retenu | Source / remarque | Statut |
|---|---|---|---|
| Taux normal ; taux réduit | السعر العادي للضريبة ; السعر المخفض | CGI ar art. 19-I (p. 49), 99 (p. 184) ; « السعر المخفض » lu à l'art. 164-II (p. 320), absent de l'art. 99 (terminologue, 2026-12-15) | verifie |
| Exercices ouverts ; bénéfice net ; produits non courants | السنوات المحاسبية المفتوحة ; الربح الصافي ; العائدات غير الجارية | CGI ar art. 19, 247-XXXVII-A (p. 474-477) | verifie |
| Établissements de crédit et organismes assimilés ; CDG ; entreprises d'assurances et de réassurance | مؤسسات الائتمان والهيئات المعتبرة في حكمها ; صندوق الإيداع والتدبير ; مقاولات التأمين وإعادة التأمين | CGI ar art. 247-XXXVII-A-6 | verifie |
| Zones d'accélération industrielle ; Casablanca Finance City | مناطق التسريع الصناعي ; القطب المالي للدار البيضاء | CGI ar art. 19-I | verifie |
| Immobilisations corporelles ; acomptes provisionnels | المستعقرات المجسدة ; الدفعات المقدمة على الحساب | CGI ar art. 19-I ; acomptes : livre des procédures (recouvrement), relevé au texte | verifie |
| Retenue à la source sur les dividendes | الحجز في المنبع على عوائد الأسهم وحصص المشاركة | CGI ar art. 13 ; note PLF 2026 ar (« الأرباح الموزعة ») | verifie |
| Cotisation minimale | الحد الأدنى للضريبة | CGI ar art. 144 (p. 275-276) ; la note PLF 2026 ar dit « المساهمة الدنيا » | verifie |
| Régime du résultat net réel / simplifié | نظام النتيجة الصافية الحقيقية / المبسطة | CGI ar art. 144-I-D | verifie |
| Avec / sans droit à déduction | مع الحق في الخصم / دون الحق في الخصم | CGI ar art. 91, 99 | verifie |
| Autoliquidation ; fournisseurs non résidents de services à distance | التصفية الذاتية للضريبة على القيمة المضافة ; موردو الخدمات عن بعد غير المقيمين | CGI ar art. 125 quater, 115 bis | verifie |
| Listes de l'art. 99 et 247-XXXXI (riz usiné, pâtes, panneaux photovoltaïques, chauffe-eau solaires, gaz et huiles de pétrole, sucre raffiné ou aggloméré, transport urbain et routier, agents et courtiers d'assurances) | الأرز المصنع ; العجائن الغذائية ; الألواح الشمسية ; السخانات الشمسية ; غاز النفط ; زيوت النفط أو الصخور ; السكر المصفى أو المكتل ; النقل الحضري ونقل المسافرين والبضائع عبر الطرق ; عون أو وسيط أو سمسار | CGI ar p. 184-185, 479-481 | verifie |
| Produits pharmaceutiques ; fournitures scolaires ; eau à usage domestique | المنتجات الصيدلية ; الأدوات المدرسية ; الماء المخصص للاستعمال المنزلي | CGI ar art. 91-92 | verifie |
| OPCVM ; logement social ; habitation principale ; assurance-vie | هيئات التوظيف الجماعي للقيم المنقولة ; السكن الاجتماعي ; السكنى الرئيسية ; التأمين على الحياة | CGI ar | verifie |
| Taxe sur les contrats d'assurances ; TSAV ; droits d'enregistrement | الرسم على عقود التأمين ; الضريبة الخصوصية السنوية على السيارات ; واجبات التسجيل | CGI ar (préambule, livre III) | verifie |
| Dépense fiscale ; rapport sur les dépenses fiscales | النفقات الجبائية ; تقرير حول النفقات الجبائية | rapport arabe PLF 2026, couverture et sommaire (PDF p. 1, 5 ; sources-mena wt_ihzmg1omn8rm, relu) | verifie |
| Régime fiscal de référence ; norme de référence | النظام الضريبي المرجعي ; النظام المرجعي | rapport arabe PLF 2026, sommaire partie 1 (PDF p. 5) et § 4 (p. 6 = PDF p. 14) ; « الجبائي » écarté | verifie |
| Perte initiale en recette ; ex post | الخسائر الحاصلة مباشرة في الموارد الجبائية ; كلفة الفارق مقارنة مع النظام المرجعي (« الخسارة الأولية في المداخيل » écarté : absent) ; بعديًّا (forgé) | rapport arabe PLF 2026, § 4 « مناهج التقييم », p. 6 (PDF p. 14) | verifie (بعديًّا : a_verifier) |
| Institutions (associations) de microfinance | مؤسسات التمويلات الصغيرة ; جمعيات التمويلات الصغيرة | BO ar 7465 bis (LF 2026, art. 19-I-C du CGI), p. 9674, lu sur l'image le 2026-12-30 (le CGI ar 2025 disait « جمعيات السلفات الصغيرة ») | valide |
| Produits contenant du sucre (TIC) | المنتجات المحتوية على السكر | forgé ; LF 2023 ar non lue | a_verifier |
| Abréviations de tableau ض.ق.م, ض.ش, ض.د, ر.د.ا | — | forgées pour la note de lecture | a_verifier |

## Fiscalité : taux 2007-2022 (page arabe, relevé du 2026-12-15)

Les éditions anciennes du CGI (2008-2022) n'ont été lues qu'en français ; formes arabes tirées du CGI ar 2025 quand elles y figurent.

| Français | Arabe retenu | Source | Statut |
|:--|:--|:--|:--|
| Taux proportionnels du barème ; taux progressifs | الأسعار النسبية للجدول ; الأسعار التصاعدية | « الجدول التصاعدي » et « الجدول النسبي » attestés au CGI ar 2025 (autres articles) ; art. 19 des éditions 2015-2022 non lu en arabe | a_verifier |
| Sociétés exerçant une activité industrielle | الشركات المزاولة لنشاط صناعي | CGI ar 2025, art. 19 / 247 (« الشركات المزاولة لنشاط صناعي ») | verifie |
| Zones franches d'exportation ; banques offshore | مناطق التصدير الحرة ; البنوك الحرة | forgé (CGI ar 2025 non sondé pour ces termes) | a_verifier |
| Résultat courant hors amortissements (cotisation minimale) | النتيجة الجارية دون احتساب الاستهلاكات | forgé | a_verifier |

## Fiscalité : LF 2027, art. 247-XXXXVIII, 247-XXXXIX, TVA 91, 92-I-57°, 99-B (page arabe, relevé du 2026-12-15)

Source : BO ar 7568 bis (loi 60-26), pdftotext par colonne (corpus sources-mena), p. 9544-9547, 9555, 9564, 9567.

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| Personnes ne faisant pas partie du personnel permanent de l'employeur | أشخاص لا ينتمون لمستخدمي المشغل الدائمين | BO 7568 bis p. 9555 | verifie |
| Voyageurs, représentants et placiers de commerce ou d'industrie | الجوالون والممثلون والعراضون التجاريون أو الصناعيون | BO 7568 bis p. 9544 (art. 58-II-B) | verifie |
| Cachets des artistes | الأجور الممنوحة للفنانين | BO 7568 bis p. 9544 (art. 60-II) | verifie |
| Libératoire (retenue) | تبرئ الاقتطاعات ... من الضريبة على الدخل | BO 7568 bis p. 9555 | verifie |
| Résultat net simplifié ; contribution professionnelle unique ; auto-entrepreneur | النتيجة الصافية المبسطة ; المساهمة المهنية الموحدة ; المقاول الذاتي | BO 7568 bis p. 9555 | verifie |
| Moyens de paiement électronique | وسائل الأداء الإلكتروني | BO 7568 bis p. 9555 | verifie |
| Fonds d'Héritage (FIFA) | صندوق الإرث | BO 7568 bis p. 9546, 9564 ; nom fr : PLF 2027 fr (corps) | verifie (ar) ; fr du PLF |
| Préparations de viande ni cuites, ni fumées, ni séchées | التحضيرات المكونة من اللحم المذكور غير المطبوخة أو المدخنة أو المجففة | BO 7568 bis p. 9546 (citée) ; traduction fr à confronter à l'édition fr | a_verifier (fr) |
| Honoraires des médecins non soumis à la taxe professionnelle ; enseignants non permanents | أتعاب الأطباء غير الخاضعين للرسم المهني ; المدرسون غير الدائمين | forgé d'après CGI fr 2026 p. 123 | a_verifier |
| Produits des placements à revenu fixe | حاصلات التوظيفات ذات الدخل الثابت | forgé (« الحاصلات » lu au BO p. 9544, art. 73-II-F-1°) | a_verifier |
| Gains de jeux de hasard en ligne de source étrangère | أرباح ألعاب الحظ عبر الإنترنت من مصدر أجنبي | forgé | a_verifier |
| Commerçants autres que les professionnels de la pêche (art. 99-B-1°) | التجار غير المهنيين المزاولين لنشاط الصيد البحري (BO) ; rendu « التجار لا المهنيون المزاولون » | BO 7568 bis p. 9547 ; lecture du « غير » à confirmer sur l'édition fr | a_verifier |

## Salaire minimum légal (2026-12-15, décrets au BO ar)

| Français | Arabe | Source | Statut |
|---|---|---|---|
| Salaire minimum légal | الحد الأدنى القانوني للأجر | décrets 2.14.343 à 2.25.983 (BO 6272 p. 5716 … 7469 p. 10038) | verifie |
| Salaires minima (2004, 2008) | الأجور الدنيا / الأجرة الدنيا | décrets 2.04.421 (BO 5219 p. 2508), 2.08.292 (BO 5649 p. 2233) | verifie |
| Industrie, commerce et professions libérales | قطاعات الصناعة والتجارة والمهن الحرة | décret 2.14.343, 2.22.606 | verifie |
| Activités non agricoles / agricoles | النشاطات غير الفلاحية / النشاطات الفلاحية | décrets 2.23.799, 2.24.1122 | verifie |
| Avantages en nature (salariés agricoles) | المنافع العينية الممنوحة لأجراء القطاع الفلاحي | décret 2.14.343 | verifie |
| Organisme assureur (AMO) | الهيئة المؤمنة | loi 37.25, BO 7433 p. 6756 | verifie |

## Registres arabes des dispositifs (2026-12-15)

Termes employés dans les traductions `nature`/`periode` des dispositifs (AF, ASD, AMO, IR) sans forme arabe lue dans une source.

| Français | Arabe | Source | Statut |
|---|---|---|---|
| Chalutiers, sardiniers, palangriers | سفن الصيد بالجر / مراكب صيد السردين والصيد بالخيط | forgé (dispositifs/amo.yml) | a_verifier |
| Palier (du barème) | الشطر | forgé | a_verifier |
| Plateforme de l'ANSS | منصة الوكالة الوطنية للدعم الاجتماعي | forgé | a_verifier |
| BO (édition en arabe) | النشرة العربية للجريدة الرسمية | forgé (déjà employé dans les pages ar) | a_verifier |
| RCAR (régime général) | النظام الجماعي لمنح رواتب التقاعد | d'après la forme RCAR-RC du RA ACAPS 2023 ar p. 57 | a_verifier |
| Rédaction issue de… (date d'effet non relevée) | صيغة ناتجة عن… (تاريخ السريان غير مرصود) | forgé | a_verifier |

## Prestations de court terme de la CNSS (2026-12-24, dahir 1-72-184 consolidé Adala 2025, ar)

Source des termes : texte consolidé arabe Adala au 3 mars 2025 (corpus sources-mena, couche texte), art. 1, 32 à 46 ; recueil CNSS 2024 (décret 2-72-541, art. 12, PDF p. 80).

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| Prestations de court terme | التعويضات القصيرة الأمد | Adala, art. 1, p. 5 | verifie |
| Indemnités journalières de maladie ou d'accident | التعويضات اليومية عن الأمراض أو الحوادث | Adala, intitulé du chapitre I, p. 24 | verifie |
| Indemnités journalières de maternité | التعويضات اليومية عن الولادة | Adala, intitulé du chapitre II, p. 26 | verifie |
| Allocation au décès | الإعانة الممنوحة عن الوفاة | Adala, intitulé du chapitre IV, p. 28 ; recueil CNSS p. 80 | verifie |
| Salaire journalier moyen | الأجر اليومي المتوسط (art. 35, 38) ; معدل الأجرة اليومية (art. 44, 46) | Adala, p. 26-29 | verifie (deux formes dans le texte) |
| Condition de stage | شرط التمرين | Adala, art. 32, p. 25 | verifie |
| Frais funéraires | صوائر الجنازة | Adala, art. 46, p. 29 | verifie |
| Indemnité pour perte d'emploi | التعويض عن فقدان الشغل | Adala, art. 43, p. 28 | verifie |
| Pension d'invalidité / de vieillesse | راتب عن الزمانة / الشيخوخة | Adala, art. 43, p. 28 | verifie |
| Paramètre (en-tête de tableau) | المقدار | forgé | a_verifier |

## Indemnité pour perte d'emploi (2026-12-24, loi 03-14, BO ar 6290 lu sur l'image ; Adala 2025 p. 29-30)

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| Perte involontaire d'emploi | فقد شغله بكيفية لا إرادية | BO 6290 p. 6812, art. 46 bis ; Adala p. 29 | verifie |
| Demandeur d'emploi (inscrit à l'ANAPEC) | طالب للشغل لدى الوكالة الوطنية لإنعاش التشغيل والكفاءات | idem | verifie |
| Apte au travail | قادرا على العمل | idem | verifie |
| Assurance volontaire | التأمين الاختياري | idem | verifie |
| Salaire mensuel moyen déclaré | الأجر الشهري المتوسط المصرح به | art. 46 ter, BO p. 6812 | verifie |
| Déchéance du droit | سقوط الحق | art. 46 quater | verifie |
| Force majeure | قوة قاهرة | art. 46 quater | verifie |
| Art. 46 bis / ter / quater / quinquies | الفصل 46 المكرر / المكرر مرتين / المكرر ثلاث مرات / المكرر أربع مرات | BO p. 6812 | verifie |
| Marins pêcheurs à la part | البحارة الصيادون بالمحاصة | art. 20, BO p. 6811 | verifie |
| Carte de conducteur professionnel | بطاقة السائق المهني | art. 20, BO p. 6811 | verifie |
| Non-salariés (Cour des comptes) | العمال غير الأجراء | CdC 2025-2026, BO 7567 bis p. 9172 | verifie |

## Remboursement de l'AMO (2026-12-24, BO ar 5344 p. 2315-2316 et BO ar 5058 p. 3451, images)

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| CNOPS | الصندوق الوطني لمنظمات الاحتياط الاجتماعي | BO ar 5344, titre du décret 2.05.736, p. 2315 | verifie |
| Taux de couverture | نسب التغطية | idem | verifie |
| Maladie grave ou invalidante nécessitant des soins de longue durée ou particulièrement coûteux | الأمراض الخطيرة أو الأمراض التي ترتب عنها عجز يتطلب علاجا طويل الأمد أو تلك التي تكون تكاليف علاجها باهظة الثمن | décret 2.05.737, art. 1-3, p. 2316 | verifie |
| Prix public (Maroc) | الثمن العمومي بالمغرب | décret 2.05.736, art. 1-3°, p. 2315 | verifie |
| Exonération totale ou partielle de la part restant à charge | يعفى المؤمن كليا أو جزئيا من الجزء الباقي على عاتقه | loi 65.00, art. 9 ; décret 2.05.736, art. 2 | verifie |
| Assurance complémentaire | تأمين تكميلي | loi 65.00, art. 9, p. 3451 | verifie |
| Forfait (remboursement forfaitaire) | تعويض جزافي ; مبالغ جزافية | loi 65.00, art. 10 ; décret 2.05.736 | verifie |
| Exclusions (art. 8) : chirurgie esthétique, cures thermales, acupuncture, mésothérapie, thalassothérapie, homéopathie, médecine douce | الجراحة التجميلية، العلاج بالحامات، الوخز بالإبر، الميزوثيرابيا، العلاج بمياه البحر، الطب التجانسي، الطب الهادئ | loi 65.00, art. 8, p. 3451 | verifie |
| Hôpitaux publics, établissements publics de santé, services sanitaires de l'État | المستشفيات العمومية والمؤسسات العمومية للصحة والمصالح الصحية التابعة للدولة | décret 2.05.737, art. 2 | verifie |

## Reste à charge selon l'ANAM (2026-12-24)

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| ANAM | الوكالة الوطنية للتأمين الصحي | loi 65.00 consolidée (Adala 2026), art. 7 s. | verifie |
| Conventions nationales | الاتفاقيات الوطنية | loi 65.00 consolidée (Adala 2026) | verifie |
| Maladie de longue durée | مرض طويل الأمد ; الأمراض الطويلة الأمد | loi 65.00 consolidée (Adala 2026) | verifie (pluriel forgé) |
| Part des dépenses restant à la charge des assurés | حصة النفقات الباقية على عاتق المؤمَّنين | forgé d'après « الجزء الباقي على عاتقه » (art. 9) | a_verifier |
| Prestations facturées | الخدمات المفوترة | forgé | a_verifier |
| Désuète (TNR) | متجاوزة | forgé (rapport ANAM en français seulement) | a_verifier |

## Finances locales (relevé du 2026-12-26, BO ar 6948 et 7412)

Formes lues dans la couche texte (`pdftotext`) des éditions arabes du BO n° 6948 (loi 07.20, 31 décembre 2020) et n° 7412 (loi 14.25, 12 juin 2025). La couche texte est défectueuse (ligature « لا », ordre de lettres : « املنهي » pour « المهني », caractère parasite dans « الأرا?ضي ») : les formes sont restituées et **à confirmer sur l'image**. Pages = pages du PDF extrait (la pagination du BO n'est pas relevée). L'édition arabe du BO 5583 (loi 47.06) reste inexploitable. Appliqué dans `glossaire.yml` (entrées sans bloc `ar` quand le terme n'est pas attesté).

| Français | Arabe | Source | Statut |
|:--|:--|:--|:--|
| Collectivités territoriales | الجماعات الترابية | BO 6948 p. 2, 4 ; BO 7412 p. 1 | verifie |
| Taxe professionnelle | الرسم المهني | BO 6948 p. 2, 4 ; BO 7412 p. 27 (couche texte : « المنهي ») | a_verifier (restitué) |
| Taxe d'habitation | رسم السكن | BO 6948 p. 14 ; BO 7412 p. 27 | verifie |
| Taxe de services communaux | رسم الخدمات الجماعية | BO 6948 p. 5, 14 ; BO 7412 p. 27 | verifie |
| Taxe sur les terrains urbains non bâtis | الرسم على الأراضي الحضرية غير المبنية | BO 6948 p. 6, 8, 12 (glyphe « ضي » altéré) | a_verifier (restitué) |
| Franchise (art. 10-II) | الإبراء من الرسم | BO 6948 p. 4 (intitulé de l'art. 10-II) ; « اإلبراء » dans la couche texte | a_verifier (restitué) |
| Droit minimum | الحد الأدنى للرسم | BO 6948 p. 4 (intitulé de l'art. 9-II) | a_verifier (restitué) |
| Ordonnateur | الآمر بالصرف (للجماعة الترابية) | BO 6948 p. 10 | a_verifier (restitué) |
| Comptable public chargé du recouvrement | المحاسب العمومي المكلف بالتحصيل | BO 6948 p. 7-10 ; BO 7412 p. 27 (art. 167 bis) | verifie |
| Percepteur communal | القابض الجماعي (pl. القباض الجماعيون) | BO 7412 p. 27 | verifie |
| Centres délimités | المراكز المحددة | BO 6948 p. 4-6 | a_verifier (restitué) |
| Périmètre urbain (loi 131-12) | المدارات الحضرية | BO 6948 p. 4-6 | a_verifier (restitué) |
| Frais de gestion (art. 11) | تكاليف التسيير (« برسم تكاليف التسيير ») | BO 6948 p. 4 | verifie |
| Zone d'accélération industrielle | مناطق التسريع الصناعي | BO 6948 p. 4 (pas d'entrée de glossaire) | a_verifier (restitué) |
| Recensement (art. 32, 49) | عمليات الإحصاء | BO 6948 p. 5, 7 (intitulés) ; la « commission » (لجنة) n'est pas attestée seule | a_verifier |
| Caisse du régisseur des recettes | صندوق « شسيع » مداخيل الجماعة | BO 6948 p. 7-10 : le mot rendu « شسيع » est une altération de la couche texte, illisible | non attesté |
| Ordre de recettes | « الأوامر » (art. 128, début de phrase seul : « تصدر الأوامر … ») | BO 6948 p. 10 ; qualificatif élidé | non attesté |
| Voie de rôle ; valeur locative ; abattement ; révision quinquennale ; taxe déclarative | — | non relevés dans les extraits (articles tronqués) ; édition arabe de la loi 47.06 (BO 5583) à océriser | non attesté |
