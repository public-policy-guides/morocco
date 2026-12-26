// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "pib": {
  "acronyme": "PIB",
  "autre": "الناتج الداخلي الإجمالي",
  "definition": "Grandeur centrale des comptes nationaux du Haut-Commissariat au Plan, en base 2014 ; la consommation finale, l'investissement et les exportations, moins les importations, le redonnent.",
  "source": "HCP, tableau B111, tableau B111",
  "terme": "Produit intérieur brut"
 },
 "revenu-disponible-brut": {
  "autre": "الدخل المتاح الإجمالي للأسر",
  "definition": "Solde du compte de distribution secondaire du revenu des ménages : au solde des revenus primaires s'ajoutent les prestations sociales et les autres transferts reçus, et se retranchent les impôts courants, les cotisations sociales et les autres transferts versés.",
  "source": "HCP, tableau B451, tableau B451",
  "terme": "Revenu disponible brut des ménages"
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
