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
corpus de sources-mena : corpus/maroc/hcp-annuaire-statistique-2024.pdf, capturée le 2026-12-13) ; note arabe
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
copie sources-mena `corpus/maroc/mef-rapport-compensation-plf2027-ar.pdf`). Versions arabes 2024 et 2026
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
copie sources-mena `corpus/maroc/acaps-ra2023-ar.pdf`) ; rapport EEP PLF 2026 arabe, fiches CMR et CNSS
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
| Taxe intérieure de consommation | رسوم داخلية على الاستهلاك (page : الرسوم الداخلية على الاستهلاك) | Annuaire 21-3 ; presse TGR : « الضريبة الداخلية على الاستهلاك » | verifie |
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
