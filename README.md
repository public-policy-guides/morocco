# Morocco — tax and benefit guide

**Site: <https://public-policy-guides.github.io/morocco/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Morocco: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: early draft.
- **Read**: [Français](https://public-policy-guides.github.io/morocco/fr/) · [العربية](https://public-policy-guides.github.io/morocco/ar/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/morocco/issues).

## Français

Guide ouvert et sourcé de la législation fiscale et sociale du Maroc : ce que dit le droit, comment il a évolué, d’où vient chaque règle, avec renvoi aux textes officiels. État : première ébauche. Site : <https://public-policy-guides.github.io/morocco/>. Corrections et remarques bienvenues dans les *issues*.

## العربية

<div dir="rtl">

دليل مفتوح وموثَّق للتشريع الجبائي والاجتماعي في المغرب: ما ينصّ عليه القانون، وكيف تطوّر، ومن أين تأتي كلّ قاعدة، مع الإحالة إلى النصوص الرسمية. الحالة: مسودة أولى. الموقع: <https://public-policy-guides.github.io/morocco/>. نرحّب بالتصويبات والملاحظات عبر الـ *issues*.

</div>

## For maintainers (notes in French)

Recueil multi-volumes (fr, ar) sur les politiques sociales et fiscales : Maroc.
Bâti sur le cœur `socle-socio-fiscal` (shared core, private),
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Volumes : `cadre`, `compensation`, `fiscalite`, `cotisations_sociales`, `caisses`, `retraites`, `prestations_sociales`, `sante`, `consommation`.

### Rendu

```bash
uv sync --extra site
uv run socle-structurer --manifeste structure-fr.yml --racine site
uv run socle-assembler --manifeste structure-fr.yml --racine site
uv run socle-structurer --manifeste structure-ar.yml --racine site
uv run socle-assembler --manifeste structure-ar.yml --racine site
```

Le site assemblé est dans `local_site/`.

### Organisation

- `structure-<langue>.yml` : manifeste d'une édition (parties, volumes, chapitres).
- `site/<langue>/<volume>/` : un livre Quarto par volume.
- `glossaire.yml` : glossaire du recueil (annexes et infobulles des volumes).
- `docs/notes/backlog.md` : suivi des actions.

### Séries

Les séries des pages sont lues dans le corpus de `../sources-mena/corpus/maroc/` (non versionné)
et figées dans `data/series/` :

```bash
uv run --extra dev python scripts/series_ma.py   # contrôles comptables, 0 écart attendu
uv run --extra dev pytest -q tests
```
