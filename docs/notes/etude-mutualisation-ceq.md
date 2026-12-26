# MOD-19 : ce qu'on peut mutualiser entre ceq-tunisie, openfisca-ceq, openfisca-ceq-afrique-ouest et openfisca-morocco

*Étude en lecture seule (sous-agent, relue et corrigée par la session morocco), 26/12/2026. État des dépôts : ceq-tunisie `cf5bb16`, openfisca-ceq `d792f30` (v3.0.0), openfisca-ceq-afrique-ouest `657cd1e`, openfisca-morocco `3c3e436` (v0.23.1).*

## Compatibilité entre openfisca-ceq et openfisca-morocco

- **openfisca-core.** Rien ne bloque. Le cœur accepte `>=44,<47` et son verrou est en 46.1.1 ; openfisca-morocco demande `>=46.1,<47`. openfisca-policy 7.1.1 demande `<47` (vu dans les métadonnées installées de ceq-tunisie). En revanche, **openfisca-ceq-afrique-ouest est bloqué sous 45** (`pyproject.toml`, `OpenFisca-Core >=44,<45`). Le Maroc ne peut donc pas entrer dans ce dépôt sans le monter de version.
- **Python.** Les quatre dépôts demandent `>=3.11`. La CI de ceq-tunisie tourne en 3.13.
- **Entités.** `add_ceq_framework` (`openfisca_ceq/tools/tax_benefit_system_ceq_completion.py:45`, lignes 69-71) n'exige que deux clés, `person` et `household`. openfisca-morocco les a (`entities.py:12`, `:91`), plus `company`. Les rôles diffèrent (`adult`/`child` au Maroc, `personne_de_reference`… dans le cœur), mais les variables du cœur n'utilisent que `household.members` et `household.sum`.
- **Noms de variables.** Aucune collision entre les 72 variables du cœur et les 321 du Maroc (comparaison des noms de classes par grep).
- **Périodes.** `salaire_brut` et les cotisations marocaines sont mensuels (`cotisations_sociales.py:30`). Les concepts CEQ sont annuels. Il faudra une agrégation à l'année dans l'étude.

## 1. TVA et taxes indirectes par poste

**Ce qui existe**
- Générateur du cœur : `openfisca_ceq/tools/indirect_taxation/variables_generator.py`.
  - `generate_postes_variables` (l.13) crée une variable par poste.
  - `generate_fiscal_base_variables` (l.415) agrège les dépenses par taux.
  - `generate_ad_valorem_tax_variables` (l.529) calcule la taxe par taux.
- Table produits → taux : `consumption_items_nomenclature.py:153` (`build_tax_rate_by_code_coicop`). Elle lit `Produits_{CODE}.xlsx`.
- Branchement : `tax_benefit_system_indirect_taxation_completion.py:26`. Utilisé par `openfisca_ceq_afrique_ouest/survey_scenario.py:516` et `app.py:147-183`.
- ceq-tunisie a sa propre chaîne, sans ce générateur : `survey_scenario/indirect_inputs_2021.py` (1 441 lignes : `taux_legaux_par_produit` l.459, rémanence l.596, part forfaitaire l.345).
- Côté Maroc : `parameters/tva/taux.yaml` (clés `normal`, `reduit_10`, `reduit_14`, `reduit_7`), `accises/tic.yaml`, `accises/compensation.yaml`. Les catalogues sourcés des articles du CGI (`openfisca_morocco/tva/article91_92.py`, `article99.py`, `article100.py`, `data/tva_*.json`) servent de base au juriste pour la table NABS → taux. Les variables TVA du modèle portent sur l'entreprise (`variables/tva.py`), pas sur la consommation du ménage.

**Degré de généricité : moyen.** Trois points restent propres aux pays d'origine dans le cœur :
1. Le chemin des paramètres est figé : `parameters(...).prelevements_obligatoires.impots_indirects.tva[taux]` (l.506, 520, 236, 302, 357).
2. La table `indirect_tax_by_country` (senegal/mali/cote_d_ivoire, `..._completion.py:19`) est écrite en dur.
3. Le module lit `raw_data.ini` section `[ceq]` **dès l'import** (`consumption_items_nomenclature.py:23-28`) : sans cette configuration, l'import échoue.

À noter aussi : `GLOBAL_YEAR_START=1994` et `GLOBAL_YEAR_STOP=2019`, ce qui suffit pour 2014 mais pas pour le scénario 2024.

