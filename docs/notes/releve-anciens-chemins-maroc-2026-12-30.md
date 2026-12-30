# Relevé des anciens chemins du Maroc (30/12/2026, lecture seule) — pour la question d'accord (format Q359)

S = `~/data/policy-guides-sources`. Rien n'a été supprimé. Relevé par `find -type f`, `find -links 1`, ensembles
d'inodes comparés au nouveau chemin (`find -printf '%i'`, `comm`), `du --apparent-size`.

| Ancien chemin (gelé) | Fichiers | Taille apparente | Sans autre lien | Sans pendant (inode) au nouveau chemin | Nouveau chemin |
|---|---|---|---|---|---|
| S/mena/corpus/maroc | 422 | 781 Mo | 0 | 1 : `provenance.csv` (voir 1) | S/morocco/corpus/national-sources (INF-16, Q269 d) |
| S/morocco/corpus/jo | 12 739 | 30,8 Go | 0 | 0 | S/morocco/corpus/official-gazettes (Q208 a) |
| S/official-gazettes/morocco | 12 734 | 30,8 Go | 1 : `provenance.csv` (voir 2) | 1 : le même | S/morocco/corpus/official-gazettes (Q60 puis Q208 a) |

Place libérée par la suppression : ≈ 0 (mêmes inodes), sauf deux `provenance.csv` (54 ko et 2,5 Mo). Disque `/` à
96 % (45 Go libres) : sans effet.

1. `S/mena/corpus/maroc/provenance.csv` (219 lignes) : son autre lien est `/tmp/pgs-morocco-avant-pull/
   national-sources-provenance.csv` (copie de sécurité faite ce matin en débloquant le `pull`) ; le
   `corpus/national-sources/provenance.csv` actuel, recréé par git, a le **même contenu** (`diff` : 0 ligne).
2. `S/official-gazettes/morocco/provenance.csv` (12 748 lignes) contre `S/morocco/corpus/official-gazettes/
   provenance.csv` (12 748 lignes) : 7 lignes diffèrent ; l'ancien garde 5 échecs `URLError` de 1987 (BO ar 3870 bis,
   3871-3874) que le nouveau remplace par les captures réussies (PR sources-morocco #2), et 2 lignes de 1960/1972
   (BO 2465, 3121) au même fichier, même taille, même statut. Le nouveau contient tout l'ancien.
3. Non versionné, hors corpus : `S/mena/data/maroc/` (3 fichiers, 44 ko) — **copié** (pas déplacé) dans le dépôt
   morocco (`sources/series/depenses-fiscales-plf2026-{ir,tva}.csv`, `docs/notes/depenses-fiscales-plf2026.md`,
   sources-morocco#9) ; l'original peut partir avec le lot.
4. Liens symboliques : `~/projets/depot-sources-maroc → S/morocco` (dépôt entier, pas un ancien chemin) : à garder.
   Aucun `~/projets/jo-maroc`.
5. Index : `S/mena/corpus/index.db` indexe encore 184 PDF sous `maroc/` (ancien chemin) ; le guide lit désormais
   `S/morocco/corpus/index.db` (morocco#232). Après suppression : relancer `ppg-index --depot S/mena` (purge
   incrémentale, quelques secondes).

## Commandes exactes (session morocco, après accord ; `ppg-where` puis data-guard)

```bash
S=~/data/policy-guides-sources
ppg-where $S/mena/corpus/maroc $S/morocco/corpus/jo $S/official-gazettes/morocco $S/mena/data/maroc
rm -rf $S/mena/corpus/maroc $S/mena/data/maroc        # mena : le Maroc n'y garde rien
rm -rf $S/morocco/corpus/jo                           # ignoré par git (sources-morocco#6)
rm -rf $S/official-gazettes/morocco                   # dernier pays sous S/official-gazettes ?
rm -rf /tmp/pgs-morocco-avant-pull                    # copies de sécurité du 30/12
uv run --project ~/projets/public-policy-guides/core ppg-index --depot $S/mena   # purge des 184 entrées maroc/
```

`S/official-gazettes/` : vérifier qu'il ne reste aucun autre pays avant de supprimer le dossier parent (hors de cette
commande). `.gitignore` de sources-morocco : retirer la ligne `corpus/jo/` après coup (PR).

## MANIFEST (`~/data/MANIFEST.yml`, PR machine-config)

Entrées gelées à annoter « supprimé le … (accord de l'auteur) » : l. 142-144 (`official-gazettes/morocco`), l. 160-161
(`morocco/corpus/jo`), l. 165-166 (`mena/corpus/maroc`). Entrées à jour : l. 157-159 (`morocco/corpus/official-gazettes`),
l. 162-164 (`morocco/corpus/national-sources`).
