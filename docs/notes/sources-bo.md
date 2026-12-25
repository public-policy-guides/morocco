# Où sont les Bulletins officiels (BO) marocains (décision de Mahdi du 2026-12-25)

Les sources législatives du pays vivent dans `~/data/policy-guides-sources/` (variable `POLICY_GUIDES_SOURCES`
quand elle est définie), **à part des microdonnées** (le reste de `~/data`). Lire les BO là ; n'y écrire que sur
accord de Mahdi, et par la collecte, pas par copie à la main.

| Lieu | Contenu | Usage |
|---|---|---|
| `~/data/policy-guides-sources/official-gazettes/morocco/pdf/<ar\|fr>/<année>/BO_<n°>_<Ar\|Fr\|ar\|fr>.pdf` | **Collecte des BO** (≈ 4 940 PDF au 2026-12-25 : fr et ar de 2026 à 1987 en remontant). `provenance.csv` (url, chemin, taille, date, sha256), `collecte.log`, `mesures.csv`. Casse variable (`BO_7036_Ar.pdf`, `bo_4432_fr.pdf`, `.PDF`) : chercher avec `find -iname`. | **Premier lieu de lecture** d'un BO. |
| `~/data/policy-guides-sources/morocco/` | BO isolés (`BO_*.pdf`), éditions du CGI, textes coordonnés de la loi 47-06, bulletins TGR des finances locales ; `SHA256SUMS`, notes de capture. | Pièces capturées avant la collecte. |
| `~/data/policy-guides-sources/mena/corpus/maroc/` | Corpus de sources-mena (rapports, consolidés ACAPS/Adala, quelques BO) ; registre `mena/sources/registre.yml` (statuts). | Sources non législatives et statuts. |

Trous connus (2026-12-25) : la collecte s'est arrêtée en 1987 (ar) sur 5 échecs réseau consécutifs ; les BO antérieurs
manquent (p. ex. **BO 3121 de 1972**, dahir 1-72-184 ; **BO 3389 bis de 1977**, RCAR). À reprendre par la collecte (dépôt
de sources), pas à la main. En attendant, lecture ponctuelle depuis sgg.gov.ma dans `/tmp`.

Repérage (jamais cité) : API du journal openmoroccangovernment (`/entries?filter[textNumber]=1.72.184`, numéros avec points),
références datées d'openfisca-morocco (`docs/notes/revue-openfisca/references-openfisca-morocco-*.csv`), Legimaroc au
navigateur seulement. URL officielles : `http://www.sgg.gov.ma/BO/bo_<fr|ar>/<année>/BO_<n°>_<fr|ar>.pdf` (http ; `-bis`
pour les numéros bis) ; BO récents : `https://www.sgg.gov.ma/BO/FR/2873/<année>/BO_<n°>_Fr.pdf` (motif de provenance.csv).

Pièges de lecture : BO ar anciens sans couche texte → `pdftoppm -r 110 -f N -l N -png` et lire l'image ; page imprimée ≠
page PDF (noter les deux) ; l'édition fr (traduction officielle) paraît parfois après l'édition ar, sous un autre numéro
(décret 2-20-935 : BO ar 7014, BO fr 7036).
