<!-- Note documentaire (agent documentaliste, 2026-12-15). Corpus : ${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/ (lecture seule) et ${POLICY_GUIDES_SOURCES}/morocco/. Matière à rédiger pour le volume « fiscalité » (site/fr/fiscalite/index.qmd), pas une page publiée. Rien tiré de la loi de finances 2027 ni du PLF 2027. -->

# Note documentaire : « La fiscalité » (impôts sur les sociétés, sur le revenu, sur la consommation), Maroc

Je n'ai modifié aucun fichier sous `site/`. Seul fichier écrit : cette note.

**Conventions de pages.** Chaque valeur clé porte deux numéros : la page **imprimée** et la page **PDF**.

| PDF | Décalage imprimé / PDF |
|---|---|
| LF 2023 (BO 7154 bis), LF 2024 (BO 7259 bis) | imprimé = PDF + 2126 (LF 2023), PDF + 2910 (LF 2024) |
| CGI 2026 fr (`dgi-cgi-2026-fr.pdf`), CGI 2025 ar | imprimé = PDF + 1 |
| Rapport sur les dépenses fiscales PLF 2026 | imprimé = PDF − 7 (introduction = p. 1 = PDF 8) |
| CGI d'origine, BO 5487 bis | imprimé = PDF |
| Note de présentation PLF 2026 | pas de numéro imprimé relevé : PDF seul, « imprimé à relire » |

**Statuts.** « lu » = lu dans la couche texte (`pdftotext -layout`), recoupé page par page. « décodé » = texte à police encodée, décodé par un décalage de 29 sur les codes de caractères, vérifié sur les mots voisins ; les chiffres restent « à relire sur l'image ». « à relire sur l'image » = non vu à l'écran.

**Abréviations.** LF = loi de finances. CGI = code général des impôts. IS = impôt sur les sociétés. IR = impôt sur le revenu. TVA = taxe sur la valeur ajoutée. TIC = taxes intérieures de consommation. MDH = millions de dirhams.

**Fichiers du corpus.**

| Clé ou nom | Fichier (morocco/corpus/national-sources/ sauf mention) | Contenu |
|---|---|---|
| `bo-7154bis-2022` | `sgg-bo-7154bis-lf2023-fr.pdf` | LF 2023 (loi 50-22), édition de traduction |
| *candidate* `bo-7259bis-2023` | `sgg-bo-7259bis-lf2024-fr.pdf` | LF 2024 (loi 55-23) : trouvée en local |
| `bo-7362-2024` | `sgg-bo-7362-lf2025-fr.pdf` | LF 2025 (loi 60-24) |
| `bo-7465bis-2025` | `sgg-bo-7465bis-lf2026-fr.pdf` | LF 2026 (loi 50-25) |
| *candidate* `dgi-cgi-2026` | `dgi-cgi-2026-fr.pdf` (775 p.) | CGI consolidé 2026, avec notes de bas de page donnant l'article et la LF de chaque modification |
| *candidate* `dgi-cgi-2025-ar` | `dgi-cgi-2025-ar.pdf` (768 p.) | CGI arabe, édition 2025 (pas d'édition 2026 arabe dans l'archive) |
| *candidate* `bo-5487bis-2007` | `${POLICY_GUIDES_SOURCES}/morocco/BO_5487-bis_fr.pdf` (174 p.) | CGI d'origine, LF 43-06, BO du 1er janvier 2007 |
| *candidate* `mef-depenses-fiscales-plf2026` | `mef-depenses-fiscales-plf2026-fr.pdf` (176 p.) | Rapport sur les dépenses fiscales, annexe au PLF 2026 |
| *candidate* `mef-note-plf2026` (clé du registre sources-mena) | `plf2026-note-presentation-fr.pdf` | Note de présentation du PLF 2026 |
| `cdc-rapport-2025-2026` | `bo-7567-bis-ar-2026-cour-des-comptes-rapport-2025-2026.pdf` | Rapport de la Cour des comptes, BO 7567 bis |

## (a) Plan proposé du chapitre

1. **Le dispositif en 2026.** Un tableau d'ensemble : trois impôts, leur article de CGI et leur dernier texte.
2. **L'impôt sur les sociétés** (§ 1 ci-dessous).
   - Taux avant 2023 et taux cibles de 2026.
   - Calendrier de convergence, impôt retenu à la source sur les dividendes.
   - Cotisation minimale.
3. **La taxe sur la valeur ajoutée** (§ 2).
   - De quatre taux à deux (7, 10, 14, 20 % → 10 et 20 %).
   - Calendrier 2024-2026 des taux transitoires.
4. **L'impôt sur le revenu : une lignée** (§ 3). CGI 2007, LF 2010, LF 2025, avec le trou 2010-2024 signalé tel quel.
5. **Les dépenses fiscales** (§ 4). Nombre de mesures et coût par impôt, 2024-2025 ; mesures de tête ; mesures supprimées par année.
6. **Les taxes intérieures de consommation** : une page courte, ou un renvoi (§ 5).
7. **Le rendement** : les tableaux déjà dans la page (TGR brut / SCRT net) restent, avec les ordres de grandeur du PLF 2026 en renvoi (§ 6, famille « prévision »).

**Tableaux proposés** (nouveaux, sous le nom de série à créer dans `catalog.yml` s'ils sont chiffrés) :

- **T1.** Calendrier des taux de l'IS, 2022 à 2026 (§ 1.2). Une ligne par catégorie, une colonne par exercice.
- **T2.** Taux de TVA : 2007 / 31 décembre 2023 / 2024 / 2025 / 2026, par catégorie d'opération (§ 2.2).
- **T3.** Barème de l'IR : CGI 2007 / lacune 2010-2024 / 2025 (§ 3).
- **T4.** Dépenses fiscales 2024 et 2025 par impôt, avec nombre de mesures et part (§ 4.2).
- **T5.** Dix premières mesures du tableau 9 (TVA), cinq premières des tableaux 10 et 11.
- **T6.** Mesures supprimées par année (§ 4.4).

## (b) Faits sourcés

### 1. Impôt sur les sociétés

**1.1 Textes et dates d'effet**

| N° | Énoncé | Valeur | Source (clé, page imprimée / PDF) | Statut |
|---|---|---|---|---|
| IS-1 | Loi de finances n° 50-22 pour 2023, promulguée par le dahir n° 1-22-75 du 18 joumada I 1444 (13 décembre 2022) ; BO 7154 bis du 23 décembre 2022 ; article 6 = modifications du CGI | art. 19 réécrit, art. 247-XXXVII ajouté | `bo-7154bis-2022`, p. 2153 / PDF 27 (art. 19) ; p. 2164-2165 / PDF 38-39 (247-XXXVII) | lu |
| IS-2 | Taux normal de l'art. 19-I après réforme, « sous réserve des dispositions du paragraphe XXXVII-A de l'article 247 » : A = 20 % ; B = 35 % pour les sociétés au bénéfice net ≥ 100 000 000 DH ; C = 40 % pour les établissements de crédit et organismes assimilés, Bank Al-Maghrib, la Caisse de dépôt et de gestion et les entreprises d'assurances et de réassurance | 20 / 35 / 40 % | `bo-7154bis-2022`, p. 2153 / PDF 27 ; CGI 2026, p. 50-51 / PDF 49-50 (art. 19-I A, B, C avec notes) | lu |
| IS-3 | Exclusions du taux de 35 % (art. 19-I-B) : sociétés de services « Casablanca Finance City », sociétés des zones d'accélération industrielle, sociétés constituées à compter du 1er janvier 2023 qui s'engagent par convention avec l'État à investir ≥ 1 500 000 000 DH sur 5 ans (immobilisations corporelles conservées 10 ans, hors établissements et entreprises publics) | — | `bo-7154bis-2022`, p. 2153 / PDF 27 | lu |
| IS-4 | Règle des « trois exercices » : lorsque le bénéfice net est < 100 000 000 DH, le taux de 20 % ne s'applique que s'il reste inférieur à ce montant pendant 3 exercices consécutifs. LF 2024 (loi 55-23, art. 6) ajoute : l'alinéa ne joue pas si le bénéfice atteint le seuil par des produits non courants (art. 9-I-C-1°) | — | `bo-7154bis-2022`, p. 2153 / PDF 27 ; LF 2024 (*candidate* `bo-7259bis-2023`), p. 2928 / PDF 18 ; CGI 2026, p. 50-51 / PDF 49-50 | lu |
| IS-5 | LF 2026 (loi 50-25, art. 7) : les institutions de microfinance constituées en SA qui ont reçu l'actif et le passif d'associations de microfinance sont exclues du taux de 40 % pendant 5 exercices consécutifs à compter du premier exercice d'exploitation | — | CGI 2026, p. 51 / PDF 50, note 154. Texte de la LF 2026 non relu dans `bo-7465bis-2025` : **à relire** | lu (CGI) |
| IS-6 | Régime transitoire : « les taux de l'impôt sur les sociétés prévus par l'article 19 en vigueur au 31 décembre 2022 seront progressivement majorés ou minorés, selon le cas, pour chaque exercice, au titre des exercices ouverts durant la période allant du 1er janvier 2023 au 31 décembre 2026 » | calendrier en T1 (§ 1.2) | `bo-7154bis-2022`, p. 2164-2165 / PDF 38-39 ; CGI 2026, p. 475-477 / PDF 474-476 | lu |
| IS-7 | Acomptes provisionnels : calculés aux taux de l'exercice (247-XXXVII-B) | — | `bo-7154bis-2022`, p. 2165 / PDF 39 | lu |
| IS-8 | Date d'effet générale : les paragraphes de l'article 6 portant sur la cotisation minimale (art. 144-I-D) valent pour les exercices ouverts à compter du 1er janvier 2023 (IV-23) ; les entreprises des zones d'accélération industrielle sont soumises aux taux de droit commun ou transitoires dès les exercices ouverts à compter du 1er janvier 2023 (IV-5) | 1/1/2023 | `bo-7154bis-2022`, p. 2169-2170 / PDF 43-44 | lu |

**Remarque sur la date d'effet de l'art. 19 lui-même.** La LF 2023 ne donne pas de date d'effet propre pour le nouvel art. 19-I. Il s'applique « sous réserve » du régime transitoire, qui couvre les exercices 2023-2026. Les taux de l'art. 19 réécrit valent donc seuls à compter des exercices ouverts le 1er janvier 2027. L'art. IV-5 de la LF 2023, à propos des zones d'accélération, renvoie d'ailleurs à « l'article 19-I ou 73-I ou 247-XXXVII-A » (p. 2169 / PDF 43), et le même article IV-26 écrit « le taux prévu à l'article 19-I (A ou B) … à compter du 1er janvier 2027 » (p. 2170 / PDF 44). C'est la seule mention explicite de 2027 : elle est dans le texte voté en 2022.

**1.2 T1 : calendrier de convergence (art. 247-XXXVII-A du CGI)**

Source : `bo-7154bis-2022`, p. 2164-2165 / PDF 38-39 ; recoupé avec CGI 2026, p. 475-477 / PDF 474-476. Statut : lu. Les taux « avant » sont ceux « en vigueur au 31 décembre 2022 » que le texte cite.

| § 247-XXXVII-A | Catégorie | Avant (31/12/2022) | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| 1 | Barème 10 % (bénéfice net ≤ 300 000 DH) | 10 % | 12,50 | 15 | 17,50 | 20 |
| 2 | Taux spécifique des zones d'accélération industrielle et des sociétés Casablanca Finance City | 15 % | 16,25 | 17,50 | 18,75 | 20 |
| 3 | Sociétés de l'art. 6 (listes de B-3° et 5°, D-1°, 3° et 4°, etc.) au bénéfice net ≥ 100 M DH | 20 % | 23,75 | 27,50 | 31,25 | 35 |
| 4 | Sociétés industrielles au bénéfice net < 100 M DH | 26 % | 24,50 | 23 | 21,50 | 20 |
| 5a | Barème de 31 %, bénéfice net > 1 M DH et < 100 M DH | 31 % | 28,25 | 25,50 | 22,75 | 20 |
| 5b | Barème de 31 %, bénéfice net ≥ 100 M DH | 31 % | 32 | 33 | 34 | 35 |
| 6 | Établissements de crédit, Bank Al-Maghrib, CDG, assurances | 37 % | 37,75 | 38,50 | 39,25 | 40 |
| C | Retenue à la source sur les dividendes (art. 19 et 73-II-C-3°) | 15 % | 13,75 | 12,50 | 11,25 | 10 |

- Le taux de 20 % reste applicable, pendant la période, aux sociétés de l'art. 6 au bénéfice net entre 1 M et 100 M DH, et aux sociétés dont le bénéfice net est de 300 001 à 1 000 000 DH (p. 2165 / PDF 39).
- Les sociétés qui s'engagent à investir ≥ 1,5 Md DH (art. 19-I-B-3) restent à 20 % sur toute la période (p. 2165 / PDF 39).
- Les sociétés dont le bénéfice net est ≥ 100 M DH ne bénéficient d'aucun taux inférieur aux taux ci-dessus, même si leur bénéfice descend sous ce seuil au cours d'un exercice 2023-2026 (p. 2165 / PDF 39).
- Les taux « avant » se lisent donc : 10 / 20 / 31 % selon le bénéfice, 37 % pour le secteur financier. Le barème 10-20-31 % lui-même n'est pas imprimé dans les LF lues : on ne peut l'attester que par cette référence du transitoire. **Texte avant 2023 : à lire sur le CGI 2022** (voir la fiche proposée ci-dessous).

**1.3 Antécédents.**

| N° | Énoncé | Source | Statut |
|---|---|---|---|
| IS-9 | CGI d'origine (loi 43-06, dahir 1-06-232 du 10 hija 1427 = 31 décembre 2006, BO 5487 bis du 1er janvier 2007), art. 19 : taux normal 35 % ; 39,6 % pour les établissements de crédit, Bank Al-Maghrib, la CDG et les sociétés d'assurances et de réassurance ; taux spécifiques de 8,75 % pour les zones franches d'exportation (art. 19-II-A)… | `bo-5487bis-2007`, p. 19 / PDF 19 | décodé ; chiffres à relire sur l'image |
| IS-10 | Le CGI 2026 cite la LF 2008 (loi 38-07, art. 8) à côté de la LF 2023 en note du taux de 40 % : les étapes entre 39,6 % (2007), 37 % (avant 2023) et 40 % (2026) sont donc dans la LF 2008. Le texte de la LF 2008 n'est pas dans le corpus | CGI 2026, p. 51 / PDF 50, note 152 | lu (CGI) ; LF 2008 **non lue** |
| IS-11 | Le taux normal « unifié » 20 % : le CGI 2026 cite en note les LF 2013, 2016, 2018, 2019, 2020, 2022 et 2023 pour l'art. 19-I-A. Les paliers intermédiaires entre 2007 et 2022 sont **non lus** | CGI 2026, p. 50 / PDF 49, note 149 | lu (note) |

**1.4 Cotisation minimale (art. 144 du CGI)**

| N° | Énoncé | Valeur | Source | Statut |
|---|---|---|---|---|
| CM-1 | CGI 2007, art. 144-I-D : taux de 0,50 % ; 0,25 % pour les ventes de produits pétroliers, gaz, beurre, huile, sucre, farine, eau, électricité ; 6 % pour les professions des art. 89-I-12 et 91-VI-1° exercées par des personnes soumises à l'IR ; minimum de 1 500 DH pour les sociétés | 0,50 / 0,25 / 6 % | `bo-5487bis-2007`, p. 69-70 / PDF 69-70 | décodé ; à relire sur l'image |
| CM-2 | LF 2023, art. 6 : art. 144-I-D, « Le taux de la cotisation minimale est fixé à : 0,25 % ; 0,15 % pour les opérations effectuées par les entreprises commerciales au titre des ventes portant sur [liste élidée] ; 4 % pour les professions définies … » | 0,25 / 0,15 / 4 % | `bo-7154bis-2022`, p. 2158 / PDF 32 | lu |
| CM-3 | Date d'effet de CM-2 : exercices ouverts à compter du 1er janvier 2023 (IV-23) | 1/1/2023 | `bo-7154bis-2022`, p. 2170 / PDF 44 | lu |
| CM-4 | CGI 2026, art. 144-I-D en vigueur : 0,25 % ; 0,15 % (produits pétroliers, gaz, beurre, huile, sucre, farine, eau, électricité, médicaments) ; 4 % pour les professions des art. 89-I-12° et 91-VI-1° ; minimum de 3 000 DH (IS) et 1 500 DH (IR, résultat net réel ou simplifié) | idem | CGI 2026, p. 268-270 / PDF 267-269 | lu |
| CM-5 | La Cour des comptes écrit : « le taux de la cotisation minimale a été réduit de 0,50 % à 0,25 % du chiffre d'affaires » | 0,50 → 0,25 % | `cdc-rapport-2025-2026`, p. 9190 / PDF 124 (arabe) | lu |
| CM-6 | **Tension à signaler.** La note de présentation du PLF 2026 parle d'une réduction « progressive » des taux de la cotisation minimale « sur une période de quatre ans (2023-2026) ». Ni la LF 2023 ni l'art. 247-XXXVII du CGI 2026 ne contiennent de calendrier pour la cotisation minimale : le taux de 0,25 % est fixé d'emblée pour les exercices ouverts à compter du 1er janvier 2023. Ne pas reprendre la formule « progressive » sans texte | `mef-note-plf2026`, PDF 127 et PDF 142 (imprimé à relire) | lu ; écart non résolu |

Les valeurs « avant 2023 » de la cotisation minimale entre 2007 et 2022 ne sont pas lues (les LF 2019, 2020 et 2022 sont citées en note du CGI 2026, p. 269 / PDF 268).

**1.5 Contexte de la réforme de l'IS (mots des sources, à citer comme tels)**

- La Cour des comptes écrit que « la révision générale des taux de l'IS a été la mesure principale de la LF 2023 en matière de réforme fiscale », pour atteindre « par une approche progressive à fin 2026 » des taux cibles de 20 % (bénéfice net < 100 M DH), 35 % (≥ 100 M DH), et 40 % pour les banques et assurances (`cdc-rapport-2025-2026`, p. 9190 / PDF 124). Traduction de l'arabe : à confirmer par le traducteur arabe.
- Le PLF 2026 (note de présentation, PDF 127) écrit que la réforme de l'IS « a permis d'appliquer un taux unique de 20 % à la grande partie des sociétés de petite et moyenne taille et d'améliorer la contribution fiscale des grandes entreprises et du secteur bancaire d'assurance, en portant leurs taux d'imposition respectivement à 35 % et 40 % ». Même source, PDF 142 : « unifier les taux ».
- Cadre : loi-cadre n° 69-19 portant réforme fiscale, dahir n° 1-21-86 du 15 hija 1442 (26 juillet 2021) ; la page du ministère des Finances le confirme par son intitulé (résultat de recherche, texte du BO non lu). Les « troisièmes Assises nationales de la fiscalité » des 3 et 4 mai 2019 à Skhirat sont citées par la note PLF 2026 (PDF 142). La Cour des comptes cite les articles 4, 9 et 13 de la loi-cadre pour les mesures prioritaires (p. 9192 / PDF 126). **Le texte de la loi-cadre n'a pas été lu** : voir lacunes.
- Effet sur les dépenses fiscales : « la réforme de l'IS, introduite par la loi de finances 2023, a conduit à la suppression de 14 mesures fiscales, réduisant de 59,8 % les dépenses liées à l'IS » (`mef-depenses-fiscales-plf2026`, p. 1 / PDF 8). Voir § 4.

### 2. Taxe sur la valeur ajoutée

| N° | Énoncé | Valeur | Source | Statut |
|---|---|---|---|---|
| TVA-1 | CGI d'origine (BO 5487 bis, 1er janvier 2007), art. 98 : « Le taux normal de la taxe sur la valeur ajoutée est fixé à 20 % » ; art. 99 : taux réduits 7 % (eau livrée aux réseaux publics et assainissement, location de compteurs d'eau et d'électricité, gaz de pétrole, huiles de pétrole, produits pharmaceutiques, fournitures scolaires, conserves de sardines, lait en poudre, savon de ménage, voiture économique, péage autoroutier…), 10 % (hôtellerie et restauration, entre autres) et 14 % (beurre, graisses alimentaires, thé, travaux immobiliers, transport de voyageurs et de marchandises, véhicule utilitaire léger économique…) | 20 ; 7 ; 10 ; 14 % | `bo-5487bis-2007`, p. 49-50 / PDF 49-50 | décodé ; **listes complètes à relire sur l'image** |
| TVA-2 | Quatre taux avant la réforme de 2024, deux après : « les taux de la TVA ont été ramenés à deux (10 % et 20 %) au lieu des quatre en vigueur (7 %, 10 %, 14 % et 20 %), mises en œuvre progressivement sur trois ans à compter de 2024 » | 4 → 2 taux | `cdc-rapport-2025-2026`, p. 9190 / PDF 124 (arabe) | lu |
| TVA-3 | LF 2024 : loi de finances n° 55-23, dahir n° 1-23-91 du 30 joumada I 1445 (14 décembre 2023), BO 7259 bis du 25 décembre 2023 ; article 6 = CGI ; effet « à compter du 1er janvier 2024 » pour les art. 99, 121, 247 (XXXVII-A, XXXVIII, XXXXI) et autres | — | *candidate* `bo-7259bis-2023`, p. 2928 / PDF 18 | lu |
| TVA-4 | Art. 99 réécrit (« Taux normal de la taxe ») : « Le taux de la taxe sur la valeur ajoutée est fixé à : A) 20 % ; B) 10 % : 1° avec droit à déduction pour [liste] ; 2° sans droit à déduction pour les prestations des agents démarcheurs ou courtiers d'assurances » | 20 / 10 % | LF 2024, p. 2931-2932 / PDF 21-22 ; CGI 2026, p. 179-185 / PDF 178-184 | lu |
| TVA-5 | **Art. 98 abrogé** à compter du 1er janvier 2024 (« les articles 98, 165 et 226 bis … sont abrogés ») | — | LF 2024, art. 6-III, p. 2939 / PDF 29 ; CGI 2026, p. 179 / PDF 178 (« Article 98.- (abrogé) », note LF 2024) | lu |
| TVA-6 | Le taux de 10 % de l'art. 99-B-1° couvre, après la LF 2024 et la LF 2026 : hébergement et restauration ; location d'immeubles à usage hôtelier ; œuvres d'art ; billets de musée, cinéma, théâtre ; huiles fluides alimentaires hors huile de palme ; sel de cuisine ; riz usiné ; pâtes alimentaires autres que celles de l'art. 91-I-A-1° (LF 2026, art. 7) ; panneaux photovoltaïques ; chauffe-eaux solaires ; aliments du bétail ; gaz de pétrole et hydrocarbures gazeux ; huiles de pétrole ; opérations de banque et de crédit ; matériels agricoles listés ; bois en grumes ; engins de pêche ; eau et assainissement hors art. 92-I-55° ; voiture économique ; sucre raffiné (sous XXXXI-E) ; transport urbain et routier (sous XXXXI-G) | 10 % | CGI 2026, p. 179-185 / PDF 178-184, notes 656-683 | lu |
| TVA-7 | Eau à usage domestique : exonérée avec droit à déduction pour les ventes de l'eau destinée à l'usage domestique par les organismes de distribution publique, les prestations d'assainissement et la location du compteur d'eau (art. 92-I-55°). L'eau livrée aux réseaux publics hors art. 92-I-55° est à 10 % | exonération / 10 % | LF 2024, art. 92-I-55°, p. 2931 / PDF 21 ; art. 99-B-1°, p. 2932 / PDF 22 ; art. 247-XXXXI-A (10 % à compter du 1er janvier 2024), p. 2938 / PDF 28 | lu |

