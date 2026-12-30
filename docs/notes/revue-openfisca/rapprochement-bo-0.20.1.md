# Rapprochement des BO : openfisca-morocco 0.20.1 et guide (2026-12-30)

Entrées : `references-openfisca-morocco-0.20.1.csv` (liens sgg.gov.ma, n° de BO tiré de l'URL : 42 BO distincts) ;
`dispositifs/*.yml` (clés `bo-NNNN-AAAA` : 38 BO) ; `site/*/**/references.json` (clés `bo-…` : 181 BO) ; texte des
`.qmd` fr (numéros de loi ou décret cités). Le modèle a évolué depuis 0.20.1 : liste à refaire sur la version courante avant
d'en faire une issue.

## BO cités par le modèle et absents du guide (14)

Sujet couvert par le guide sous une autre source (aucune action) :

| BO | Texte (selon le modèle) | Paramètre | Dans le guide |
|---|---|---|---|
| 3213 | décret 2-73-633 (TFP 1,6 %, mod. 2-86-820) | cotisations.cnss.taxe_formation_professionnelle | cotisations_sociales (décrets cités) |
| 6292 | loi 03-14, art. 46 ter (IPE 70 %) | indemnite_perte_emploi.taux_remplacement | prestations_sociales |
| 7344 | décret 2-22-910 (revalorisation des pensions CNSS) | retraites.cnss.revalorisation_2020 | retraites |
| 6423 bis | LF 70-15 pour 2016 (seuil pensions 168 000 DH) | impot_revenu.pensions | fiscalite |
| 6736 bis | LF 80-18 pour 2019 (auto-entrepreneur 0,5 %) | regimes_professionnels.auto_entrepreneur | fiscalite |
| 6113 bis | LF 115-12 pour 2013 (droit fixe 1 000 DH) | enregistrement.droits | fiscalite (LF citée) |
| 6048 | LF 22-12 pour 2012 (immeubles bâtis 4 %) | enregistrement.droits | LF citée ailleurs ; taux immobiliers non traités |
| 6217 bis | LF 110-13 pour 2014 (minimum de 3 000 DH, art. 144-I-D) | impot_societes.cotisation_minimale | fiscalite § cotisation minimale, montant 2026 d'après le CGI ; date d'origine (LF 2014) non dite |
| 5174 | LF 48-03 pour 2004, art. 12 (TVA réduite 7 % et 14 %) | tva.taux.reduit_14 | fiscalite § TVA, à partir du CGI de 2007 ; avant 2007 non traité |

Sujet non traité par le guide (pistes facultatives, au backlog) :

| BO | Texte (selon le modèle) | Paramètre |
|---|---|---|
| 4287 bis, 4400 | LF 42-94 pour 1995, art. 10 ; décret 2-96-629 (TIC gasoil) | accises.tic.produits_energetiques.gasoil |
| 6577 bis | LF 73-16 pour 2017 (terrains nus 5 %, art. 133-I-G) | enregistrement.droits |
| 6484 | décret 2-16-375 (conservation foncière 1,5 %) | enregistrement.droits.conservation_fonciere |
| 5280 | décret 2-04-570, art. 2 (plafond annuel des heures sup.) | code_travail.heures_supplementaires |

## BO des dispositifs absents des liens du modèle (24)

Rapprochement au niveau du n° de BO seulement (le modèle cite parfois le même texte sans lien sgg, ou une autre
édition) : à confronter paramètre par paramètre avant tout signalement au mainteneur.

| BO | Dispositif(s) |
|---|---|
| 2465, 2488, 2493 | allocations-familiales |
| 5058, 6310, 6586, 7132, 7147 bis, 7204, 7258, 7328, 7478 | amo |
| 5344 | amo, cotisations-cnss |
| 5542, 6290, 6317 | cotisations-cnss |
| 6280, 6314, 6322 | compensation |
| 7321, 7468, 7523, 7530 | aide-sociale-directe |
| 7568 bis | impot-revenu |

BO cités par le modèle, présents au guide mais pas dans les dispositifs : 3389 bis, 4432, 5167, 5278 bis, 5584,
5591 bis, 6944 bis, 7014, 7036, 7049 bis, 7259 bis, 7367, 7418, 7469 (cités dans le texte des volumes).
