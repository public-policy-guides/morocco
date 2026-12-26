# Plan — verser la gouvernance de la CNSS au volume « caisses » (décrets 2-87-738 et 2-92-965)

Architecte, 2026-12. Aucun `.qmd` écrit. Matériau : `structure-fr.yml`, `site/fr/caisses/index.qmd`
(90 lignes), `dispositifs/cotisations-cnss.yml`, `docs/notes/backlog.md` (l. 8, 81, 101-102, 121-123).

## 0. Constat

- Le volume `caisses` (partie IV, un seul chapitre `index.qmd`) est une ébauche **de données** :
  Présentation, Le plan du volume, « Les régimes de base, 2012-2023 » (ACAPS), « Les comptes de la CMR
  et de la CNSS, 2015-2024 » (fiches EEP), deux encadrés de champ. Aucune section ne parle de la caisse
  comme institution (organes, tutelle) ; aucun texte juridique n'y est cité.
- Domicile : la tutelle et le conseil d'administration concernent **l'institution**, pas un taux
  (`cotisations_sociales`) ni une prestation (`prestations_sociales`, `retraites`). Leur place est donc
  le volume `caisses` (« Les caisses et leurs régimes »).
- Ce qui a été lu (backlog l. 121-123, 101-102) :
  - 2-87-738 (BO 3940 p. 152, 2/5/1988) : art. 1, les attributions du ministre du travail au titre des art. 1, 6,
    10, 12, 29 et 30 [CORRIGÉ le 26/12 : « 80 » était une erreur de lecture ; image du BO 3940 p. 152] du dahir 1-72-184 passent au ministre de la santé publique ; art. 2, pouvoir de proposer
    concurremment (art. 3, 19, 20, 40, 41, 44, 68) ; art. 3, membres du conseil d'administration nommés par
    décret ; art. 4, comité (art. 8, 7e al.) ;
  - 2-92-965 (fr p. 191, ar p. 791-792) : abroge les art. 1-2 du 2-87-738 ; les attributions reviennent au
    ministre de l'emploi.
- Classement (documentaire) : ni l'un ni l'autre n'est une rupture d'un dispositif socio-fiscal. Ils ne
  changent ni le public, ni le financeur, ni les prestations. Ils déplacent l'autorité de tutelle, puis la
  rétablissent : ce sont des **étapes de gouvernance**. 2-92-965 **annule** en partie 2-87-738.
  Objet : **non relevé** (l'intitulé exact des deux décrets n'est pas au backlog ; ne pas déduire « pourquoi
  la santé » des effets).

## 1. Section, encadré ou ligne de tableau ?

