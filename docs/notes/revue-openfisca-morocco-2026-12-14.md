<!-- Depuis le 29/12/2026 (décision de l'auteur), le dépôt de travail est openfisca/openfisca-morocco
     (https://github.com/openfisca/openfisca-morocco) ; les liens MasterSwords1/… ci-dessous sont l'historique daté (GitHub redirige). -->
# Revue de MasterSwords1/openfisca-morocco (2026-12-14)

Dépôt lu : https://github.com/MasterSwords1/openfisca-morocco, commit 9adcd14 (15/12/2026, publication PyPI).
Paramètres comparés à nos dispositifs (`dispositifs/*.yml`, relus au BO) et au tableau des cotisations
(`site/fr/cotisations_sociales`). Rien n'est versé chez nous depuis ce dépôt : c'est un modèle, pas une source.

## Corrections à leur proposer (issue ou PR, sur accord de l'utilisateur)

1. **Décret 2.26.838 publié** : leur `aide_sociale_directe.yaml` (commentaire l. 207-210) et
   `docs/aide-sociale-directe-notes/amendments.md` le disent « non publié » et ne l'appliquent pas.
   Il est au BO arabe n° 7567 du 7 décembre 2026, p. 8986 : art. 1 (art. 2, al. 2, du décret 2-23-1067 :
   minimum 600 DH par mois), art. 2 (annexe, point b : aide forfaitaire 600 DH). Relu à la couche
   texte le 2026-12-14 (${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/bo-7567-ar-2026.pdf, p. 4).
   **Date d'effet** : le décret n'en fixe aucune (art. 3 : exécution et publication seulement). Le
   « 1er janvier 2027 » vient de la presse et du communiqué du Conseil de gouvernement (12/11/2026),
   pas du texte. Nous retenons la publication (7/12/2026) ; à eux de choisir, en le disant.
2. **Plancher de 500 DH** : ils le disent « non vérifié au texte primaire » (page ANSS). Il est au
   décret 2-23-1067, art. 2, al. 2 (BO 7253 du 4/12/2023, p. 10237, relu sur l'image).
3. **Aide spéciale (décret 2-25-1064)** : il leur manque la somme minimale de 10 000 DH remise à la
   majorité (art. 13, BO 7468, p. 9966-9967).
4. Allocations familiales : leur série commence en 2019 (300 / 36 DH). Historique vérifié chez nous :
   200 / 36 DH depuis le 1/7/2008 (décret 2.08.358, BO 5649 p. 2235) ; condition de salaire ≥ 60 % du
   SMIG et 108 jours de cotisation en six mois (dahir 1-72-184 art. 40) non modélisées.
5. AMO : taux 2016 conformes (2,26 + 2,26 + 1,85 = 6,37 %), mais aucun historique : 5 % (2005),
   5,85 % (12/7/2007), cf. `dispositifs/amo.yml`.
6. Taxe de formation professionnelle citée « loi 30-97 » : le taux de 1,6 % vient du décret
   2-73-633 du 22 mai 1974, art. 3 modifié par le décret 2-86-820 du 31/12/1986 ; assiette = toutes
   rémunérations brutes (art. 4), charge des seuls employeurs (art. 5), perçue par la CNSS (art. 6).
   Recueil consolidé CNSS 2024, PDF p. 74 (couche texte relue le 2026-12-14). BO du 2-86-820 non ouvert.

Concordances : seuil RSU 9,743001 ; barème ASD 2023/2025/2026 ; rentrée 200/300 DH ; prime
exceptionnelle 12 mois au 30/7/2026 ; AF 100 DH au 1/1/2023 ; taux CNSS (0,33/0,67, 3,96/7,93,
0,19/0,38, 6,40, plafond 6 000 DH).

## À en tirer (à vérifier au BO avant tout versement)

- [VERSÉ] Limites d'âge des AF : décret 2-72-541, art. 6 (mod. 2-96-319 du 9/9/1996) — 12, 18, 21 ans,
  sans limite (handicap, loi 07-92) + cas de la fille/sœur de moins de 21 ans tenant le ménage.
  Recueil CNSS 2024, PDF p. 79. § AF fr + ar, étape decret-2-72-541-art-6. Leur paramètre est exact.
- [VERSÉ] Taxe de formation professionnelle : § taux CNSS fr + ar (recueil p. 74).
- ASD, aide de rentrée : le décret 2-24-706 (BO 7321 p. 4864, image relue) ne dit RIEN d'une limite
  de six enfants ; seule la note « versée en septembre, hors total » y figure. La limite d'openfisca
  vient de la page ANSS ; la loi 58-23 plafonne les enfants à six pour l'allocation mensuelle, sans
  viser l'aide de rentrée (créée après). Point à signaler dans le ticket : source à préciser.
- SMIG horaire 2004-2026 (9,66 → 17,92 DH) avec ses décrets : utile pour la condition de 60 % du SMIG.
- Liens d'accès : https://www.anss.gov.ma/fr/lois-decrets (textes ASD).
- Chiffres de presse (Médias24, 12/11/2026 : 4 M ménages, 5,8 M enfants, 71 MMDH versés, 39 % au
  forfait) : non versables, à recouper par une source officielle.

## Bilan de reprise (2026-12-14)
Repris : âges des AF, taxe de formation (fr + ar). En attente : SMIG (registre sources-mena).
Non repris, à décider : leur législation IR / TVA / IS (pistes de BO au backlog) ; notre volume
fiscalité ne traite que des recettes, sans § barème.

## Revue de tous les paramètres (4 agents, 2026-12-14/15)
Détail : docs/notes/revue-openfisca/{ir,irpro,is_tva_enr,travail}.csv ; sources : sources-a-cataloguer.csv (35) ;
PDF : ${POLICY_GUIDES_SOURCES}/morocco/. Sondages de la session Maroc : BO 7362 bis (barème 2025), 7465 bis (3 600),
6944 bis (CPU 10 %), 7154 bis (IS 40 %), 7259 bis (TVA 20/10 %), 7367, 7469, 6272 (SMIG) : concordants.

**Aucun écart de VALEUR sur ~160 paramètres.** Les défauts sont de source et de date :
- Références fausses : `BO 7253` (décrets ASD) cité pour les dividendes et pour TOUTE la TVA → LF 2025 BO 7362 bis
  p. 2989 ; LF 2024 BO 7259 bis p. 2931, 2938-2939. `BO 5487 bis` (CGI 2007) cité pour 47/48 régimes
  professionnels → CPU : LF 2021 BO 6944 bis p. 2048, 2057 et LF 2022 BO 7049 bis p. 2618 ; auto-entrepreneur :
  LF 2019 BO 6736 bis p. 1972, LF 2014 BO 6217 bis p. 2900, 2909. `loi 30-97` (taxe de formation) → décret 2-73-633.
  `art. 356` pour les heures mensuelles → art. 184 (2 288 h/an ; 191 h/mois = arrondi non légal).
- Dates : Code du travail daté 1/7/2004 → 8/6/2004 (à confirmer) ; ancrage 2026-01-01 généralisé (IR, régimes
  professionnels, IS, enregistrement) au lieu des dates d'effet ; option foncière 20 % au 1/1/2025, pas 2026.
- Historiques absents : dividendes 12,5 % (1/1/2025) ; IS transitoire 2023-2025 (32/33/34 %, 37,75/38,5/39,25 %) ;
  terrains nus 4 % (2012-2017) ; auto-entrepreneur 1 %/2 % avant 2019 ; AF 2008 ; AMO avant 2016.
- Mineur : TVA 7 % LF 2005 p. 2127 (pas 2126).
Non lus : LF 2008-2010 (BO 5591 bis, 5695 bis, 5800 bis), SMIG 2011 et 2019, coefficients CPU 2021.
Non traité : catalogues JSON TVA (data/, ~5 Mo).

## Réponse du mainteneur (2026-12-15, issues/131 fermé)

Corrections fusionnées : PR #135 (ASD, SMIG, taxe de formation), #136 (TVA, dividendes), #137 (régimes professionnels, v0.18.34), #138 (code du travail, v0.18.35).
- Retenus : 1 (décret 2.26.838, BO 7567 p. 8986 ; 600 DH daté 2027-01-01 par choix de modélisation, 500 DH en 2026), 2 (plancher : décret 2-23-1067 art. 2 al. 2, BO 7253 p. 10237), 3 (six enfants : loi 58-23 art. 2), 5 (taxe de formation : décret 2-73-633, BO 3213), 6 (SMIG : BO de 2.14.343, 2.22.606, 2.23.799, 2.24.1122, 2.25.983).
- TVA : BO 7259 bis p. 2931 et 2938-2939 ; 7 % : BO 5278 bis p. 2127. Dividendes 12,5 % au 1/1/2025 : BO 7362 p. 2989 ; seuil art. 160 bis 40 000 DH : p. 2986 ; option foncière 20 % : 1/1/2025 (p. 2993). Régimes pro : lois 65-20 (BO 6944 bis p. 2048, 2057), 76-21 (BO 7049 bis p. 2618), 80-18 (BO 6736 bis p. 1972). smig.heures_mensuelles : code du travail art. 184 (2 288 h/an).
- Code du travail : en vigueur le 8 juin 2004 (art. 589, BO 5167 du 8/12/2003), lu par le mainteneur ; non relu par nous.
- Refusés : 4 (plancher de 10 000 DH à la majorité : non calculé) ; 7 et dates historiques (AF avant 2023, AMO avant 2016, IS, cotisation minimale, enregistrement) : extension de modélisation hors périmètre.
- Restent « unverified » chez eux : SMIG 2.04.421, 2.08.292, 2.11.247, 2.19.424, que nous avons lus (bo-5219-2004, bo-5649-2008, bo-5959-2011, bo-6790-2019). Barème 2009 non repris.
