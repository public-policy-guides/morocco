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
- [ ] Accueil : `lang` et `dir` absents (HTML en `lang="en"`). Lacune du socle, notée dans son
  backlog.
- [x] Champ de la ligne CNSS du tableau 10 ACAPS : trois branches du régime général (Rapport PS
  2023, p. 5, note 5) ; CNSS-LT = branche long terme. Encadré de `caisses` réécrit le 2026-12-12.
- [ ] Révision de D.61 2022 (82 449 → 89 830 entre secteurs 2022 et provisoires 2024) : cause.
- [ ] Comptes 2022-2025 de B111 (PIB) en PDF seulement : lire les rapports du HCP.
- [ ] Rendre les pages au navigateur et les relire (tableaux larges de `cadre` et `caisses`).
- [x] Publication (2026-12-12) : https://benjello.github.io/reperes-socio-fiscaux-maroc/ (fr, ar :
      HTTP 200). Dépôt public benjello/reperes-socio-fiscaux-maroc, `socle-deployer publier --executer`
      (clé « CI repère maroc (lecture) » sur le socle, secret, Pages), run 48952204330 vert.
- [ ] Golden de contenu non capturé (`socle-golden capturer`, sur une sortie `--optimiser`).
- [ ] CI : actions en Node.js 20 dépréciées (checkout@v4, setup-uv@v5, ssh-agent@v0.9.0) : à
      monter dans le gabarit du workflow du socle (`socle-deployer installer`).
- [ ] Bascule temporaire éventuelle du socle en path editable : non faite (socle tiré par git).
