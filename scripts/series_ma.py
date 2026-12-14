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
CORPUS = Path(os.environ.get("CORPUS_MAROC", RACINE.parent.parent / "sources-mena" / "corpus" / "maroc"))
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


# Comptes des ménages (S.14) en PDF, base 2014 : compte de distribution secondaire du revenu,
# toutes les lignes (B.5, D.62, D.7 reçus ; D.5, D.61, D.7 versés ; B.6). (fichier, page, édition)
HCP_PDF_S14 = [("hcp-cn-secteurs-2022-fr.pdf", 23, "Comptes des secteurs institutionnels 2022"),
               ("hcp-cn-secteurs-2023-fr.pdf", 24, "Comptes des secteurs institutionnels 2023"),
               ("hcp-cn-secteurs-2024-fr.pdf", 25, "Comptes des secteurs institutionnels 2024"),
               ("hcp-cn-secteurs-2025-fr.pdf", 24, "Comptes des secteurs institutionnels 2025")]


def lire_s14_pdf(pdf: str, page: int, edition: str) -> list[dict]:
    lignes = _texte(pdf)[page - 1]
    debut = next(i for i, l in enumerate(lignes) if "Compte de distribution secondaire du revenu" in l)
    entete = next(l for l in lignes[:debut][::-1] if "Code" in l and "Opérations" in l)
    annees = re.findall(r"(20\d\d)(\*{0,2})", entete)
    cote, out = "", []
    for l in lignes[debut + 1:]:
        t = l.strip()
        if t.startswith("Compte"):
            break
        if t in ("Ressources", "Emplois"):
            cote = t.lower()
            continue
        m = re.match(r"([BD]\.\d+)\s+(.+?)\s{2,}(.+)$", t)
        if not m:
            continue
        nums = [c for c in re.split(r"\s{2,}", m.group(3)) if _NOMBRE.match(c)]
        if len(nums) != len(annees):
            raise ValueError(f"{pdf} p. {page} : {m.group(1)} : {nums} pour {annees}")
        for (a, etoiles), c in zip(annees, nums):
            out.append({"source": pdf, "edition": edition, "page_pdf": page, "cote": cote,
                        "code": m.group(1), "operation": m.group(2).strip(), "annee": int(a),
                        "statut": etoiles, "valeur_mdh": _nombre(c)})
    attendus = {("ressources", c) for c in ("B.5", "D.62", "D.7")} | \
               {("emplois", c) for c in ("D.5", "D.61", "D.7", "B.6")}
    if {(l["cote"], l["code"]) for l in out} != attendus:
        raise ValueError(f"{pdf} p. {page} : codes lus {sorted({(l['cote'], l['code']) for l in out})}")
    return out


# Économie totale (S.1) en PDF, base 2014 : comptes de production et d'exploitation (première page
# des comptes de S.1). (fichier, page, édition)
HCP_PDF_S1 = [("hcp-cn-secteurs-2022-fr.pdf", 11, "Comptes des secteurs institutionnels 2022"),
              ("hcp-cn-secteurs-2023-fr.pdf", 12, "Comptes des secteurs institutionnels 2023"),
              ("hcp-cn-secteurs-2024-fr.pdf", 13, "Comptes des secteurs institutionnels 2024"),
              ("hcp-cn-secteurs-2025-fr.pdf", 12, "Comptes des secteurs institutionnels 2025")]
_CODE_S1 = re.compile(r"(P\.\d+|D\.?\d+(?:-\d+)?|B\.\d(?:/B\.\d)?)\s+(.+?)\s{2,}(.+)$")
_NOMBRE_S1 = re.compile(r"^-?\s?\d{1,3}(?: \d{3})*$")


