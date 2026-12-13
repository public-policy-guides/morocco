# Backlog — repères socio-fiscaux : Maroc

## Ouverture du dépôt (2026-12-12, socle-amorcer ; rien de commité)

- [x] Squelette amorcé (`socle-amorcer`, fr + ar, 9 volumes), `socle-agents --configurer .`,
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
  l'humain ; rien appliqué à `structure-ar.yml`.
- [ ] Accueil : `lang` et `dir` absents (HTML en `lang="en"`). Lacune du socle, notée dans son
  backlog.
- [x] Champ de la ligne CNSS du tableau 10 ACAPS : trois branches du régime général (Rapport PS
  2023, p. 5, note 5) ; CNSS-LT = branche long terme. Encadré de `caisses` réécrit le 2026-12-12.
- [ ] Révision de D.61 2022 (82 449 → 89 830 entre secteurs 2022 et provisoires 2024) : cause.
- [x] Comptes 2022-2025 de B111 (PIB) en PDF seulement : 2026-12-13, comptes de production et
      d'exploitation de S.1, éditions secteurs 2022-2025 (`hcp-s1-production-exploitation-pdf.csv`,
      `ma.hcp_s1_editions`, 6 identités contrôlées, écart 0) → cadre (PIB par édition), cotisations
      (D.12 par édition). Reste : emplois du PIB (consommation, FBCF) 2022-2025 non lus.
- [ ] Rendre les pages au navigateur et les relire (tableaux larges de `cadre` et `caisses`).
- [x] Publication (2026-12-12) : https://benjello.github.io/reperes-socio-fiscaux-maroc/ (fr, ar :
      HTTP 200). Dépôt public benjello/reperes-socio-fiscaux-maroc, `socle-deployer publier --executer`
      (clé « CI repère maroc (lecture) » sur le socle, secret, Pages), run 48952204330 vert.
- [ ] Golden de contenu non capturé (`socle-golden capturer`, sur une sortie `--optimiser`).
- [ ] CI : actions en Node.js 20 dépréciées (checkout@v4, setup-uv@v5, ssh-agent@v0.9.0) : à
      monter dans le gabarit du workflow du socle (`socle-deployer installer`).
- [ ] Bascule temporaire éventuelle du socle en path editable : non faite (socle tiré par git).

## Figures et tableaux riches (relevé du 2026-12-12)
- [x] Les 6 pages fr (cadre, fiscalité ×2, cotisations, prestations, caisses ×2, compensation)
      passent par le composant riche (`tableaux_ma.riche` → `quarto.figure_tabs`) ; provenance
      par `catalog.yml` (6 séries, `figtools_riche.charger_catalogue`) ; figures (`tm.figure`,
      `quarto.figure_series`) pour compensation, cotisations, prestations et caisses ; tableau seul
      pour cadre et fiscalité. Lignes « Source » déplacées dans le composant (`sources_md`,
      `note_lecture`). Rendu local vérifié (socle local en surcouche `uv run --with-editable`),
      `socle-verifier-tout` : tableaux_riches 0, BILAN OK (2026-12-12, non commité).
- [ ] **Ne pas commiter avant le socle** : la migration exige `quarto.figure_tabs(None, df)` et
      `quarto.figure_series`, non encore poussés. Ordre : commit et push du socle, puis
      `uv lock --upgrade-package socle-socio-fiscal`, rendu, commit du Maroc.
- [ ] Graduations des axes sans séparateur de milliers (« 35000 ») : attendre
      `socle.format.nombre` (backlog du socle).
- [ ] Même constat pour le dépôt Égypte (0 figure riche).

## Chiffres vérifiés à verser (sources-mena, 2026-12-12)

- [ ] Prestations : montants CNSS en vigueur — AF 300 DH × 3 enfants (décret 2.19.750, BO ar 6808,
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
      tests figés. Restes : restitutions blé tendre importé et transport routier (non ventilés),
      avant 2012 (produits pétroliers), page arabe.
- [x] Compensation : charge de la Caisse de compensation par produit (butane 2012-2025, sucre
      consommation et importation 2020-2025, blé tendre/farine 2020-2025, milliards de DH), rapports
      sur la compensation annexés aux PLF 2026-2027 (registre sources-mena, entrée « Rapport sur la
      compensation », 2026-12-13) → catalog.yml et page compensation, après le push du socle. Champ
      différent de D.31 (HCP) : deux séries côte à côte, sans les enchaîner.