**2.1 T2 : calendrier des taux transitoires (art. 247-XXXXI du CGI)**

Source : LF 2024, p. 2938-2939 / PDF 28-29, recoupé avec CGI 2026, p. 480-481 / PDF 479-480. Statut : lu. Principe du texte : « à titre transitoire et par dérogation aux dispositions des articles 99 et 121 ci-dessus » (121 = importation).

| § 247-XXXXI | Opération | 31/12/2023 | 1/1/2024 | 1/1/2025 | 1/1/2026 |
|---|---|---|---|---|---|
| A | Eau (réseaux de distribution publique, assainissement, compteur d'eau) | 7 % (non écrit dans la LF 2024 : voir ci-dessous) | 10 % | 10 % | 10 % |
| B | Énergie électrique | 14 % | 16 | 18 | 20 |
| C | Location du compteur d'électricité | 7 % | 11 | 15 | 20 |
| D | Ventes d'électricité de source renouvelable par les producteurs | 14 % | 12 | 10 | 10 |
| E | Sucre raffiné ou aggloméré | 7 % | 8 | 9 | 10 |
| F | Transport de voyageurs et de marchandises, hors transport urbain et routier | 14 % | 16 | 18 | 20 |
| G | Transport urbain, transport routier de voyageurs et de marchandises | 14 % | 13 | 12 | 10 |
| H | Services des agents démarcheurs et courtiers d'assurances | 14 % | 12 | 10 | 10 |

- Pour la ligne A, le texte de la LF 2024 ne donne pas le taux antérieur. Le 7 % de 2023 est celui de l'art. 99 du CGI d'origine (TVA-1) et de la Cour des comptes (TVA-2). Une confirmation sur le CGI 2023 est nécessaire (**à relire sur l'image du CGI 2023**).
- Dispositions d'accompagnement : le changement de taux de l'électricité n'a « pas d'incidence sur les tarifs de vente de l'énergie électrique fixés par voie réglementaire » (LF 2024, art. 6-IV-9, p. 2940 / PDF 30).
- Après 2026, tous les taux transitoires ont disparu : le CGI 2026 (art. 99) ne contient plus que 20 % et 10 %. L'art. 247-XXXXI reste dans le code comme texte de transition (CGI 2026, p. 480-481).
- Dispositions voisines de la LF 2024, utiles au contexte : art. 125 quinquies (autoliquidation, opérations à compter du 1er juillet 2024), art. 115 bis (fournisseurs de services à distance non résidents, à compter du 1er janvier 2024) (LF 2024, p. 2939 / PDF 29).

**2.2 Exonérations nommées par un texte lu (seulement celles-ci)**

- LF 2024, art. 92-I-19° : « les produits pharmaceutiques » (exonération avec droit à déduction) ; art. 91-I-E-4° : « les fournitures scolaires et les produits et matières entrant dans leur composition » (sans droit à déduction) ; art. 92-I-55° : l'eau à usage domestique (TVA-7). Source : p. 2930-2931 / PDF 20-21. Statut : lu. Les listes d'articles sont largement élidées (points de suite) dans l'édition de la LF : **la liste complète est dans le CGI 2026, art. 91-92, p. 148-165 / PDF 148-165 : non relue.**
- La Cour des comptes résume : l'exonération a été étendue « aux produits de base comme les produits pharmaceutiques et les fournitures scolaires » (p. 9190 / PDF 124, arabe).
- Le PLF 2026 écrit que la réforme de la TVA « repose sur une approche progressive s'étalant sur trois ans (2024-2026), et vise à garantir la neutralité de cette taxe pour les entreprises, notamment à travers la convergence vers deux taux (10 % et 20 %) » ; et que « la généralisation de l'exonération de la TVA pour les produits de base de large consommation a été retenue comme un objectif central » (`mef-note-plf2026`, PDF 127, imprimé à relire). Ce texte est la description par le gouvernement de ce qu'il cherche (distincte du texte de loi).
- Rapport sur les dépenses fiscales : le système de référence de la TVA comprend les taux 0 %, 10 % et 20 %, et les seuils de 500 000 DH (fabricants et prestataires) et 2 000 000 DH (commerçants) (p. 5 / PDF 12). La LF 2024 a donc rendu 10 % le taux « réduit » de référence.
- Effet : la réforme de la TVA (LF 2024) a « supprimé 24 mesures supplémentaires » et entraîné « une baisse de 28,3 % des dépenses fiscales correspondantes » (p. 1 / PDF 8).

### 3. Impôt sur le revenu : lignée du barème

| N° | Énoncé | Source | Statut |
|---|---|---|---|
| IR-1 | **CGI d'origine (2007).** Art. 73-I : exonérée jusqu'à 24 000 DH ; 15 % de 24 001 à 30 000 ; 25 % de 30 001 à 45 000 ; 35 % de 45 001 à 60 000 ; 40 % de 60 001 à 120 000 ; 42 % pour le surplus | `bo-5487bis-2007`, p. 36 / PDF 36 | décodé ; chiffres plausibles, **à relire sur l'image** |
| IR-2 | **LF 2010 (loi 48-09, art. 7).** Le CGI 2026 donne en note de la ligne « 37 % pour le surplus » : « Article 7 de la loi de finances n° 48-09 pour l'année budgétaire 2010 ». Le CGI arabe 2025 donne pour la même note : « [le barème] a été modifié par le I de l'article 7 de la loi de finances pour 2009 ». **Les deux notes diffèrent (2010 contre 2009) : ne pas trancher sans lire le BO** | CGI 2026, p. 119 / PDF 118, note 417 ; CGI 2025 ar, p. 120 / PDF 119, note 1 | lu |
| IR-3 | **Barème 2010-2024 : non lu.** Le BO 5800 bis (LF 2010) n'est ni dans le corpus ni dans `depot-sources-maroc`. Aucun document local n'imprime les tranches intermédiaires 2010-2024 | — | lacune |
| IR-4 | Seules les bornes de l'ancien barème sont attestées : la Cour des comptes écrit que la LF 2025 « a relevé le plafond de la première tranche exonérée de 30 000 à 40 000 dirhams, élargi les autres tranches, et abaissé le taux marginal de 38 % à 37 % » ; la note de présentation du PLF 2026 écrit « la réduction du taux marginal d'imposition de 38 % à 37 % » | `cdc-rapport-2025-2026`, p. 9190 / PDF 124 ; `mef-note-plf2026`, PDF 99 | lu |
| IR-5 | **LF 2025 (loi 60-24, art. 8).** Barème : exonéré ≤ 40 000 ; 10 % (40 001-60 000) ; 20 % (60 001-80 000) ; 30 % (80 001-100 000) ; 34 % (100 001-180 000) ; 37 % au-delà. Texte identique dans le CGI 2026 (art. 73-I, note 416) et dans le CGI arabe 2025 | `bo-7362-2024`, p. 2982 ; CGI 2026, p. 119 / PDF 118 ; CGI 2025 ar, p. 120 / PDF 119 (« شريحة الدخل إلى غاية 40 000 درهم معفاة ») | lu |
| IR-6 | Contexte du barème 2025 : la note de présentation du PLF 2026 range la réforme de l'IR parmi les mesures du « dialogue social central : accord du 29 avril 2024 », avec « le relèvement de la première tranche du revenu annuel exonérée, le réaménagement des autres tranches en vue de les élargir et de réduire les taux d'imposition qui leur sont appliqués, la réduction du taux marginal d'imposition de 38 % à 37 % et la révision de la déduction annuelle pour charges de famille, en relevant son montant à 500 dirhams au lieu de 360 dirhams » | `mef-note-plf2026`, PDF 99 (imprimé à relire) | lu |
| IR-7 | Effet chiffré annoncé : la réforme de l'IR « a permis d'injecter 5,2 milliards de dirhams dans le pouvoir d'achat des salariés actifs et un milliard de dirhams dans le pouvoir d'achat des retraités » | `mef-note-plf2026`, PDF 142 (imprimé à relire) | lu (annonce du ministère, non vérifiée) |
| IR-8 | Barème de référence : le rapport sur les dépenses fiscales range le barème de l'art. 73-I, l'abattement pour frais professionnels plafonné à 35 000 DH, l'abattement de 40 % sur le revenu foncier brut et l'abattement forfaitaire sur pensions (70 % sur la partie ≤ 168 000 DH, 40 % sur le surplus) dans la norme, non dans les dépenses fiscales | `mef-depenses-fiscales-plf2026`, p. 4 / PDF 11 | lu |

**Proposition pour T3** (barème de l'IR en trois lignes) : 2007 (IR-1, décodé), 2010-2024 (« non lu, bornes seules : exonération jusqu'à 30 000 DH, taux marginal 38 % », IR-4), 2025 (IR-5). Ne pas écrire les tranches 2010-2024.

**Remarque sur la cohérence avec l'ébauche.** Les valeurs de la page (barème 2025, charges de famille, frais professionnels, pensions de base) sont déjà sourcées. IR-5 les confirme par le CGI 2026 et le CGI arabe 2025. Le rapport sur les dépenses fiscales ajoute la mesure « exonération des pensions de retraite et rentes viagères des régimes de base » (art. 57-27°) : coût 458 MDH en 2025 et **978 MDH en prévision 2026** (tableau 11, p. 31 / PDF 38). Elle chiffre ce que l'ébauche décrit.

### 4. Dépenses fiscales : rapport annexé au PLF 2026

Source : `mef-depenses-fiscales-plf2026` (176 p. ; copie Internet Archive du 17 octobre 2026 de finances.gov.ma/Publication/db/2026/Rapport-depenses-fiscales_Fr.pdf, selon `capture.txt` de sources-mena). Famille de chiffres : **rapport budgétaire, coût estimé « perte initiale en recette »** (méthode p. 6 / PDF 13), à ne pas mêler aux recettes de la TGR ou de la SCRT.

**4.1 Définition, méthode, périmètre**

- Une dépense fiscale est « toute disposition fiscale s'écartant du régime fiscal de référence » (p. 2 / PDF 9). Méthode de la « perte initiale en recette », « ex-post », « en présumant que cette adoption n'a aucun effet sur les comportements des contribuables » (p. 6 / PDF 13). Pour certaines mesures, « l'estimation reste donc approximative » (p. 7 / PDF 14).
- Périmètre : impôts de la DGI (IS, IR, TVA, droits d'enregistrement, taxe spéciale annuelle sur les véhicules, taxe sur les contrats d'assurances) et de l'ADII (droits d'importation, TVA à l'importation, TIC) (p. 3 / PDF 10).
- Depuis 2006 un rapport annuel est annexé au PLF ; le Maroc se classe « 28e rang sur 105 pays » à l'indice mondial de transparence des dépenses fiscales (GTETI) (p. 1 / PDF 8). Le poids dans le PIB est « autour de 2 % » (p. 1 / PDF 8). Le PIB utilisé n'est pas donné dans l'introduction : **à relire** si le chapitre cite ce ratio.
- La codification des mesures (7 positions) est décrite p. 8 / PDF 15.

**4.2 T4 : totaux et répartition par impôt (tableaux 1 et 2)**

Source : p. 9-10 / PDF 16-17. Statut : lu. Montants en MDH.

| Impôt | Mesures recensées 2024 | Évaluées 2024 | Coût 2024 | Part | Mesures recensées 2025 | Évaluées 2025 | Coût 2025 | Part | Variation |
|---|---|---|---|---|---|---|---|---|---|
| TVA | 65 | 60 | 15 017 | 47,7 % | 67 | 61 | 16 339 | 51,0 % | +8,8 % |
| IS | 52 | 42 | 2 843 | 9,0 % | 55 | 46 | 2 737 | 8,6 % | −3,7 % |
| IR | 77 | 55 | 4 888 | 15,5 % | 78 | 57 | 4 896 | 15,3 % | +0,2 % |
| Droits d'enregistrement (DE) | 41 | 39 | 848 | 2,7 % | 42 | 40 | 824 | 2,6 % | −2,8 % |
| Taxe spéciale annuelle sur les véhicules (TSAV) | 9 | 9 | 259 | 0,8 % | 9 | 9 | 274 | 0,9 % | +5,8 % |
| Taxe sur les contrats d'assurances (TCA) | 14 | 14 | 4 163 | 13,2 % | 14 | 14 | 4 371 | 13,7 % | +5,0 % |
| TIC | 7 | 7 | 1 812 | 5,8 % | 6 | 6 | 962 | 3,0 % | −46,9 % |
| Droits d'importation (DI) | 3 | 3 | 1 663 | 5,3 % | 3 | 3 | 1 613 | 5,0 % | −3,1 % |
| **Total** | **268** | **229** | **31 493** | | **274** | **236** | **32 015** | | **+1,7 %** |

- Le texte du rapport : 274 mesures recensées en 2025 contre 268 en 2024 ; 236 évaluées en 2025, soit 86 % ; hausse de 522 MDH (de 31 493 à 32 015) due à la TVA (+1 322 MDH) ; baisse de 850 MDH pour les TIC (p. 10 / PDF 17).
- Vérification : la somme des montants 2025 des 8 lignes est 16 339 + 2 737 + 4 896 + 824 + 274 + 4 371 + 962 + 1 613 = 32 016, contre 32 015 publié (arrondis). Celle de 2024 : 15 017 + 2 843 + 4 888 + 848 + 259 + 4 163 + 1 812 + 1 663 = 31 493. Conforme.
- Tableau 1 (p. 9 / PDF 16) : 86 % des mesures sont antérieures à la LF 2020 (237 sur 274 en 2025, 29 083 MDH soit 91 % du coût). Mesures de la LF 2024 : 3 mesures, 388 MDH en 2024, 1 912 MDH en 2025. Mesures de la LF 2025 : 8, 458 MDH.
- Tableau 3 (p. 11 / PDF 18) : exonérations totales 200 mesures, 23 395 MDH (73,1 % du coût 2025) ; réductions 19, 5 836 MDH (18,2 %) ; facilités de trésorerie 6, 1 548 ; déductions 18, 802 ; taxations forfaitaires 9, 179 ; exonérations temporaires ou partielles 17, 164 ; abattements 4, 90.
- Tableau 7 (p. 16 / PDF 23), par vocation 2025 : sociale 16 794 MDH (52,5 %), économique 14 802 MDH (46,2 %), culturelle 418 MDH (1,3 %).
- Tableau 6 (p. 14-15 / PDF 21-22), par objectif 2025 : mobiliser l'épargne intérieure 6 179 MDH (19,3 %) ; soutenir le pouvoir d'achat 5 963 (18,6 %) ; faciliter l'accès au logement 5 265 (16,4 %).
- Tableau 4 (p. 12 / PDF 19), par secteur 2025 : sécurité et prévoyance sociale 7 467 MDH (23,3 %) ; activités immobilières 5 525 (17,3 %) ; électricité et gaz 5 257 (16,4 %).
- Tableau 5 (p. 13 / PDF 20), par bénéficiaire 2025 : ménages 14 873 MDH (46,5 %), dont salariés 4 520 ; entreprises 14 356 (44,8 %).

**4.3 T5 : mesures de tête par impôt (tableaux 9 à 13)**

Les tableaux sont classés par coût 2025 décroissant (vérifié sur les premières lignes). « Coût 2024 actualisé / Coût 2025 / Prévision 2026 ». Statut : lu.

*TVA, tableau 9 (p. 18 / PDF 25)* :

| Mesure | Référence CGI | 2024 | 2025 | 2026 (prév.) |
|---|---|---|---|---|
| Taux réduit de 10 % avec droit à déduction sur les huiles de pétrole ou de schistes, brutes ou raffinées | art. 99 (B-1°) ; art. 121 (1°) | 5 873 | 5 257 | 5 571 |
| Exonération des cessions de logements sociaux (50 à 80 m², prix ≤ 250 000 DH HT) | art. 92 (I-28°) | 2 511 | 2 416 | 2 560 |
| Exonération des prestations des entreprises d'assurances relevant de la taxe sur les contrats d'assurances (et Takaful) | art. 91 (I-D-3°) | 1 886 | 1 964 | 2 081 |
| Exonération des biens d'équipement acquis par la Fondation Mohammed VI des sciences et de la santé | art. 92 (I-17-c°) ; art. 123 (31°-c) | 388 | 1 905 | 2 018 |
| Matériels à usage exclusivement agricole (facilité de trésorerie) | art. 92 (I-5°) ; art. 123 (15°) | 611 | 708 | 750 |
| Sucre brut (betterave, canne) | art. 91 (I-A-3°) ; art. 123 (1°) | 826 | 641 | 679 |

*IS, tableau 10 (p. 25 / PDF 32)* : OPCVM (art. 6-I-A-16°) 1 255 / 1 272 / 1 357 ; promoteurs de 500 logements sociaux (art. 247-XVI-A°) 368 / 422 / 450 ; exploitations agricoles à chiffre d'affaires < 5 M DH (art. 6-I-A-29°) 243 / 258 / 275 ; amortissement dégressif (art. 10-III-C-1°) 176 / 187 / 199 ; OPCI (art. 6-I-A-31°) 108 / 140 / 149 ; sociétés Casablanca Finance City (art. 6-II-B-6°) 50 / 91 / 98.

*IR, tableau 11 (p. 31 / PDF 38)* : cession de l'habitation principale (art. 63-II-B) 547 / 627 / 669 ; assurance-vie ≥ 8 ans (art. 57-10°) 520 / 552 / 588 ; intérêts reçus par les non-résidents sur prêts à l'État (art. 45) 450 / 477 / 508 ; donations familiales d'immeubles (art. 63-III) 464 / 476 / 508 ; **pensions de retraite des régimes de base (art. 57-27°) — / 458 / 978** ; intérêts de prêts au logement (art. 28-II) 410 / 428 / 456.

*TIC, tableau 13 (p. 46 / PDF 53)* : carburants des bateaux de pêche marocains (D. 2-85-890) 1 120 / 961 / 1 025 ; combustibles de l'ONEE (fuel lourd, houille, coke) 691 / « supprimée » / — ; total 1 812 / 962 / 1 026.

**4.4 T6 : mesures supprimées par année (tableau 8, p. 17 / PDF 24)**

Total 207 mesures, 37 049 MDH, de 2006 à 2025. Années récentes : 2021 : 15 mesures, 2 846 MDH ; 2022 : 4, 2 059 ; 2023 : 28, 3 919 ; 2024 : 27, 6 686 ; 2025 : 2, 1 637. Statut : lu. Le rapport ne dit pas ici si ces montants sont ceux de l'année de suppression ou un coût résiduel : **à relire la définition** avant de les comparer aux 14 et 24 mesures citées pour l'IS et la TVA (p. 1 / PDF 8).

**4.5 Références de normes fiscales (système de référence), utiles pour la section IS-TVA**

- IS (p. 3 / PDF 10) : 20 % sous 100 M DH ; 35 % à partir de 100 M DH ; 40 % pour le secteur financier ; 8 % de l'impôt forfaitaire des marchés ; 10 % de retenue sur produits bruts des non-résidents et sur dividendes ; 20 % sur produits de placement à revenu fixe.
- TVA (p. 5 / PDF 12) : 0 %, 10 % et 20 %.
- Taxe sur les contrats d'assurances (TCA) : taux de référence de 14 % ; droits d'importation : 2,5 % (p. 5 / PDF 12).

### 5. Taxes intérieures de consommation (TIC)

| N° | Énoncé | Source | Statut |
|---|---|---|---|
| TIC-1 | Les TIC n'ont **pas** leur texte dans le CGI. Leur base est le dahir portant loi n° 1-77-340 du 25 chaoual 1397 (9 octobre 1977) « déterminant les quotités applicables aux marchandises et ouvrages soumis à taxes intérieures de consommation » ; la LF 2023, art. 5, en modifie les art. 1, 9 et 10 à compter du 1er janvier 2023 | `bo-7154bis-2022`, p. 2148-2149 / PDF 22-23 | lu |
| TIC-2 | La LF 2023 ajoute un tableau L (taxe sur les produits contenant du sucre : biscuits, confiserie, chocolat, produits laitiers, confitures, boissons) et un tableau H (liquides de cigarettes électroniques, 675 DH/kg pour le muassel sans tabac). **Les tableaux imprimés sont partiellement élidés** (points de suite) : les quotités complètes ne sont pas dans l'édition lue | idem | lu ; barème complet **non lu** |
| TIC-3 | Le rapport sur les dépenses fiscales ne couvre que les exonérations « limitées aux seuls produits énergétiques » (p. 5 / PDF 12) | `mef-depenses-fiscales-plf2026`, p. 5 / PDF 12 | lu |
| TIC-4 | Recettes (famille « prévision » : projet de loi de finances 2026, à ne pas confondre avec les réalisations TGR/SCRT) : TIC sur les produits énergétiques 23 159 063 000 DH contre 19 560 027 000 en 2025 ; TIC sur les tabacs manufacturés 17 717 100 000 contre 13 700 020 000 | `mef-note-plf2026`, PDF 30 (imprimé à relire) | lu |

**Report** : barème complet des TIC (tableaux A à L du dahir 1-77-340 consolidé) à relever sur le texte consolidé de l'ADII ou sur le BO de la LF où il est imprimé en entier. **Ne pas écrire de quotité** dans le chapitre d'ici là.

### 6. Rendement (renvoi, famille « prévision »)

Les ordres de grandeur du PLF 2026 (note de présentation, PDF 30 ; **projet, non réalisation**) : IS 95 614 035 000 DH contre 74 156 857 000 en 2025 (+28,93 %) ; IR 64 665 046 000 contre 61 010 686 000 (+5,99 %) ; TVA à l'intérieur (DGI) 51 347 857 000 contre 44 870 682 000 (+14,44 %) ; TVA collectée par l'ADII 71 048 230 000 contre 64 066 372 000 (+10,90 %). Ce sont des prévisions de recettes ; ne pas les juxtaposer aux séries TGR (brut) ou SCRT (net) déjà dans la page. Le tableau brut de la TGR du registre (déc. 2025 : IS 94 791 et IR 65 848 MDH en réalisation provisoire, selon `registre.yml`) en est la contrepartie réalisée : voir le tableau « Recettes brutes » de la page.

## (c) Références candidates

Clés déjà présentes dans `site/fr/references.json` : `bo-7154bis-2022`, `bo-7362-2024`, `bo-7465bis-2025`, `cdc-rapport-2025-2026`. Les entrées suivantes sont **nouvelles**.

```json
[
  {
    "id": "bo-7259bis-2023",
    "type": "legislation",
    "title": "Loi de finances n° 55-23 pour l'année budgétaire 2024, promulguée par le dahir n° 1-23-91 du 30 joumada I 1445 (14 décembre 2023)",
    "container-title": "Bulletin officiel (édition de traduction officielle)",
    "issued": {"date-parts": [[2023, 12, 25]]},
    "number": "7259 bis",
    "URL": "https://www.sgg.gov.ma/BO/FR/2873/2023/BO_7259-bis_fr.pdf",
    "note": "BO n° 7259 bis du 25 décembre 2023. Art. 6 (code général des impôts). Copie : corpus sources-mena, sgg-bo-7259bis-lf2024-fr.pdf (IA du 2 décembre 2024, finances.gov.ma/Publication/db/2023/BO_7259-bis_fr.pdf).",
    "title-short": "LF 2024 (BO 7259 bis)"
  },
  {
    "id": "dgi-cgi-2026",
    "type": "legislation",
    "title": "Code général des impôts, édition 2026 (texte consolidé avec notes de modification)",
    "author": [{"literal": "Direction générale des impôts"}],
    "issued": {"date-parts": [[2026]]},
    "URL": "https://www.tax.gov.ma/",
    "note": "Copie : corpus sources-mena, dgi-cgi-2026-fr.pdf (775 p., copie Internet Archive du 23 octobre 2026 de tax.gov.ma/wps/wcm/connect/08712531-…/CGI+2026+FR.pdf). Pages imprimées = pages PDF + 1.",
    "title-short": "CGI 2026"
  },
  {
    "id": "dgi-cgi-2025-ar",
    "type": "legislation",
    "title": "المدونة العامة للضرائب، نسخة 2025",
    "author": [{"literal": "المديرية العامة للضرائب"}],
    "issued": {"date-parts": [[2025]]},
    "language": "ar",
    "URL": "https://www.tax.gov.ma/",
    "note": "Copie : corpus sources-mena, dgi-cgi-2025-ar.pdf (768 p., IA du 5 septembre 2025, CGI+2025+AR.pdf). Le texte extrait perd les hamza : relire les termes sur l'image.",
    "title-short": "CGI 2025 (ar)"
  },
  {
    "id": "bo-5487bis-2007",
    "type": "legislation",
    "title": "Code général des impôts, institué par l'article 5 de la loi de finances n° 43-06 pour l'année budgétaire 2007, promulguée par le dahir n° 1-06-232 du 10 hija 1427 (31 décembre 2006)",
    "container-title": "Bulletin officiel",
    "issued": {"date-parts": [[2007, 1, 1]]},
    "number": "5487 bis",
    "URL": "https://web.archive.org/web/20070325115529id_/http://www.sgg.gov.ma:80/BO/bulletin/FR/2007/BO_5487-bis_FR.pdf",
    "note": "BO n° 5487 bis du 11 hija 1427 (1er janvier 2007). Copie : depot-sources-maroc, BO_5487-bis_fr.pdf (police encodée, décalage de 29 ; chiffres à relire sur l'image). Art. 19 (p. 19), 73-I (p. 36), 98-99 (p. 49-50), 144 (p. 69-70).",
    "title-short": "CGI 2007 (BO 5487 bis)"
  },
  {
    "id": "mef-depenses-fiscales-plf2026",
    "type": "report",
    "title": "Rapport sur les dépenses fiscales, projet de loi de finances pour l'année 2026",
    "author": [{"literal": "Ministère de l'Économie et des Finances"}],
    "issued": {"date-parts": [[2025, 10]]},
    "URL": "https://web.archive.org/web/20261017215710id_/https://www.finances.gov.ma/Publication/db/2026/Rapport-depenses-fiscales_Fr.pdf",
    "note": "Copie : corpus sources-mena, mef-depenses-fiscales-plf2026-fr.pdf (176 p.). Pages imprimées = pages PDF − 7. Date d'émission à vérifier (le PLF est déposé en octobre 2025).",
    "title-short": "Dépenses fiscales PLF 2026"
  },
  {
    "id": "mef-note-plf2026",
    "type": "report",
    "title": "Note de présentation du projet de loi de finances pour l'année 2026",
    "author": [{"literal": "Ministère de l'Économie et des Finances"}],
    "issued": {"date-parts": [[2025, 10]]},
    "URL": "https://web.archive.org/web/20261019103000id_/https://www.finances.gov.ma/Publication/db/2026/note-presentation_Fr.pdf",
    "note": "Copie : corpus sources-mena, plf2026-note-presentation-fr.pdf. Clé du registre sources-mena ; absente de references.json. Pas de numéro imprimé relevé : citer la page PDF.",
    "title-short": "Note PLF 2026"
  },
  {
    "id": "bo-7010-2021",
    "type": "legislation",
    "title": "Loi-cadre n° 69-19 portant réforme fiscale, promulguée par le dahir n° 1-21-86 du 15 hija 1442 (26 juillet 2021)",
    "container-title": "Bulletin officiel (édition de traduction officielle)",
    "issued": {"date-parts": [[2021, 8, 5]]},
    "number": "7010",
    "URL": "https://archive.gazettes.africa/archive/ma/2021/ma-bulletin-officiel-dated-2021-08-05-no-7010.pdf",
    "note": "CANDIDATE NON LUE : référence trouvée par recherche web (hébergeur secondaire gazettes.africa ; numéro et date du BO à confirmer sur sgg.gov.ma). Texte non téléchargé.",
    "title-short": "Loi-cadre 69-19"
  }
]
```

## (d) Notions pour le glossaire

Le terme arabe n'est donné que s'il est lu dans `dgi-cgi-2025-ar.pdf` ; le texte extrait perd les hamza (« األدنى » pour « الأدنى »), les formes ci-dessous sont **normalisées** et à confirmer sur l'image.

| Terme (fr) | Arabe, avec article | Source canonique pressentie |
|---|---|---|
| impôt sur les sociétés (IS) | الضريبة على الشركات : intitulé du titre I, 109 occurrences ; art. 19 « سعر الضريبة » (taux d'imposition), PDF 48 | CGI, art. 1 et 19 |
| impôt sur le revenu (IR) | الضريبة على الدخل : 129 occurrences ; art. 73 « سعر الضريبة » ; art. 73-I « جدول حساب الضريبة » (barème de calcul), PDF 119 | CGI, art. 73 |
| taxe sur la valeur ajoutée (TVA) | الضريبة على القيمة المضافة : 249 occurrences ; art. 99 « السعر العادي للضريبة » (taux normal de la taxe), PDF 183 | CGI, art. 99 |
| cotisation minimale | الحد الأدنى للضريبة : art. 144, PDF 272 | CGI, art. 144 |
| barème de calcul de l'impôt | جدول حساب الضريبة : art. 73-I (le mot « الجدول التصاعدي », employé par la Cour des comptes, **n'apparaît pas** dans le CGI) | CGI, art. 73-I ; Cour des comptes, p. 9190 |
| taux spécifiques | أسعار خاصة : art. 73-II | CGI, art. 73-II |
| charges de famille | الأعباء العائلية (10 occurrences ; article à relever) | CGI, art. 74 (à confirmer) |
| exonération | الإعفاء (310 occurrences) | CGI, art. 6, 91, 92 |
| taux réduit (de TVA), taux transitoire | « (à titre transitoire) » : à relever sur l'art. 247-XXXXI arabe | CGI, art. 247 |
| dépense fiscale | **aucun terme arabe lu** : « النفقات الجبائية » n'est pas dans le CGI ; à chercher dans le rapport arabe de la Cour des comptes ou dans une édition arabe du rapport sur les dépenses fiscales (non captée) | rapport sur les dépenses fiscales |
| taxes intérieures de consommation (TIC) | **non lu** (« الرسوم الداخلية على الاستهلاك » absent du CGI : le dahir 1-77-340 n'y est pas) | dahir portant loi n° 1-77-340 |
| convergence (des taux) | **non lu** dans un texte de loi ; la Cour des comptes écrit « حصر … في سعرين » (limiter à deux taux) | Cour des comptes, p. 9190 |
| loi-cadre sur la réforme fiscale | non lu | loi-cadre n° 69-19 |

Notions FR proposées pour le glossaire du volume, avec la source canonique : *impôt sur les sociétés*, *taux normal*, *convergence des taux* (LF 2023 art. 247-XXXVII ; LF 2024 art. 247-XXXXI), *exercice ouvert à compter du*, *cotisation minimale* (art. 144), *retenue à la source*, *taux réduit*, *droit à déduction*, *exonération avec / sans droit à déduction* (art. 91 et 92), *dépense fiscale* (rapport PLF 2026, p. 2), *système fiscal de référence*, *taxes intérieures de consommation* (dahir 1-77-340), *loi-cadre* (69-19).

## (e) Lacunes et reports (à verser au backlog durable)

1. **Barème de l'IR 2010-2024.** Le BO 5800 bis (LF 2010, loi 48-09, art. 7) n'est pas dans le corpus ni dans `depot-sources-maroc`. Aucune source locale n'imprime les tranches 2010-2024. Les bornes sont citées de seconde main (30 000 DH ; 38 %).
   - **Pistes** : (a) BO 5800 bis en ligne (sgg.gov.ma, motif `BO/FR/…/BO_5800-bis_Fr.pdf`, ou Wayback `web.archive.org/web/…id_/…`) ; (b) CGI 2024 ou 2023 sur tax.gov.ma (barème 2010-2024 reproduit à l'art. 73-I) ; (c) LF 2008 et 2009 pour les étapes 2007-2009.
   - **Discordance à lever** : note 417 du CGI 2026 (LF 2010) contre note 1 du CGI arabe 2025 (LF 2009).
2. **CGI d'origine (BO 5487 bis)** : lu par décodage ; les chiffres cités (barème, 35 % / 39,6 %, taux de TVA, 0,50 % / 0,25 % / 6 %) sont **à relire sur l'image** avant publication. Le décodage (caractère + 29, accent « é » rendu par `p`) est une technique à consigner dans le guide de recherche. Elle peut servir à d'autres BO de 2007 à police encodée du dépôt.
3. **Étapes IS et TVA entre 2007 et 2022** : la LF 2008 (38-07) et les LF 2013, 2016, 2018, 2019, 2020, 2022 sont citées en notes du CGI 2026 (art. 19, 99, 144) mais pas lues. Le texte de l'art. 19 « avant 2023 » (barème 10 / 20 / 31 / 37 %) n'est connu que par les mentions du régime transitoire.
4. **LF 2026 (BO 7465 bis)** : les articles IS (microfinance, 40 %), TVA (pâtes alimentaires, art. 91-I-A-1°) et retenue à la source de 5 % (art. 247-XXXXVI) sont lus dans le CGI 2026 par les notes, **pas dans le BO**. À relire dans `sgg-bo-7465bis-lf2026-fr.pdf`.
5. **Loi-cadre n° 69-19** (dahir 1-21-86 du 26 juillet 2021) : texte non lu. Une recherche web a donné BO 7010 du 5 août 2021 (hébergeur secondaire) ; le téléchargement a échoué (la réponse n'était pas un PDF). Les exposés des motifs des LF 2023 et 2024 (notes de présentation des PLF 2023 et 2024) ne sont pas dans le corpus : le « contexte avec les mots de l'époque » n'est donc couvert que par la note du PLF 2026 (rétrospective), la Cour des comptes (2026) et le rapport sur les dépenses fiscales. **À capturer** : notes de présentation des PLF 2023 et 2024 (finances.gov.ma/Publication/db/2023/ et /2024/), LF 2023 et LF 2024 exposés.
6. **Liste complète des exonérations de TVA** (art. 91 à 94 du CGI 2026, PDF 148-165) : non relue. Seules celles que la LF 2024 imprime sont citées.
7. **TIC** : barème complet absent (tableaux partiellement élidés dans la LF 2023). Pas de quotités dans le chapitre.
8. **Valeurs 2026 de TVA (taux de 10 % de l'eau, ligne A de T2)** : le taux de 7 % du 31 décembre 2023 pour l'eau est celui du CGI 2007 et de la Cour des comptes, non d'un texte de 2023. Confirmer sur le CGI 2023.
9. **Cotisation minimale** : écart entre « réduction progressive 2023-2026 » (note PLF 2026) et le texte (0,25 % d'emblée pour 2023). À trancher sur le BO.
10. **Rapport sur les dépenses fiscales** : date d'émission exacte, URL d'origine, PIB de référence du ratio « autour de 2 % », et définition des montants du tableau 8 (supprimées) à relire. Les montants 2026 sont des prévisions.
11. **Traduction de la Cour des comptes** (texte arabe, p. 9190 / PDF 124) : les passages cités sont ma traduction ; à valider avec le terminologue.
12. **Exclusion** : loi de finances 2027 et PLF 2027 ne sont pas utilisés. Le rapport de la Cour des comptes (BO 7567 bis, déc. 2026) parle du PLF 2027 aux mêmes pages ; seuls les passages sur les LF 2023 à 2026 sont repris.

## (f) Recherches infructueuses : fiches rejouables proposées

Aucune fiche existante n'a été trouvée sur ces sujets (le dépôt ne tient pas d'outil de fiches pour ce volume). Passe du 2026-12-15. Couverture : corpus sources-mena et `depot-sources-maroc` tels qu'au 2026-12-15 ; BO jusqu'au 7567 bis (8 décembre 2026) pour la Cour des comptes.

| Id proposé | Objet | Où | Requêtes lancées | Couverture |
|---|---|---|---|---|
| `ma-ir-bareme-2010-2024` | Barème de l'art. 73-I du CGI de la LF 2010 à la LF 2024 | corpus, dépôt, CGI 2026 fr et 2025 ar, LF 2025 | `grep` de « 38 % », « 38% », « 30 000 » dans les LF 2025 et 2026, la note PLF 2026, les CGI ; pdftotext du dépôt (LF 2014, 2019, 2021 et CGI 2007) | LF 2010 (BO 5800 bis) absente ; scans des LF 2014 et 2019 non océrisés (le barème n'y est pas modifié selon les notes du CGI) |
| `ma-loi-cadre-69-19` | Texte de la loi-cadre portant réforme fiscale | web | recherche « loi-cadre n° 69-19 portant réforme fiscale dahir 1-21-86 Bulletin officiel 2021 » ; téléchargement de droit-afrique.com (échec) et de gazettes.africa (réponse non PDF) | non lue |
| `ma-lf-2008-2022-is-tva` | Étapes de l'IS (39,6 → 37 %) et de la TVA entre 2007 et 2022 | corpus, dépôt | lecture des notes de bas de page du CGI 2026 (art. 19, 98-99, 144) | LF citées, non lues |
| `ma-tic-bareme` | Quotités des TIC (dahir 1-77-340 consolidé) | LF 2023 | lecture de l'art. 5 de la LF 2023 | tableaux élidés |

**Techniques nouvelles à consigner dans le guide de recherche.**
- Le CGI consolidé (tax.gov.ma) donne, en note de bas de page, l'article et la LF de chaque modification : bon outil pour dater une lignée (« Article 6 de la loi de finances n° 55-23 pour 2024 »).
- Le texte des LF au BO est lisible en `pdftotext -layout`, mais les articles du CGI y sont largement élidés (« …………… (la suite sans modification) ») : un texte avant/après complet exige le CGI consolidé de l'année concernée.
- Décoder un BO à police encodée : caractère + 29 sur la couche texte (BO 5487 bis).
- Le rapport sur les dépenses fiscales classe ses mesures par coût décroissant : les premières lignes donnent les « mesures principales ».
