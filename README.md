# Repères socio-fiscaux — Maroc

Recueil multi-volumes (fr, ar) sur les politiques sociales et fiscales : Maroc.
Bâti sur le cœur [`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal),
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Volumes : `cadre`, `compensation`, `fiscalite`, `cotisations_sociales`, `caisses`, `retraites`, `prestations_sociales`, `sante`, `consommation`.

## Rendu

```bash
uv sync --extra site
uv run socle-structurer --manifeste structure-fr.yml --racine site
uv run socle-assembler --manifeste structure-fr.yml --racine site
uv run socle-structurer --manifeste structure-ar.yml --racine site
uv run socle-assembler --manifeste structure-ar.yml --racine site
```

Le site assemblé est dans `local_site/`.

## Organisation

- `structure-<langue>.yml` : manifeste d'une édition (parties, volumes, chapitres).
- `site/<langue>/<volume>/` : un livre Quarto par volume.
- `glossaire.yml` : glossaire du recueil (annexes et infobulles des volumes).
- `docs/notes/backlog.md` : suivi des actions.

## Séries

Les séries des pages sont lues dans le corpus de `../sources-mena/corpus/maroc/` (non versionné)
et figées dans `data/series/` :

```bash
uv run --extra dev python scripts/series_ma.py   # contrôles comptables, 0 écart attendu
uv run --extra dev pytest -q tests
```
