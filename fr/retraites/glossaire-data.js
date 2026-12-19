// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "duree-assurance": {
  "autre": "مدة التأمين",
  "definition": "Nombre de jours d'assurance dont justifie l'assuré de la CNSS. Depuis la loi n° 02-24 de 2025, 1 320 jours ouvrent droit à la pension de vieillesse, contre 3 240 auparavant ; le montant minimum de la pension est fixé par tranche de jours d'assurance.",
  "source": "BO 7383 (2025), art. 53 nouveau",
  "terme": "Durée d'assurance"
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
