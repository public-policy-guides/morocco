# ENCDM 2013-2014 (Maroc) : généalogie des lots de microdonnées

Statut : enquête de provenance, lecture seule (26/12/2026), avant l'injecteur ENCDM 2014 × Maroc (MOD-19 étape 2,
dépôt `ceq-maroc`). Règle de l'auteur : documenter la généalogie d'un lot d'enquête avant de le choisir.
Lu : métadonnées des deux `.sav` (`pyreadstat`, sans les valeurs), note technique du HCP (XLSX), pages HCP et IHSN,
présentation des résultats (PDF). Recherche en ligne déléguée (compte rendu du 26/12, chiffres repris ici seulement
après relecture de la note technique).

## Conclusion en bref

1. **Producteur** : Haut-Commissariat au Plan (HCP). Collecte du 1/7/2013 au 30/6/2014, 15 970 ménages ordinaires
   enquêtés (« 16 000 » dans la page de méthode), fraction de sondage 1/450.
2. **Un seul lot diffusé, par un seul diffuseur** : le fichier de microdonnées à grande diffusion (FMGD) du HCP, en
   accès libre sans inscription, SPSS et texte, publié le 4/11/2019 (communiqué du 7/11/2019). Le catalogue IHSN
   (`MAR_2014_ENCDM_v01_M`, notice 8571, DDI v01 du 2/11/2020 par la Banque mondiale) est une **fiche** qui renvoie au
   HCP, pas un second dépôt. Rien chez l'ERF (OAMDI : pas de Maroc au catalogue HHIES), rien trouvé chez LIS ni dans
   un NADA du HCP (non vérifié pour ces deux derniers).
3. **Nos fichiers sont ce lot officiel**, à l'octet : `~/data/morocco/hcp/encdm-2014/` (collecte du 12/12/2026,
   SHA-256 dans `~/data/morocco/PROVENANCE.md`, identiques à ceux du prototype openfisca-morocco du 16/12/2026).
4. **C'est un fichier DÉRIVÉ par le producteur**, pas les bases de collecte : échantillon complet, mais variables
   « agrégées et supprimées » pour l'anonymisation (note technique, note 3). Les dépenses sont livrées déjà annualisées
   et agrégées en 375 rubriques de la nomenclature des biens et services de l'enquête : 9 grands groupes, 63 sous-groupes
   à deux chiffres, **303 rubriques à trois chiffres** (niveau le plus fin diffusé). Pas de quantités, pas de mode
   d'acquisition, **aucun revenu**. Fichier individus : 16 variables démographiques et d'activité, sans montant.
5. **Lot amont** (bases de collecte, NABS complète, quantités) : non diffusé ; à demander au HCP le jour où une étude
   l'exige. Q53 étant reportée (aucune administration contactée), l'injecteur part du FMGD.
6. **Contrôles publiés** : la note technique donne, pour chaque variable du fichier ménage, l'effectif des ménages
   acquéreurs et les moyennes et totaux pondérés et non pondérés ; ce sont les cibles de l'injecteur (§ c).

## (a) Arbre

```
Collecte HCP, 1/7/2013 – 30/6/2014, 15 970 ménages ordinaires, dépenses en NABS 2014       [HCP, non diffusé]
│
Bases apurées, agrégats, pondérations finales                                               [HCP, non diffusé]
│
FMGD « ENCDM 2014 », anonymisé et agrégé ; .sav écrits le 29/08/2019 (individus) et        [HCP, diffusé]
│   le 29/10/2019 (ménages) ; note technique du 1/11/2019 ; mise en ligne le 4/11/2019
├── hcp.ma/file/231078 (ménages, 15 970 × 792), /231079 (individus, 75 691 × 16),
│   /231076 (note technique) ─────────────► ~/data/morocco/hcp/encdm-2014/ (12/12/2026)
└── fiche IHSN 8571 (DDI v01, 2/11/2020) : renvoi au HCP
```

Dérivés détenus : aucun à ce jour. L'injecteur écrira ses sorties sous `~/data/morocco/hcp/derive/encdm-2014/`
(déclaré au manifeste, écrivain `ceq-maroc`).

## (b) Ce que le lot contient (métadonnées constatées)

| Fichier | Lignes | Colonnes | Contenu |
|---|---|---|---|
| ménages | 15 970 | 792 | identifiant `N_ménage`, poids `coef_ménage` (somme 7 190 456) et `coef_indiv` (somme 33 579 281, nommé `coef_individu_sum` dans la note), milieu, 12 régions, taille, pauvreté, vulnérabilité, quintiles et déciles, 11 caractéristiques du chef ; `DAM`, `DAP` et 7 + 7 agrégats par fonction ; `DAM_G*` et `DAP_G*` (375 chacun) |
| individus | 75 691 | 16 | `N_ménage`, `Nordre`, `Coef_individu`, milieu, région, sexe, âge, lien de parenté (11 modalités), état matrimonial, scolarité, diplôme, activité, profession, secteur, statut (agrégés) |

Codes des rubriques : `DAM_G1` à `DAM_G9` (le groupe « 1 » est le groupe 0/1, alimentation) ; sous-groupes à deux
chiffres (`01` à `09` pour l'alimentation, puis `11`…) ; rubriques à trois chiffres. Seules les 303 rubriques à trois
chiffres entrent dans la table `expenditures` de l'injecteur ; les niveaux supérieurs servent au contrôle de
conservation. Poids de la DAM : la note prescrit `coef_individu_sum` pour la DAM, mais ses propres totaux de DAM sont
pondérés par `coef_ménage` (fréquence pondérée 7 190 456) ; l'injecteur garde les deux poids d'origine et le
contrôle suit les totaux publiés.

## (c) Contrôles publiés retenus

- Note technique, onglet « Fichier_ Ménage » : pour chaque `DAM*`, nombre de ménages acquéreurs (non pondéré et
  pondéré), moyenne et total non pondérés et pondérés. Exemple : `DAM`, 15 970 ménages, moyenne pondérée
  76 317,23 DH, total pondéré 548 755 682 373 DH ; `DAM_G1` (alimentation), moyenne pondérée 28 071,07 DH.
- Onglet « Fichier_ Individus » : fréquences pondérées par modalité ; population 33 579 281.
- Présentation des résultats (hcp.ma/file/229767, tableau 1) : DAM 76 317 DH (urbain 87 277, rural 55 554), DAMP
  15 876 DH, taille moyenne 4,7 ; tableau 4 : coefficients budgétaires par groupe (alimentation 37,0 %).
  Cohérence : 33 579 281 / 7 190 456 = 4,67.

## (d) Indécidable ici

- Plan de sondage à trois degrés (HCP) ou deux (IHSN) : sans effet sur l'injecteur (pas de strates ni de grappes
  diffusées).
- Droit de redistribution des fichiers (openfisca-morocco #151) : aucune licence formelle, seule une demande de
  citation ; rien n'est donc redistribué (ni microdonnée ni extrait dans un dépôt), seuls des totaux publiés.
- Existence d'un NADA du HCP ou d'une copie LIS : non trouvée, non exclue.

## Reports

- Lire la nomenclature NABS 2014 du corpus pour les libellés des 303 rubriques (table postes → régime fiscal, lot 1).
- Questionnaire dépenses en arabe seulement : à lire pour la définition de l'autoconsommation et des cadeaux dans la DAM.
- Lot amont : demande au HCP en attente de la levée de Q53.
