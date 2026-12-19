// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "duree-assurance": {
  "autre": "Durée d'assurance",
  "definition": "عدد أيام التأمين التي يثبتها المؤمَّن له لدى الصندوق الوطني للضمان الاجتماعي. ومنذ القانون رقم 02.24 لسنة 2025، تخوّل 1320 يومًا من التأمين الحق في معاش الشيخوخة، بعدما كانت 3240 يومًا؛ ويُحدَّد المبلغ الأدنى للمعاش حسب شطر أيام التأمين.",
  "source": "BO 7383 (2025), art. 53 nouveau",
  "terme": "مدة التأمين"
 },
 "pension-minimale": {
  "autre": "Pension minimale",
  "definition": "المبلغ الذي لا يُصرف معاش دونه. ففي نظام المعاشات المدنية، يبلغ 1 500 درهم في الشهر ابتداء من فاتح يناير 2018 بعد 10 سنوات من الخدمة، وهو المبلغ نفسه في نظام المعاشات العسكرية وفي النظام الجماعي لمنح رواتب التقاعد؛ وفي الصندوق الوطني للضمان الاجتماعي، يتراوح الحد الأدنى لمعاش الشيخوخة بين 600 و1 000 درهم في الشهر حسب شطر أيام التأمين.",
  "source": "BO 6496 (2016), loi 71-14, art. 1 (art. 13) et art. 3",
  "terme": "الحد الأدنى للمعاش"
 },
 "pension-proportionnelle": {
  "autre": "Pension proportionnelle",
  "definition": "معاش الشيخوخة الذي يصرفه الصندوق الوطني للضمان الاجتماعي، منذ القانون رقم 02.24 لسنة 2025، للمؤمَّن له الذي يتوفر على 1320 يومًا من التأمين على الأقل وأقل من 3240 يومًا.",
  "source": "BO 7383 (2025), art. 53 nouveau",
  "terme": "المعاش النسبي"
 },
 "plafond-cotisation": {
  "autre": "Plafond de cotisation",
  "definition": "مبلغ الأجرة الذي لا يُستحق اشتراك فيما يتجاوزه. ففي النظام العام للصندوق الوطني للضمان الاجتماعي، تُحتسب اشتراكات التعويضات القصيرة الأمد والطويلة الأمد على الأجرة في حدود سقف 6 000 درهم في الشهر؛ أما التعويضات العائلية والتأمين عن المرض فلا سقف لهما.",
  "source": "CNSS, recueil sécurité sociale 2024, p. 73",
  "terme": "سقف الاشتراك"
 },
 "rapport-demographique": {
  "autre": "Rapport démographique",
  "definition": "عدد المساهمين لكل متقاعد في نظام للتقاعد. والمؤشر الذي تنشره هيئة مراقبة التأمينات والاحتياط الاجتماعي هو، مع التقريب، حاصل قسمة المساهمين على المتقاعدين الأصليين وحدهم.",
  "source": "ACAPS, prévoyance sociale 2023, p. 9 du PDF ; tableau 4, p. 25 du PDF",
  "terme": "المؤشر الديموغرافي"
 },
 "regimes-base": {
  "autre": "Régimes de base",
  "definition": "أنظمة التقاعد التي تُضاف إليها الأنظمة التكميلية الاختيارية. وتحصي هيئة مراقبة التأمينات والاحتياط الاجتماعي سبعة منها: نظاما المعاشات المدنية والمعاشات العسكرية للصندوق المغربي للتقاعد، والنظام العام للنظام الجماعي لمنح رواتب التقاعد، ونظام الضمان الاجتماعي ونظام المعاشات الخاص بالعمال غير الأجراء للصندوق الوطني للضمان الاجتماعي، والنظامان الداخليان لبنك المغرب وللمكتب الوطني للكهرباء والماء الصالح للشرب.",
  "source": "ACAPS, prévoyance sociale 2023, p. 4 du PDF",
  "terme": "الأنظمة الأساسية"
 },
 "regimes-complementaires": {
  "autre": "Régimes complémentaires",
  "definition": "أنظمة تقاعد اختيارية تُضاف إلى الأنظمة الأساسية: نظام الصندوق المهني المغربي للتقاعد، والنظام التكميلي للنظام الجماعي لمنح رواتب التقاعد، ونظام « التكميلي » الذي يدبّره الصندوق المغربي للتقاعد لفائدة المنخرطين في نظامي المعاشات المدنية والعسكرية.",
  "source": "ACAPS, prévoyance sociale 2023, p. 4 du PDF",
  "terme": "الأنظمة التكميلية"
 },
 "taux-couverture": {
  "autre": "Taux de couverture",
  "definition": "حصة السكان المشمولين بنظام ما. ففي التأمين الإجباري الأساسي عن المرض، تنسب هيئة مراقبة التأمينات والاحتياط الاجتماعي المستفيدين، أي المؤمَّنين وذوي حقوقهم، إلى السكان؛ وفي التقاعد، تنسب النشيطين المشتغلين المشمولين بتغطية الأنظمة الأساسية إلى مجموع النشيطين المشتغلين.",
  "source": "ACAPS, prévoyance sociale 2023, tableaux 3 et 29, p. 25 et 32 du PDF",
  "terme": "نسبة التغطية"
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
