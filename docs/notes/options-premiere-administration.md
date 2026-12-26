# Par quelle administration commencer : CNSS, DEPF ou DGI ? Note d'options (26/12/2026)

Question du contributeur marocain (via relations, 26/12) : le paquet openfisca-morocco tourne hors ligne avec survey-manager
sur l'ENCDM 2014 ; à quelle administration présenter d'abord l'outil ? Décision de l'auteur. Note de la session morocco.

## Faits établis

- **Données** : l'ENCDM 2014 publique ne contient que des dépenses (375 variables `DAM_G*` : 9 groupes, 63 sous-groupes,
  303 postes à 3 chiffres ; vérifié sur les métadonnées du `.sav`, 26/12). Aucun revenu, aucune affiliation CNSS/CMR
  (note roadmap `hcp-maroc-microsimulation.md`, `openfisca-morocco/docs/encdm-prototype.md`). Tout calcul d'IR ou de
  cotisations sur cette enquête repose sur des revenus reconstruits depuis la dépense (méthode CEQ, MOD-19 lot 3).
- **Modèle** (openfisca-morocco 0.26.0) : législation la plus riche sur l'IR (barèmes depuis 2007), l'IS, la TVA côté
  entreprise, les droits d'enregistrement, la CNSS (cotisations, AF depuis 1979, IJ, retraite, IPE) et le RCAR ; barèmes
  `compensation.yaml` et `tic.yaml` présents mais pas encore branchés sur la consommation des ménages.
- **MOD-19** : premier livrable prévu = incidence TVA + compensation par décile sur l'ENCDM 2014 (lots 0-2), puis revenus
  reconstruits, IR et cotisations imputés, transferts (lots 3-6).
- **Contacts** : aucun contact institutionnel n'est consigné dans le dépôt ; à demander au contributeur (non vérifié).

## Options

| | Ce que l'administration y gagnerait | Ce qu'il faut du modèle et de MOD-19 | Risques |
|---|---|---|---|
| **A. DEPF** (Direction des études et des prévisions financières, ministère de l'économie et des finances) | Incidence de la TVA et de la compensation (butane, sucre, farine) par décile, simulation de la réforme du butane et de sa neutralisation par l'aide sociale directe ; la DEPF publie les rapports sur la compensation et les dépenses fiscales que le calage utiliserait | Lots 0-2 de MOD-19 (table des 303 postes → taux de TVA et subventions, calage sur recettes de TVA et charge de compensation 2014) ; scénario 2024 (lot 7) pour la réforme du butane | Sujet sensible (subventions) ; la DEPF a peut-être ses propres modèles ; résultats 2014 à vieillir pour parler de 2024 |
| **B. CNSS** | Simulation des cotisations, des allocations familiales (séries depuis 1979), des IJ, de l'IPE et des réformes de retraite ; contrôle de cohérence des paramètres historiques | Partie législative déjà riche ; microsimulation fragile sur l'ENCDM (salariés formels et affiliation imputés, lot 3) : un usage par cas types (explorateur de législation) est plus crédible qu'une microsimulation | La CNSS dispose de ses données administratives : l'enquête imputée ne lui apprend presque rien ; risque de comparaison défavorable avec ses propres chiffres |
| **C. DGI** | Paramètres du CGI tenus et sourcés (IR, IS, TVA, cotisation minimale), cas types, chiffrage de mesures de la loi de finances | IR et IS sur l'ENCDM reposent sur des revenus reconstruits : aucun chiffrage budgétaire crédible sans données fiscales ; usage limité aux cas types et à la TVA à la consommation | Données fiscales confidentielles, non partageables ; risque que l'outil soit jugé sur un chiffrage d'IR qu'il ne peut pas faire sur cette enquête |

## Recommandation

**A (DEPF)**, parce que c'est la seule des trois pour laquelle l'ENCDM 2014 permet un résultat solide sans données
administratives : l'incidence de la TVA et de la compensation repose sur la dépense observée, et c'est le premier livrable
déjà prévu de MOD-19 (lot 2). Présenter d'abord la DGI ou la CNSS exposerait l'outil à des chiffrages d'IR ou de cotisations
fondés sur des revenus imputés.

Ordre suggéré : DEPF à la sortie du lot 2 (et en même temps que la demande au HCP, Q29 b) ; puis CNSS et DGI avec les cas
types de l'explorateur de législation, sans microsimulation des revenus.

Ce qui ferait changer la recommandation : un contact déjà établi à la CNSS ou à la DGI (l'accès compte plus que le sujet) ;
une demande explicite de l'une d'elles ; l'accès à des données administratives (déclarations, fichiers d'affiliés) qui
rendrait l'IR ou les cotisations simulables.

## Reports et lacunes

Contacts existants non connus ; attentes réelles des trois administrations non documentées ; existence de modèles internes
(DEPF notamment) non vérifiée ; page de proposition du contributeur non lue (non transmise).
