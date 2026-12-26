# PIB long du Maroc : état des lieux (Q87 a, 26/12/2026)

Consigne transverse Q87 a (roadmap, 26/12) ; convention du socle : `docs/conventions/catalogue-et-series.md`,
§ « Séries longues du PIB : toutes les bases, normalisation par période ». Modèle : senegal #100
(`site/fr/fiscalite/_annexe_pib.qmd`). Statuts : VÉRIFIÉ (document local ouvert, page) ; ANNONCÉ (lu sur
une page web ou dans un document, fichier non récupéré) ; NON VÉRIFIÉ.

## 1. Bases du PIB marocain

| Base | Système | Années | Disponible localement ? | Document |
|---|---|---|---|---|
| 2014 | SCN 2008 | 2014-2025 | **oui** (VÉRIFIÉ) | voir § 2 |
| 2014 rétropolée | SCN 2008 | 1980-2013 | **non** (ANNONCÉ) | annuaire statistique 2024, p. PDF 632 : « rétropolation des comptes de 1980 à 2014 […] les résultats sont aujourd'hui disponibles sur le site web du HCP » ; fichier non localisé |
| 2007 | SCN 1993 (à vérifier) | NON VÉRIFIÉ | non | menu « Comptes de BASE 2007 » et page « Rétropolation – Base 2007 » de https://applications-web.hcp.ma/DCN/ (consultés le 26/12/2026 ; liens de la page rétropolation commentés dans le HTML, aucun fichier listé) |
| 1998 | SCN 1993 | NON VÉRIFIÉ | non | même site, menu « Comptes de Base 1998 » (« compilés selon le système des comptes nationaux 1993 », page d'accueil, 26/12/2026) |
| 1980 | SCN 1968 | NON VÉRIFIÉ | non | aucune trace lue |

Passage effectif à la base 2014 : publications de 2022, comptes trimestriels depuis le premier trimestre 2014
(annuaire statistique 2024, p. PDF 632).

## 2. Documents sources locaux (base 2014)

Tous sous `~/data/policy-guides-sources/mena/corpus/maroc/` (journal `capture.txt`).

| Fichier | Contenu PIB | Années | Lu par le dépôt |
|---|---|---|---|
| `hcp-cn-agreg-pib-2014-b111.xlsx` (tableau B111, https://applications-web.hcp.ma/DCN/ress/b14/B111.xlsx) | ressources-emplois, PIB | 2014-2021 | `data/series/hcp-b111-ressources-emplois.csv` (`ma.hcp_b111_ressources_emplois`) |
| `hcp-cn-secteurs-2021-fr.docx` (édition 2021) | PIB = valeurs du B111 (1 239 836 ; 1 152 419 ; 1 284 154 pour 2019-2021) | 2019-2021 | non (doublon du B111) |
| `hcp-cn-secteurs-2022-fr.pdf` p. 11 | B.1, compte de production de S.1 | 2020-2022 | `hcp-s1-production-exploitation-pdf.csv` (`ma.hcp_s1_editions`) |
| `hcp-cn-secteurs-2023-fr.pdf` p. 12 | idem | 2021-2023 | idem |
| `hcp-cn-secteurs-2024-fr.pdf` p. 13 | idem | 2022-2024 | idem |
| `hcp-cn-secteurs-2025-fr.pdf` p. 12 | idem (2024 semi-définitif, 2025 provisoire) | 2023-2025 | idem |
| `hcp-cn-prov-2024-fr.pdf` p. 8, 10, 12 | PIB 1 333 539 ; 1 479 763 ; 1 596 799 = édition 2024 | 2022-2024 | non (doublon) |
| `hcp-annuaire-statistique-2024.pdf` p. PDF 637 | PIB 1 152 477 (2020, = éd. 2022) ; 1 276 563 ; 1 330 558 ; 1 463 358 (2021-2023, = éd. 2023) | 2020-2023 | non (doublon) |
| `hcp-cn-trim-pib-valeur-2014.xlsx` | PIB trimestriel | depuis 2014T1 | non |
| `bam-bulletin-trim-t1-2025-fr.pdf` p. 49-50 | PIB par branche, base 2014 | non relevé | non |

Recherche faite (26/12/2026) : `ppg-pdf-grep` sur « base (19|20)xx », « rétropol », « année de base » dans
l'annuaire 2024, les comptes provisoires 2024, le rapport complet secteurs 2025 et le bulletin BAM ; inventaire
des 204 fichiers du corpus `mena/corpus/maroc/`, de `~/data/policy-guides-sources/morocco/` (BO, CGI) et de
`~/data/morocco/` (microdonnées) : **aucun PIB en base 2007, 1998 ou rétropolé 1980-2013, aucune série UNdata
(pas de fichier `c504`), WDI, WEO ou FMI pour le Maroc**.

## 3. Écarts sur années communes (une seule base : révisions de millésime, pas changements de base)

Millions de dirhams courants, base 2014. Valeurs lues dans `data/series/` (sources ci-dessus).

| Année | B111 (2022) | éd. 2022 | éd. 2023 | éd. 2024 | éd. 2025 | Écart extrême |
|---|---|---|---|---|---|---|
| 2020 | 1 152 419 | 1 152 477 | | | | +58 (+0,005 %) |
| 2021 | 1 284 154 | 1 274 727 | 1 276 563 | | | −9 427 (−0,73 %, éd. 2022 / B111) |
| 2022 | | 1 330 158 | 1 330 558 | 1 333 539 | | +3 381 (+0,25 %) |
| 2023 | | | 1 463 358 | 1 479 763 | 1 485 635 | +22 277 (+1,52 %) |
| 2024 | | | | 1 596 799 | 1 614 569* | +17 770 (+1,11 %) |

\* semi-définitif. La cause de la révision 2021 (B111 → éd. 2022) n'est pas documentée dans les éditions lues.
<!-- TODO (documentaliste) : cause de la révision du PIB 2021 entre le B111 (2022) et l'édition 2022. -->

## 4. Ce qui manque (pour l'annexe « toutes les bases ensemble »)

1. **Rétropolation base 2014, 1980-2013** (HCP, annoncée par l'annuaire 2024 p. PDF 632) : fichier à localiser
   sur hcp.ma puis à verser au corpus `mena/corpus/maroc/` (écriture sous `~/data` : à faire par l'humain ou un
   documentaliste autorisé).
2. **Comptes en base 2007 et en base 1998** (PIB nominal), et leur rétropolation (« Base 2007 ») : site DCN,
   liens non visibles le 26/12/2026.
3. **Comparaison internationale** : UNdata (`ppg-undata-sna`, table 1.1, Maroc = 504), WDI, WEO : rien de local.
4. Rapport méthodologique base 2014 (`RappBase14.pdf`, 164 p.) : ampleur de la révision base 2007 → 2014 ;
   ouvert en /tmp lors de la note du socle, non versé au corpus.

**Conséquence** : l'annexe PIB long sur le modèle senegal #100 n'est **pas faite** : localement une seule base
(2014), déjà montrée dans le volume `cadre` (`#sec-cadre-pib`, `#sec-cadre-pib-editions`). Une annexe à une
seule base doublerait ces sections.

## 5. Normalisation par période des ratios au PIB : où elle s'applique

Outil du socle : la convention (point 2) passe par `plan-macro.yml` → `serie_pib` / `series_pib` (cache
`socle.cache`) et `socle.plan`, qui divise chaque année par le PIB de sa base ; `pib_segments` et `ruptures`
par rattachement. `ppg_core/splice.py` (`ppg-splice`) n'est **qu'un contrôle** (point 4 : son coefficient ne
fabrique aucune série publiée) ; en mode `official=True` il prend chaque année dans le segment prioritaire sans
coefficient et diagnostique les ratios entre bases sur les années communes, ce qui est le relevé des écarts
du § 3 attendu en note.

État du dépôt : les figures de ratios ne passent pas par `socle.plan` mais par
`scripts/tableaux_ma.py:pib_composite()` (dernière édition des comptes des secteurs pour 2020-2025, B111 avant
2020) : **une seule base, donc aucune rupture aujourd'hui** ; la règle « dernière édition qui publie l'année »
est l'analogue, à l'intérieur de la base 2014, de la normalisation par période. Figures concernées
(volume fr, mêmes slugs en ar) :

| Figure (slug) | Années | Effet de la règle |
|---|---|---|
| `cadre-poids`, `cotisations-poids`, `prestations-poids` (poids_s13) | 2014-2025 | aucun (base 2014) |
| `caisses-poids`, `sante-poids` | 2014-2023 | la série ACAPS commence en 2012 (`acaps-regimes-base.csv`) : 2012-2013 exigeraient le PIB rétropolé ou base 2007 → **rupture à marquer en 2014** si on les ajoute |
| `fiscalite-poids`, `compensation-poids`, `finances-locales-poids` | 2019-2025 | aucun |
| 10 figures `manquant:pib` (caisses : cotisations, prestations, EEP CMR, CNSS AMO, CNSS RG ; fr et ar, `figures-denominateurs.csv` du dépôt principal) | 2012/2015-2024 | une vue « % du PIB » s'y ajouterait avec le même dénominateur ; 2012-2013 : idem ci-dessus |
| Dépenses fiscales longues (TODO de `fiscalite/index.qmd`, rapports PLF depuis 2006) | 2006- | **relevé documentaire** (point 3) : garder le PIB du rapport ; sinon base 2007 avant 2014, rupture marquée |

Recommandation (à trancher par l'humain) : déclarer une série de cache `ma.pib-normalisation` (base 2014,
dernière édition par année, colonne `base`) et la poser en `serie_pib` de `plan-macro.yml`, pour que
`pib_composite()` et `socle.plan` lisent le même dénominateur ; à faire quand le Maroc aura un cache
`socle.cache` (report (1) de la note du socle `sources-comptes-nationaux/morocco.md`).
