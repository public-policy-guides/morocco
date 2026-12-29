# Cotisation AMO sur les pensions : base légale et historique (MOD-20)

Instruite le 2026-12 (agent juriste). Lecture sur l'image des BO locaux ; web seulement pour repérer.
Statuts : **LU** = lu au BO (n°, page imprimée) ; **SITE** = lu sur site officiel non BO (extrait de recherche, page non ouverte) ; **NV** = non vérifié.

## Tableau

| Régime | Période (effet) | Taux | Assiette / seuil / bornes | Texte | Statut |
|---|---|---|---|---|---|
| Pensionnés du privé (CNSS) | 2005-08-18 → 2015-12-31 | 4 % | Montant global des pensions de base servies ; **dû seulement si ≥ 910 DH/mois (agriculture) ou ≥ 1 289 DH/mois (autres secteurs)** ; ni plancher ni plafond | Décret 2-05-734 du 18/07/2005, art. 3, BO fr 5344 du 18/08/2005, p. 610 | LU (image) |
| idem | depuis 2016-01-01 | **4,52 %** | Idem (seuils 910/1 289 : art. 3 modifié seulement en son 1er alinéa, « reste inchangé ») | Décret 2-14-707 du 10/11/2014, art. 1 (art. 3 al. 1 nouveau) et art. 2 (effet 1er janvier 2016), BO ar 6310 du 20/11/2014, p. 8008 ; éd. fr non cherchée | LU (image) |
| Pensionnés TNS (CNSS, loi 98-15) | depuis 2019-01-21 | 4,52 % du montant global des pensions | — | Décret 2-18-623 du 17/01/2019, art. 1-2, BO ar 6745, p. 151 | déjà versé au guide (dispositifs/amo.yml), non relu ici |
| Pensionnés du public (CMR, RCAR, autres caisses ; gestion CNOPS) | 2005-08-18 → aujourd'hui | **2,5 %** | Montant global des pensions de base servies, **minimum mensuel 70 DH, plafond mensuel 400 DH** ; précompte par l'organisme de pensions, assiette communiquée à la CNOPS en fin d'année (art. 5) ; versement sous 15 jours après le mois (art. 4) | Décret 2-05-735 du 18/07/2005, art. 2, 4, 5, BO fr 5344, p. 611 | LU (image) |
| idem, 2006-2026 | aucune modification trouvée | — | — | Recherche « 2-05-735 / 2.05.735 » dans la couche texte des BO fr 2006-2026 : 0 résultat (mais beaucoup de BO anciens sans couche texte : recherche négative **partielle**) | NV |
| idem | taux 2,5 %, 70-400 DH encore en vigueur | | | cnops.org.ma/fr/cotisations (extrait : « plafond mensuel 400 DH … décret ») ; cnss.ma « 4,52 % des pensions de base » pour les retraités CNSS | SITE (extraits) |
| Transfert CNOPS → CNSS | loi 54-23 : entrée en vigueur 12 mois après le 1er du mois suivant la publication, soit **1er février 2027** (calcul) | taux non modifié par la loi | La loi remplace « organismes gestionnaires » par « organisme gestionnaire » (CNSS) ; art. 107 de la loi 65-00 : le taux des pensionnés reste fixé par décret | Dahir 1-26-01 du 22/01/2026 (en-tête p. 859 et sommaire ; le 1.25.68 du 31/12/2025, voisin au sommaire, promulgue la loi 52.23 sur les traducteurs assermentés), BO ar 7478 du 29/01/2026, p. 859-865 ; art. 19 (entrée en vigueur) p. 865 | LU (p. 859, 860, 863, 865) |

## Droit commun (loi 65-00)
- Art. 106 (3°) : pour les pensionnés des deux secteurs, l'assiette est le montant global des pensions de retraite servies, quel que soit l'âge de départ. Art. 46 : assiette = montant global de toutes les pensions (retraite, vieillesse, invalidité, ayants droit), **hors retraite complémentaire**. Art. 107 : le pensionné supporte sa cotisation ; le taux est fixé par décret. Art. 112 : si plusieurs régimes, chacun verse à l'organisme la cotisation correspondant à sa pension. Lu dans la version consolidée Adala (29/01/2026) du corpus sources-mena : **source non BO** ; l'art. 106 et 107 d'origine sont au BO 5058 (2002), non relu.

