// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "abattement": {
  "autre": "Abattement sur la valeur locative",
  "definition": "Réduction de 75 % de la valeur locative d'une habitation principale avant l'application du barème de la taxe d'habitation : seul le quart de la valeur est imposé. Il n'est pas cumulable.",
  "source": "BO 5584 (2007), art. 24, p. 1267",
  "terme": "Abattement sur la valeur locative"
 },
 "centre-delimite": {
  "autre": "المراكز المحددة",
  "definition": "Agglomération d'une commune rurale désignée par un texte réglementaire, où la taxe d'habitation, la taxe de services communaux et la taxe sur les terrains non bâtis sont dues.",
  "source": "BO 5584 (2007), art. 2, alinéa 2, p. 1261",
  "terme": "Centre délimité"
 },
 "collectivites-territoriales": {
  "autre": "الجماعات الترابية",
  "definition": "Communes, préfectures et provinces, régions : les trois niveaux à qui la loi n° 47-06 attribue le produit de dix-sept taxes. Depuis la loi n° 07-20 de 2020, la loi s'intitule « relative à la fiscalité des collectivités territoriales » et non plus « locales ».",
  "source": "BO 7014 (2021), art. 1er et titre, p. 1189 ; p. 1198",
  "terme": "Collectivités territoriales"
 },
 "commission-recensement": {
  "autre": "Commission de recensement",
  "definition": "Commission nommée pour six ans par le gouverneur, qui recense chaque année les immeubles relevant de la taxe d'habitation et établit des grilles de valeurs locatives. Elle recense aussi les redevables de la taxe professionnelle.",
  "source": "BO 5584 (2007), art. 32 et 17, pp. 1264-1268",
  "terme": "Commission de recensement"
 },
 "droit-minimum": {
  "autre": "الحد الأدنى للرسم",
  "definition": "Montant de taxe professionnelle au-dessous duquel la cotisation ne peut descendre pour les redevables sans local fixe, fixé par classe d'activité. Depuis la loi n° 07-20, il distingue les communes dont le ressort inclut un périmètre urbain de celles dont il n'en inclut pas.",
  "source": "BO 5584 (2007), art. 9-II, p. 1264",
  "terme": "Droit minimum"
 },
 "frais-de-gestion": {
  "autre": "تكاليف التسيير",
  "definition": "Part du produit de la taxe professionnelle et de la taxe d'habitation que le budget général de l'État retient pour établir la taxe : 10 % de 2008 à 2020, 2 % depuis la loi n° 07-20.",
  "source": "BO 5584 (2007), art. 11 et 29, pp. 1265 et 1268",
  "terme": "Frais de gestion"
 },
 "franchise": {
  "autre": "الإبراء من الرسم",
  "definition": "Seuil au-dessous duquel une taxe locale n'est ni émise ni payée. Il est de 100 dirhams en 2007 et de 200 dirhams depuis la loi n° 07-20 de 2020.",
  "source": "BO 5584 (2007), art. 10-II, p. 1265 ; art. 28, p. 1268",
  "terme": "Franchise"
 },
 "impot-societes": {
  "acronyme": "IS",
  "autre": "الضريبة على الشركات",
  "definition": "Impôt direct sur le bénéfice net des sociétés, régi par le code général des impôts. Depuis la loi de finances 2023, son taux est de 20 %, de 35 % pour un bénéfice net d'au moins 100 millions de dirhams et de 40 % pour les établissements de crédit et les entreprises d'assurances, atteints par paliers pour les exercices ouverts en 2026.",
  "source": "LF 2023 (BO 7154 bis), art. 6, p. 2153 (CGI art. 19-I)",
  "terme": "Impôt sur les sociétés"
 },
 "ir": {
  "acronyme": "IR",
  "autre": "الضريبة على الدخل",
  "definition": "Impôt direct payé par les ménages, compté parmi les impôts courants sur le revenu et le patrimoine du compte de distribution secondaire de leur revenu.",
  "source": "HCP, tableau B451, tableau B451",
  "terme": "Impôt sur le revenu"
 },
 "ordonnateur": {
  "autre": "الآمر بالصرف",
  "definition": "Autorité de la collectivité qui prescrit ses recettes et ses dépenses. Elle émet les ordres de recettes des taxes gérées par la collectivité et fixe par arrêté le taux applicable dans la fourchette de la loi.",
  "source": "BO 5584 (2007), art. 168, p. 1287",
  "terme": "Ordonnateur"
 },
 "ordre-de-recettes": {
  "autre": "Ordre de recettes",
  "definition": "Titre qui rend une créance fiscale exécutoire. Il est émis par le ministre chargé des finances pour la taxe professionnelle, la taxe d'habitation et la taxe de services communaux, et par l'ordonnateur de la collectivité pour les autres taxes.",
  "source": "BO 5584 (2007), art. 128, p. 1278",
  "terme": "Ordre de recettes"
 },
 "percepteur-communal": {
  "autre": "القابض الجماعي",
  "definition": "Comptable public désigné par arrêté conjoint des ministres de l'Intérieur et des Finances, seul habilité depuis la loi n° 14-25 de 2025 à recouvrer les taxes des collectivités autres que la taxe professionnelle, la taxe d'habitation et la taxe de services communaux. Ces trois taxes relèvent des receveurs de l'administration fiscale.",
  "source": "BO 7418 (2025), art. 167 bis, pp. 2233-2234",
  "terme": "Percepteur communal"
 },
 "perimetre-urbain": {
  "autre": "المدارات الحضرية",
  "definition": "Zone urbaine fixée conformément à la loi n° 131-12 sur la délimitation des ressorts territoriaux, qui remplace depuis 2021 la distinction entre communes urbaines et rurales pour délimiter le champ de plusieurs taxes locales.",
  "source": "BO 7014 (2021), art. 21, 33, 36 et 39, pp. 1190-1192",
  "terme": "Périmètre urbain"
 },
 "regisseur-recettes": {
  "autre": "Régisseur de recettes",
  "definition": "Agent de la collectivité qui encaisse à sa caisse les taxes déclaratives et les droits au comptant, c'est-à-dire ceux que le redevable déclare et paie spontanément. Depuis 2025, le percepteur communal est seul habilité à recouvrer les taxes de la collectivité autres que les trois grandes.",
  "source": "BO 5584 (2007), art. 126-127, p. 1278",
  "terme": "Régisseur de recettes"
 },
 "taxe-habitation": {
  "acronyme": "TH",
  "autre": "رسم السكن",
  "definition": "Taxe locale sur les immeubles bâtis occupés par leur propriétaire ou mis gratuitement à la disposition de proches. Elle succède à la taxe urbaine ; elle porte sur la valeur locative, après abattement de 75 % pour l'habitation principale, selon un barème progressif de 0 à 30 %.",
  "source": "BO 5584 (2007), art. 19-32, pp. 1266-1268",
  "terme": "Taxe d'habitation"
 },
 "taxe-professionnelle": {
  "acronyme": "TP",
  "autre": "الرسم المهني",
  "definition": "Taxe locale due par toute personne qui exerce une activité professionnelle au Maroc, établie sur la valeur locative des locaux et du matériel et non sur le bénéfice. Elle succède à l'impôt des patentes ; son taux de 10, 20 ou 30 % dépend de la classe de l'activité.",
  "source": "BO 5584 (2007), art. 5-7, 9, pp. 1261-1264",
  "terme": "Taxe professionnelle"
 },
 "taxe-services-communaux": {
  "acronyme": "TSC",
  "autre": "رسم الخدمات الجماعية",
  "definition": "Taxe locale sur les immeubles bâtis, y compris les logements loués, et sur le matériel relevant de la taxe professionnelle. Elle est calculée sur la valeur locative de la taxe d'habitation ou de la taxe professionnelle, au taux de 10,50 % ou de 6,50 % selon la zone.",
  "source": "BO 5584 (2007), art. 33-38, pp. 1268-1269",
  "terme": "Taxe de services communaux"
 },
 "taxe-terrains-non-batis": {
  "autre": "الرسم على الأراضي الحضرية غير المبنية",
  "definition": "Taxe locale sur les terrains situés dans les périmètres urbains et non construits, due au mètre carré. Son tarif, fixé selon la destination d'urbanisme du terrain en 2007, dépend depuis la loi n° 14-25 de 2025 du niveau d'équipement de la zone.",
  "source": "BO 5584 (2007), art. 39-47, pp. 1269-1271",
  "terme": "Taxe sur les terrains urbains non bâtis"
 },
 "tva": {
  "acronyme": "TVA",
  "autre": "الضريبة على القيمة المضافة",
  "definition": "Impôt indirect dont le bulletin de la TGR distingue la part perçue à l'intérieur et celle perçue à l'importation ; une part revient aux collectivités territoriales et n'entre pas dans les recettes de l'État.",
  "source": "TGR, bulletin de décembre 2025, p. 3",
  "terme": "Taxe sur la valeur ajoutée"
 },
 "valeur-locative": {
  "autre": "Valeur locative",
  "definition": "Loyer annuel que procurerait un bien loué dans des conditions normales : base commune de la taxe professionnelle, de la taxe d'habitation et de la taxe de services communaux. Celle des habitations est fixée par comparaison avec les loyers du quartier et révisée tous les cinq ans par une majoration forfaitaire de 2 %.",
  "source": "BO 5584 (2007), art. 7, p. 1263 ; art. 23, p. 1267 ; art. 35, p. 1269",
  "terme": "Valeur locative"
 },
 "voie-de-role": {
  "autre": "Voie de rôle",
  "definition": "Mode d'établissement d'une taxe sur une liste nominative des redevables, le rôle, dressée par l'administration. La taxe est exigible le deuxième mois suivant sa mise en recouvrement.",
  "source": "BO 5584 (2007), art. 10-I-1°, p. 1264 ; art. 132, p. 1278",
  "terme": "Voie de rôle"
 }
}
;
// <<< glossaire-json
(function () {
  if (document.getElementById("glossaire-infobulles")) return;
  const bloc = document.createElement("script");
  bloc.type = "application/json";
  bloc.id = "glossaire-infobulles";
  bloc.textContent = JSON.stringify(SOCLE_GLOSSAIRE);
  document.head.appendChild(bloc);
})();
