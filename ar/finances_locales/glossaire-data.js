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
  "autre": "Centre délimité",
  "definition": "تجمعات سكنية داخل الجماعات القروية تعيَّن بنص تنظيمي، وتُستحق فيها الرسوم المتعلقة بالسكن والخدمات الجماعية والأراضي غير المبنية.",
  "source": "BO 5584 (2007), art. 2, alinéa 2, p. 1261",
  "terme": "المراكز المحددة"
 },
 "collectivites-territoriales": {
  "autre": "Collectivités territoriales",
  "definition": "الجماعات والعمالات والأقاليم والجهات، وهي المستفيدة من الرسوم التي يحدّدها القانون رقم 47.06؛ ومنذ القانون رقم 07.20 يحمل هذا القانون عنوان «المتعلق بجبايات الجماعات الترابية».",
  "source": "BO 7014 (2021), art. 1er et titre, p. 1189 ; p. 1198",
  "terme": "الجماعات الترابية"
 },
 "commission-recensement": {
  "autre": "Commission de recensement",
  "definition": "Commission nommée pour six ans par le gouverneur, qui recense chaque année les immeubles relevant de la taxe d'habitation et établit des grilles de valeurs locatives. Elle recense aussi les redevables de la taxe professionnelle.",
  "source": "BO 5584 (2007), art. 32 et 17, pp. 1264-1268",
  "terme": "Commission de recensement"
 },
 "droit-minimum": {
  "autre": "Droit minimum",
  "definition": "مبلغ لا يمكن أن ينزل عنه الرسم المهني بالنسبة للملزمين الذين لا يتوفرون على محل قار، ويحدَّد حسب فئة النشاط.",
  "source": "BO 5584 (2007), art. 9-II, p. 1264",
  "terme": "الحد الأدنى للرسم"
 },
 "frais-de-gestion": {
  "autre": "Frais de gestion",
  "definition": "حصة من عائد الرسم المهني ورسم السكن تعود إلى الميزانية العامة للدولة مقابل تكاليف التسيير: 10 % من 2008 إلى 2020 و2 % منذ القانون رقم 07.20.",
  "source": "BO 5584 (2007), art. 11 et 29, pp. 1265 et 1268",
  "terme": "تكاليف التسيير"
 },
 "franchise": {
  "autre": "Franchise",
  "definition": "عتبة لا يُصدَر الرسم المحلي ولا يُؤدى دونها؛ وهي 100 درهم سنة 2007 و200 درهم منذ القانون رقم 07.20.",
  "source": "BO 5584 (2007), art. 10-II, p. 1265 ; art. 28, p. 1268",
  "terme": "الإبراء من الرسم"
 },
 "impot-societes": {
  "acronyme": "IS",
  "autre": "Impôt sur les sociétés",
  "definition": "ضريبة مباشرة على الربح الصافي للشركات، تؤطّرها المدونة العامة للضرائب. ومنذ قانون المالية لسنة 2023، يبلغ سعرها 20 %، و35 % بالنسبة لربح صافٍ لا يقل عن 100 مليون درهم، و40 % بالنسبة لمؤسسات الائتمان ومقاولات التأمين، وتُبلَغ هذه الأسعار تدريجيًا بالنسبة للسنوات المحاسبية المفتوحة في 2026.",
  "source": "LF 2023 (BO 7154 bis), art. 6, p. 2153 (CGI art. 19-I)",
  "terme": "الضريبة على الشركات"
 },
 "ir": {
  "acronyme": "IR",
  "autre": "Impôt sur le revenu",
  "definition": "ضريبة مباشرة تؤدّيها الأسر، تُحتسب ضمن الضرائب الجارية على الدخل والممتلكات في حساب التوزيع الثانوي لدخلها.",
  "source": "HCP, tableau B451, tableau B451",
  "terme": "الضريبة على الدخل"
 },
 "ordonnateur": {
  "autre": "Ordonnateur",
  "definition": "السلطة التي تأمر بتنفيذ مداخيل الجماعة الترابية ونفقاتها؛ وهو الذي يصدر أوامر المداخيل المتعلقة بالرسوم التي تدبّرها الجماعة.",
  "source": "BO 5584 (2007), art. 168, p. 1287",
  "terme": "الآمر بالصرف"
 },
 "ordre-de-recettes": {
  "autre": "Ordre de recettes",
  "definition": "Titre qui rend une créance fiscale exécutoire. Il est émis par le ministre chargé des finances pour la taxe professionnelle, la taxe d'habitation et la taxe de services communaux, et par l'ordonnateur de la collectivité pour les autres taxes.",
  "source": "BO 5584 (2007), art. 128, p. 1278",
  "terme": "Ordre de recettes"
 },
 "percepteur-communal": {
  "autre": "Percepteur communal",
  "definition": "محاسب عمومي يعيَّن بقرار مشترك للسلطة الحكومية المكلفة بالداخلية والسلطة الحكومية المكلفة بالمالية، وهو المؤهل لاستخلاص رسوم الجماعات الترابية غير الرسم المهني ورسم السكن ورسم الخدمات الجماعية.",
  "source": "BO 7418 (2025), art. 167 bis, pp. 2233-2234",
  "terme": "القابض الجماعي"
 },
 "perimetre-urbain": {
  "autre": "Périmètre urbain",
  "definition": "المجال الحضري المحدد طبقا لأحكام القانون رقم 131.12، وهو الذي يعتمده القانون رقم 07.20 لتحديد مجال تطبيق عدة رسوم محلية.",
  "source": "BO 7014 (2021), art. 21, 33, 36 et 39, pp. 1190-1192",
  "terme": "المدارات الحضرية"
 },
 "regisseur-recettes": {
  "autre": "Régisseur de recettes",
  "definition": "Agent de la collectivité qui encaisse à sa caisse les taxes déclaratives et les droits au comptant, c'est-à-dire ceux que le redevable déclare et paie spontanément. Depuis 2025, le percepteur communal est seul habilité à recouvrer les taxes de la collectivité autres que les trois grandes.",
  "source": "BO 5584 (2007), art. 126-127, p. 1278",
  "terme": "Régisseur de recettes"
 },
 "taxe-habitation": {
  "acronyme": "TH",
  "autre": "Taxe d'habitation",
  "definition": "رسم محلي على العقارات المبنية التي يشغلها مالكوها أو يضعونها مجانا رهن إشارة أقاربهم، ويُحتسب على أساس القيمة الكرائية بعد التخفيض.",
  "source": "BO 5584 (2007), art. 19-32, pp. 1266-1268",
  "terme": "رسم السكن"
 },
 "taxe-professionnelle": {
  "acronyme": "TP",
  "autre": "Taxe professionnelle",
  "definition": "رسم محلي يؤديه كل شخص يزاول نشاطا مهنيا بالمغرب، ويُحتسب على أساس القيمة الكرائية للمحلات والعتاد لا على أساس الربح.",
  "source": "BO 5584 (2007), art. 5-7, 9, pp. 1261-1264",
  "terme": "الرسم المهني"
 },
 "taxe-services-communaux": {
  "acronyme": "TSC",
  "autre": "Taxe de services communaux",
  "definition": "رسم محلي على العقارات المبنية، بما فيها المساكن المكتراة، وعلى العتاد الخاضع للرسم المهني، ويُحتسب على أساس القيمة الكرائية بسعر 10,50 % أو 6,50 % حسب المنطقة.",
  "source": "BO 5584 (2007), art. 33-38, pp. 1268-1269",
  "terme": "رسم الخدمات الجماعية"
 },
 "taxe-terrains-non-batis": {
  "autre": "Taxe sur les terrains urbains non bâtis",
  "definition": "رسم محلي على الأراضي الواقعة داخل المدارات الحضرية وغير المبنية، يُؤدى عن كل متر مربع، وتحدّد أسعاره منذ القانون رقم 14.25 حسب مستوى تجهيز المنطقة.",
  "source": "BO 5584 (2007), art. 39-47, pp. 1269-1271",
  "terme": "الرسم على الأراضي الحضرية غير المبنية"
 },
 "tva": {
  "acronyme": "TVA",
  "autre": "Taxe sur la valeur ajoutée",
  "definition": "ضريبة غير مباشرة تميّز نشرة الخزينة العامة للمملكة بين ما يُحصَّل منها في الداخل وما يُحصَّل عند الاستيراد؛ ويعود جزء منها إلى الجماعات الترابية ويُستثنى من مداخيل الدولة.",
  "source": "TGR, bulletin de décembre 2025, p. 3",
  "terme": "الضريبة على القيمة المضافة"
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
