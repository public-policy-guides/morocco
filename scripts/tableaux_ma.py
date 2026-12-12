"""Tableaux des pages, lus dans data/series/ (instantanés écrits par scripts/series_ma.py).

Aucun calcul : les tableaux reprennent les valeurs publiées. Appel depuis une page de volume ::

    import sys; sys.path.insert(0, "../../../scripts")
    import tableaux_ma as tm
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from IPython.display import Markdown

SERIES = Path(__file__).resolve().parent.parent / "data" / "series"
ESPACE = "\u202f"   # espace fine insécable (séparateur de milliers)


def lire(nom: str) -> pd.DataFrame:
    return pd.read_csv(SERIES / nom)


def nombre(v, decimales: int = 0) -> str:
    if pd.isna(v):
        return ""
    s = f"{v:,.{decimales}f}".replace(",", ESPACE).replace(".", ",")
    return s.replace("-", "−")


def markdown(df: pd.DataFrame, decimales: int = 0) -> Markdown:
    """Tableau Markdown : première colonne en libellé, les autres en nombres alignés à droite."""
    cols = list(df.columns)
    lignes = ["| " + " | ".join(str(c) for c in cols) + " |",
              "|" + "|".join([":--"] + ["--:"] * (len(cols) - 1)) + "|"]
    for _, r in df.iterrows():
        cellules = [str(r[cols[0]])] + [nombre(r[c], decimales) for c in cols[1:]]
        lignes.append("| " + " | ".join(cellules) + " |")
    return Markdown("\n".join(lignes))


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


def acaps(tableau: str) -> pd.DataFrame:
    d = lire("acaps-regimes-base.csv")
    d = d[d.tableau == tableau]
    t = d.pivot_table(index="regime", columns="annee", values="valeur_mdh", sort=False)
    t.columns = [str(c) for c in t.columns]
    t.index = [{"REGIMES INTERNES": "Régimes internes", "TOTAL": "Total"}.get(i, i) for i in t.index]
    return t.reset_index(names="Régime")
