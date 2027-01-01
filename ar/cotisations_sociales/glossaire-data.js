// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "amo": {
  "acronyme": "AMO",
  "autre": "Assurance maladie obligatoire de base",
  "definition": "تأمين عن المرض أحدثه القانون رقم 65.00 بمثابة مدونة التغطية الصحية الأساسية (2002). يدبّره الصندوق الوطني للضمان الاجتماعي بالنسبة لأجراء القطاع الخاص والصندوق الوطني لمنظمات الاحتياط الاجتماعي بالنسبة للقطاع العام، ثم امتد إلى العمال غير الأجراء، وإلى الأشخاص غير القادرين على تحمل واجبات الاشتراك، وإلى الأشخاص القادرين على تحمل واجبات الاشتراك الذين لا يزاولون أي نشاط؛ وتُحدَّد نسب الاشتراك فيه بمرسوم.",
  "source": "BO 5058 (2002), loi n° 65-00",
  "terme": "التأمين الإجباري الأساسي عن المرض"
 },
 "plafond-cotisation": {
  "autre": "Plafond de cotisation",
  "definition": "مبلغ الأجرة الذي لا يُستحق اشتراك فيما يتجاوزه. ففي النظام العام للصندوق الوطني للضمان الاجتماعي، تُحتسب اشتراكات التعويضات القصيرة الأمد والطويلة الأمد على الأجرة في حدود سقف 6 000 درهم في الشهر؛ أما التعويضات العائلية والتأمين عن المرض فلا سقف لهما.",
  "source": "CNSS, recueil sécurité sociale 2024, p. 73",
  "terme": "سقف الاشتراك"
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
