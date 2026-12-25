# MOD-19 — incidence CEQ Maroc sur l'ENCDM 2014 : proposition de plan (26/12/2026)

Proposition de la session morocco à la session roadmap ; aucun calcul engagé. Bases : note roadmap
`docs/notes/hcp-maroc-microsimulation.md` (25/12), `openfisca-morocco/docs/encdm-prototype.md` (#146 : démographie et
consommation se raccordent, aucun revenu), cœur `openfisca-ceq` ≥ 2.0 (`add_ceq_framework`), précédents `ceq-tunisie`
et `openfisca-ceq-afrique-ouest`.

## Point de vigilance sur le périmètre (à corriger dans la fiche MOD-19)

La fiche liste en (3) « Tayssir, AMO Tadamon, aide sociale directe ». **En 2014, seuls Tayssir et le RAMED existent** ;
AMO Tadamon (2022-2023) et l'aide sociale directe (fin 2023) n'ont pas d'objet sur l'année de l'enquête. Proposition :
année de base 2014 avec Tayssir, RAMED (en nature, revenu final) et compensation ; AMO Tadamon et ASD seulement dans un
scénario vieilli 2024 (lot 7), comme la réforme du butane.

## Architecture (décision à prendre)

| Option | Avantages | Inconvénients |
|---|---|---|
| A. Dépôt `ceq-maroc` (comme `ceq-tunisie`) : dépend d'`openfisca-morocco` et d'`openfisca-ceq` | sépare législation et enquête ; motif déjà éprouvé ; microdonnées hors paquet législatif (#151) | un dépôt de plus à tenir |
| B. Module dans `openfisca-morocco` | un seul dépôt | mêle barèmes et chaîne d'enquête ; CI du modèle alourdie ; accord de redistribution HCP en suspens |
| C. Pays de plus dans `openfisca-ceq-afrique-ouest` | outillage commun | hors région ; nommage trompeur |

**Recommandation : A.** Ce qui la ferait changer : décision de regrouper toutes les études CEQ dans un seul dépôt
multi-pays (alors C renommé).

Entrées construites : parquet hors dépôt, sous un dossier de `~/data` à déclarer dans `MANIFEST.yml` (écriture dans
`~/data` = accord de Mahdi). Microdonnées HCP en lecture seule.

## Lots (un livrable vérifiable chacun ; agents du socle entre parenthèses)

0. **Entrées** (constructeur-enquete) : lecture des `.sav` (pyreadstat, SHA-256 de #146), ménages et individus, poids.
   Critères : population pondérée et nombre de ménages comparés au RGPH 2014 (source à ouvrir, pas de mémoire) ;
   dépense annuelle moyenne par ménage et par personne comparée à la publication HCP de l'ENCDM 2014 ; écriture complète
   ou rien.
1. **Table des 303 postes NABS** → taux de TVA du CGI 2014 (référence `dgi-cgi-2014` du dépôt repères), drapeaux TIC et
   compensation (butane, sucre, farine subventionnée). Repart de la correspondance de #146. Postes mixtes et taux
   effectifs notés poste par poste (juriste pour les taux ; documentaliste pour les articles).
2. **Impôts indirects et subventions** : TVA payée par le ménage (hypothèse d'achats informels explicite, par décile ou
   par milieu), TIC tabac et carburants en valeur, subvention de compensation par unité (prix 2014 et charge de la
   Caisse : rapports compensation du MEF). Calage : recettes de TVA intérieure 2014 (TOFE / SCRT) et charge de
   compensation 2014. Premier résultat publiable : incidence TVA + compensation par décile de consommation.
3. **Revenus de marché reconstruits** (méthode CEQ, décision de l'auteur) : revenu disponible ≈ consommation par tête ;
   imputation du statut formel (emploi salarié, secteur) et de l'affiliation CNSS/CMR ; cotisations et IR 2014
   d'`openfisca-morocco` par inversion net → brut ; calage sur recettes IR salaires et cotisations 2014.
4. **Transferts directs 2014** : Tayssir (règles 2014 à documenter, éligibilité par commune et enfant scolarisé),
   autres transferts monétaires existants en 2014 à inventorier (juriste) ; calage sur les dépenses des programmes.
5. **En nature** (optionnel, revenu final) : RAMED, éducation publique par niveau, au coût unitaire budgétaire.
6. **Sorties CEQ** : revenus de marché, disponible, consommable, final par décile ; Gini, pauvreté (seuils HCP 2014),
   Kakwani, Reynolds-Smolensky ; tableaux au format CEQ. Vérification croisée possible avec une étude CEQ Maroc publiée
   si elle existe (verificateur-oracle ; à rechercher, non vérifié).
7. **Scénario 2024** (séparé) : vieillissement (IPC par division, parts ENNVM 2022-23 publiées, population), réforme du
   butane, ASD et AMO Tadamon à éligibilité imputée.

Ordre : 0 → 1 → 2 (premier livrable) → 3 → 4 → 6 ; 5 et 7 ensuite. Taille : lots 0-2 ≈ M, lots 3-6 ≈ L.

## Contraintes

ENCDM léger (16 000 ménages) : calcul sans risque mémoire, mais toujours sous `systemd-run … MemoryMax=14G`. Le volume
repères documente la loi, pas le modèle : les résultats d'incidence relèvent de `place: lab_donnees`, pas des chapitres.

## Décisions attendues (Mahdi)

1. Architecture A / B / C (recommandation A).
2. Dossier `~/data` des entrées construites et déclaration au manifeste.
3. Périmètre 2014 corrigé (Tayssir, RAMED ; ASD et AMO Tadamon au scénario 2024).
4. Demande au HCP (module revenus 2014, accord de redistribution #151) : envoi à un tiers.

## Lacunes

Population RGPH 2014 et dépense moyenne ENCDM publiées non vérifiées ; règles Tayssir 2014 non lues ; existence d'une
étude CEQ Maroc publiée non vérifiée ; tabulations ENNVM 2022-23 non lues.
