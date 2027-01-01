// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "pib": {
  "acronyme": "PIB",
  "autre": "Produit intérieur brut",
  "definition": "المقدار المحوري في الحسابات الوطنية للمندوبية السامية للتخطيط، حسب سنة الأساس 2014؛ ويعطيه مجموع الاستهلاك النهائي والاستثمار والصادرات، ناقص الواردات.",
  "source": "HCP, tableau B111, tableau B111",
  "terme": "الناتج الداخلي الإجمالي"
 },
 "revenu-disponible-brut": {
  "autre": "Revenu disponible brut des ménages",
  "definition": "رصيد حساب التوزيع الثانوي لدخل الأسر: يُضاف إلى رصيد المداخيل الأولية التعويضات الاجتماعية والتحويلات الأخرى المحصّلة، وتُطرح منه الضرائب الجارية والمساهمات الاجتماعية والتحويلات الأخرى المدفوعة.",
  "source": "HCP, tableau B451, tableau B451",
  "terme": "الدخل المتاح الإجمالي للأسر"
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
