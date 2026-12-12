"""Séries du Maroc, figées dans data/series/ depuis le corpus de sources-mena.

Valeurs LUES dans les documents, jamais calculées ; les sommes ne servent qu'aux contrôles
(écart toléré : l'arrondi de la publication, 1 à 2 millions de DH par terme).

    uv run python scripts/series_ma.py            # écrit data/series/*.csv, affiche les contrôles
    CORPUS_MAROC=/chemin uv run python scripts/series_ma.py

Sources (corpus de sources-mena, corpus/maroc/, registre sources/registre.yml, statut « verifie ») :
- HCP, comptes nationaux base 2014 (xlsx) : B111 ressources et emplois de biens et services,
  B441 comptes non financiers des administrations publiques (S.13) ;
- TGR, Bulletin mensuel de statistiques des finances publiques (BMSFP), décembre 2025, p. 3 :
  recettes ordinaires BRUTES (avant remboursements, dégrèvements et restitutions) ;
- MEF (DTFE), Situation des charges et ressources du Trésor (SCRT), décembre 2021 à 2024,
  « Détail des recettes ordinaires » : recettes NETTES (des remboursements, dégrèvements et
  restitutions) et hors TVA des collectivités territoriales. Autre périmètre que le BMSFP (brut,
  hors TVA des collectivités) : ne pas mélanger les deux bases.
"""

from __future__ import annotations

import csv
import os
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
CORPUS = Path(os.environ.get("CORPUS_MAROC", RACINE.parent / "sources-mena" / "corpus" / "maroc"))
SORTIE = RACINE / "data" / "series"


# ── HCP (xlsx) ──────────────────────────────────────────────────────────────────

def lire_hcp(fichier: str) -> list[dict]:
    """Tableau HCP en format long : compte, côté, code, opération, année, valeur (millions de DH)."""
    df = pd.read_excel(CORPUS / fichier, header=None)
    entete = next(i for i in range(len(df)) if str(df.iloc[i, 1]).strip() == "Code")
    annees = {j: int(float(df.iloc[entete, j])) for j in range(3, df.shape[1])
              if pd.notna(df.iloc[entete, j])}
    compte, cote, lignes = "", "", []
    for i in range(entete + 1, len(df)):
        code, op = df.iloc[i, 1], df.iloc[i, 2]
        op = str(op).strip() if pd.notna(op) else ""
        if not op and pd.isna(code):
            continue   # lignes sans libellé ni code (reliquats en bas de feuille B441) : écartées
        valeurs = {a: df.iloc[i, j] for j, a in annees.items() if pd.notna(df.iloc[i, j])}
        if not valeurs:
            if op in ("Ressources", "Emplois"):
                cote = op.lower()
            elif op:
                compte, cote = op, ""
            continue
        for a, v in valeurs.items():
            lignes.append({"source": fichier, "compte": compte, "cote": cote,
                           "code": str(code).strip() if pd.notna(code) else "", "operation": op,
                           "annee": a, "valeur_mdh": int(round(float(v)))})
    return lignes


# ── Tableaux PDF (couche texte) ─────────────────────────────────────────────────

def _texte(pdf: str) -> list[list[str]]:
    """Pages du PDF (pdftotext -layout), découpées en lignes."""
    out = subprocess.run(["pdftotext", "-layout", str(CORPUS / pdf), "-"], check=True,
                         capture_output=True, text=True).stdout
    return [p.splitlines() for p in out.split("\f")]


_NOMBRE = re.compile(r"^-?\d{1,3}(?:[ .]\d{3})*$")


def _colonnes(ligne: str) -> tuple[str, list[str]]:
    """(libellé, cellules) d'une ligne de tableau : cellules séparées par 2 espaces ou plus."""
    morceaux = [m.strip() for m in re.split(r"\s{2,}", ligne.strip()) if m.strip()]
    return (morceaux[0], morceaux[1:]) if morceaux else ("", [])


def _nombre(cellule: str) -> int:
    return int(cellule.replace(" ", "").replace(".", ""))


