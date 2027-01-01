// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "charge-compensation": {
  "autre": "Charge de compensation",
  "definition": "نفقات الدولة المخصّصة لدعم أسعار مواد أساسية (غاز البوتان والسكر والقمح اللين والدقيق الوطني)؛ ويفصّلها التقرير حول المقاصة حسب المادة.",
  "source": "Rapport sur la compensation, PLF 2027, table des matières",
  "terme": "نفقات المقاصة"
 },
 "scrt": {
  "acronyme": "SCRT",
  "autre": "Situation des charges et ressources du Trésor",
  "definition": "وضعية تنشرها مديرية الخزينة والمالية الخارجية؛ تقدّم مداخيل صافية وخارج الضريبة على القيمة المضافة للجماعات الترابية، وتقيّد المقاصة ضمن النفقات العادية بالتحملات المستحقة.",
  "source": "SCRT, décembre 2024, en-tête",
  "terme": "وضعية تحملات وموارد الخزينة"
 },
 "subvention-produits": {
  "autre": "Subventions sur les produits",
  "definition": "إعانات تدفعها الإدارات العمومية بحسب كمية المنتجات أو قيمتها؛ تقيّدها الحسابات الوطنية في موارد حساب تخصيص المداخيل الأولية بإشارة سالبة.",
  "source": "HCP, tableau B441, tableau B441",
  "terme": "الإعانات المتعلقة بالمنتجات"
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