def lire_s1_pdf(pdf: str, page: int, edition: str, codes: set[str] | None = None) -> list[dict]:
    """Comptes d'une page du HCP (Code, Opérations, années). `codes` : ne lire que ces codes (les
    autres lignes, dont celles au libellé sur deux lignes, sont ignorées)."""
    lignes = _texte(pdf)[page - 1]
    entete = next(l for l in lignes if "Code" in l and "Opérations" in l)
    annees = re.findall(r"(20\d\d)(\*{0,2})", entete)
    compte, cote, out = "", "", []
    for l in lignes:
        t = l.strip()
        if t.startswith("Compte"):
            compte, cote = t, ""
            continue
        if t in ("Ressources", "Emplois"):
            cote = t.lower()
            continue
        m = _CODE_S1.match(t)
        if not m or not compte or (codes and m.group(1) not in codes):
            continue
        nums = [c for c in re.split(r"\s{2,}", m.group(3)) if _NOMBRE_S1.match(c)]
        if len(nums) != len(annees):
            raise ValueError(f"{pdf} p. {page} : {m.group(1)} : {nums} pour {annees}")
        for (a, etoiles), c in zip(annees, nums):
            out.append({"source": pdf, "edition": edition, "page_pdf": page, "compte": compte,
                        "cote": cote, "code": m.group(1), "operation": m.group(2).strip(),
                        "annee": int(a), "statut": etoiles,
                        "valeur_mdh": int(c.replace(" ", ""))})
    return out


def controler_s1(lignes: list[dict], tolerance: int = 3) -> list[str]:
    """Identités des comptes de production et d'exploitation de S.1, par source et année."""
    v: dict[tuple, dict] = {}
    for l in lignes:
        v.setdefault((l["source"], l["annee"]), {}).setdefault(
            ("prod" if "production" in l["compte"] else "expl", l["code"]), []).append(l["valeur_mdh"])
    prod, expl = "prod", "expl"
    ecarts = []
    for (src, a), x in v.items():
        g = lambda c, k=expl, i=0: x[(k, c)][i]
        regles = {
            "P.1 = marchande + non marchande": g("P.1", prod) - g("P.1", prod, 1) - g("P.1", prod, 2),
            "B.1 = P.1 + D21-31 − P.2": g("P.1", prod) + g("D21-31", prod) - g("P.2", prod) - g("B.1", prod),
            "D.1 = D.11 + D.12": g("D.1") - g("D.11") - g("D.12"),
            "D.2 = D.21 + D.29": g("D.2") - g("D.21") - g("D.29"),
            "D.3 = D.31 + D.39": g("D.3") - g("D.31") - g("D.39"),
            "B.2/B.3 = B.1 − D.1 − D.2 − D.3 (imprimé négatif)": g("B.1") - g("D.1") - g("D.2") - g("D.3") - g("B.2/B.3"),
        }
        ecarts += [f"{src} [{a}] S.1 {r} : écart {e}" for r, e in regles.items() if abs(e) > tolerance]
    return ecarts


# Emplois du PIB (S.1 et reste du monde), base 2014 : (fichier, pages utilisation du revenu,
# capital, reste du monde, édition). Le PIB est B.1 du compte de production de S.1 (HCP_PDF_S1).
HCP_PDF_EMPLOIS = [("hcp-cn-secteurs-2022-fr.pdf", (13, 14, 27), "Comptes des secteurs institutionnels 2022"),
                   ("hcp-cn-secteurs-2023-fr.pdf", (14, 15, 28), "Comptes des secteurs institutionnels 2023"),
                   ("hcp-cn-secteurs-2024-fr.pdf", (15, 16, 29), "Comptes des secteurs institutionnels 2024"),
                   ("hcp-cn-secteurs-2025-fr.pdf", (14, 15, 28), "Comptes des secteurs institutionnels 2025")]
EMPLOIS_COMPTES = {"Compte d’utilisation du revenu disponible": {"P.3"},
                   "Compte de capital": {"P.51", "P.52", "P.53"},
                   "Compte extérieur des biens et services": {"P.6", "P.7"}}


