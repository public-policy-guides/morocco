// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "damp": {
  "acronyme": "DAMP",
  "autre": "متوسط النفقة السنوية للفرد",
  "definition": "Dépense annuelle des ménages rapportée au nombre de personnes, mesurée par l'enquête nationale sur le niveau de vie des ménages du HCP ; elle atteint 20 658 dirhams en 2022.",
  "source": "HCP, ENNVM, tabulations, tableau SD 01",
  "terme": "Dépense annuelle moyenne par personne"
 },
 "quintile": {
  "autre": "الخُمس",
  "definition": "Chacun des cinq groupes de même effectif qui partagent la population, rangée par dépense par personne croissante : C1 regroupe le cinquième le moins aisé, C5 le cinquième le plus aisé.",
  "source": "HCP, ENNVM, tabulations, tableau SD 12",
  "terme": "Quintile"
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
