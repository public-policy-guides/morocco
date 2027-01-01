// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "aide-sociale-directe": {
  "autre": "Aide sociale directe",
  "definition": "نظام أحدثه القانون رقم 58.23 لسنة 2023، يشمل ثلاث إعانات: إعانات للحماية من المخاطر المرتبطة بالطفولة للأسر التي لها أولاد تتكفل بهم، وإعانة جزافية للأسر التي ليس لها أولاد أو يتجاوز عمر أولادها إحدى وعشرين سنة، وإعانة خاصة للأطفال اليتامى والأطفال المهملين نزلاء مؤسسات الرعاية الاجتماعية. ويُشترط أن تكون الأسرة مقيمة بالمغرب ومقيدة بالسجل الاجتماعي الموحد وأن تستجيب للعتبة المحددة في 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 1 à 4",
  "terme": "الدعم الاجتماعي المباشر"
 },
 "allocations-familiales": {
  "autre": "Allocations familiales",
  "definition": "تعويض شهري يؤديه الصندوق الوطني للضمان الاجتماعي لأجراء القطاع الخاص عن كل ولد مكفول، في حدود ستة أولاد، إذا تقاضى المؤمن له خلال الشهر أجرة تعادل ما لا يقل عن نسبة 60 % من الحد الأدنى القانوني للأجر. ويُموَّل باشتراك يتحمّله المشغل بنسبة 6,40 % من الأجرة الإجمالية، دون سقف.",
  "source": "BO 5649 (2008), décret 2.08.358, art. 1 et 2",
  "terme": "التعويضات العائلية"
 },
 "cnss": {
  "acronyme": "CNSS",
  "autre": "Caisse nationale de sécurité sociale",
  "definition": "صندوق النظام العام للضمان الاجتماعي، ويغطي ثلاثة فروع: فرع التعويضات الطويلة الأمد (التقاعد والعجز والمتوفّى عنهم)، والتعويضات العائلية، وفرع التعويضات القصيرة الأمد؛ ويدبّر كذلك التأمين الإجباري الأساسي عن المرض لأجراء القطاع الخاص.",
  "source": "ACAPS, prévoyance sociale 2023, p. 5 du PDF, note 5",
  "terme": "الصندوق الوطني للضمان الاجتماعي"
 },
 "plafond-cotisation": {
  "autre": "Plafond de cotisation",
  "definition": "مبلغ الأجرة الذي لا يُستحق اشتراك فيما يتجاوزه. ففي النظام العام للصندوق الوطني للضمان الاجتماعي، تُحتسب اشتراكات التعويضات القصيرة الأمد والطويلة الأمد على الأجرة في حدود سقف 6 000 درهم في الشهر؛ أما التعويضات العائلية والتأمين عن المرض فلا سقف لهما.",
  "source": "CNSS, recueil sécurité sociale 2024, p. 73",
  "terme": "سقف الاشتراك"
 },
 "registre-social-unifie": {
  "autre": "Registre social unifié",
  "definition": "سجل تُقيَّد فيه الأسر، ويحدد مؤشره الاستفادة من الأنظمة الموجَّهة: أمو تضامن إلى غاية 9,3264284، وجدول اشتراك أمو الشامل فوق ذلك، والدعم الاجتماعي المباشر تحت العتبة المحددة في 9,743001.",
  "source": "BO 7253 (2023), loi 58-23, art. 3",
  "terme": "السجل الاجتماعي الموحد"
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
