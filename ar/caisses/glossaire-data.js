// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "acaps": {
  "acronyme": "ACAPS",
  "autre": "Autorité de contrôle des assurances et de la prévoyance sociale",
  "definition": "هيئة تراقب قطاع التأمينات والاحتياط الاجتماعي؛ تنشر كل سنة تقريرًا حول الاحتياط الاجتماعي، يقدّم ملحقه الإحصائي اشتراكات وتعويضات الأنظمة الأساسية.",
  "source": "ACAPS, rapport d'activité 2023, rapport d'activité 2023",
  "terme": "هيئة مراقبة التأمينات والاحتياط الاجتماعي"
 },
 "cmr": {
  "acronyme": "CMR",
  "autre": "Caisse marocaine des retraites",
  "definition": "صندوق تقاعد أعوان القطاع العام؛ تغطي بطاقته الوصفية المعاشات المدنية والعسكرية، بينما لا يأخذ تقرير الهيئة سوى نظام المعاشات المدنية.",
  "source": "Rapport EEP, PLF 2026, fiche signalétique de la CMR",
  "terme": "الصندوق المغربي للتقاعد"
 },
 "cnss": {
  "acronyme": "CNSS",
  "autre": "Caisse nationale de sécurité sociale",
  "definition": "صندوق النظام العام للضمان الاجتماعي، ويغطي ثلاثة فروع: فرع التعويضات الطويلة الأمد (التقاعد والعجز والمتوفّى عنهم)، والتعويضات العائلية، وفرع التعويضات القصيرة الأمد؛ ويدبّر كذلك التأمين الإجباري الأساسي عن المرض لأجراء القطاع الخاص.",
  "source": "ACAPS, prévoyance sociale 2023, p. 5 du PDF, note 5",
  "terme": "الصندوق الوطني للضمان الاجتماعي"
 },
 "solde-technique": {
  "autre": "Solde technique",
  "definition": "الرصيد الذي تنشره البطاقة الوصفية لصندوق ما إلى جانب اشتراكاته وخدماته؛ وهو سالب كل سنة من 2015 إلى 2024 بالنسبة للصندوق المغربي للتقاعد.",
  "source": "Rapport EEP, PLF 2026, fiches signalétiques de la CMR et de la CNSS",
  "terme": "الناتج التقني"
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
