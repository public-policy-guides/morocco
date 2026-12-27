# Raccord guide ↔ modèle (SOC-14, 2026-12-27)

Comment le guide lit openfisca-morocco, et ce que la mesure a trouvé.

## Mécanique

- Un paramètre d'un `dispositifs/*.yml` qui porte `chemin:` (paramètre openfisca-morocco) est capturé dans
  `data/instantanes.yml` par `ppg-snapshots --depuis-dispositifs dispositifs` (commande en tête de
  `data/instantanes_demandes.yml`, version PyPI du modèle : 0.27.0 à la capture). Le rendu et `ppg-agreement` lisent
  l'instantané, sans le modèle.
- `ppg-agreement` compare valeur, date d'effet et texte cité ; planchers dans `agreement.lock.yml`.
- `ppg-coverage --tree data/arbre-modele.yml` compte les feuilles du modèle lues par le guide ; cliquet dans
  `tables-couverture.lock.yml`.
- Chemins proposés par `ppg-agreement --suggest --parameters <openfisca_morocco/parameters>`, retenus un à un sur le
  libellé (les suggestions par valeur seule désignaient souvent un timbre ou une taxe sans rapport).

## Mesure (instantané openfisca-morocco 0.27.0)

Couverture : 3 → 21 feuilles sur 358 (20 par un dispositif, 1 par un tableau). Accord : valeur 36/59, date 38/47,
texte 8/33 ; 20 paramètres mesurés, 4 sans chemin.

Sans chemin (le modèle n'a pas de paramètre équivalent) :
- `aide-sociale-directe.aide-speciale-minimum-majorite` (10 000 DH remis à la majorité) ;
- `amo.taux-cnss-salaries` (6,37 % au total : le modèle le décompose en `cotisations.amo.base.salarie`,
  `base.employeur`, `solidarite.employeur`, depuis 2016 seulement) ;
- `amo.taux-cnops` (CNOPS non modélisée) ;
- `impot-revenu.charges-famille-plafond` (le modèle calcule le plafond : `nombre_maximum_personnes` × montant).

Chemin choisi faute de correspondance exacte : `impot-revenu.frais-pro-taux` (20 % en 2009, 35 % en 2023, 45 % en
2027) → `frais_professionnels.taux_basse_remuneration` ; le modèle range le taux 2010-2022 dans un autre paramètre
(`taux_2010_2022`).

## Écarts, à porter au modèle (constats openfisca-morocco)

1. **Loi de finances 2027 absente** (BO ar 7568 bis du 11/12/2026, dispositif `impot-revenu`, étape `lf-2027`,
   vérifiée) : barèmes 2027 à 2031, réduction pour charges de famille 700 DH en 2027, frais professionnels 45 % en
   2027 et fin du taux de 25 % au-delà de 78 000 DH. Le modèle garde le barème et les montants 2026.
   **PR openfisca/openfisca-morocco #268** (27/12, tests verts, fusion par le mainteneur) ; non couverts : retenue à
   la source 28/26/24/22 % (art. 247-XXXXVIII), abattement de 50 % (247-XXXXIX), pensions (57-27°, 58), autres articles
   IR (57-16°, 63-II-A, 82, 82 bis, 160 bis, 173-IV, 241 bis). Après publication : recapturer data/instantanes.yml,
   `ppg-agreement --write-lock`.
2. **Aide sociale directe, décret 2-26-838** : 600 DH (aide forfaitaire et plancher du chef de famille) au
   2026-12-07 dans le guide (date de publication, BO 7567 ; le décret ne fixe pas de date d'effet), au 2027-01-01
   dans le modèle. **Expliqué** : le modèle documente un choix de modélisation (« le 1er janvier 2027 annoncé par le
   gouvernement », métadonnées de `plancher_mensuel` et `aide_forfaitaire_mensuelle`). Écart conservé, pas de PR :
   le guide suit la règle de l'entrée en vigueur à la publication, le modèle le calendrier de versement annoncé.
3. **AMO des non-salariés** : 6,37 % au 2019-01-21 dans le guide (BO 6745), au 2019-01-01 dans le modèle.
   **Expliqué** : la variable du modèle est annuelle ; l'en-tête de `cotisations/independants.yaml` date les valeurs
   du 1er janvier 2019 (« premier exercice modélisé ») en citant la publication du 21 janvier. Pas de PR.
4. **Valeurs 0 avant l'entrée en vigueur** : `prime_exceptionnelle.mois_max` et
   `aide_speciale_enfant_place.montant_mensuel` valent 0 dès 2023-12-01 ; le guide n'a pas de valeur avant 2026.
   Pratique du modèle (formule commune à toute la période), écart de forme seulement.

## Écarts, au guide

5. **Allocations familiales 1979-1996** : le modèle a l'historique (36 DH en 1979, 54 en 1988, 80 en 1991, 100 en
   1994-07, 150 en 1996-07) ; les paramètres du dispositif commencent en 2008 (le chapitre cite les textes en prose
   et par `tbl-prestations-af`, tirée du modèle). Verser les valeurs au dispositif quand elles sont lues sur l'image.
6. **IR 2007-2008** : le modèle a le barème, la réduction pour charges de famille (180 DH) et le plafond des frais
   professionnels (24 000 DH) de 2007 ; les paramètres du guide commencent en 2009, bien que l'étape `cgi-2007`
   existe.

Accord sur le texte (8/33) : le modèle cite rarement le même texte que le guide (référence de loi de finances ou de
décret absente des métadonnées, ou citée autrement) ; non dépouillé.