def lire_emplois_pdf(pdf: str, pages: tuple, edition: str) -> list[dict]:
    """P.3, P.51, P.52, P.53 (S.1), P.6, P.7 (reste du monde). L'édition 2023 imprime « P.52 »
    devant les objets de valeur : le code est rétabli en P.53 d'après le libellé (marqué)."""
    out = []
    for page in pages:
        for l in lire_s1_pdf(pdf, page, edition, {c for cs in EMPLOIS_COMPTES.values() for c in cs}):
            compte = next((k for k in EMPLOIS_COMPTES if l["compte"].startswith(k)), None)
            if compte is None or l["code"] not in EMPLOIS_COMPTES[compte]:
                continue
            l["note"] = ""
            if l["code"] == "P.52" and "objets de valeur" in l["operation"]:
                l["code"], l["note"] = "P.53", "code imprimé P.52, rétabli d'après le libellé"
            out.append(l)
    lus = {l["code"] for l in out}
    if lus != {"P.3", "P.51", "P.52", "P.53", "P.6", "P.7"} or len(out) != 6 * len({l["annee"] for l in out}):
        raise ValueError(f"{pdf} : emplois lus {sorted((l['code'], l['annee']) for l in out)}")
    return out


def controler_emplois(emplois: list[dict], s1: list[dict], tolerance: int = 3) -> list[str]:
    """PIB (B.1 de S.1) = P.3 + P.51 + P.52 + P.53 + P.6 − P.7, par source et année."""
    pib = {(l["source"], l["annee"]): l["valeur_mdh"] for l in s1
           if l["code"] == "B.1" and "production" in l["compte"]}
    v: dict[tuple, dict] = {}
    for l in emplois:
        v.setdefault((l["source"], l["annee"]), {})[l["code"]] = l["valeur_mdh"]
    ecarts = []
    for k, x in v.items():
        e = pib[k] - (x["P.3"] + x["P.51"] + x["P.52"] + x["P.53"] + x["P.6"] - x["P.7"])
        if abs(e) > tolerance:
            ecarts.append(f"{k[0]} [{k[1]}] B.1 − (P.3 + P.5 + P.6 − P.7) = {e}")
    return ecarts


def controler_s14(lignes: list[dict], tolerance: int = 3) -> list[str]:
    """B.5 + D.62 + D.7 reçus − D.5 − D.61 − D.7 versés = B.6, par source et année."""
    v: dict[tuple, dict] = {}
    for l in lignes:
        v.setdefault((l["source"], l["annee"]), {})[(l["cote"], l["code"])] = l["valeur_mdh"]
    ecarts = []
    for (src, a), x in v.items():
        e = (x[("ressources", "B.5")] + x[("ressources", "D.62")] + x[("ressources", "D.7")]
             - x[("emplois", "D.5")] - x[("emplois", "D.61")] - x[("emplois", "D.7")]
             - x[("emplois", "B.6")])
        if abs(e) > tolerance:
            ecarts.append(f"{src} [{a}] S.14 B.6 − (B.5 + D.62 + D.7 − D.5 − D.61 − D.7) = {-e}")
    return ecarts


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


# Charge de compensation, SCRT de décembre : ligne « Compensation » du tableau de synthèse
# (« charges dues et non des paiements », renvoi du tableau). L'édition de décembre 2021 porte ce
# tableau en image : 2021 est lu dans l'édition de décembre 2022. (fichier, édition, année)
SCRT_SYNTHESE = [("mef-scrt-dtfe2021-situation-fr.pdf", "décembre 2020", 2020),
                 ("mef-scrt-2022-12-fr.pdf", "décembre 2022", 2022),
                 ("mef-scrt-2023-12-fr.pdf", "décembre 2023", 2023),
                 ("mef-scrt-2024-12-fr.pdf", "décembre 2024", 2024)]


def lire_scrt_compensation() -> list[dict]:
    out = []
    for pdf, edition, an in SCRT_SYNTHESE:
        for l in lire_tableau(pdf, "I - RECETTES ORDINAIRES", {"Compensation": "compensation"},
                              [str(an - 1), f"LF {an}", str(an)]):
            out.append({**l, "edition": edition})
    return out


