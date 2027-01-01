// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "bareme-progressif": {
  "autre": "الجدول التصاعدي",
  "definition": "Barème qui découpe le revenu imposable en tranches et applique à chacune un taux croissant, la première tranche étant exonérée. Celui de l'impôt sur le revenu figure à l'article 73-I du code général des impôts, que les lois de finances réécrivent.",
  "source": "LF 2025 (BO 7362), art. 8, p. 2982 (CGI art. 73-I)",
  "terme": "Barème progressif"
 },
 "charges-famille": {
  "autre": "الخصم عن الأعباء العائلية",
  "definition": "Somme fixe déduite du montant annuel de l'impôt sur le revenu pour chaque personne à la charge du contribuable, dans la limite d'un plafond (article 74-I du code général des impôts).",
  "source": "LF 2025 (BO 7362), art. 8, p. 2982 (CGI art. 74-I)",
  "terme": "Réduction pour charges de famille"
 },
 "cotisation-minimale": {
  "autre": "الحد الأدنى للضريبة",
  "definition": "Minimum d'impôt calculé en proportion du chiffre d'affaires (article 144 du code général des impôts), dû par les sociétés et par les contribuables à l'impôt sur le revenu imposés sur leur résultat net, même en l'absence de bénéfice. Taux de droit commun de 0,25 % depuis 2023.",
  "source": "LF 2023 (BO 7154 bis), art. 6, p. 2158 (CGI art. 144)",
  "terme": "Cotisation minimale"
 },
 "depense-fiscale": {
  "autre": "النفقة الجبائية",
  "definition": "Disposition fiscale qui s'écarte du régime fiscal de référence (exonération, taux réduit, abattement, facilité de trésorerie) et allège l'impôt par rapport à cette norme. Son coût est estimé chaque année dans un rapport annexé au projet de loi de finances.",
  "source": "Dépenses fiscales PLF 2026, p. 2",
  "terme": "Dépense fiscale"
 },
 "droit-deduction": {
  "autre": "الحق في الخصم",
  "definition": "Droit pour l'assujetti à la TVA de déduire de la taxe due sur ses opérations imposables la taxe qui a grevé les éléments de leur prix (article 101 du code général des impôts). Une opération taxée ou exonérée « avec droit à déduction » l'ouvre ; « sans droit à déduction », la taxe payée sur les achats reste à la charge du vendeur.",
  "source": "CGI 2026, art. 101-1° et 3°, p. 185",
  "terme": "Droit à déduction"
 },
 "droit-fixe-proportionnel": {
  "autre": "الواجبات النسبية والواجب الثابت",
  "definition": "Les deux modes de tarification des droits d'enregistrement : le droit proportionnel applique à la valeur de l'acte un taux fixé par l'article 133, le droit fixe est un montant forfaitaire en dirhams, fixé par l'article 135, quelle que soit cette valeur. Le droit de timbre combine les deux modes.",
  "source": "CGI 2026, art. 133 et 135, pp. 247, 255",
  "terme": "Droit proportionnel et droit fixe"
 },
 "droits-enregistrement": {
  "autre": "واجبات التسجيل",
  "definition": "Impôts perçus lors de l'enregistrement de certains actes et conventions, notamment les mutations entre vifs à titre gratuit ou onéreux (ventes, donations, échanges), les partages et les inventaires après décès. Ils relèvent du livre I, titre IV, du code général des impôts et se calculent par des taux proportionnels (article 133) ou des droits fixes (article 135).",
  "source": "CGI 2026, art. 127 et 133, pp. 227, 247-254",
  "terme": "Droits d'enregistrement"
 },
 "droits-timbre": {
  "autre": "واجبات التمبر",
  "definition": "Droits perçus sur les actes et conventions soumis à l'enregistrement et sur les écrits que l'article 252 du code général des impôts énumère. Ils forment le livre III, titre premier, du code et combinent des droits proportionnels et des droits fixes.",
  "source": "CGI 2026, art. 249 et 252, pp. 488, 492-494",
  "terme": "Droits de timbre"
 },
 "frais-professionnels": {
  "autre": "خصم المصاريف المرتبطة بالوظيفة أو العمل",
  "definition": "Abattement forfaitaire, en pourcentage du revenu salarial brut imposable et plafonné, qui tient lieu des frais inhérents à la fonction ou à l'emploi dans le calcul du revenu salarial imposable (article 59-I du code général des impôts).",
  "source": "LF 2023 (BO 7154 bis), art. 6, p. 2155 (CGI art. 59-I)",
  "terme": "Déduction forfaitaire des frais professionnels"
 },
 "impot-societes": {
  "acronyme": "IS",
  "autre": "الضريبة على الشركات",
  "definition": "Impôt direct sur le bénéfice net des sociétés, régi par le code général des impôts. Depuis la loi de finances 2023, son taux est de 20 %, de 35 % pour un bénéfice net d'au moins 100 millions de dirhams et de 40 % pour les établissements de crédit et les entreprises d'assurances, atteints par paliers pour les exercices ouverts en 2026.",
  "source": "LF 2023 (BO 7154 bis), art. 6, p. 2153 (CGI art. 19-I)",
  "terme": "Impôt sur les sociétés"
 },
 "indemnite-licenciement": {
  "autre": "التعويض عن الفصل",
  "definition": "Indemnité due par l'employeur au salarié lié par un contrat de travail à durée indéterminée qu'il licencie après six mois de travail dans la même entreprise (code du travail, article 52). Pour chaque année ou fraction d'année de travail effectif, elle vaut 96 heures de salaire pour les cinq premières années d'ancienneté, 144 heures de la sixième à la dixième, 192 heures de la onzième à la quinzième et 240 heures au-delà (article 53).",
  "source": "BO 5210 (2004), code du travail, art. 52 et 53, p. 609",
  "terme": "Indemnité de licenciement"
 },
 "inventaire-deces": {
  "autre": "إحصاء التركة",
  "definition": "Recensement et estimation des biens d'une succession par deux adoul que désigne le juge, d'office ou à la demande de tout intéressé, en présence des parties : l'acte indique sa date, ses auteurs, son lieu et les parties qui l'ont demandé, et estime les immeubles, titres, meubles, valeurs et numéraire. Il a lieu, s'il y a motif, dans l'année du décès (loi n° 58-25 relative à la procédure civile, 2026, article 300 ; avant elle, code de procédure civile de 1974, article 241). Le code général des impôts le soumet au droit d'enregistrement de 1 %.",
  "source": "BO 7485 (2026), القانون رقم 58.25 المتعلق بالمسطرة المدنية، المادتان 300 و301، ص. 1262-1263",
  "terme": "Inventaire après décès"
 },
 "ir": {
  "acronyme": "IR",
  "autre": "الضريبة على الدخل",
  "definition": "Impôt direct payé par les ménages, compté parmi les impôts courants sur le revenu et le patrimoine du compte de distribution secondaire de leur revenu.",
  "source": "HCP, tableau B451, tableau B451",
  "terme": "Impôt sur le revenu"
 },
 "kafala": {
  "autre": "الكفالة",
  "definition": "Prise en charge d'un enfant abandonné : l'engagement de prendre en charge sa protection, son éducation et son entretien « au même titre que le ferait un père pour son enfant », selon l'article 2 de la loi n° 15-01 (2002). La kafala ne donne droit ni à la filiation ni à la succession.",
  "source": "BO 5036 (2002), loi n° 15-01, art. 2, p. 915",
  "terme": "Kafala"
 },
 "recettes-fiscales": {
  "autre": "المداخيل الجبائية",
  "definition": "Le bulletin de la TGR les donne pour leur montant brut, sans déduire les remboursements, dégrèvements et restitutions fiscaux ; la SCRT les donne nettes. Les deux séries ne s'enchaînent pas.",
  "source": "TGR, bulletin de décembre 2025, p. 3",
  "terme": "Recettes fiscales brutes et nettes"
 },
 "retenue-source": {
  "autre": "الحجز في المنبع",
  "definition": "Mode de perception par lequel celui qui verse un revenu (employeur, débirentier, société ou établissement qui distribue des dividendes) prélève l'impôt sur chaque paiement, pour le compte du Trésor, et le reverse à l'administration (articles 156 et 158 du code général des impôts).",
  "source": "CGI 2026, art. 156-I, p. 293 ; art. 158, p. 295",
  "terme": "Retenue à la source"
 },
 "taux-marginal": {
  "autre": "السعر الهامشي",
  "definition": "Taux de la tranche la plus haute du barème progressif, qui frappe la fraction du revenu dépassant le seuil de cette tranche. Celui de l'impôt sur le revenu passe de 38 % à 37 % avec la loi de finances 2025.",
  "source": "Cour des comptes, rapport 2025-2026, p. 9190",
  "terme": "Taux marginal d'imposition"
 },
 "taux-reduit": {
  "autre": "السعر المخفض",
  "definition": "Taux d'un impôt inférieur à son taux normal, réservé à certaines opérations, à certains biens ou à certains contribuables, comme le taux de 10 % de la TVA (article 99 du code général des impôts). Lorsqu'il s'écarte du régime fiscal de référence, il constitue une dépense fiscale.",
  "source": "Dépenses fiscales PLF 2026, p. 48",
  "terme": "Taux réduit"
 },
 "taxe-contrats-assurances": {
  "autre": "الرسم على عقود التأمين",
  "definition": "Taxe spéciale que supportent les contrats d'assurances passés par les entreprises d'assurances et de réassurance. Elle est établie sur le montant des primes, surprimes ou cotisations, au taux de 7 %, 10 % ou 14 % selon la nature de l'opération.",
  "source": "CGI 2026, art. 280, 283 et 284, pp. 517, 520-521",
  "terme": "Taxe sur les contrats d'assurances"
 },
 "tic": {
  "acronyme": "TIC",
  "autre": "الرسوم الداخلية على الاستهلاك",
  "definition": "Impôts indirects perçus par l'Administration des douanes et impôts indirects sur certains produits, notamment les produits énergétiques, les tabacs manufacturés, les boissons et, depuis 2023, les produits contenant du sucre, selon des quotités par unité fixées par le dahir portant loi n° 1-77-340 du 9 octobre 1977. Elles ne relèvent pas du code général des impôts.",
  "source": "LF 2023 (BO 7154 bis), art. 5, pp. 2148-2149",
  "terme": "Taxes intérieures de consommation"
 },
 "tva": {
  "acronyme": "TVA",
  "autre": "الضريبة على القيمة المضافة",
  "definition": "Impôt indirect dont le bulletin de la TGR distingue la part perçue à l'intérieur et celle perçue à l'importation ; une part revient aux collectivités territoriales et n'entre pas dans les recettes de l'État.",
  "source": "TGR, bulletin de décembre 2025, p. 3",
  "terme": "Taxe sur la valeur ajoutée"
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
