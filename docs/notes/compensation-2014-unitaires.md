# Compensation 2013-2014 : charges et subventions unitaires (pour l'incidence CEQ, ENCDM 2014)

Note documentaire, 2026-12-26. Collecte du jour : `/tmp` seulement. Rien dans `~/data`, rien commité.
Enquête ENCDM : 1/7/2013 – 30/6/2014 (donc 2 semestres de deux années civiles : voir « Points indécidables »).

## 0. Sources lues (primaires, MEF / DB)

| Clé proposée | Document | URL de lecture | Statut du fichier |
|---|---|---|---|
| `mef-compensation-plf2014` | MEF, *Rapport sur la compensation, PLF 2014* (PDF créé le 12/10/2013, 37 p. récupérées) | `https://web.archive.org/web/20220129105915id_/https://www.finances.gov.ma/Publication/db/2013/compens_fr.pdf` (original : `finances.gov.ma/Publication/db/2013/compens_fr.pdf`) | **Tronqué à 1 Mio** par l'Internet Archive (`/tmp/f13.pdf`, sha256 `4adf5649…`). Reconstruit avec `mutool clean` ; texte lisible mais parties de pages brouillées. Fin du rapport (pp. 30-35) lue. |
| `mef-compensation-plf2015-synthese` | MEF, *Synthèse du rapport sur le système de compensation accompagnant le PLF 2015* (3 p., déc. 2014) | `https://web.archive.org/web/20220119204620id_/https://www.finances.gov.ma/Publication/db/2014/synthese_caisse_comp_Fr.pdf` | complet (`s14.pdf`, sha256 `75d1c4a5…`) |
| `mef-compensation-plf2014-synthese-en` | MEF, *Summary of the report on compensation for the year 2014* (4 p., mars 2014, anglais) | `https://web.archive.org/web/20220118072226id_/https://www.finances.gov.ma/Publication/db/2014/compensation%20PLF%202014_eng.pdf` | complet (`e14b.pdf`, `4c478565…`) |
| `mef-compensation-plf2016` (déjà au `references.json`, « non ouvert ») | MEF, *Rapport sur la compensation, PLF 2016* (33 p.) | `https://web.archive.org/web/20240620061601id_/https://www.finances.gov.ma/Publication/db/2016/compens_fr.pdf` ; copie identique : `https://web.archive.org/web/20160418041147id_/http://www.chambredesrepresentants.ma/sites/default/files/compens_fr.pdf` | complet (`c2016.pdf`, `463ebdff…`). **Désormais ouvert** : mettre à jour la note de `references.json`. |
| `mef-compensation-plf2017` | MEF, *Rapport sur la compensation, PLF 2017* (37 p.) | `https://web.archive.org/web/20220620093539id_/https://www.finances.gov.ma/Publication/db/2017/compens_fr.pdf` | complet (`c17b.pdf`, `5026bcfe…`) ; ne sert qu'au recoupement des séries 2013-2014 |

Pagination citée = **page imprimée du rapport** (en bas de page), pas page PDF. Le PLF 2016 est la source la plus utile : il redonne,
sur une base homogène, les séries 2008-2014 (graphiques dont les valeurs sont lues dans la couche texte du PDF).
Le PLF 2014 donne les unités 2013 « en direct » (janv.-août). Les deux PLF 2015 / 2014 « complets » ne sont **pas** récupérables
(PDF `Publication/db/2014/compens_fr.pdf` tronqué à 1 Mio, irréparable : le serveur ne sert que 1 048 576 octets, `mutool` échoue).
Le répertoire `db/2015/` n'a aucune capture.

## 1. Tableau des valeurs

Statuts : **PDF** = valeur écrite en toutes lettres/tableau dans le texte ; **graph.** = valeur lue dans l'étiquette d'un graphique
(couche texte du PDF) ; **calcul** = calcul de ma part, refaisable ; **NT** = non trouvé.

### 1.1 Charge de compensation (MMDH = milliards de DH)

