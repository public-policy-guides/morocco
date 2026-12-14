"""Tableaux des pages, lus dans data/series/ (instantanés écrits par scripts/series_ma.py).

Aucun calcul : les tableaux reprennent les valeurs publiées. Appel depuis une page de volume ::

    import sys; sys.path.insert(0, "../../../scripts")
    import tableaux_ma as tm
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from IPython.display import Markdown
from socle import figtools_riche as fr
from socle import quarto

RACINE = Path(__file__).resolve().parent.parent
SERIES = RACINE / "data" / "series"
_CATALOGUE: list[str] = []

# Langue de la page : dossier `site/<langue>/<volume>/` d'où Quarto exécute le code.
LIBELLES = RACINE / "data" / "libelles-ar.yml"
POLICE_AR = RACINE / "scripts" / "fonts" / "NotoNaskhArabic-Regular.ttf"  # licence OFL, comme le précis tunisien


def langue() -> str:
    parts = Path.cwd().parts
    for i in range(len(parts) - 2, -1, -1):
        if parts[i] == "site" and parts[i + 1] in ("fr", "ar"):
            return parts[i + 1]
    return "fr"


fr.set_lang_resolver(langue)
if POLICE_AR.exists():
    fr.set_font_ar(POLICE_AR)


def _libelles_ar() -> dict[str, str]:
    import yaml
    return yaml.safe_load(LIBELLES.read_text(encoding="utf-8")) or {}


def traduire(s: str) -> str:
    """Libellé de tableau ou de figure dans la langue de la page : table `data/libelles-ar.yml`
    (français → arabe) ; un libellé absent de la table reste en français. Les marques « * »
    des années sont gardées."""
    if langue() != "ar" or not isinstance(s, str):
        return s
    base = s.rstrip("*")
    return _libelles_ar().get(base, base) + s[len(base):]


def _traduire_df(df: pd.DataFrame) -> pd.DataFrame:
    if langue() != "ar":
        return df
    df = df.rename(columns={c: traduire(c) for c in df.columns})
    obj = df.select_dtypes(exclude="number").columns
    return df.assign(**{c: df[c].map(traduire) for c in obj})


def lire(nom: str) -> pd.DataFrame:
    return pd.read_csv(SERIES / nom)


def riche(df: pd.DataFrame, serie: str | tuple[str, ...], *, slug: str, caption: str, decimales: int = 0,
          fig=None, sources_md: str = "", note_lecture: str = "") -> Markdown:
    """Tableau riche du socle (onglets Données, Sources ; figure en tête si `fig`), provenance
    tirée de catalog.yml (`serie` : id du catalogue). Chunk `#| output: asis`. Numéroté
    `tbl-<slug>` sans figure, `fig-<slug>` avec."""
    if not _CATALOGUE:
        _CATALOGUE.extend(fr.charger_catalogue(RACINE / "catalog.yml"))
        _variantes_langue()
    nums = df.select_dtypes("number").columns
    df = df.assign(**{c: df[c].round(decimales) for c in nums})
    if decimales == 0:
        df = df.assign(**{c: df[c].astype("Int64") for c in nums})
    df = _traduire_df(df)
    return Markdown(quarto.figure_tabs(
        fig, df, slug=slug, caption=caption, series_ids=(serie,) if isinstance(serie, str) else tuple(serie), generated="{{< meta date >}}",
        sources_md=sources_md, note_lecture=note_lecture))


def _variantes_langue() -> None:
    """Champs `titre_ar`, `unite_ar`, `perimetre_ar` du catalogue (ignorés par `socle.serie`),
    ajoutés à la provenance déclarée : l'onglet Sources les lit dans la langue de la page."""
    import yaml
    for s in yaml.safe_load((RACINE / "catalog.yml").read_text(encoding="utf-8")):
        extra = {k: v for k, v in s.items() if k.endswith("_ar")}
        if extra:
            for sid in dict.fromkeys((s["id"], s["id"].replace(".", "-").replace("_", "-"))):
                fr.register_provenance(sid, **{**fr.meta(sid), **extra})


