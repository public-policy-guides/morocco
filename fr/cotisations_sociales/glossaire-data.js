// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "amo": {
  "acronyme": "AMO",
  "autre": "التأمين الإجباري الأساسي عن المرض",
  "definition": "Assurance maladie instituée par la loi n° 65-00 portant code de la couverture médicale de base (2002). Gérée par la CNSS pour les salariés du secteur privé et par la CNOPS pour le secteur public, elle s'étend ensuite aux travailleurs non salariés, aux personnes qui ne peuvent pas cotiser et aux personnes sans activité capables de cotiser ; ses taux de cotisation sont fixés par décret.",
  "source": "BO 5058 (2002), loi n° 65-00",
  "terme": "Assurance maladie obligatoire de base"
 },
 "plafond-cotisation": {
  "autre": "سقف الاشتراك",
  "definition": "Montant du salaire au-delà duquel la part excédentaire n'est pas soumise à cotisation. Au régime général de la CNSS, les prestations à court et à long terme sont assises sur le salaire plafonné à 6 000 DH par mois ; les prestations familiales et l'AMO n'ont pas de plafond.",
  "source": "CNSS, recueil sécurité sociale 2024, p. 73",
  "terme": "Plafond de cotisation"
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