# Rapport sur la compensation annexé au PLF (MEF), graphiques « charge de compensation » par
# produit, milliards de DH. Les valeurs sont les étiquettes des barres dans la couche texte,
# rattachées à l'année de l'axe la plus proche en colonne (écart toléré : 2 caractères).
# (fichier, édition, titre du graphique, produit)
COMPENSATION_GRAPHIQUES = [
    ("mef-rapport-compensation-plf2026-fr.pdf", "PLF 2026",
     "charge de compensation du gaz butane (MMDH)", "butane"),
    ("mef-rapport-compensation-plf2027-fr.pdf", "PLF 2027",
     "charge de compensation du gaz butane (MMDH)", "butane"),
    ("mef-rapport-compensation-plf2026-fr.pdf", "PLF 2026",
     "Charge de compensation du sucre à la consommation (MMDH)", "sucre_consommation"),
    ("mef-rapport-compensation-plf2027-fr.pdf", "PLF 2027",
     "Charge annuelle du sucre à la consommation en MMDH", "sucre_consommation"),
    ("mef-rapport-compensation-plf2027-fr.pdf", "PLF 2027",
     "charge à l'importation du sucre brut en MMDH", "sucre_importation"),
    ("mef-rapport-compensation-plf2027-fr.pdf", "PLF 2027",
     "Charge de compensation de la FNBT et du blé tendre en MMDH", "ble_farine"),
]
# Totaux écrits dans le texte (contrôle) : (édition, produit, première, dernière année, total).
COMPENSATION_TOTAUX = [("PLF 2026", "butane", 2012, 2024, 167.2),
                       ("PLF 2027", "butane", 2015, 2025, 137.8)]
_ANNEE_AXE = re.compile(r"(?<!\d)(20\d\d)(\s?\(?\*\)?)?(?!\d)")
_ETIQUETTE = re.compile(r"(?<![\d,%])(\d{1,2},\d{1,2}|\d{1,2})(?![\d,%])")


def lire_graphique(pdf: str, titre: str, n_lignes: int = 40) -> tuple[int, dict[int, tuple]]:
    """(page, {année: (valeur, prévision ?)}) des étiquettes d'un graphique en barres."""
    for no, lignes in enumerate(_texte(pdf), 1):
        debut = next((i for i, l in enumerate(lignes) if titre in l), None)
        if debut is None:
            continue
        bloc = lignes[debut + 1:debut + 1 + n_lignes]
        k = next(i for i, l in enumerate(bloc) if len(_ANNEE_AXE.findall(l)) >= 3)
        axe = [(int(m.group(1)), (m.start(1) + m.end(1)) / 2, bool(m.group(2)))
               for m in _ANNEE_AXE.finditer(bloc[k])]
        out = {}
        for l in bloc[:k]:
            for m in _ETIQUETTE.finditer(l):
                c = (m.start() + m.end()) / 2
                an, x, prev = min(axe, key=lambda a: abs(a[1] - c))
                if an in out or abs(x - c) > 2:
                    raise ValueError(f"{pdf} p. {no} « {titre} » : étiquette {m.group(1)} "
                                     f"ambiguë (année {an})")
                out[an] = (float(m.group(1).replace(",", ".")), prev)
        return no, out
    raise ValueError(f"{pdf} : graphique « {titre} » introuvable")


def lire_compensation_produits() -> list[dict]:
    out = []
    for pdf, edition, titre, produit in COMPENSATION_GRAPHIQUES:
        page, vals = lire_graphique(pdf, titre)
        for an, (v, prev) in sorted(vals.items()):
            out.append({"source": pdf, "edition": edition, "page_pdf": page, "produit": produit,
                        "annee": an, "statut": "prévision janv.-août" if prev else "",
                        "valeur_mmdh": v})
    return out


def controler_compensation(lignes: list[dict]) -> list[str]:
    ecarts = []
    for ed, produit, a0, a1, total in COMPENSATION_TOTAUX:
        s = sum(l["valeur_mmdh"] for l in lignes if (l["edition"], l["produit"]) == (ed, produit)
                and a0 <= l["annee"] <= a1 and not l["statut"])
        if abs(s - total) > 0.15:
            ecarts.append(f"compensation {ed} {produit} {a0}-{a1} : Σ = {s:.1f}, écrit {total}")
    butane = {}
    for l in lignes:
        if l["produit"] == "butane" and not l["statut"]:
            butane.setdefault(l["annee"], set()).add(l["valeur_mmdh"])
    ecarts += [f"compensation butane {a} : éditions divergentes {sorted(v)}"
               for a, v in butane.items() if len(v) > 1]
    return ecarts


