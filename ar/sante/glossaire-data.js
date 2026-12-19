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
 "amo-chamil": {
  "autre": "AMO Chamil",
  "definition": "نظام للتأمين الإجباري الأساسي عن المرض أحدثه القانون رقم 60.22 لفائدة الأشخاص القادرين على تحمل واجبات الاشتراك الذين لا يزاولون أي نشاط، المقيدين بالسجل الاجتماعي الموحد والذين يتجاوز مؤشرهم 9,3264284. ويرتفع الاشتراك الشهري حسب أشطر المؤشر، من 144 إلى 1 164 درهمًا.",
  "source": "BO 7258 (2023), décret 2-23-690, art. 6",
  "terme": "أمو الشامل"
 },
 "amo-tadamon": {
  "autre": "AMO Tadamon",
  "definition": "نظام للتأمين الإجباري الأساسي عن المرض خاص بالأشخاص غير القادرين على تحمل واجبات الاشتراك، المقيدين بالسجل الاجتماعي الموحد والذين لا يتجاوز مؤشرهم 9,3264284. ويحلّ محلَّ نظام المساعدة الطبية ابتداء من فاتح دجنبر 2022؛ وتؤدّي الدولة الاشتراك، أي 6,37 % من مبلغ جزافي يساوي الحد الأدنى القانوني السنوي للأجر.",
  "source": "BO 7147 bis (2022), décret 2-22-797, art. 9 à 11, 17 et 20",
  "terme": "أمو تضامن"
 },
 "amo-tns": {
  "acronyme": "AMO-TNS",
  "autre": "AMO des travailleurs non salariés",
  "definition": "نظام للتأمين الإجباري الأساسي عن المرض امتد إلى العمال غير الأجراء بموجب القانون رقم 98.15 لسنة 2017. ويبلغ الاشتراك فيه 6,37 % من دخل جزافي يُحدَّد فئةً فئةً، وهو مضاعَف للحد الأدنى القانوني السنوي للأجر.",
  "source": "BO 6586 (2017), loi n° 98-15",
  "terme": "نظام العمال غير الأجراء"
 },
 "registre-social-unifie": {
  "autre": "Registre social unifié",
  "definition": "سجل تُقيَّد فيه الأسر، ويحدد مؤشره الاستفادة من الأنظمة الموجَّهة: أمو تضامن إلى غاية 9,3264284، وجدول اشتراك أمو الشامل فوق ذلك، والدعم الاجتماعي المباشر تحت العتبة المحددة في 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 3",
  "terme": "السجل الاجتماعي الموحد"
 },
 "reserves-techniques": {
  "autre": "Réserves techniques",
  "definition": "جزء احتياطيات نظام من أنظمة التأمين الإجباري الأساسي عن المرض المتميز عن الفوائض المتراكمة؛ ويُدرج فيه الملحق الإحصائي لهيئة مراقبة التأمينات والاحتياط الاجتماعي احتياطي الأمان وسطر « PPAP ».",
  "source": "ACAPS, prévoyance sociale 2023, tableaux 41 à 44, p. 36 du PDF",
  "terme": "الاحتياطيات التقنية"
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