def figure(df: pd.DataFrame, *, ylabel: str, lignes: list[str] | None = None,
           en_colonnes: bool = False):
    """Courbes d'un tableau large. Par défaut une courbe par ligne (libellé en 1re colonne,
    années en colonnes) ; `en_colonnes` : une courbe par colonne, années en 1re colonne (les
    marques « * » des années sont ôtées). `lignes` : libellés à tracer (toutes sinon)."""
    t = df.set_index(df.columns[0])
    if not en_colonnes:
        t = t.T
    t.index = [int(str(a).rstrip("*")) for a in t.index]
    cols = lignes or list(t.columns)
    if POLICE_AR.exists():
        fr.apply_lang_font()
    return quarto.figure_series(list(t.index),
                                {fr.fig_text(traduire(c.strip())): list(t[c]) for c in cols},
                                xlabel=fr.fig_text(traduire("Année")), ylabel=fr.fig_text(ylabel))


def hcp(nom: str, codes: list[tuple[str, str, str]] | None = None, compte: str | None = None,
        libelles: dict[tuple[str, str], str] | None = None) -> pd.DataFrame:
    """Tableau HCP (format long) en large : une ligne par (côté, code, opération), années en
    colonnes. `codes` : liste de (côté, code, opération) à garder, dans cet ordre."""
    df = lire(nom)
    if compte:
        df = df[df["compte"] == compte]
    df = df.assign(cle=list(zip(df["cote"].fillna(""), df["code"].fillna(""),
                                df["operation"])))
    large = df.pivot_table(index="cle", columns="annee", values="valeur_mdh", sort=False)
    if codes:
        large = large.loc[[c for c in codes if c in large.index]]
    libelles = libelles or {}
    large.index = [libelles.get((c[1], c[2]), c[2])
                   for c in large.index]
    large.columns = [str(a) for a in large.columns]
    return large.reset_index(names="Opération")


EDITIONS_S13 = [("Tableur B441", "hcp-b441"),
                ("Comptes des secteurs institutionnels 2022", "hcp-secteurs-2022"),
                ("Comptes nationaux provisoires 2024", "hcp-provisoires-2024"),
                ("Comptes des secteurs institutionnels 2025", "hcp-secteurs-2025")]
COURTS = {"Tableur B441": "Tableur (2014-2020)",
          "Comptes des secteurs institutionnels 2022": "Secteurs 2022",
          "Comptes nationaux provisoires 2024": "Provisoires 2024",
          "Comptes des secteurs institutionnels 2025": "Secteurs 2025"}


def s13_editions(code: str, cote: str) -> pd.DataFrame:
    """Une opération des administrations publiques (S.13), une colonne par édition du HCP :
    les révisions se lisent d'une colonne à l'autre. 2024 : semi-définitif ; 2025 : provisoire."""
    x = lire("hcp-b441-administrations-publiques.csv")
    x = x[(x.code == code) & (x.cote == cote)
          & (x.compte == "Compte de distribution secondaire du revenu")].assign(
        edition="Tableur B441")
    p = lire("hcp-s13-distribution-secondaire-pdf.csv")
    p = p[(p.code == code) & (p.cote == cote)]
    d = pd.concat([x[["edition", "annee", "valeur_mdh"]], p[["edition", "annee", "valeur_mdh"]]])
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh")
    t = t[[e for e, _ in EDITIONS_S13 if e in t.columns]].rename(columns=COURTS)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


EDITIONS_S14 = ["Base 2014, tableur B451"] + [f"Comptes des secteurs institutionnels {a}"
                                               for a in (2022, 2023, 2024, 2025)]
COURTS_S14 = {"Base 2014, tableur B451": "Tableur (2014-2020)",
              **{f"Comptes des secteurs institutionnels {a}": f"Secteurs {a}"
                 for a in (2022, 2023, 2024, 2025)}}
SOURCES_S14 = ("HCP, tableau B451 [@hcp-b451] ; comptes des secteurs institutionnels 2022 "
               "[@hcp-secteurs-2022], 2023 [@hcp-secteurs-2023], 2024 [@hcp-secteurs-2024] et 2025 "
               "[@hcp-secteurs-2025].")


def s14_editions(code: str, cote: str) -> pd.DataFrame:
    """Une opération des ménages (S.14), compte de distribution secondaire du revenu, une
    colonne par édition du HCP (jamais raccordées). 2024 : semi-définitif ; 2025 : provisoire."""
    d = lire("hcp-s14-distribution-secondaire.csv")
    d = d[(d.code == code) & (d.cote == cote)]
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh")
    t = t[[e for e in EDITIONS_S14 if e in t.columns]].rename(columns=COURTS_S14)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


