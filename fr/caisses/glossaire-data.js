// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "acaps": {
  "acronyme": "ACAPS",
  "autre": "هيئة مراقبة التأمينات والاحتياط الاجتماعي",
  "definition": "Autorité qui contrôle le secteur des assurances et de la prévoyance sociale ; elle publie chaque année un rapport sur la prévoyance sociale, dont l'annexe statistique donne les cotisations et les prestations des régimes de base.",
  "source": "ACAPS, rapport d'activité 2023, rapport d'activité 2023",
  "terme": "Autorité de contrôle des assurances et de la prévoyance sociale"
 },
 "cmr": {
  "acronyme": "CMR",
  "autre": "الصندوق المغربي للتقاعد",
  "definition": "Caisse de retraite des agents du secteur public ; sa fiche signalétique couvre les pensions civiles et militaires, alors que le rapport de l'ACAPS ne retient que le régime des pensions civiles.",
  "source": "Rapport EEP, PLF 2026, fiche signalétique de la CMR",
  "terme": "Caisse marocaine des retraites"
 },
 "cnss": {
  "acronyme": "CNSS",
  "autre": "الصندوق الوطني للضمان الاجتماعي",
  "definition": "Caisse du régime général de sécurité sociale, qui couvre trois branches : la branche long terme (retraite, invalidité, survivants), les allocations familiales et la branche court terme ; elle gère aussi l'assurance maladie obligatoire des salariés du secteur privé.",
  "source": "ACAPS, prévoyance sociale 2023, p. 5 du PDF, note 5",
  "terme": "Caisse nationale de sécurité sociale"
 },
 "solde-technique": {
  "autre": "الناتج التقني",
  "definition": "Solde que la fiche signalétique d'une caisse publie en regard de ses cotisations et de ses prestations ; celui de la CMR est négatif chaque année de 2015 à 2024.",
  "source": "Rapport EEP, PLF 2026, fiches signalétiques de la CMR et de la CNSS",
  "terme": "Solde technique"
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
