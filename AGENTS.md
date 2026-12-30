# Consignes pour les agents — repères socio-fiscaux : Maroc

Renvois seulement : le contenu vit dans le README, les notes et le socle.

- **Démarrer une session** : `uv run ppg-session start .` (git du dépôt et de ses voisins, relais récents, taille de
  session ; réglages : `[session]` de `socle.toml`).
- **Backlog** : `docs/notes/backlog.md`. Tout report y va, jamais seulement dans la conversation.
- **Présentation** : `README.md`.
- **Sources** : registre, statuts, veille, index et corpus dans le dépôt de sources `~/data/policy-guides-sources/morocco`
  (repris de mena le 30/12, Q361 a), pas ici ; repérage des BO : `docs/notes/sources-bo.md`.
- **Structure** : `structure-<langue>.yml` ; `ppg-structure` en tire les `_quarto.yml` et l'accueil (ne pas les éditer).
- **Agents** : génériques du socle + propres au dépôt (`.pi/agents/`, `herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.claude/agents/`, `opencode.json`,
  `.pi/settings.json`). Convention : `../core/docs/conventions/socle-et-surcharges.md`.
- **Données d'enquête** : aucune analyse de lot dans ce dépôt public ; notes et fiche « données » du pays dans le dépôt
  privé roadmap, `docs/notes/donnees/morocco/` (décisions 3 b et Q134 a du 27/12), par PR que roadmap fusionne.

## Particularités du dépôt

- Python : toujours `uv run`.
- Deux langues, fr et ar : le texte arabe reprend le vocabulaire du BO en arabe (lu sur l'image) ; ce qui est forgé est
  consigné dans `docs/notes/relecture-ar.md` pour relecture par un locuteur. Ne rien inventer sans texte officiel.
- Dépôts voisins : `../core` (socle), `../tunisia`, modèle `openfisca/openfisca-morocco`, `ceq-maroc` (privé).
- Règles générales (sources, rendre compte, autonomie, commits, décisions à l'auteur) : `~/.pi/agent/AGENTS.md` et
  `../core/docs/conventions/rendre-compte.md`, sans copie ici.
