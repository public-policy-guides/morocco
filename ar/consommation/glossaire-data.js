// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "damp": {
  "acronyme": "DAMP",
  "autre": "Dépense annuelle moyenne par personne",
  "definition": "النفقة السنوية للأسر منسوبةً إلى عدد الأفراد، كما يقيسها البحث الوطني حول مستوى معيشة الأسر للمندوبية السامية للتخطيط؛ وقد بلغ 20 658 درهمًا سنة 2022.",
  "source": "HCP, ENNVM, tabulations, tableau SD 01",
  "terme": "متوسط النفقة السنوية للفرد"
 },
 "quintile": {
  "autre": "Quintile",
  "definition": "كل فئة من الفئات الخمس المتساوية العدد التي تقسّم السكان، مرتّبين حسب النفقة للفرد تصاعديًا: تضم C1 الخُمس الأقل يسرًا، وC5 الخُمس الأكثر يسرًا.",
  "source": "HCP, ENNVM, tabulations, tableau SD 12",
  "terme": "الخُمس"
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