## Pour le modèle
- Privé : 4 % (2005-08-18), 4,52 % (2016-01-01), seuil 1 289 DH/mois (910 agriculture) jusqu'au 2011-09-25, puis minimum mensuel des pensions CNSS (2-11-464), réversion sans seuil : condition d'application.
- Public : 2,5 % avec min 70 / max 400 DH par mois : aucune révision trouvée. L'historique 2005-2026 se réduit à une étape.
- La date d'effet de 2-05-734/735 est la publication (aucune autre date) : 2005-08-18 (convention déjà retenue au guide).

## Relais 104 (30/12/2026) : décret 2-07-233 lu

Décret 2-07-233 du 28/6/2007 (BO fr 5548 p. 985-986 ; BO ar 5542 p. 2308, images) : majoration patronale 1,5 % (et non 1,85 %, qui vient du 2-14-707 en 2016) ; art. 3 : pensionnés 4 % si le montant global des pensions de base ≥ 500 DH/mois, sans distinction de secteur ; vigueur au 1/8/2007 (édition ar seulement). Le tableau ci-dessus est donc incomplet : seuils 910/1 289 du 18/8/2005 au 31/7/2007, 500 DH du 1/8/2007 au 25/9/2011, puis minimum des pensions CNSS. openfisca-morocco (amo.yaml, nœud pensions) le modélisait déjà (dates : 1/1/2006, 1/8/2007, 1/10/2011) : pas de PR modèle AMO des pensions à ouvrir.

## Reports et lacunes
- Édition fr de 2-14-707 : BO fr 6314 du 4/12/2014, p. 4770-4771 (PDF p. 18-19), lue sur l'image le 28/12/2026 : art. 1 (art. 3, premier alinéa : « Le taux de cotisation due par les titulaires de pensions est fixé à 4,52 % sur le montant global des pensions de base », suite sans modification), art. 2 (vigueur au 1er janvier 2016) ; conforme à l'édition ar (BO 6310). Même décret : salariés du privé 4,52 % (+ 1,85 %), marins pêcheurs à la part 1,36 % / 1,70 %, assurance volontaire 4,52 %.
- Art. 19 de la loi 54-23 et divergence 1.25.68 / 1.26.01 : RÉSOLU (relais 102, lu sur l'image, BO ar 7478 p. 865, PDF p. 83) : « يدخل هذا القانون حيز التنفيذ بعد انقضاء اثني عشر شهرا، تحتسب ابتداء من فاتح الشهر الموالي للشهر الذي تم فيه نشر هذا القانون بالجريدة الرسمية » ; publication 29/01/2026, donc 1er février 2027 (déduit). Le dahir 1.25.68 (31/12/2025) est celui de la loi 52.23 (traducteurs assermentés, BO 7478 PDF p. 35), cité juste avant au sommaire : la loi 54-23 est bien promulguée par le dahir 1.26.01 ; guide et références déjà conformes.
- BO fr 7478 absent de la collecte (trou) ; seule l'édition ar est lue.
- Seuils 910/1 289 DH : RÉSOLU (relais 101, lu sur l'image) : le décret 2-11-464 du 6/9/2011 (BO ar 5981 du 26/9/2011 p. 4731 ; BO fr 5984 du 6/10/2011 p. 2207-2208 ; sans date d'effet, donc 2011-09-26) récrit l'art. 3 : seuil = « montant minimum mensuel des pensions d'invalidité ou de vieillesse servies par la CNSS » (décret 2-96-318 modifié par 2-08-360) ; pensions de réversion soumises « quel que soit le montant ». Le 2-14-707 ne récrit que le taux du premier alinéa (« …… », « La suite sans modification »). Pour le modèle : seuil 910/1 289 du 2005-08-18 au 2011-09-25, puis minimum des pensions CNSS ; réversion sans seuil dès 2011-09-26.
- Décrets AMO 2022-2024 quant aux pensionnés : CLOS (relais 101, couche texte) — 2-22-190 (BO ar 7080) vise des catégories de TNS de la loi 98-15 (« معاش » seulement au sens du régime de la loi 99-15) ; 2-23-690 (BO ar 7258) et 2-24-770 (BO ar 7361) : aucune occurrence de « معاش » dans le numéro ; rien sur la cotisation des pensionnés. Pour mémoire : décrets 2-22-797 / 2-23-866 (Tadamon) non pertinents a priori.
- Pages CNOPS/CNSS : extraits de recherche seulement (le fetch a échoué).