def s1_editions(code: str, compte: str = "production") -> pd.DataFrame:
    """Une opération de l'économie totale (S.1), comptes de production ou d'exploitation (`compte` :
    mot du titre du compte), une colonne par édition « secteurs » du HCP (2020-2025)."""
    d = lire("hcp-s1-production-exploitation-pdf.csv")
    d = d[(d.code == code) & d.compte.str.contains(compte)]
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh", aggfunc="first")
    t = t[[e for e in EDITIONS_S14 if e in t.columns]].rename(columns=COURTS_S14)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


SOURCES_S1 = ("HCP, comptes des secteurs institutionnels 2022 [@hcp-secteurs-2022], 2023 "
              "[@hcp-secteurs-2023], 2024 [@hcp-secteurs-2024] et 2025 [@hcp-secteurs-2025], comptes "
              "de l'économie totale.")


EMPLOIS_LIBELLES = {"P.3": "Consommation finale", "P.51": "FBCF", "P.52": "Variation des stocks",
                    "P.53": "Objets de valeur", "P.6": "Exportations", "P.7": "Importations",
                    "B.1": "PIB"}


def emplois_editions() -> pd.DataFrame:
    """Emplois du PIB (S.1, reste du monde) et PIB (B.1 de S.1), une ligne par édition « secteurs »
    du HCP et par année : valeurs lues, éditions jamais raccordées."""
    e = lire("hcp-emplois-pib-pdf.csv")[["edition", "annee", "code", "valeur_mdh"]]
    p = lire("hcp-s1-production-exploitation-pdf.csv")
    p = p[(p.code == "B.1") & p.compte.str.contains("production")][["edition", "annee", "code", "valeur_mdh"]]
    t = pd.concat([e, p]).pivot_table(index=["edition", "annee"], columns="code",
                                      values="valeur_mdh", aggfunc="first")
    t = t[list(EMPLOIS_LIBELLES)].rename(columns=EMPLOIS_LIBELLES).reset_index()
    t["edition"] = t.edition.map(COURTS_S14)
    t["annee"] = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.annee]
    return t.rename(columns={"edition": "Édition", "annee": "Année"})


def acaps(tableau: str) -> pd.DataFrame:
    d = lire("acaps-regimes-base.csv")
    d = d[d.tableau == tableau]
    t = d.pivot_table(index="regime", columns="annee", values="valeur_mdh", sort=False)
    t.columns = [str(c) for c in t.columns]
    t.index = [{"REGIMES INTERNES": "Régimes internes", "TOTAL": "Total"}.get(i, i) for i in t.index]
    return t.reset_index(names="Régime")


def scrt_compensation() -> pd.DataFrame:
    """Ligne « Compensation » de la SCRT : une ligne par année réalisée, une colonne par édition
    de décembre (les prévisions de loi de finances sont écartées)."""
    d = lire("mef-scrt-compensation.csv")
    d = d[d.colonne.str.fullmatch(r"\d{4}")]
    t = d.pivot_table(index="colonne", columns="edition", values="valeur_mdh", sort=False)
    t = t[sorted(t.columns, key=lambda e: int(e.split()[-1]))]
    t.columns = [f"SCRT {e}" for e in t.columns]
    return t.reset_index(names="Année")


PRODUITS = {"butane": "Gaz butane", "sucre_consommation": "Sucre (consommation)",
            "sucre_importation": "Sucre brut (importation)",
            "ble_farine": "Blé tendre et farine nationale"}


def compensation_produits() -> pd.DataFrame:
    """Charge par produit (milliards de DH), édition PLF 2027 ; butane 2012-2014 lu dans
    l'édition PLF 2026 (les deux éditions concordent sur les années communes). Prévisions
    janvier-août écartées."""
    d = lire("mef-compensation-produits.csv")
    d = d[d.statut.isna() | (d.statut == "")]
    d = d[(d.edition == "PLF 2027") | ((d.produit == "butane") & (d.annee < 2015))]
    t = d.pivot_table(index="produit", columns="annee", values="valeur_mmdh", sort=False)
    t = t.loc[[p for p in PRODUITS if p in t.index]]
    t.index = [PRODUITS[p] for p in t.index]
    t.columns = [str(c) for c in t.columns]
    return t.reset_index(names="Produit")