def lire_tableau(pdf: str, titre: str, postes: dict[str, str], colonnes: list[str],
                 n_lignes: int = 60, facultatifs: dict[str, str] | None = None) -> list[dict]:
    """Lit, sur la page qui porte `titre`, les lignes dont le libellé normalisé commence par une
    clé de `postes` ; les `len(colonnes)` premières cellules numériques sont rendues."""
    for no, lignes in enumerate(_texte(pdf), 1):
        debut = next((i for i, l in enumerate(lignes) if l.strip().startswith(titre)), None)
        if debut is None:
            continue
        lus, out = set(), []
        tous = {**postes, **(facultatifs or {})}
        for l in lignes[debut:debut + n_lignes]:
            lib, cells = _colonnes(l)
            lib_n = re.sub(r"\(\d\)|\(\*+\)|\s+", " ", lib).strip().rstrip(" :").lower()
            poste = next((p for k, p in tous.items() if lib_n == k.lower()), None)
            if poste is None or poste in lus:
                continue
            nums = [c for c in cells if _NOMBRE.match(c)][:len(colonnes)]
            if len(nums) < len(colonnes):
                continue
            lus.add(poste)
            for col, c in zip(colonnes, nums):
                out.append({"source": pdf, "page_pdf": no, "poste": poste, "colonne": col,
                            "valeur_mdh": _nombre(c)})
        manquants = set(postes.values()) - lus
        if manquants:
            raise ValueError(f"{pdf} p. {no} : postes non lus {sorted(manquants)}")
        return out
    raise ValueError(f"{pdf} : titre « {titre} » introuvable")


BMSFP_POSTES = {
    "RECETTES FISCALES": "recettes_fiscales", "IMPÔTS DIRECTS": "impots_directs",
    "Taxe Professionnelle": "taxe_professionnelle", "Impôt sur les Sociétés": "is",
    "Impôt sur le Revenu": "ir", "Taxe d’Habitation": "taxe_habitation",
    "Contribution Sociale de Solidarité sur les bénéfices": "css_benefices",
    "Majorations de retard": "majorations", "Taxe aérienne pour solid. et promot. Touristique":
    "taxe_aerienne", "Autres": "autres_directs", "DROITS DE DOUANE": "droits_douane",
    "IMPÔTS INDIRECTS": "impots_indirects", "TAXES INTERIEURES DE CONSOMMATION": "tic",
    "Tabacs manufacturés": "tic_tabacs", "Produits énergétiques": "tic_energie",
    "TAXE SUR LA VALEUR AJOUTEE": "tva", "à l’intérieur": "tva_interieur",
    "à l’importation": "tva_importation", "DROITS D’ENREGISTREMENT ET TIMBRE": "enregistrement",
}
# « Autres » apparaît deux fois (impôts directs, puis TIC) : le premier est pris ; « autres TIC »
# s'obtient comme reste dans le contrôle, il n'est pas publié ici.

SCRT_POSTES = {
    "RECETTES FISCALES": "recettes_fiscales", "Impôts directs": "impots_directs",
    "Impôt sur les sociétés (I.S)": "is", "Impôt sur le revenu ( I.R)": "ir",
    "Autres impôts directs": "autres_directs", "Impôts indirects": "impots_indirects",
    "Taxe sur la valeur ajoutée (T.V.A)": "tva", "(Intérieure)": "tva_interieur",
    "(Importation)": "tva_importation", "Taxe intérieure de consommation (T.I.C)": "tic",
    "(Tabacs)": "tic_tabacs", "(Produits énergétiques)": "tic_energie",
    "Droits de douane (D.D)": "droits_douane", "Enregistrement et timbre (D.E.T)": "enregistrement",
}
# Détail des impôts directs : publié jusqu'à l'édition 2023, regroupé en « Autres » en 2024.
SCRT_FACULTATIFS = {
    "Taxe professionnelle": "taxe_professionnelle",
    "Contribution de solidarité sur les bénéfices": "css_benefices",
    "Contribution sociale de solidarité sur les bénéfices": "css_benefices",
    "Taxe urbaine/d'habitation": "taxe_habitation", "Taxe d'habitation": "taxe_habitation",
    "Majorations": "majorations",
    "Taxe aérienne pour la solidarité et la promotion touristique": "taxe_aerienne",
}

