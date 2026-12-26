// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "auto-entrepreneur": {
  "autre": "المقاول الذاتي",
  "definition": "Personne non salariée exerçant une activité privée sous le régime de la loi n° 114-13, rangée parmi les travailleurs non salariés du régime de pensions. Sa cotisation de retraite vaut 1,57 fois sa cotisation d'assurance maladie.",
  "source": "BO 6745 (2019), décret n° 2-18-622, art. 10, p. 150",
  "terme": "Auto-entrepreneur"
 },
 "cnss": {
  "acronyme": "CNSS",
  "autre": "الصندوق الوطني للضمان الاجتماعي",
  "definition": "Caisse du régime général de sécurité sociale, qui couvre trois branches : la branche long terme (retraite, invalidité, survivants), les allocations familiales et la branche court terme ; elle gère aussi l'assurance maladie obligatoire des salariés du secteur privé.",
  "source": "ACAPS, prévoyance sociale 2023, p. 5 du PDF, note 5",
  "terme": "Caisse nationale de sécurité sociale"
 },
 "duree-assurance": {
  "autre": "مدة التأمين",
  "definition": "Nombre de jours d'assurance dont justifie l'assuré de la CNSS. Depuis la loi n° 02-24 de 2025, 1 320 jours ouvrent droit à la pension de vieillesse, contre 3 240 auparavant ; le montant minimum de la pension est fixé par tranche de jours d'assurance.",
  "source": "BO 7383 (2025), art. 53 nouveau",
  "terme": "Durée d'assurance"
 },
 "invalidite": {
  "autre": "معاش الزمانة",
  "definition": "Pension servie à l'assuré dont l'incapacité de travail entraîne une invalidité. À la CNSS, elle suppose 1 080 jours d'assurance, dont 108 dans les douze derniers mois (aucune durée en cas d'accident), et elle est temporaire ; son taux est de 50 % du salaire mensuel moyen de 1 080 à 3 240 jours, puis de 1 point par période de 216 jours, jusqu'à 70 %. Au RCAR, en 1977, elle est de 2 % du salaire moyen de carrière par année de service, sans dépasser 60 %.",
  "source": "BO ar 3121 (1972), dahir 1-72-184, chapitre V, art. 47 à 52",
  "terme": "Pension d'invalidité"
 },
 "pecule": {
  "autre": "القنوة",
  "definition": "Capital versé à la place de la pension lorsque la pension de vieillesse liquidée à partir de 65 ans est inférieure au minimum de la CNSS ; il égale la pension multipliée par un coefficient actuariel.",
  "source": "BO 6632 (2017), loi n° 99-15, art. 36 et 37, p. 1358",
  "terme": "Pécule"
 },
 "pension-minimale": {
  "autre": "الحد الأدنى للمعاش",
  "definition": "Montant le plus bas auquel une pension est servie. Au régime des pensions civiles, il est de 1 500 DH par mois depuis le 1er janvier 2018 après 10 ans de service, montant repris pour les pensions militaires et le RCAR ; à la CNSS, la pension de vieillesse minimale va de 600 à 1 000 DH par mois selon la tranche de jours d'assurance.",
  "source": "BO 6496 (2016), loi 71-14, art. 1 (art. 13) et art. 3",
  "terme": "Pension minimale"
 },
 "pension-proportionnelle": {
  "autre": "المعاش النسبي",
  "definition": "Pension de vieillesse que la CNSS sert, depuis la loi n° 02-24 de 2025, à l'assuré qui justifie d'au moins 1 320 et de moins de 3 240 jours d'assurance.",
  "source": "BO 7383 (2025), art. 53 nouveau",
  "terme": "Pension proportionnelle"
 },
 "pension-survivants": {
  "autre": "راتب المتوفى عنهم",
  "definition": "Pension due aux ayants droit d'un titulaire de pension d'invalidité ou de vieillesse, ou d'un assuré qui remplissait les conditions d'ouverture de ces pensions. À la CNSS, le conjoint reçoit 50 % de la pension du défunt, partagés à parts égales entre les épouses, et les orphelins ensemble 50 % (de père et de mère) ou 25 % (de père ou de mère). Au RCAR, la réversion est de la moitié de la pension au conjoint.",
  "source": "BO ar 3121 (1972), dahir 1-72-184, chapitre VII, art. 57 à 61",
  "terme": "Pension de survivants"
 },
 "plafond-cotisation": {
  "autre": "سقف الاشتراك",
  "definition": "Montant du salaire au-delà duquel la part excédentaire n'est pas soumise à cotisation. Au régime général de la CNSS, les prestations à court et à long terme sont assises sur le salaire plafonné à 6 000 DH par mois ; les prestations familiales et l'AMO n'ont pas de plafond.",
  "source": "CNSS, recueil sécurité sociale 2024, p. 73",
  "terme": "Plafond de cotisation"
 },
 "rapport-demographique": {
  "autre": "المؤشر الديموغرافي",
  "definition": "Nombre de cotisants par retraité d'un régime de retraite. Le rapport publié par l'ACAPS est, à l'arrondi près, le quotient des cotisants par les seuls retraités principaux.",
  "source": "ACAPS, prévoyance sociale 2023, p. 9 du PDF ; tableau 4, p. 25 du PDF",
  "terme": "Rapport démographique"
 },
 "regime-par-points": {
  "autre": "نظام بالنقط",
  "definition": "Régime dans lequel chaque cotisation, nette des chargements de gestion, est convertie en points inscrits au compte individuel ; la pension est le total des points multiplié par la valeur du point à la liquidation.",
  "source": "BO 6632 (2017), loi n° 99-15, art. 20 à 26, pp. 1356-1357",
  "terme": "Régime par points"
 },
 "regimes-base": {
  "autre": "الأنظمة الأساسية",
  "definition": "Régimes de retraite auxquels s'ajoutent les régimes complémentaires facultatifs. L'ACAPS en compte sept : les pensions civiles et les pensions militaires de la CMR, le régime général du RCAR, le régime de la sécurité sociale et celui des travailleurs non salariés de la CNSS, et les régimes internes de Bank Al-Maghrib et de l'ONEE.",
  "source": "ACAPS, prévoyance sociale 2023, p. 4 du PDF",
  "terme": "Régimes de base"
 },
 "regimes-complementaires": {
  "autre": "الأنظمة التكميلية",
  "definition": "Régimes de retraite facultatifs qui s'ajoutent aux régimes de base : celui de la CIMR, le régime complémentaire du RCAR et le régime ATTAKMILI, géré par la CMR pour les affiliés des pensions civiles et militaires.",
  "source": "ACAPS, prévoyance sociale 2023, p. 4 du PDF",
  "terme": "Régimes complémentaires"
 },
 "revenu-forfaitaire": {
  "autre": "الدخل الجزافي",
  "definition": "Revenu fixé par voie réglementaire pour chaque catégorie de travailleurs non salariés, sur lequel est assise la cotisation du régime de pensions ; l'adhérent peut choisir une assiette plus élevée à son immatriculation.",
  "source": "BO 6632 (2017), loi n° 99-15, art. 14 à 16, p. 1355",
  "terme": "Revenu forfaitaire"
 },
 "salaire-reference": {
  "autre": "الأجرة المرجعية",
  "definition": "Salaire servant de base au calcul d'une pension. À la CNSS, c'est le salaire mensuel moyen, moyenne mensuelle des salaires soumis à cotisation sur une période fixée par pension : 96 mois pour la vieillesse (trois ou cinq ans en 1972) et 12 ou 60 mois pour l'invalidité. Au RCAR, la notion correspondante est le salaire moyen de carrière.",
  "source": "BO ar 3121 (1972), dahir 1-72-184, art. 50 et 55",
  "terme": "Salaire de référence"
 },
 "taux-couverture": {
  "autre": "نسبة التغطية",
  "definition": "Part d'une population couverte par un régime. Pour l'AMO de base, l'ACAPS rapporte les bénéficiaires, assurés et ayants droit, à la population ; pour la retraite, les actifs occupés couverts par les régimes de base aux actifs occupés.",
  "source": "ACAPS, prévoyance sociale 2023, tableaux 3 et 29, p. 25 et 32 du PDF",
  "terme": "Taux de couverture"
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
