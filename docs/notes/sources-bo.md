# Où sont les Bulletins officiels (BO) marocains (décision de Mahdi du 2026-12-25)

Les sources législatives du pays vivent dans `~/data/policy-guides-sources/` (variable `POLICY_GUIDES_SOURCES`
quand elle est définie), **à part des microdonnées** (le reste de `~/data`). Lire les BO là ; n'y écrire que sur
accord de Mahdi, et par la collecte, pas par copie à la main.

| Lieu | Contenu | Usage |
|---|---|---|
| `~/data/policy-guides-sources/morocco/corpus/official-gazettes/pdf/<ar\|fr>/<année>/BO_<n°>_<Ar\|Fr\|ar\|fr>.pdf` | **Collecte des BO** (≈ 12 740 PDF au 2026-12-26 : fr de 2026 à 1912, ar de 2026 à 1913). `provenance.csv` (url, chemin, taille, date, sha256), `collecte.log`, `mesures.csv`. Casse variable (`BO_7036_Ar.pdf`, `bo_4432_fr.pdf`, `.PDF`) : chercher avec `find -iname`. | **Premier lieu de lecture** d'un BO. |
| `~/data/policy-guides-sources/morocco/` | BO isolés (`BO_*.pdf`), éditions du CGI, textes coordonnés de la loi 47-06, bulletins TGR des finances locales ; `SHA256SUMS`, notes de capture. | Pièces capturées avant la collecte. |
| `~/data/policy-guides-sources/morocco/corpus/national-sources/` | Corpus de sources-mena (rapports, consolidés ACAPS/Adala, quelques BO) ; registre `mena/sources/registre.yml` (statuts). | Sources non législatives et statuts. |

Trous connus (mis à jour 2026-12-26) : la collecte, arrêtée un temps en 1987, remonte désormais à 1912 (fr) et 1913 (ar) ; BO 2666 (1963), 3121 (1972), 3140 (1973) et 3389 bis (1977) sont lisibles localement. Les BO anciens n'ont souvent pas de couche texte (lecture sur l'image). Restent au catalogue des échecs (404, non-pdf) : à reprendre par la collecte (dépôt de sources), pas à la main.

Repérage (jamais cité) : API du journal openmoroccangovernment (`/entries?filter[textNumber]=1.72.184`, numéros avec points),
références datées d'openfisca-morocco (`docs/notes/revue-openfisca/references-openfisca-morocco-*.csv`), Legimaroc
(https://www.sgg.gov.ma/legimaroc/, plein texte des sommaires et pages, fr et ar, 1912-2026 ; référence du mainteneur
d'openfisca-morocco, Q152 a). API JSON de Legimaroc (29/12/2026) : `api/session` (avec User-Agent et Referer) rend un jeton
(30 min) à passer en en-tête `X-BO-Session` ; `api/liste?q=<n°>&offset=0&limit=50` (textes du sommaire : langue, BO,
date, numéro, titre, URL officielle), `api/fulltext?q=…&lang=fr|ar&bo=<n°>` (pages PDF où le mot paraît). Script : `uv run scripts/legimaroc.py texte <n°>` (éditions fr/ar, BO, date, URL ; `--titre`, `--csv`) et `uv run scripts/legimaroc.py pages <mots> --lang fr --bo <n°>`. Le numéro
d'un texte se cherche avec tirets (« 05-89 ») ; les deux éditions sortent. Les BO fr de 2013 n'ont que des numéros pairs. URL officielles : `http://www.sgg.gov.ma/BO/bo_<fr|ar>/<année>/BO_<n°>_<fr|ar>.pdf` (http ; `-bis`
pour les numéros bis) ; BO récents : `https://www.sgg.gov.ma/BO/FR/2873/<année>/BO_<n°>_Fr.pdf` (motif de provenance.csv).

Pièges de lecture : BO ar anciens sans couche texte → `pdftoppm -r 110 -f N -l N -png` et lire l'image ; page imprimée ≠
page PDF (noter les deux) ; l'édition fr (traduction officielle) paraît parfois après l'édition ar, sous un autre numéro
(décret 2-20-935 : BO ar 7014, BO fr 7036). Sous le Protectorat (vérifié 1947-1955, relais 101), l'édition ar ne
reprend que les dahirs, arrêtés viziriels et avis : les arrêtés résidentiels et ceux du secrétaire général du
Protectorat (Caisse d'aide sociale, BO 1835 à 2228) n'y paraissent pas ; ne pas y chercher d'édition ar.