CACHE = RACINE / "data" / "seriescache"
REGIMES_EEP = {"cmr": "CMR", "cnss-rg": "CNSS, régime général", "cnss-amo": "CNSS, AMO"}
POSTES_EEP = {"cotisations": "cotisations et contributions", "prestations": "pensions et prestations",
              "solde": "solde technique"}


def eep_series(regime: str) -> list[str]:
    """Ids catalogue des trois relevés d'un régime (fiches EEP)."""
    return [f"ma.eep_{regime.replace('-', '_')}_{p}" for p in POSTES_EEP]


def eep_caisses(regime: str) -> pd.DataFrame:
    """Fiche signalétique d'une caisse (rapport EEP annexé au PLF) : cotisations, prestations,
    solde technique, une colonne par année (relevés data/releves/, cache data/seriescache/)."""
    lignes = {}
    for p, lib in POSTES_EEP.items():
        c = pd.read_csv(CACHE / f"ma-eep-{regime}-{p}.csv")
        lignes[lib[0].upper() + lib[1:]] = dict(zip(c.periode.astype(str), c.valeur))
    return pd.DataFrame(lignes).T.reset_index(names=REGIMES_EEP[regime])


def cns(tableau: str) -> pd.DataFrame:
    """Comptes nationaux de la santé 2022, tableau 2.2, 4.1 ou 4.2, tel qu'imprimé."""
    d = pd.read_csv(SERIES / "ms-cns-2022.csv", dtype={"tableau": str, "groupe": str},
                    keep_default_na=False)
    d = d[d.tableau == tableau]
    if tableau == "2.2":
        m = d[d.colonne == "montant"].reset_index(drop=True)
        t = pd.DataFrame({"groupe": m.groupe.replace("", "Ensemble"), "poste": m.poste,
                          "montant": m.valeur, "part": d[d.colonne == "part"].valeur.to_numpy()})
        return t.rename(columns={"groupe": "Mode de financement", "poste": "Financeur",
                                 "montant": "Millions de dirhams", "part": "Part (%)"})
    noms = {"adherents": "Adhérents", "ayants_droit": "Ayants droit", "beneficiaires": "Bénéficiaires",
            "beneficiaires_par_adherent": "Bénéficiaires par adhérent",
            "part_population": "Part de la population (%)",
            "prestations": "Prestations", "administration": "Administration", "total": "Total",
            "prestations_par_beneficiaire": "Prestations par bénéficiaire"}
    t = d.pivot_table(index="poste", columns="colonne", values="valeur", sort=False)
    t = t[[c for c in noms if c in t.columns]]
    if tableau == "4.2":   # dirhams → millions de dirhams, sauf la colonne par bénéficiaire
        for c in ("prestations", "administration", "total"):
            t[c] = t[c] / 1e6
    for c in ("adherents", "ayants_droit", "beneficiaires", "prestations_par_beneficiaire"):
        if c in t.columns:
            t[c] = t[c].round().astype("Int64")
    return t.rename(columns=noms).reset_index(names="Organisme")


ENNVM_GROUPES_COURTS = {
    "4": "4-Logement, eau, électricité, gaz et combustibles",
    "5": "5-Ameublement et équipement ménager",
    "13": "13-Soins personnels, protection sociale, divers",
    "14": "14-Paiements fiscaux, transferts, remboursements de prêts",
}


def _groupe_court(g: str) -> str:
    if g.startswith("Dépense annuelle"):
        return "Dépense annuelle par personne"
    return ENNVM_GROUPES_COURTS.get(g.split("-")[0], g.replace(" (S)", ""))


def ennvm(tableau: str, mesure: str, milieu: str = "Ensemble") -> pd.DataFrame:
    """ENNVM 2022/2023 : DAMP (DH) ou coefficients budgétaires (%) par groupe ; SD 01 par milieu,
    SD 12 par quintile de dépense du `milieu` (National, Urbain, Rural)."""
    d = lire("hcp-ennvm-2022-structure.csv")
    d = d[(d.tableau == tableau) & (d.mesure == mesure) & (d.milieu == milieu)]
    t = d.pivot_table(index="groupe", columns="categorie", values="valeur", sort=False)
    t = t[list(dict.fromkeys(d.categorie))]
    t.index = [_groupe_court(g) for g in t.index]
    t.columns.name = None
    return t.reset_index(names="Groupe de dépense")