CONTROLES = {   # total = somme des termes (millions de DH)
    "bmsfp": [("recettes_fiscales", ["impots_directs", "droits_douane", "impots_indirects",
                                     "enregistrement"]),
              ("impots_directs", ["taxe_professionnelle", "is", "ir", "taxe_habitation",
                                  "css_benefices", "majorations", "taxe_aerienne",
                                  "autres_directs"]),
              ("impots_indirects", ["tic", "tva"]),
              ("tva", ["tva_interieur", "tva_importation"])],
    "scrt": [("recettes_fiscales", ["impots_directs", "impots_indirects", "droits_douane",
                                    "enregistrement"]),
             ("impots_directs", ["taxe_professionnelle", "is", "ir", "css_benefices",
                                 "taxe_habitation", "majorations", "taxe_aerienne",
                                 "autres_directs"]),
             ("impots_indirects", ["tva", "tic"]),
             ("tva", ["tva_interieur", "tva_importation"])],
}


def controler(lignes: list[dict], regles, tolerance: int = 3) -> list[str]:
    ecarts = []
    cles = sorted({(l["source"], l["colonne"]) for l in lignes})
    for src, col in cles:
        v = {l["poste"]: l["valeur_mdh"] for l in lignes if (l["source"], l["colonne"]) == (src, col)}
        for total, termes in regles:
            if total in v and any(t in v for t in termes):
                e = v[total] - sum(v.get(t, 0) for t in termes)   # termes absents : non publiés
                if abs(e) > tolerance:
                    ecarts.append(f"{src} [{col}] {total} − Σ = {e}")
    return ecarts


# Comptes des administrations publiques (S.13) en PDF, base 2014 : compte de distribution
# secondaire du revenu (premier bloc Ressources / Emplois de la page). (fichier, page, édition)
HCP_PDF_S13 = [("hcp-cn-secteurs-2022-fr.pdf", 20, "Comptes des secteurs institutionnels 2022"),
               ("hcp-cn-prov-2024-fr.pdf", 46, "Comptes nationaux provisoires 2024"),
               ("hcp-cn-secteurs-2025-fr.pdf", 21, "Comptes des secteurs institutionnels 2025")]
CODES_S13 = {("ressources", "D.5"), ("ressources", "D.61"), ("emplois", "D.62")}


def lire_s13_pdf(pdf: str, page: int, edition: str) -> list[dict]:
    lignes = _texte(pdf)[page - 1]
    entete = next(l for l in lignes if "Code" in l and "Opérations" in l)
    annees = re.findall(r"(20\d\d)(\*{0,2})", entete)
    cote, vus, out = "", 0, []
    for l in lignes:
        t = l.strip()
        if t in ("Ressources", "Emplois"):
            vus += t == "Ressources"
            if vus > 1:
                break   # fin du compte de distribution secondaire
            cote = t.lower()
            continue
        m = re.match(r"(D\.\d+)\s+(.+?)\s{2,}(.+)$", t)
        if not m or (cote, m.group(1)) not in CODES_S13:
            continue
        nums = [c for c in re.split(r"\s{2,}", m.group(3)) if _NOMBRE.match(c)]
        if len(nums) != len(annees):
            raise ValueError(f"{pdf} p. {page} : {m.group(1)} : {nums} pour {annees}")
        for (a, etoiles), c in zip(annees, nums):
            out.append({"source": pdf, "edition": edition, "page_pdf": page, "cote": cote,
                        "code": m.group(1), "operation": m.group(2).strip(), "annee": int(a),
                        "statut": {"": "", "*": "*", "**": "**"}[etoiles],
                        "valeur_mdh": _nombre(c)})
    if len({(l["cote"], l["code"]) for l in out}) != len(CODES_S13):
        raise ValueError(f"{pdf} p. {page} : codes lus {sorted({l['code'] for l in out})}")
    return out


