# Vocabulaire arabe marocain des titres (relevé du 2026-12-13, à relire par un locuteur)

Les titres de `structure-ar.yml` viennent du socle (formes tunisiennes). Relevé des usages
officiels marocains. Statuts (convention de sources-mena) : `verifie` = lu dans un document du
corpus ; `annonce` = extrait de moteur de recherche (titre ou résumé d'une page officielle), page
non ouverte : finances.gov.ma et cnss.ma ne répondent pas depuis la machine de travail (délai
dépassé, 2026-12-13) et n'ont pas de copie à l'Internet Archive. **Rien n'est encore appliqué
à `structure-ar.yml`.**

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