# Comptes nationaux de la santé 2022 (ministère de la Santé et de la Protection sociale), couche
# texte. Les lignes chiffrées suivent le titre dans l'ordre imprimé ; le libellé est contrôlé
# quand il est sur la même ligne (les libellés sur deux lignes laissent la ligne chiffrée vide).
# (titre, [(groupe, poste)], colonnes, unité)
CNS_PDF = "ms-comptes-nationaux-sante-2022-fr.pdf"
_FIN_22 = [("Etat", "Etat"), ("Ménages", "Ménages"), ("CT", "CT"), ("EEP", "EEP"),
           ("Entreprises privées", "Entreprises privées")]
CNS_TABLEAUX = {
    "2.2": ("Tableau 2.2:",
            [("Contributions à l'assurance maladie", p) for _, p in _FIN_22]
            + [("Contributions à l'assurance maladie", "Sous-Total")]
            + [("Contributions directes (hors assurance maladie)", p) for _, p in _FIN_22]
            + [("Contributions directes (hors assurance maladie)", p)
               for p in ("Coopération Internationale", "Autres (ONGs, …)", "Sous-Total")]
            + [("", "Total")],
            ["montant", "part"], "millions de dirhams ; part en %"),
    "4.1": ("Tableau 4.1:",
            [("", p) for p in ("CNOPS", "CNSS", "Mutuelles et Régimes Internes",
                               "Assurances Privées", "Sous Total 1", "AMO-Solidaire",
                               "Sous Total 2", "CNSS (droit fermé)", "Total")],
            ["adherents", "ayants_droit", "beneficiaires", "beneficiaires_par_adherent",
             "part_population"], "personnes ; ratio ; part en %"),
    "4.2": ("Tableau 4.2:",
            [("", p) for p in ("CNOPS", "CNSS", "Mutuelles et Régimes Internes",
                               "Assurances Privées", "Total")],
            ["prestations", "administration", "total", "prestations_par_beneficiaire"],
            "dirhams ; dirhams par bénéficiaire"),
}
_CNS_NOMBRE = r"\d{1,3}(?: \d{3})*(?:,\d+)?%?"


def lire_cns() -> list[dict]:
    out = []
    pages = _texte(CNS_PDF)
    for tab, (titre, postes, colonnes, unite) in CNS_TABLEAUX.items():
        no, lignes = next((i, p) for i, p in enumerate(pages, 1)
                          if any(l.strip().startswith(titre) for l in p))
        debut = next(i for i, l in enumerate(lignes) if l.strip().startswith(titre))
        motif = re.compile(rf"^\s*(.*?)\s*((?:{_CNS_NOMBRE}\s{{2,}}){{{len(colonnes) - 1}}}{_CNS_NOMBRE})\s*(?:\d+)?\s*$")
        k = 0
        for l in lignes[debut + 1:]:
            if k == len(postes):
                break
            m = motif.match(l)
            if not m:
                continue
            groupe, poste = postes[k]
            lib = m.group(1).strip()
            if lib and not poste.lower().startswith(lib.lower()[:12]):
                raise ValueError(f"CNS tab. {tab} p. {no} : « {lib} » lu, « {poste} » attendu")
            cells = re.findall(_CNS_NOMBRE, m.group(2))
            for col, c in zip(colonnes, cells):
                out.append({"source": CNS_PDF, "page_pdf": no, "tableau": tab, "groupe": groupe,
                            "poste": poste, "colonne": col, "unite": unite,
                            "valeur": float(c.rstrip("%").replace(" ", "").replace(",", "."))})
            k += 1
        if k != len(postes):
            raise ValueError(f"CNS tab. {tab} p. {no} : {k} lignes lues sur {len(postes)}")
    return out


