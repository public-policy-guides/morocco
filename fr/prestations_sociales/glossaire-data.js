// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "aide-sociale-directe": {
  "autre": "الدعم الاجتماعي المباشر",
  "definition": "Régime créé par la loi n° 58-23 de 2023, qui comprend trois aides : une protection contre les risques liés à l'enfance pour les familles qui ont des enfants à charge, une aide forfaitaire pour les familles sans enfant ou dont les enfants ont 21 ans ou plus, et une aide aux enfants orphelins ou abandonnés placés en institution. La famille doit résider au Maroc et être inscrite au registre social unifié avec un indice sous le seuil de 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 1 à 4",
  "terme": "Aide sociale directe"
 },
 "allocations-familiales": {
  "autre": "التعويضات العائلية",
  "definition": "Allocation mensuelle que la CNSS verse aux salariés du secteur privé pour chaque enfant à charge, dans la limite de six enfants, si l'assuré a perçu dans le mois un salaire au moins égal à 60 % du salaire minimum légal. Elle est financée par une cotisation de l'employeur de 6,40 % du salaire brut, sans plafond.",
  "source": "BO 5649 (2008), décret 2.08.358, art. 1 et 2",
  "terme": "Allocations familiales"
 },
 "registre-social-unifie": {
  "autre": "السجل الاجتماعي الموحد",
  "definition": "Registre où s'inscrivent les familles et dont l'indice ouvre ou ferme l'accès aux dispositifs ciblés : l'AMO Tadamon jusqu'à 9,3264284, le barème de l'AMO Chamil au-delà, et l'aide sociale directe sous le seuil de 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 3",
  "terme": "Registre social unifié"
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