| Grandeur | 2013 | 2014 | Source (page imprimée) | Statut |
|---|---|---|---|---|
| Charge **totale** | 42,4 | 32,7 | PLF 2016 p. 12-13 (« a baissé de 56,6 MMDH en 2012 à 32,7 MMDH au titre de l'année 2014 ») ; 2013 : étiquette du graphique | 2014 **PDF** ; 2013 **graph.** |
| Produits pétroliers (dont butane) | 36,0 | 27,2 (dont 1,4 d'accompagnement) | PLF 2016 p. 20 ; PLF 2017 reprend 36,0 / 27,2 | **graph.** |
| **Butane** | 13,2 | 13,4 | PLF 2016 p. 20 | **graph.** (PLF 2017 : 13,2 / **13,5**, p. 21 env. : écart 0,1 de révision) |
| Butane 2014 « près de 14 » ; 52 % des produits pétroliers | | ≈ 14 | synthèse PLF 2015 p. 2 (prévision déc. 2014) | PDF (prévision, supplantée) |
| **Sucre** (total) | 3,6 (3,554 selon PLF 2017) | 3,2 (3,226 selon PLF 2017) | PLF 2016 p. 24 ; PLF 2017 (graphique « Evolution de la charge de compensation du sucre (MDH) ») | **PDF** (p. 24) / **graph.** |
|  dont subvention à la consommation | 3,4 | 3,4 | PLF 2016 p. 24 | **PDF** |
|  dont subvention à l'importation | 0,1 | −0,2 (restitution ≈ 200 MDH) | PLF 2016 p. 24 | **PDF** |
| **Blé tendre + farine** (total) | 2,9 | 2,2 | PLF 2016 p. 29 | **graph.** |
|  dont subvention FNBT | 1,3 | 1,3 | PLF 2016 p. 29 (« à hauteur de 1,3 MMDH ») | **PDF** |
|  dont soutien blé national et importé | 1,2 | 0,5 | id. | graph. |
|  dont magasinage et transport | 0,4 | 0,3 | id. | graph. |
| **Gasoil** | 15,9 (PLF 2015 syn. : 15,8) | 8,9 (PLF 2015 syn. : 8,8) | PLF 2016 p. 13 ; synthèse PLF 2015 p. 2 | graph. / PDF |
| **Supercarburant** | 0,7 | 0,04 | PLF 2016 p. 13 | graph. |
| **Fuel N2 industriel** | 1,4 | 0,08 | id. | graph. |
| **Fuel ONEE** (hors appui direct) | 4,9 | 1,7 | id. | graph. |
| Crédits ouverts LF 2014 | | 41,65 (dont 6,65 d'arriérés, 28 pétrole, 5 alimentaire, 2 accompagnement) | PLF 2014 p. 34 | **PDF** |

Contrôle de cohérence : 2013 : 15,9+0,7+1,4+4,9+13,2 = 36,1 ≈ 36,0 ✔ ; 36,0+3,6+2,9 = 42,5 ≈ 42,4 ✔. 2014 : 27,2+3,2+2,2 = 32,6 ≈ 32,7 ✔ ;
en revanche 8,9+0,04+0,08+1,7+13,4 = 24,1, plus 1,4 d'accompagnement = 25,5 ≠ 27,2 : **1,7 MMDH non expliqués** (peut-être l'appui à l'ONEE ou un
autre produit ; indécidable avec le seul graphique).

### 1.2 Subventions unitaires

| Produit | Valeur | Unité | Période | Source (page) | Statut |
|---|---|---|---|---|---|
| **Butane**, par tonne | **6 863** | DH/t | 2013 (moyenne annuelle) | PLF 2016 p. 19 | graph. (PLF 2017 identique) |
| Butane, par tonne | **6 579** | DH/t | **2014** | id. | graph. |
| Butane, bonbonne 12 kg | **82** | DH | 2013 | id. | graph. |
| Butane, bonbonne 12 kg | **79** | DH | 2014 | id. | graph. ; recoupe 6,579 × 12 kg = 78,9 ✔ (calcul) |
| Butane, bonbonne 3 kg | ≈ **20** | DH | « quatre dernières années » (2011-2014) | PLF 2016 p. 19 (« éq. 20 DH par bonbonne de 3 Kg ») | PDF (ordre de grandeur) ; par proportion : 2013 ≈ 20,6 ; 2014 ≈ 19,7 (**calcul**) |
| Butane, Jan.-août 2013 | 6 627 | DH/t | janv.-août 2013 (butane 794 $/t, 8,50 DH/$) | PLF 2014 p. 17 | **PDF** |
| Butane, coût de revient réel | 122 (2013) ; 119 (2014) | DH/bonbonne 12 kg | | PLF 2016 p. 19 ; part de la subvention 67 % / 66 % | **PDF** (tableau) |
| Butane, part des composantes dans la charge | 95 % soutien du prix ; 2-3 % transport ; 2-3 % importation | % | 2013-2014 | PLF 2016 p. 17 | graph. |
| **Sucre** subvention forfaitaire à la consommation | **2 847 TTC** = **2 661 HT** | DH/t (= 2,847 DH/kg TTC) | 2013 (hausse de 2 531 TTC à 2 847 TTC par la revalorisation de la betterave de +35 DH/t et de la canne de +25 DH/t) ; inchangée en 2014 | PLF 2016 pp. 2-3 et 21 (IV.1.1) ; ligne 2015 inchangée p. 30 | **PDF** |
| Sucre, hausse de 661 DH/t HT (deux tranches 2012-2013) | +661 | DH/t | 2012-2013 | PLF 2014 p. 30 | PDF (le PLF 2014 écrit « 80 et 50 DH/T » de revalorisation de la betterave et de la canne ; le PLF 2016 écrit « +45/+25 » puis « +35/+25 » : **écart de rédaction** non tranché, sans effet sur le forfait) |
| Sucre, prix cible à l'importation du sucre brut | 5 335 | DH/t | 2013 → 2015 | PLF 2016 pp. 2-3, 21 ; PLF 2014 p. 18 | PDF |
| Sucre, forfait (rappel) | 2,8 | DH/kg | « systématiquement accordée » | PLF 2016 p. 21 | PDF |
| **Farine nationale (FNBT)** | **143,7** (hors transport) | DH/quintal | « actuelle », rapport d'oct. 2015 ; la période n'est pas précisée (valeur 2015 selon le contexte) | PLF 2016 p. 25 (V.1.2) | **PDF** ; **non datée pour 2013-2014** |
| FNBT, provinces du Sud | 238,375 | DH/quintal | id. | id. | PDF |
| FNBT, contingent | **9,0 puis 8,5** Mqx (moitié de 2013) | millions de quintaux/an | 2008-2013 : 9 ; 2e semestre 2013 : 8,5 ; 2015 : 8,0 ; le contingent 2014 n'est pas écrit (probablement 8,5, non sourcé) | PLF 2016 pp. 3-4, 25 ; PLF 2014 p. 31 (« Réduction du contingent de 500 000 qx ») | **PDF** |
| FNBT, subvention unitaire calculée 2013-2014 | ≈ 1,3 MMDH ÷ 8,5-9 Mqx ≈ **144-153** DH/Ql | | | **calcul** : charge FNBT (1,3) divisée par le contingent. Le résultat recoupe 143,7 ✔ mais ce n'est qu'un ordre de grandeur (contingent annuel moyen 2013 = 8,75 → 148,6) | **calcul** |
| Prix cible farine | 350 (libre) ; 200 (subventionnée) | DH/Ql | « actuel » | PLF 2016 p. 25 (V.1.1) | PDF |
| Prix de référence du blé tendre rendu moulin | 270 (campagne 2014-15) ; 260 (prix cible à la frontière, 1996) | DH/Ql | | PLF 2016 pp. 3, 27 | PDF |
| **Gasoil** (subvention fixée par le texte) | 2,6 (de 16/9/2013) ; **2,15** (janv. 2014) ; **1,70** (avril) ; **1,25** (juillet) ; **0,80** (octobre) ; **0** (1/1/2015) | DH/L | 16/9/2013 → 1/1/2015 | PLF 2016 pp. 1-2, 5-7 (II.1, tableau p. 9, graphique p. 7) ; PLF 2014 p. 5 ; synthèse PLF 2015 p. 1 | **PDF** |
| Gasoil, subvention unitaire **moyenne annuelle** | 3,0 (2013) ; **1,6** (2014) ; 4,0 (2012) | DH/L | | PLF 2016 p. 12 (graphique « Evolution de la subvention unitaire du gasoil ») | **graph.** |
| Gasoil, janv.-août 2013 | 3,14 | DH/L (39 % du prix de vente) | | PLF 2014 p. 17 | **PDF** |
| **Supercarburant** subvention fixée | 0,80 (16/9/2013 → 31/1/2014) ; 0 depuis le 1/2/2014 | DH/L | | PLF 2016 pp. 1-2, 5 | **PDF** |
| Super, moyenne annuelle | 1,1 (2013) ; **0** (2014 ; la charge 2014 est de 0,04 MMDH) ; 2,3 (2012) | DH/L | | PLF 2016 p. 12 | graph. |
| Super, janv.-août 2013 | 1,22 | DH/L (10 %) | | PLF 2014 p. 17 | PDF |
| **Fuel N2 industriel** | 930 (de 16/9/2013) ; 0 (depuis 1/2/2014) | DH/t | | PLF 2016 pp. 1-2, 5 | PDF |
| Fuel N2, moyenne annuelle | 1 356 (2013) ; 0 (2014) ; 2 498 (2012) | DH/t | | PLF 2016 p. 12 | graph. |
| Fuel ONEE (N2 / spécial) | 3 597 / 4 546 (2013) ; 3 245 / 4 495 (2014) | DH/t | moyennes annuelles, hors appui direct à l'ONEE | PLF 2016 p. 12 | graph. (l'ordre de lecture N2 / spécial est lu sur le graphique : **à confirmer** à l'œil) |

### 1.3 Prix de vente réglementés au consommateur

| Produit | Prix | Unité | Date | Source (page) | Statut |
|---|---|---|---|---|---|
| **Butane**, bonbonne 12 kg | **40** | DH | fixe (depuis 1990 : 3 333,33 DH/t) ; inchangé 2013-2014 | PLF 2016 p. 16 (III.2) | **PDF** (hors différentiel de transport) |
| Butane, bonbonne 3 kg | **10** | DH | id. | id. | PDF |
| Butane, prix au public | 3 333,33 | DH/t | depuis 1990 | id. | PDF |
| **Super** | **12,18** (avant indexation) → **12,77** (après la révision du 16/9/2013) | DH/L | 16/10/2013 : « initial » ; 16/9/2013 : +59 ct/L | PLF 2014 p. 6 ; PLF 2016 p. 8 (« prix pré-indexation : 12,18 ») | PDF |
| Super, maximum 2014 | 13,68 | DH/L | juillet 2014 | PLF 2016 p. 8 ; synthèse PLF 2015 p. 2 | PDF |
| Super, 16/12/2014 | 10,86 | DH/L | | synthèse PLF 2015 p. 2 (graphique) ; baisse de 2,82 DH/L depuis le 1/7/2014 | graph./PDF |
| **Gasoil** | **8,15** (avant indexation) → **8,84** (16/9/2013) | DH/L | | PLF 2014 p. 6 ; PLF 2016 p. 9 | PDF |
| Gasoil, maximum 2014 | 9,69 | DH/L | juillet 2014 | PLF 2016 p. 10 | graph. |
| Gasoil, révisions effectives 2014 | +0,34 (16/1) ; +0,32 (16/4) ; +0,49 (16/7) ; 0 (16/10) ; −0,70 (16/12) ; total +0,45 | DH/L | 2014 | PLF 2016 p. 9 | **PDF** (tableau) |
| **Fuel N2** | 4 666,04 (avant) → 5 328,92 (16/9/2013) ; maximum 6 095,46 (juillet 2014) | DH/t | | PLF 2014 p. 6 ; PLF 2016 pp. 8-10 | PDF |
| **Sucre** (granulé, pain, morceaux) | **NT** | DH/kg | | Aucun des rapports lus (PLF 2014, 2016, 2017 ; synthèses) ne donne le prix au détail. | **non trouvé** |
| **Farine nationale** (prix de cession / de détail) | **NT** | DH/Ql | | PLF 2016 p. 25 donne le *prix cible* (200 DH/Ql subventionnée) et la subvention, pas le prix de cession. | **non trouvé** |
| Structure de consommation du sucre | granulé 56 % ; pain 30 % ; morceaux et lingots 14 % | % | 2014 | PLF 2016 p. 22 | graph. |
| Consommation de sucre blanc | 1 211 (2012) ; 1 203 (2013) ; 1 220 (2014 prévision selon le graphique ; texte : « repli d'environ 1 % par an » en 2013 et 2014) | kt | | PLF 2016 p. 22 | graph. (**séquence ambiguë** : voir ci-dessous) |
| Mises à la consommation de butane | 1,98 (2013) ; 2,1 (2014) | Mt | | PLF 2016 p. 20 | graph. + PDF (2,1 en toutes lettres p. 15) |

### 1.4 Textes et dates de la réforme des carburants

| Date | Mesure | Texte cité par le rapport | Statut |
|---|---|---|---|
| 16/9/2013 | Indexation partielle super, gasoil, fuel N2 industriel ; subventions plafonnées à 0,8 DH/L, 2,6 DH/L et 930 DH/t ; révision le 16 de chaque mois sur moyenne mobile ; seuil de ± 2,5 % | Arrêté du Chef du Gouvernement **n° 3-69-13 du 19 août 2013** (PLF 2014 p. 5 ; PLF 2016 p. 5) | texte cité par le rapport ; **BO non ouvert** ici. Le BO 6184 (backlog) n'est pas lu. |
| 15/1/2014 | Dispositions 2014 : arrêté du Chef du Gouvernement **n° 3-01-14 du 15 janvier 2014** ; arrêté conjoint Finances/Énergie/Affaires générales **n° 31-14 du 15 janvier 2014** (échéancier du gasoil) ; arrêté **n° 3-208-14** le complétant (super et fuel N2 totalement indexés, révision les 1er et 16) | synthèse PLF 2014 anglaise p. 3-4 ; PLF 2016 p. 5-6 | idem |
| 1/2/2014 | Super et fuel N2 industriel : **plus aucune subvention** (indexation totale ; révision 1er/16) | PLF 2016 p. 5 | PDF |
| 16/1, 16/4, 16/7, 16/10/2014 | Gasoil : subvention 2,15 / 1,70 / 1,25 / 0,80 DH/L (réduction de 45 ct par trimestre) | arrêté conjoint 31-14 | PDF ; l'anglais de 2014 écrit « 16 juin » pour la 3e étape, le PLF 2016 écrit « juillet » et son tableau « 16 Juil » |
| 1/6/2014 | Fuel N2 et fuel spécial destinés à l'électricité : indexation totale ; la subvention est remplacée par un transfert forfaitaire à l'ONEE (contrat-programme 2014-2017) | PLF 2016 p. 2, 6 | PDF |
| 1/1/2015 | Gasoil entièrement décompensé ; passage à l'homologation (accord du 26/12/2014 Gouvernement-GPM-SAMIR pour 1/1 au 30/11/2015 ; arrêté du ministre délégué aux Affaires générales **n° 4554-14 du 29/12/2014** pour les prix plafonds) ; péréquation supprimée (0,88 DH/L super ; 0,11 gasoil) | PLF 2016 pp. 2, 7 | PDF |

## 2. Réponse au critère d'arrêt (subvention unitaire 2014 par produit)

1. **Butane** : sourcée. **79 DH par bonbonne de 12 kg en 2014** (6 579 DH/t), 82 DH en 2013 (6 863 DH/t) — PLF 2016 p. 19 ; prix payé 40 DH (12 kg), 10 DH (3 kg). La charge 2014 (13,4 MMDH) divisée par les mises à la consommation (2,1 Mt) donne 6 381 DH/t ; l'écart avec 6 579 vient du fait que la charge inclut l'importation et le transport (≈ 5 % : le 95 % de soutien au prix donne 6 062) et de l'arrondi des 2,1 Mt (**calcul**, simple contrôle).
2. **Sucre** : sourcée. **2 847 DH/t TTC (2,847 DH/kg)** de forfait à la consommation, inchangé en 2013-2014 ; la subvention additionnelle à l'importation est ≈ nulle (0,1 MMDH en 2013, −0,2 en 2014).
3. **Farine nationale** : **143,7 DH/Ql** (provinces du Sud 238,375) est la seule valeur unitaire écrite, mais dans le rapport PLF 2016 et sans date pour 2014. Pour 2013-2014, **calcul de recoupement** : 1,3 MMDH ÷ 8,5-9 Mqx ≈ 144-153 DH/Ql. Statut : **valeur 2015 sourcée, valeur 2014 reconstruite**. Cible : un rapport PLF 2015 / PLF 2014 complet ou l'arrêté/décision annuelle du coût de revient de la FNBT.
4. **Produits pétroliers liquides** : sourcés. Gasoil : subvention fixée 2,15 → 0,80 DH/L au fil de 2014, **moyenne annuelle 1,6 DH/L** (graph.), prix de vente 8,84 DH/L (16/9/2013) puis ≈ 8,5-9,7 ; super : 0,80 DH/L jusqu'au 31/1/2014, **0** ensuite ; fuel N2 industriel : 930 DH/t puis 0 ; fuel ONEE : voir 1.2.

## 3. Points indécidables

1. **Prix de détail du sucre et de la FNBT en 2013-2014** : aucun rapport MEF lu ne les donne. À chercher : arrêtés de prix au BO, documents de l'ONICL (farine), ODECO/ministère des Affaires générales (sucre). Je n'ai pas ouvert le BO : le sgg.gov.ma et finances.gov.ma n'ont pas répondu depuis cette machine (curl `000`), et le web ouvert ne m'a rendu que de la presse (non citée). Piste (non source) : le rapport PLF 2013 (`db/2012/4803_compens_fr.pdf`, repéré par un moteur de recherche, absent de l'Internet Archive) évoque « le prix de cession du blé tendre à la minoterie, les marges de mouture, les prix de vente à la consommation » : à rouvrir si le site est joignable.
2. **Série de consommation de sucre** : le graphique du PLF 2016 (p. 22) donne la suite 1 142 / 1 161 / 1 185 / 1 206 / 1 225 / 1 211 / 1 203 / 1 220*, mais l'ordre des années n'a pu être attribué sûrement (couche texte seulement) ; le texte parle d'un « repli en 2013 puis en 2014 d'environ 1 % par an ». Ne pas utiliser sans lecture de l'image (`pdftoppm`).
3. **Valeurs « graph. »** : toutes les valeurs marquées « graph. » viennent de la couche texte d'un PDF de MEF (étiquettes de graphique) ; je ne les ai pas contrôlées sur l'image. Elles sont cohérentes entre elles (voir § 1.1 et 1.2), ce qui les rend fiables à ± l'arrondi.
4. **Alignement sur la période d'enquête (1/7/2013-30/6/2014)** : les subventions unitaires du gasoil, du super et du fuel varient pendant la période (3 ruptures : 16/9/2013, 1/2/2014, quatre paliers du gasoil) ; les rapports ne donnent que des **moyennes annuelles civiles** (2013, 2014) et des **paliers**. Calculer l'incidence par produit pétrolier à partir des paliers (date × consommation) plutôt que de la moyenne annuelle. Le butane, le sucre et la FNBT sont fixes sur la période (prix et forfaits inchangés), donc pas de ce problème.
5. **Écart d'1,7 MMDH** sur la charge 2014 des produits pétroliers (voir § 1.1).
6. **Dates et montants divergents entre éditions** : gasoil 2013 15,9 (PLF 2016) / 15,8 (synthèse PLF 2015) ; 2014 8,9 / 8,8 ; butane 2014 13,4 (PLF 2016) / 13,5 (PLF 2017) / « près de 14 » (prévision déc. 2014) : prendre la dernière édition lue (PLF 2017) sauf mention, et noter l'écart.
7. **Subvention FNBT « 143,7 »** : si c'est la valeur 2015, la valeur 2014 est peut-être identique (coût de revient et prix de cession fixes), mais le rapport ne l'affirme pas.

## 4. Références candidates (CSL-JSON)

```json
[
  {"id":"mef-compensation-plf2014","type":"report","title":"Rapport sur la compensation, projet de loi de finances pour l'année 2014","author":[{"literal":"Ministère de l'Économie et des Finances"}],"publisher":"Ministère de l'Économie et des Finances","issued":{"date-parts":[[2013,10]]},"URL":"https://web.archive.org/web/20220129105915id_/https://www.finances.gov.ma/Publication/db/2013/compens_fr.pdf","note":"Copie de l'Internet Archive tronquée à 1 Mio, reconstruite (mutool). Original : finances.gov.ma/Publication/db/2013/compens_fr.pdf. Annexe au PLF 2014.","title-short":"MEF, rapport compensation PLF 2014"},
  {"id":"mef-compensation-plf2014-synthese-en","type":"report","title":"Summary of the report on compensation for the year 2014","author":[{"literal":"Ministère de l'Économie et des Finances, Direction du budget"}],"issued":{"date-parts":[[2014,3]]},"URL":"https://web.archive.org/web/20220118072226id_/https://www.finances.gov.ma/Publication/db/2014/compensation%20PLF%202014_eng.pdf","note":"Synthèse en anglais du rapport PLF 2014 ; Internet Archive.","title-short":"MEF, synthèse compensation 2014 (en)"},
  {"id":"mef-compensation-plf2015-synthese","type":"report","title":"Synthèse du rapport sur le système de compensation accompagnant le PLF 2015","author":[{"literal":"Ministère de l'Économie et des Finances"}],"issued":{"date-parts":[[2014,12]]},"URL":"https://web.archive.org/web/20220119204620id_/https://www.finances.gov.ma/Publication/db/2014/synthese_caisse_comp_Fr.pdf","note":"Internet Archive. Original : finances.gov.ma/Publication/db/2014/synthese_caisse_comp_Fr.pdf.","title-short":"MEF, synthèse compensation PLF 2015"},
  {"id":"mef-compensation-plf2017","type":"report","title":"Rapport sur la compensation, projet de loi de finances pour l'année 2017","author":[{"literal":"Ministère de l'Économie et des Finances"}],"issued":{"date-parts":[[2016]]},"URL":"https://web.archive.org/web/20220620093539id_/https://www.finances.gov.ma/Publication/db/2017/compens_fr.pdf","note":"Internet Archive. Annexe au PLF 2017.","title-short":"MEF, rapport compensation PLF 2017"}
]
```
`mef-compensation-plf2016` existe déjà (`references.json`, `site/fr`) : garder la clé, **changer la note** (« non ouvert » → lu le 2026-12-26 via Internet Archive : `https://web.archive.org/web/20240620061601id_/https://www.finances.gov.ma/Publication/db/2016/compens_fr.pdf`, copie `chambredesrepresentants.ma/sites/default/files/compens_fr.pdf`).

## 5. Fiches rejouables (propositions pour le backlog)

- **comp-prix-detail-2013-2014** : prix de vente au public du sucre (granulé, pain, morceaux) et prix de cession de la FNBT en 2013-2014. Où : BO (arrêtés de prix), ONICL, ODECO, rapport PLF 2013 `db/2012/4803_compens_fr.pdf`. Requêtes lancées le 2026-12-26 : recherche web sur « arrêté prix de vente sucre granulé pain farine nationale ... 2013 » ; grep de « prix de vente|DH/kg|prix de cession » dans les PLF 2014, 2016, 2017 ; CDX Wayback `finances.gov.ma/Publication/db/{2012,2013,2014,2015,2017}/` (le répertoire 2012 ne retient que `8494_compens_ar.pdf` ; 2015 vide). Couverture : PLF 2014, 2016, 2017 et synthèses lus ; BO jamais ouverts (réseau). **Non conclu.**
- **comp-plf2015-complet** : rapport PLF 2015 (`db/2014/compens_fr.pdf`) : toutes les captures Wayback sont tronquées à 1 048 576 octets (4 captures testées : 20220121, 20230610, 20240619 ×2). Alternatives non essayées : `compens_ar.pdf` (capture 20201023), `Compensation arabe _2_ 20 janvier 2014.pdf` (rapport PLF 2014 en arabe, 20201022), `db/2013/compens_ar` ; sites de la Chambre des représentants/conseillers ; archive.today.
- **comp-textes-bo-2013-2014** : arrêtés 3-69-13 (19/8/2013), 3-01-14, 3-208-14 (carburants), arrêté conjoint 31-14 du 15/1/2014 : **jamais ouverts**. À lire au BO 6184 (backlog) et aux BO de janvier-février 2014 par la collecte (`find -iname 'BO_62*'`), sans quoi seul le rapport du MEF les cite.

## Reports et lacunes

**Reports** : lecture des BO d'août 2013 à janvier 2014 (textes des arrêtés) ; vérification des valeurs « graph. » sur l'image (`pdftoppm`) ; rapport PLF 2015 complet ; ODECO/ONICL pour les prix de détail ; inscription des clés au `references.json` (par `ppg-bibliography`) et des séries au `catalog.yml`.
**Lacunes** : prix de détail du sucre et de la FNBT 2013-2014 (non trouvés) ; subvention FNBT datée 2013-2014 (reconstruite) ; textes primaires (BO) des arrêtés de carburants ; ventilation de l'écart de 1,7 MMDH (2014).