# ACAPS, Rapport sur la prévoyance sociale 2023, p. 26 : tableaux 10 (cotisations) et 11
# (prestations) des régimes de base, millions de DH, 2012-2023. Le libellé « REGIMES INTERNES »
# est imprimé sur deux lignes, de part et d'autre des valeurs.
ACAPS_PS = ("acaps-rapport-prevoyance-sociale-2023-fr.pdf", 26)
ACAPS_TABLEAUX = {"Tableau 10.": "cotisations", "Tableau 11.": "prestations"}
_DECIMAL = re.compile(r"^\d{1,3}(?:\.\d{3})*,\d$")


def lire_acaps_regimes_base() -> list[dict]:
    pdf, page = ACAPS_PS
    lignes = _texte(pdf)[page - 1]
    out, tableau, annees = [], None, []
    for l in lignes:
        t = l.strip()
        tab = next((v for k, v in ACAPS_TABLEAUX.items() if t.startswith(k)), None)
        if t.startswith("Tableau"):
            tableau, annees = tab, []
            continue
        if tableau is None:
            continue
        if re.fullmatch(r"(20\d\d\s+)+20\d\d", t):
            annees = [int(a) for a in t.split()]
            continue
        lib, cells = _colonnes(l)
        if _DECIMAL.match(lib):
            lib, cells = "REGIMES INTERNES", [lib] + cells
        nums = [c for c in cells if _DECIMAL.match(c)]
        if not annees or len(nums) != len(annees):
            continue
        for a, c in zip(annees, nums):
            out.append({"source": pdf, "page_pdf": page, "tableau": tableau, "regime": lib,
                        "annee": a, "valeur_mdh": float(c.replace(".", "").replace(",", "."))})
    return out


def controler_acaps(lignes: list[dict], tolerance: float = 0.3) -> list[str]:
    ecarts = []
    for tab in ACAPS_TABLEAUX.values():
        for a in sorted({l["annee"] for l in lignes}):
            v = {l["regime"]: l["valeur_mdh"] for l in lignes
                 if l["tableau"] == tab and l["annee"] == a}
            e = v.get("TOTAL", 0) - sum(x for r, x in v.items() if r != "TOTAL")
            if len(v) != 5 or abs(e) > tolerance:
                ecarts.append(f"ACAPS {tab} {a} : {len(v)} régimes, TOTAL − Σ = {e:.1f}")
    return ecarts


def ecrire(nom: str, lignes: list[dict]) -> None:
    SORTIE.mkdir(parents=True, exist_ok=True)
    with open(SORTIE / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)
    print(f"{nom} : {len(lignes)} valeurs")


def main() -> int:
    ecrire("hcp-b111-ressources-emplois.csv", lire_hcp("hcp-cn-agreg-pib-2014-b111.xlsx"))
    ecrire("hcp-b441-administrations-publiques.csv", lire_hcp("hcp-cn-adm-publiques-2014-b441.xlsx"))

    ecrire("hcp-s13-distribution-secondaire-pdf.csv",
           [l for f, pg, ed in HCP_PDF_S13 for l in lire_s13_pdf(f, pg, ed)])

    bmsfp = lire_tableau("tgr-bmsfp-2025-12-fr.pdf", "RECETTES ORDINAIRES", BMSFP_POSTES,
                         ["2024", "LF 2025", "2025"])
    for l in bmsfp:
        l["edition"] = "décembre 2025"
    scrt = []
    for an in (2021, 2022, 2023, 2024):
        lus = lire_tableau(f"mef-scrt-{an}-12-fr.pdf", "DETAIL DES RECETTES ORDINAIRES",
                           SCRT_POSTES, [str(an - 1), f"LF {an}", str(an)],
                           facultatifs=SCRT_FACULTATIFS)
        for l in lus:
            l["edition"] = f"décembre {an}"
        scrt += lus
    acaps = lire_acaps_regimes_base()
    ecrire("acaps-regimes-base.csv", acaps)
    ecarts = controler_acaps(acaps) + controler(bmsfp, CONTROLES["bmsfp"]) + controler(scrt, CONTROLES["scrt"])
    ecrire("tgr-bmsfp-recettes-brutes.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in bmsfp])
    ecrire("mef-scrt-recettes-nettes.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in scrt])
    for e in ecarts:
        print(f"ÉCART : {e}")
    print(f"contrôles : {len(ecarts)} écart(s)")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