def controler_cns(lignes: list[dict]) -> list[str]:
    v = {(l["tableau"], l["groupe"], l["poste"], l["colonne"]): l["valeur"] for l in lignes}
    regles = []   # (libellé, total, termes)
    am, cd = "Contributions à l'assurance maladie", "Contributions directes (hors assurance maladie)"
    for col, tol in (("montant", 0.3), ("part", 0.3)):
        for g in (am, cd):
            termes = [k for k in v if k[:2] == ("2.2", g) and k[3] == col and k[2] != "Sous-Total"]
            regles.append((f"2.2 {g[:25]} {col}", ("2.2", g, "Sous-Total", col), termes, tol))
        regles.append((f"2.2 Total {col}", ("2.2", "", "Total", col),
                       [("2.2", am, "Sous-Total", col), ("2.2", cd, "Sous-Total", col)], tol))
    for col in ("adherents", "ayants_droit", "beneficiaires"):
        t = lambda p: ("4.1", "", p, col)
        regles += [(f"4.1 ST1 {col}", t("Sous Total 1"), [t(p) for p in ("CNOPS", "CNSS",
                    "Mutuelles et Régimes Internes", "Assurances Privées")], 0),
                   (f"4.1 ST2 {col}", t("Sous Total 2"), [t("Sous Total 1"), t("AMO-Solidaire")], 0),
                   # Le document imprime un écart d'une personne (ayants droit 17 520 508 contre
                   # 15 879 300 + 1 641 207, d'où les bénéficiaires) : vérifié sur l'image, p. 71.
                   (f"4.1 Total {col}", t("Total"), [t("Sous Total 2"), t("CNSS (droit fermé)")], 1)]
    for p in CNS_TABLEAUX["4.1"][1]:
        t = lambda c: ("4.1", "", p[1], c)
        regles.append((f"4.1 {p[1]} bénéficiaires", t("beneficiaires"),
                       [t("adherents"), t("ayants_droit")], 0))
    for _, p in CNS_TABLEAUX["4.2"][1]:
        t = lambda c: ("4.2", "", p, c)
        regles.append((f"4.2 {p} total", t("total"), [t("prestations"), t("administration")], 0))
    for col in ("prestations", "administration", "total"):
        t = lambda p: ("4.2", "", p, col)
        regles.append((f"4.2 Total {col}", t("Total"), [t(p) for _, p in CNS_TABLEAUX["4.2"][1][:-1]], 0))
    ecarts = []
    for nom, total, termes, tol in regles:
        e = v[total] - sum(v[k] for k in termes)
        if abs(e) > tol + 1e-6:
            ecarts.append(f"CNS {nom} : total − Σ = {e:.1f}")
    return ecarts


# ENNVM 2022/2023 (HCP), tabulations : tableaux « SD » de la feuille « Partie3 » (DAMP en DH
# courants et coefficients budgétaires en %, par groupe de la COICOP marocaine).
ENNVM_XLSX = "hcp-ennvm-2022-2023-tabulations.xlsx"
ENNVM_FEUILLE = "Partie3-Structure de la DAMP"


