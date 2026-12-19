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
 "amo-chamil": {
  "autre": "أمو الشامل",
  "definition": "Régime de l'assurance maladie obligatoire créé par la loi n° 60-22 pour les personnes capables de cotiser qui n'exercent aucune activité, inscrites au registre social unifié avec un indice supérieur à 9,3264284. La cotisation mensuelle croît par tranches de l'indice, de 144 à 1 164 DH.",
  "source": "BO 7258 (2023), décret 2-23-690, art. 6",
  "terme": "AMO Chamil"
 },
 "amo-tadamon": {
  "autre": "أمو تضامن",
  "definition": "Régime de l'assurance maladie obligatoire des personnes incapables de cotiser, inscrites au registre social unifié avec un indice qui ne dépasse pas 9,3264284. Il remplace le régime d'assistance médicale (RAMED) depuis le 1er décembre 2022 ; l'État paie la cotisation, soit 6,37 % d'un forfait égal au salaire minimum annuel.",
  "source": "BO 7147 bis (2022), décret 2-22-797, art. 9 à 11, 17 et 20",
  "terme": "AMO Tadamon"
 },
 "amo-tns": {
  "acronyme": "AMO-TNS",
  "autre": "نظام العمال غير الأجراء",
  "definition": "Régime de l'assurance maladie obligatoire étendu aux travailleurs non salariés par la loi n° 98-15 de 2017. La cotisation est de 6,37 % d'un revenu forfaitaire fixé catégorie par catégorie, multiple du salaire minimum annuel.",
  "source": "BO 6586 (2017), loi n° 98-15",
  "terme": "AMO des travailleurs non salariés"
 },
 "registre-social-unifie": {
  "autre": "السجل الاجتماعي الموحد",
  "definition": "Registre où s'inscrivent les familles et dont l'indice ouvre ou ferme l'accès aux dispositifs ciblés : l'AMO Tadamon jusqu'à 9,3264284, le barème de l'AMO Chamil au-delà, et l'aide sociale directe sous le seuil de 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 3",
  "terme": "Registre social unifié"
 },
 "reserves-techniques": {
  "autre": "الاحتياطيات التقنية",
  "definition": "Part des réserves d'un régime de l'AMO de base distincte des excédents cumulés ; le cahier statistique de l'ACAPS y range la réserve de sécurité et la ligne « PPAP ».",
  "source": "ACAPS, prévoyance sociale 2023, tableaux 41 à 44, p. 36 du PDF",
  "terme": "Réserves techniques"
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