**Pour le Maroc**
- Soit une couche d'alias de paramètres dans l'étude, soit (mieux) une PR au cœur qui rende paramétrables le chemin, la liste des taxes et la table (DataFrame passé directement plutôt qu'un xlsx lu via la config).
- La table des postes NABS, la TIC et la compensation (taxes et subventions spécifiques, pas ad valorem) restent à écrire côté Maroc. Seul `generate_tariff_variables` (l.579) s'en approche.

## 2. Calage

- **Pondérations** : `ceq_tunisie/calibration/calage.py:144` (`calibrer_poids`) appelle `openfisca_policy.calmar` (méthode logit bornée, marges âge × sexe, garde-fous sur les valeurs manquantes). Marges déclaratives dans `calibration/marges.py`, références dans `references_2021.py`. Le mécanisme est générique ; les marges sont propres au pays.
- **Montants** : `openfisca_ceq_afrique_ouest/survey_scenario.py:143-270`.
  - `inflate_to_match_gross_valued_added_and_consumption` : liste de revenus en dur.
  - `inflate_variables_sum_to_target` et `reach_target` : génériques, mais ce sont des méthodes de `CEQSurveyScenario`.
- **Recettes** : `data/tax_targets.py` (lecture de cibles par pays).
- **Pour le Maroc** : sortir `inflate_variables_sum_to_target` et `reach_target` en fonctions du cœur (ou d'openfisca-policy), et calquer `calage.py` de Tunisie. Pour le lot 0, calmar n'est pas indispensable : les poids HCP reproduisent déjà les agrégats publiés (`docs/encdm-prototype.md`, section Weights).

## 3. Revenus reconstruits depuis la consommation

- **Le précédent exact est tunisien.** Dans le do-file `CEQ_TUN21_March2025/2.DoFiles/01_MI2021.do:519-541`, `yn_hh = yd_hh − dtr_totl_hh`, puis répartition entre apporteurs (salariés, retraités). En Python :
  - variable `yn_hh_cible` (`tax_benefit_system/ceq_tunisia/variables/ceq/menage/revenu_ceq.py:57`) ;
  - `yn_pe_cible` et indicateurs d'inversion (`.../individu/inversion_revenus.py:207-286`) ;
  - moteur `mi2021_inversion.py` (1 207 lignes : `prepare_mi2021_inversion_inputs` l.690, `apply_mi2021_inversion` l.741) ;
  - `passage_net_brut.py:22` (`net_vers_brut_banque`).
- **Degré de généricité : faible.** Le code est lié aux barèmes tunisiens (IRPP, contribution sociale de solidarité, régimes CNSS et CNRPS) et à la réplication fidèle de la Banque mondiale.
- **Réutilisable** : le schéma « consommation − transferts → net par apporteur → brut ». Pour l'inversion elle-même, deux voies :
  - `MarginalRateTaxScale.inverse()` d'openfisca-core (présent dans `openfisca_core/taxscales/marginal_rate_tax_scale.py`) ;
  - une inversion numérique (bissection sur `calculate`) appliquée à openfisca-morocco, plus robuste face aux plafonds CNSS et aux frais professionnels.
- Afrique de l'Ouest part de revenus harmonisés observés (`data/income_loader.py`) : ce n'est pas un précédent.
- Le cœur fournit les concepts (`openfisca_ceq/variables/income.py` : `market_income` l.108, `disposable_income` l.41, `consumable_income` l.27, `final_income` l.54).
- **Pour le Maroc** : écrire une petite fonction générique d'inversion net → brut par bissection, à remonter au cœur. La répartition entre apporteurs et l'imputation du statut formel (emploi salarié, affiliation CNSS/CMR) restent propres au Maroc.

## 4. Sorties CEQ par décile

- **Cœur** : `openfisca_ceq/tools/statistics.py`. On y trouve `gini` (l.98), `concentration_coefficient` (l.114), `headcount` (l.148), `decile_labels` et `decile_table` (l.158, 169), `incidence_by_group` (l.201), `inequality_table` (l.217), et les variables `decile_*_per_capita` (`variables/statistics.py`). Fonctions pures sur tableaux, sans dépendance à un pays ; le docstring dit qu'elles reproduisent celles des deux études à 1e-12 près.
- **Trois Gini existent encore** :
  - `ceq_tunisie/survey_scenario/compute_ceq_statistics.py:51` (`weighted_gini`) ;
  - `openfisca_policy.statshelpers.gini`, utilisé par `openfisca_ceq_afrique_ouest/results/inequality.py:6` ;
  - celui du cœur.
- **Absents des trois dépôts** : Kakwani, Reynolds-Smolensky et les indices FGT1 et FGT2 (seul le taux de pauvreté existe). Kakwani existe toutefois dans `openfisca_policy.statshelpers.kakwani` (l. 145 ; vérifié par la session principale), dépendance déjà présente. Les tableaux par décile d'Afrique de l'Ouest (`results/inequality.py:85-275`) sont génériques en pratique.
- **Pour le Maroc** : utiliser le cœur tel quel. Ajouter au cœur Kakwani (en reprenant ou en appelant celui d'openfisca-policy), Reynolds-Smolensky, FGT(α) et le tableau d'incidence de `results/inequality.py`.

## 5. Structure des dépôts

| | ceq-tunisie | afrique-ouest | Maroc proposé |
|---|---|---|---|
| Système socio-fiscal | propre (`tax_benefit_system/ceq_tunisia`, entités `individu`/`menage`, greffe manuelle du cœur `reform.py:175`) | `add_ceq_framework` (`ceq_framework.py:244`) | `add_ceq_framework` sur `openfisca_morocco` |
| Scénario | `ReformScenario` (`survey_scenario/scenario.py:148`) | `AbstractSurveyScenario` (`survey_scenario.py:51`) | `ReformScenario` (openfisca-policy 7) |
| Chemins | `config.py` (variables d'environnement, `~/data/ceq-tunisie`) | `raw_data.ini` par pays (`data/__init__.py:29`) | variable d'environnement, `~/data/...` déclaré au manifeste |
| Données | builder en étapes `input_data_builder/step_00…07` | `build_ceq_data` (l.272) | lot 0 sur le modèle de ces étapes |
| Tests et CI | `pytest.ini` (unitaires par défaut, marqueur `donnees` sauté en CI), `.github/workflows/tests.yml` | tests sautés sans configuration (`tests/conftest.py:64`) | même schéma |

**Le meilleur modèle est afrique-ouest** : le cœur greffé sur le système socio-fiscal du pays, sans le copier. ceq-tunisie est plus lourd (réplication Banque mondiale, app, graphe) et n'utilise pas `add_ceq_framework`.

## Architecture proposée

**A. `ceq-maroc` autonome** (dépend d'openfisca-ceq ≥ 3, openfisca-morocco 0.23, openfisca-policy 7)
- Avantages : démarrage immédiat ; versions compatibles ; législation et enquête séparées.
- Inconvénients : on recopie localement les trous du cœur (chemin TVA, calage par montants, Kakwani) et on ajoute une quatrième copie de code.

**B. Remonter d'abord quatre briques dans openfisca-ceq, puis un `ceq-maroc` mince**
- Les quatre briques :
  - (i) générateur indirect paramétrable (chemin des paramètres, taxes, table en DataFrame, import sans configuration) ;
  - (ii) calage des montants sur une cible ;
  - (iii) inversion net → brut générique ;
  - (iv) Kakwani, Reynolds-Smolensky, FGT et tableau d'incidence.
- Avantages : la Tunisie et l'Afrique de l'Ouest en profitent ; le Maroc ne garde que ses paramètres.
- Inconvénients : une version 3.1 du cœur à publier ; il faut vérifier la non-régression d'afrique-ouest sur ses données ; le premier livrable arrive plus tard.

**C. Module Maroc dans un dépôt multi-pays (afrique-ouest renommé)**
- Avantages : outillage commun.
- Inconvénients : openfisca-core est bloqué sous 45 dans ce dépôt ; nommage trompeur ; CI commune avec des données d'autres pays.

**Recommandation : B allégée, menée par lots.** Créer `ceq-maroc` (A) dès le lot 0. Chaque brique part au cœur juste avant le lot qui en a besoin :
- (i) avant le lot 2 ;
- (iv) au lot 6 ;
- (iii) au lot 3 ;
- (ii) quand on calera sur des recettes.

La recommandation changerait dans deux cas : si la publication d'openfisca-ceq n'est pas sous notre contrôle (alors A pur, avec les briques en attente dans `ceq-maroc`) ; ou si l'on décide de regrouper toutes les études CEQ (alors C, après montée d'afrique-ouest à core 46).

## Reports et lacunes

- **Nombre de postes non tranché** : le plan dit « 303 postes NABS », mais `scripts/encdm_prototype.py:172` et `docs/encdm-prototype.md` disent « 375 sous-groupes `DAM_G*` ». À vérifier sur les `.sav`, que je n'ai pas lus (consigne).
- Contrainte openfisca-core de la version installée d'openfisca-data-manager non vérifiée.
- Aucun import réel des quatre paquets ensemble : la compatibilité vient des contraintes déclarées et d'un grep des noms, pas d'un essai `add_ceq_framework(MoroccoTaxBenefitSystem())`. C'est le premier test à écrire.
- Non lus : `openfisca_ceq/variables/taxes.py`, `subsidies.py`, `contributions.py` en détail (correspondance avec la TIC et la compensation marocaines) ; `ceq_tunisie/survey_scenario/scenario.py` au-delà de sa déclaration ; le moteur de l'app ; la CI d'openfisca-morocco.
- Pistes non suivies :
  - `MarginalRateTaxScale.inverse()` face aux plafonds CNSS marocains ;
  - l'existence d'une étude CEQ Maroc publiée pour servir d'oracle ;
  - le coût de la mise à niveau d'afrique-ouest vers core 46 (nécessaire pour l'option C).