| Option | Pour | Contre |
|---|---|---|
| **A. Section `##` « L'administration de la CNSS et sa tutelle »** dans `caisses/index.qmd` | Domicile juste ; elle peut ensuite accueillir le conseil d'administration, la tutelle financière et l'AMO confiée à la CNSS ; on peut y renvoyer depuis les autres volumes | Avec deux décrets seulement, la section serait maigre. Sans l'antécédent (dahir 1-72-184 d'origine, art. 1 et 6-12, non lus pour cet objet), elle commencerait à 1988, sans mise en place (r. 16) |
| **B. Encadré** (`callout-note`) « La tutelle de la CNSS passe à la santé publique, 1988-1992 » | Court, il colle au matériau lu ; on peut le verser tout de suite | Il n'a pas de section où se ranger : le volume n'a que des sections de données, et un encadré sur la tutelle dans « Les comptes de la CMR et de la CNSS » serait hors sujet. Ce serait un îlot |
| **C. Ligne dans un tableau chronologique existant** (réformes AF, `prestations_sociales` ; taux, `cotisations_sociales`) | Tableaux déjà là | **Hors sujet** : ces décrets ne changent aucun paramètre. L'art. 2 (pouvoir de proposer les décrets des art. 19, 20, 40, 41…) est de la procédure ; il n'a pas sa place dans un tableau de barème (l'économique avant le juridique) |
| **D. Registre seul** (étape au dispositif, sans prose) | Rien à rédiger | Le dépôt n'a pas de dispositif « CNSS (institution) » ; `cotisations-cnss.yml` n'est pas le bon support. Le texte resterait invisible |

**Recommandation : A, en version courte, montée en deux temps.**

1. Maintenant, créer la section avec deux éléments seulement :
   - une phrase d'antécédent, **à condition** que les art. 1 et 6-12 du dahir 1-72-184 aient été relus
     (corpus consolidé ACAPS déjà cité `acaps-dahir-1-72-184`, ou mieux BO 3121) ;
   - un petit tableau-registre « La tutelle de la CNSS, 1988-1992 : textes et articles », à trois colonnes
     (texte avec date et BO ; articles touchés du dahir 1-72-184 ; ce qui change). On y met deux lignes, 2-87-738 et
     2-92-965, avec les art. 3 et 4 du 2-87-738 sur la même ligne.
2. Plus tard, quand les pistes du § 3 auront été lues, la section s'étend : conseil d'administration, tutelle
   financière, gestion de l'AMO.

Si l'antécédent ne peut pas être relu avant le versement, se replier sur **B**, avec la même section `##`
réduite à l'encadré et à une phrase d'annonce (pas de section parente vide, C3). Ce choix reste réversible.

Désaccord possible : on peut juger qu'un épisode de quatre ans sans effet sur les paramètres ne mérite pas
d'être publié (option D). Ce plan retient A/B : le transfert de tutelle à la santé publique dit qui
proposait les décrets de taux et de prestations entre 1988 et 1992. Ce fait sert à la lecture des textes de
cette période, que le recueil cite déjà (taux 1993, AF 1991).

## 2. Emplacement exact

- **Fichier** : `site/fr/caisses/index.qmd`, en miroir dans `site/ar/caisses/index.qmd`.
- **Position** : nouvelle section **à la fin**, après l'encadré « Ces fiches n'ont pas le champ de l'ACAPS »
  qui clôt « Les comptes de la CMR et de la CNSS, 2015-2024 » (`#sec-caisses-eep`). L'institutionnel vient
  après les chiffres (l'économique avant le juridique).
- **Titre et ancre proposés** : `## L'administration de la CNSS et sa tutelle {#sec-caisses-cnss-tutelle}`
  (pas de « gouvernance » au titre si le texte ne l'emploie pas).
- **Corollaires** :
  - ajouter une puce à « Le plan du volume » (`#sec-caisses-plan`) ;
  - mettre à jour le `TODO` de la Présentation ;
  - mettre à jour la phrase « Ce volume est une ébauche… » : elle n'annonce que des chiffres.
- **Références** : clés BO 3940 (1988) et BO de 1992 (fr p. 191, ar p. 791-792) à créer par le
  bibliographe. Aucune n'existe encore.

## 3. Ce qu'il faut en plus pour que la section tienne (pistes, rien d'affirmé)

Au documentaliste. Ces pistes sont à vérifier, aucune n'est établie :

1. **Dahir 1-72-184, rédaction d'origine** (BO 3121, 1972) : les art. 1 et 6 à 12 (organes, tutelle,
   conseil d'administration, contrôle), et les art. 29 et 30 visés (« 80 » corrigé) par 2-87-738 art. 1. C'est l'antécédent
   obligatoire. Lire aussi l'art. 8 et son 7e al. (le comité de 2-87-738 art. 4).
2. **Dahir 1-59-148** (31/12/1959) : les organes de la caisse à l'origine, si le texte est trouvable. Il n'est
   connu aujourd'hui que par renvoi (`cotisations-cnss.yml`).
3. **Rédaction actuelle des art. 6-12** dans le consolidé au 3/3/2025 (`adala-dahir-1-72-184-2025`, déjà au
   dépôt). Ses notes de bas de page devraient donner les textes modificatifs de ces articles : c'est la voie
   la plus courte pour lister les réformes du conseil d'administration.
4. **Réformes possibles du conseil d'administration et de la tutelle**, à rechercher, sans rien supposer :
   - les décrets d'attributions du ministère chargé de l'emploi après 1992 ;
   - la loi 69-00 (contrôle financier de l'État sur les établissements publics, 2003), pour la tutelle
     financière ;
   - la loi 65-00 (AMO), pour la gestion de l'AMO confiée à la CNSS ;
   - les lois 2-91 (BO 4183 bis), 17-02 (2004) et 03-14 (2014) : vérifier si elles touchent les art. 6-12.
5. **Décret 2-92-965** :
   - son intitulé exact, sa date et son numéro de BO (le backlog dit « même BO de 1992 ») ;
   - l'ordre suivi : l'art. 2 rendu au ministre de l'emploi, ou simplement abrogé ? À relire avant rédaction.
6. **Intitulé officiel du 2-87-738** : à citer mot pour mot. Sinon, la section dira « objet non relevé ».

## Risques

- Une section ouverte à 1988 sans antécédent laisserait croire que la tutelle « naît » en 1988.
- Une phrase sur la raison du transfert à la santé publique serait une déduction : à proscrire, sauf exposé
  des motifs officiel.
- L'art. 2 (proposer « concurremment ») ne doit pas être rendu par « codécision » : il faut garder les mots
  du décret.