def lire_ennvm(tableaux: tuple[str, ...] = ("SD 01", "SD 12")) -> list[dict]:
    df = pd.read_excel(CORPUS / ENNVM_XLSX, sheet_name=ENNVM_FEUILLE, header=None)
    out, tab, milieu, cats = [], None, "Ensemble", []
    for i, r in df.iterrows():
        cells = [(j, c) for j, c in enumerate(r) if pd.notna(c) and str(c).strip()]
        if not cells:
            continue
        c0 = str(r[0]).strip() if pd.notna(r[0]) else ""
        if c0.startswith("Tableau "):
            code = c0.split(":")[0].removeprefix("Tableau ").strip()
            tab, milieu, cats = (code if code in tableaux else None), "Ensemble", []
            continue
        if tab is None:
            continue
        vals = [str(c).strip() for _, c in cells]
        if len(cells) == 1 and cells[0][0] == 0 and vals[0] in ("National", "Urbain", "Rural"):
            milieu = vals[0]
            continue
        if set(vals) <= {"DAMP", "CB"}:
            # catégories : ligne précédente non vide, une par paire de colonnes (DAMP, CB)
            k = i - 1
            while df.iloc[k].isna().all():
                k -= 1
            prec = df.iloc[k]
            cats = [(j, str(prec[j]).strip()) for j, x in cells if x == "DAMP"]
            continue
        if cats and c0 and re.match(r"^(\d{1,2}-|Dépense annuelle)", c0):
            for j, cat in cats:
                for mesure, jj in (("DAMP", j), ("CB", j + 1)):
                    out.append({"source": ENNVM_XLSX, "feuille": ENNVM_FEUILLE, "ligne": i + 1,
                                "tableau": tab, "milieu": milieu, "categorie": cat,
                                "groupe": c0, "mesure": mesure, "valeur": float(r[jj])})
    return out


def controler_ennvm(lignes: list[dict]) -> list[str]:
    """Σ des 14 groupes = dépense par personne (DAMP, ±2 DH : arrondis) ; Σ CB = 100 (±0,6)."""
    tot: dict[tuple, list] = {}
    for l in lignes:
        k = (l["tableau"], l["milieu"], l["categorie"], l["mesure"])
        if l["groupe"].startswith("Dépense annuelle"):
            tot.setdefault(k, [0.0, None])[1] = l["valeur"]
        else:
            tot.setdefault(k, [0.0, None])[0] += l["valeur"]
    ecarts = []
    for k, (s, t) in tot.items():
        tol = 2 if k[3] == "DAMP" else 0.6
        if t is None or abs(s - t) > tol:
            ecarts.append(f"ENNVM {' / '.join(k)} : Σ = {s:.1f}, total {t}")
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

    menages = [l for l in lire_hcp("hcp-cn-menages-2014-b451.xlsx")
               if l["compte"] == "Compte de distribution secondaire du revenu"]
    for l in menages:
        l.update(edition="Base 2014, tableur B451", page_pdf="", statut="")
    menages += [l for f, pg, ed in HCP_PDF_S14 for l in lire_s14_pdf(f, pg, ed)]
    ecarts_s14 = controler_s14(menages)
    s1 = [l for f, pg, ed in HCP_PDF_S1 for l in lire_s1_pdf(f, pg, ed)]
    ecarts_s14 += controler_s1(s1)
    ecrire("hcp-s1-production-exploitation-pdf.csv", s1)
    emplois = [l for f, pg, ed in HCP_PDF_EMPLOIS for l in lire_emplois_pdf(f, pg, ed)]
    ecarts_s14 += controler_emplois(emplois, s1)
    ecrire("hcp-emplois-pib-pdf.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "code", "operation", "annee",
                               "statut", "valeur_mdh", "note")} for l in emplois])
    ecrire("hcp-s14-distribution-secondaire.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "cote", "code", "operation",
                               "annee", "statut", "valeur_mdh")} for l in menages])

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
    ecarts = ecarts_s14 + controler_acaps(acaps) + controler(bmsfp, CONTROLES["bmsfp"]) + controler(scrt, CONTROLES["scrt"])
    ecrire("tgr-bmsfp-recettes-brutes.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in bmsfp])
    ecrire("mef-scrt-recettes-nettes.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in scrt])
    ecrire("mef-scrt-compensation.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in lire_scrt_compensation()])
    produits = lire_compensation_produits()
    ecrire("mef-compensation-produits.csv", produits)
    ecarts += controler_compensation(produits)
    cns = lire_cns()
    ecrire("ms-cns-2022.csv", cns)
    ecarts += controler_cns(cns)
    ennvm = lire_ennvm()
    ecrire("hcp-ennvm-2022-structure.csv", ennvm)
    ecarts += controler_ennvm(ennvm)
    for e in ecarts:
        print(f"ÉCART : {e}")
    print(f"contrôles : {len(ecarts)} écart(s)")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
