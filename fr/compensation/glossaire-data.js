// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "charge-compensation": {
  "autre": "نفقات المقاصة",
  "definition": "Dépense de l'État qui soutient le prix de produits de base (gaz butane, sucre, blé tendre et farine nationale) ; le rapport sur la compensation la détaille par produit.",
  "source": "Rapport sur la compensation, PLF 2027, table des matières",
  "terme": "Charge de compensation"
 },
 "scrt": {
  "acronyme": "SCRT",
  "autre": "وضعية تحملات وموارد الخزينة",
  "definition": "Situation publiée par la Direction du Trésor et des Finances extérieures ; elle donne des recettes nettes et hors TVA des collectivités territoriales, et inscrit la compensation parmi les dépenses ordinaires, en charges dues.",
  "source": "SCRT, décembre 2024, en-tête",
  "terme": "Situation des charges et ressources du Trésor"
 },
 "subvention-produits": {
  "autre": "الإعانات المتعلقة بالمنتجات",
  "definition": "Subventions que les administrations publiques versent selon la quantité ou la valeur des produits ; les comptes nationaux les inscrivent en ressources du compte d'affectation des revenus primaires, avec un signe négatif.",
  "source": "HCP, tableau B441, tableau B441",
  "terme": "Subventions sur les produits"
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
