"""Séries du Maroc, figées dans data/series/ depuis le corpus de sources du Maroc (morocco/corpus/national-sources).

Valeurs LUES dans les documents, jamais calculées ; les sommes ne servent qu'aux contrôles
(écart toléré : l'arrondi de la publication, 1 à 2 millions de DH par terme).

    uv run python scripts/series_ma.py            # écrit data/series/*.csv, affiche les contrôles
    CORPUS_MAROC=/chemin uv run python scripts/series_ma.py

Sources (corpus ${POLICY_GUIDES_SOURCES}/morocco/corpus/national-sources/, registre sources/registre.yml, statut « verifie ») :
- HCP, comptes nationaux base 2014 (xlsx) : B111 ressources et emplois de biens et services,
  B441 comptes non financiers des administrations publiques (S.13) ;
- TGR, Bulletin mensuel de statistiques des finances publiques (BMSFP), décembre 2025, p. 3 :
  recettes ordinaires BRUTES (avant remboursements, dégrèvements et restitutions) ;
- MEF (DTFE), Situation des charges et ressources du Trésor (SCRT), décembre 2021 à 2024,
  « Détail des recettes ordinaires » : recettes NETTES (des remboursements, dégrèvements et
  restitutions) et hors TVA des collectivités territoriales.
- HCP, indice des prix à la consommation base 2017 (xlsx, feuille annuelle) : moyennes annuelles,
  ensemble, alimentation, non alimentaire. Autre périmètre que le BMSFP (brut,
  hors TVA des collectivités) : ne pas mélanger les deux bases.
"""

from __future__ import annotations

import csv
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()  # racine commune des sources
CORPUS = Path(os.environ.get("CORPUS_MAROC", SOURCES / "morocco" / "corpus" / "national-sources"))
SORTIE = RACINE / "data" / "series"


# ── HCP (xlsx) ──────────────────────────────────────────────────────────────────

def lire_hcp(fichier: str) -> list[dict]:
    """Tableau HCP en format long : compte, côté, code, opération, année, valeur (millions de DH)."""
    df = pd.read_excel(CORPUS / fichier, header=None)
    df = df.replace(r"^\s*$", pd.NA, regex=True)   # cellules blanches (classeurs rétropolés)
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


# ── PIB sur longue période : toutes les bases du HCP, sans raccord ────────────────

# (série, base, fichier du corpus) : une série par base et par rétropolation, dans l'ordre d'affichage.
PIB_LONG = [
    ("base 2014", "2014", "hcp-cn-b14-dcn2022-b111.xlsx"),
    ("base 2014 rétropolée", "2014", "hcp-cn-retro14-retro1pib14.xlsx"),
    ("base 2007", "2007", "hcp-cn-b07-b111.xlsx"),
    ("base 2007 rétropolée", "2007", "hcp-cn-retro-retro1pib.xls"),
    ("base 1998", "1998", "hcp-cn-b98-t111.xlsx"),
]


def lire_pib_long() -> list[dict]:
    """PIB aux prix courants (code B.1 des tableaux ressources-emplois), une ligne par série et
    par année, millions de DH (arrondis à l'unité, comme les tableaux publiés)."""
    out = []
    for serie, base, fichier in PIB_LONG:
        b1 = [x for x in lire_hcp(fichier) if x["code"] == "B.1"]
        if not b1:
            raise ValueError(f"{fichier} : ligne B.1 introuvable")
        out += [{"serie": serie, "base": base, "source": fichier, "annee": x["annee"],
                 "valeur_mdh": x["valeur_mdh"]} for x in b1]
    return out


# ── Prélèvements sur longue période : impôts et cotisations reçus, chaque base à part ─────────

# (base, fichier, compte retenu, codes) : le PIB (B.1, approche production) et les impôts sur la
# production et les importations (D.2) des tableaux « PIB : les trois approches » ; les impôts
# courants sur le revenu et le patrimoine (D.5) et les cotisations sociales (D.61) en ressources du
# compte de distribution secondaire du revenu de l'économie totale (S.1).
PRELEVEMENTS_LONG = [
    ("base 1998", "hcp-cn-b98-t115.xlsx", None, ("B.1", "D.2")),
    ("base 2007", "hcp-cn-b07-b115.xlsx", None, ("B.1", "D.2")),
    ("base 2014", "hcp-cn-b14-dcn2022-b115.xlsx", None, ("B.1", "D.2")),
    ("base 1998", "hcp-cn-b98-t411.xlsx", "Compte de distribution secondaire du revenu", ("D.5", "D.61")),
    ("base 2014", "hcp-cn-economie-totale-2014-b411.xlsx", "Compte de distribution secondaire du revenu",
     ("D.5", "D.61")),
]


def lire_prelevements_long() -> list[dict]:
    """Une ligne par (base, tableau, code, année), millions de DH, valeurs lues. Pour B.1, la
    première ligne du tableau (approche production) ; pour D.5 et D.61, les ressources du compte
    nommé."""
    out = []
    for base, fichier, compte, codes in PRELEVEMENTS_LONG:
        vus = set()
        for x in lire_hcp(fichier):
            if x["code"] not in codes or (compte and (x["compte"] != compte or x["cote"] != "ressources")):
                continue
            if (x["code"], x["annee"]) in vus:
                continue   # B.1 répété (approches demande et revenu) : la première est gardée
            vus.add((x["code"], x["annee"]))
            out.append({"serie": base, "source": fichier, "code": x["code"], "operation": x["operation"],
                        "annee": x["annee"], "valeur_mdh": x["valeur_mdh"]})
        manquants = set(codes) - {c for c, _ in vus}
        if manquants:
            raise ValueError(f"{fichier} : {sorted(manquants)} introuvable(s)")
    return out


def controler_prelevements_long(prel: list[dict], pib: list[dict]) -> list[str]:
    """Le PIB des tableaux « trois approches » rejoint celui des tableaux ressources-emplois de la
    même base (écart d'arrondi : 2 M DH)."""
    v = {(x["serie"], x["annee"]): x["valeur_mdh"] for x in pib}
    return [f"PIB {x['serie']} {x['annee']} : {x['source']} {x['valeur_mdh']} ≠ {v[(x['serie'], x['annee'])]}"
            for x in prel if x["code"] == "B.1" and (x["serie"], x["annee"]) in v
            and abs(x["valeur_mdh"] - v[(x["serie"], x["annee"])]) > 2]


def lire_wdi_pib(fichier: str = "wb-wdi-mar-ny-gdp-mktp-cn.json") -> list[dict]:
    """PIB courant de la Banque mondiale (WDI, NY.GDP.MKTP.CN, dirhams), converti en millions de DH
    (division par 10⁶, seule opération) ; comparaison, pas source."""
    _meta, lignes = json.loads((CORPUS / fichier).read_text(encoding="utf-8"))
    return [{"serie": "Banque mondiale (WDI)", "source": fichier, "annee": int(x["date"]),
             "valeur_mdh": x["value"] / 1e6}
            for x in sorted(lignes, key=lambda x: x["date"]) if x["value"] is not None]


def lire_rcar_plafond(fichier: str = "rcar-salaire-plafond-datagovma.xlsx") -> list[dict]:
    """RCAR, salaire plafond du régime général (jeu data.gov.ma « Évolution du salaire plafond du
    RCAR », feuille « RCAR - Salaire Plafond », 1978-2025), annuel et mensuel en DH ; contrôle :
    annuel = 12 × mensuel."""
    df = pd.read_excel(CORPUS / fichier, sheet_name=0, header=None, skiprows=1)  # feuille unique « RCAR - Salaire Plafond »
    def nombre(v) -> int:
        return int(re.sub(r"\s", "", str(v)))
    out = []
    for _, r in df.iterrows():
        a, m = nombre(r[1]), nombre(r[2])
        if a != 12 * m:
            raise ValueError(f"RCAR {r[0]} : annuel {a} ≠ 12 × mensuel {m}")
        out.append({"annee": int(r[0]), "plafond_annuel_dh": a, "plafond_mensuel_dh": m, "source": fichier})
    return out


# Séries des Nations unies (comptes officiels transmis par le Maroc, table 1.1) : seules sources du PIB
# avant 1980 ; SCN 1968, année de base non indiquée. (série UNdata, libellé)
PIB_UNDATA = [("20", "SCN 1968, série 20 (Nations unies)"), ("10", "SCN 1968, série 10 (Nations unies)")]


def lire_undata_pib(dossier: str = "undata") -> list[dict]:
    """PIB (« Equals: GROSS DOMESTIC PRODUCT ») des séries SCN 1968 de UNdata, table 1.1, Maroc (504),
    en millions de DH (dirhams / 10⁶, seule opération)."""
    from ppg_core import undata_sna
    out = []
    lignes = undata_sna.tidy(CORPUS / dossier, 101, 504)
    for serie, libelle in PIB_UNDATA:
        b1 = sorted((x for x in lignes if str(x["series"]) == serie and x["table"] == "1.1"
                     and str(x["item"]).upper().endswith("GROSS DOMESTIC PRODUCT")), key=lambda x: int(x["year"]))
        if not b1:
            raise ValueError(f"UNdata série {serie} : PIB introuvable")
        out += [{"serie": libelle, "base": "SCN 1968", "source": f"undata-sna-g101-c504 (série {serie})",
                 "annee": int(x["year"]), "valeur_mdh": float(x["value"]) / 1e6} for x in b1]
    return out


def controler_pib_long(pib: list[dict]) -> list[str]:
    """Chaque rétropolation rejoint sa base sur les années communes (écart d'arrondi : 2 M DH)."""
    v = {(x["serie"], x["annee"]): x["valeur_mdh"] for x in pib}
    ecarts = []
    for base in ("base 2014", "base 2007"):
        for (s, a), val in v.items():
            if s == f"{base} rétropolée" and (base, a) in v and abs(val - v[(base, a)]) > 2:
                ecarts.append(f"PIB {base} {a} : rétropolé {val} ≠ {v[(base, a)]}")
    return ecarts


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
BMSFP_TOTAUX = {"RECETTES FISCALES": "recettes_fiscales",
                "TOTAL DES RECETTES ORDINAIRES": "recettes_ordinaires"}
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


# S.13, compte d'affectation des revenus primaires : impôts sur la production et les importations
# (D.2) reçus, page qui précède celle du compte de distribution secondaire. (fichier, page, édition)
HCP_PDF_S13_PRIMAIRE = [(f, pg - 1, ed) for f, pg, ed in HCP_PDF_S13]


def lire_s13_d2_pdf(pdf: str, page: int, edition: str) -> list[dict]:
    lignes = _texte(pdf)[page - 1]
    if not any("Administrations Publiques (S.13)" in l for l in lignes):
        raise ValueError(f"{pdf} p. {page} : pas la page des comptes de S.13")
    entete = next(l for l in lignes if "Code" in l and "Opérations" in l)
    annees = re.findall(r"(20\d\d)(\*{0,2})", entete)
    debut = next(i for i, l in enumerate(lignes) if "affectation des revenus primaires" in l)
    out = []
    for l in lignes[debut + 1:]:
        t = l.strip()
        if t == "Emplois":
            break
        m = re.match(r"(D\.2)\s+(.+?)\s{2,}(.+)$", t)
        if not m:
            continue
        nums = [c for c in re.split(r"\s{2,}", m.group(3)) if _NOMBRE.match(c)]
        if len(nums) != len(annees):
            raise ValueError(f"{pdf} p. {page} : D.2 : {nums} pour {annees}")
        for (a, etoiles), c in zip(annees, nums):
            out.append({"source": pdf, "edition": edition, "page_pdf": page, "cote": "ressources",
                        "code": "D.2", "operation": m.group(2).strip(), "annee": int(a),
                        "statut": etoiles, "valeur_mdh": _nombre(c)})
    if not out:
        raise ValueError(f"{pdf} p. {page} : D.2 introuvable")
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


# AMO de base par régime, 2012-2023 : ACAPS PS 2023, cahier statistique, tab. 30 à 40, p. 32-35 du
# PDF (couche texte). Colonnes creuses (AMO-Étudiants depuis 2016, AMO-TNS depuis 2021) : chaque
# nombre est rattaché à l'année dont l'en-tête finit le plus près de sa fin. Lignes retenues :
# cotisations, prestations et frais, totaux (tab. 30-37) ; soldes par régime (tab. 38-40).
ACAPS_AMO_PAGES = range(32, 36)
ACAPS_AMO_TABLEAUX = {30: ("AMO-CNSS", "ressources"), 31: ("AMO-CNSS", "depenses"),
                      32: ("AMO-CNOPS", "ressources"), 33: ("AMO-CNOPS", "depenses"),
                      34: ("AMO-Etudiants", "ressources"), 35: ("AMO-Etudiants", "depenses"),
                      36: ("AMO-TNS", "ressources"), 37: ("AMO-TNS", "depenses"),
                      38: (None, "solde_technique"), 39: (None, "solde_financier"),
                      40: (None, "solde_global")}
ACAPS_AMO_POSTES = {"Cotisations": "cotisations", "Prestations et frais": "prestations", "TOTAL": "total"}
ACAPS_AMO_REGIMES = {"AMO-CNOPS": "AMO-CNOPS", "AMO-CNSS": "AMO-CNSS", "AMO-Etudiants": "AMO-Etudiants",
                     "AMO-TNS": "AMO-TNS", "Total": "Total"}
# Écart du document, relu sur l'image (p. 34-35) : AMO-TNS 2022, cotisations 2 467,7 mais
# cotisations salariales 2 467,0 (autres lignes 0,0) ; le solde technique (1 984,9) suit 2 467,0.
ACAPS_AMO_ECARTS_DOCUMENT = {("AMO-TNS", 2022)}
_AMO_NOMBRE = re.compile(r"-\s?\d[\d.]*(?:,\d+)?|\d[\d.]*(?:,\d+)?|(?<!\S)-(?!\S)")


def lire_acaps_amo() -> list[dict]:
    pdf = ACAPS_PS[0]
    pages = _texte(pdf)
    out, tab, entetes = [], None, []
    for page in ACAPS_AMO_PAGES:
        for l in pages[page - 1]:
            m = re.match(r"\s*Tableau (\d+)\.", l)
            if m:
                tab, entetes = int(m.group(1)), []
                continue
            if tab not in ACAPS_AMO_TABLEAUX:
                continue
            if re.fullmatch(r"\s*(?:En millions de dirhams\s+)?(20\d\d\s+)+20\d\d\s*", l):
                entetes = [(int(x.group()), x.end()) for x in re.finditer(r"20\d\d", l)]
                continue
            lib = re.split(r"\s{2,}", l.strip())[0]
            regime, cote = ACAPS_AMO_TABLEAUX[tab]
            cle = re.sub(r"AMO-\s+", "AMO-", lib)
            poste = (ACAPS_AMO_POSTES.get(cle) if regime else
                     ("solde" if cle in ACAPS_AMO_REGIMES else None))
            if not entetes or poste is None:
                continue
            reste = l[l.index(lib) + len(lib):]
            decal = l.index(lib) + len(lib)
            for x in _AMO_NOMBRE.finditer(reste):
                fin = decal + x.end()
                annee = min(entetes, key=lambda e: abs(e[1] - fin))[0]
                brut = x.group().replace(" ", "")
                if brut == "-":  # néant imprimé : pas de valeur
                    continue
                valeur = float(brut.replace(".", "").replace(",", "."))
                out.append({"source": pdf, "page_pdf": page, "tableau": tab,
                            "regime": regime or ACAPS_AMO_REGIMES[cle], "cote": cote,
                            "poste": poste, "annee": annee, "valeur_mdh": valeur,
                            "imprime": x.group().strip()})
    return out


def controler_acaps_amo(lignes: list[dict], tolerance: float = 0.15) -> list[str]:
    """Solde technique (tab. 38) = cotisations − prestations et frais ; solde global (tab. 40) =
    total des ressources − total des dépenses ; total des soldes = somme des régimes ; une valeur
    par (tableau, poste, année)."""
    ecarts, v = [], {}
    for l in lignes:
        k = (l["regime"], l["cote"], l["poste"], l["annee"])
        if k in v:
            ecarts.append(f"ACAPS AMO : doublon {k}")
        v[k] = l["valeur_mdh"]
    for (r, c, p, a), x in v.items():
        if c == "solde_technique" and r != "Total":
            cot, pre = v.get((r, "ressources", "cotisations", a)), v.get((r, "depenses", "prestations", a))
            if (cot is not None and pre is not None and abs(cot - pre - x) > tolerance
                    and (r, a) not in ACAPS_AMO_ECARTS_DOCUMENT):
                ecarts.append(f"ACAPS AMO {r} {a} : solde technique {x} ≠ {cot} − {pre}")
        if c == "solde_global" and r != "Total":
            res, dep = v.get((r, "ressources", "total", a)), v.get((r, "depenses", "total", a))
            if res is not None and dep is not None and abs(res - dep - x) > tolerance:
                ecarts.append(f"ACAPS AMO {r} {a} : solde global {x} ≠ {res} − {dep}")
        if c.startswith("solde") and r == "Total":
            s = sum(y for (rr, cc, _, aa), y in v.items() if cc == c and aa == a and rr != "Total")
            if abs(s - x) > tolerance:
                ecarts.append(f"ACAPS AMO {c} {a} : Total {x} ≠ Σ {s:.1f}")
    return ecarts


# Effectifs et couverture de l'AMO de base, 2012-2023 : ACAPS PS 2023, tab. 26 à 29, p. 31-32 du
# PDF (couche texte ; AMO-TADAMON absente, note 19). Tab. 28 : les lignes « Conjoints » et
# « Enfants » suivent le régime qui les précède. Tab. 26 : le libellé « Total bénéficiaires » est
# coupé sur trois lignes (nombres sur la ligne du milieu, sans libellé).
ACAPS_AMO_EFF_PAGES = (31, 32)
ACAPS_AMO_EFF_TABLEAUX = {26: "beneficiaires", 27: "assures", 28: "ayants_droit", 29: "taux_couverture"}
ACAPS_AMO_EFF_REGIMES = {"AMO-CNOPS": "AMO-CNOPS", "AMO-Etudiants": "AMO-Etudiants", "AMO-CNSS": "AMO-CNSS",
                         "AMO-TNS": "AMO-TNS", "Total": "Total", "Total assurés": "Total",
                         "Total AMO": "Total", "Global": "Total"}
_EFF_NOMBRE = re.compile(r"\d[\d.]*(?:,\d+)?%?")


def lire_acaps_amo_effectifs() -> list[dict]:
    pdf = ACAPS_PS[0]
    pages = _texte(pdf)
    out, tab, entetes, regime = [], None, [], None
    for page in ACAPS_AMO_EFF_PAGES:
        for l in pages[page - 1]:
            m = re.match(r"\s*Tableau (\d+)\.", l)
            if m:
                tab, entetes, regime = int(m.group(1)), [], None
                continue
            if tab not in ACAPS_AMO_EFF_TABLEAUX:
                continue
            if re.fullmatch(r"\s*(20\d\d\s+)+20\d\d\s*", l):
                entetes = [(int(x.group()), x.end()) for x in re.finditer(r"20\d\d", l)]
                continue
            if not entetes or not l.strip():
                continue
            if re.match(r"\s*\d", l):  # ligne de nombres sans libellé (Total coupé, tab. 26)
                if tab != 26 or len(_EFF_NOMBRE.findall(l)) < 12:
                    continue
                lib, cle, decal = "", "Total", 0
            else:
                lib = re.split(r"\s{2,}", l.strip())[0]
                decal = l.index(lib) + len(lib)
                cle = lib
            if cle in ACAPS_AMO_EFF_REGIMES:
                regime, categorie = ACAPS_AMO_EFF_REGIMES[cle], "ensemble"
            elif cle in ("Conjoints", "Enfants") and regime:
                categorie = cle.lower()
            else:
                continue
            for x in _EFF_NOMBRE.finditer(l[decal:]):
                fin = decal + x.end()
                annee = min(entetes, key=lambda e: abs(e[1] - fin))[0]
                brut = x.group()
                pct = brut.endswith("%")
                valeur = (float(brut.rstrip("%").replace(",", ".")) if pct
                          else float(brut.replace(".", "")))
                out.append({"source": pdf, "page_pdf": page, "tableau": tab,
                            "mesure": ACAPS_AMO_EFF_TABLEAUX[tab], "regime": regime,
                            "categorie": categorie, "annee": annee, "valeur": valeur,
                            "unite": "%" if pct else "personnes", "imprime": brut})
    return out


# Bénéficiaires (tab. 26) = assurés (tab. 27) + ayants droit (tab. 28) : exact pour l'AMO-CNOPS
# (toutes années), pour l'AMO-TNS et pour le total (2012-2018, 2022-2023). Pour 2012-2018, les
# assurés de l'AMO-Étudiants en excédent du tab. 26 (tous en 2012-2015, colonne vide au tab. 26)
# sont comptés parmi les bénéficiaires de l'AMO-CNSS : l'égalité ne tient que pour la somme
# CNSS + Étudiants. Écarts du document, relus sur l'image (p. 31) : en 2019, 2020 et 2021, le
# tab. 26 est inférieur de 44 558, 48 860 et 55 914 au tab. 27 + tab. 28 (CNSS + Étudiants).
ACAPS_AMO_EFF_ECARTS_DOCUMENT = {(g, a) for g in ("Total", "CNSS+Etudiants") for a in (2019, 2020, 2021)}


def controler_acaps_amo_effectifs(lignes: list[dict]) -> list[str]:
    """Totaux = Σ régimes (tab. 26-28 ; tab. 29 à 0,11 point, composantes arrondies au dixième) ;
    ayants droit = conjoints + enfants (tab. 28) ; bénéficiaires = assurés + ayants droit pour
    l'AMO-CNOPS, l'AMO-TNS, la somme CNSS + Étudiants et le total, hors écarts du document ;
    une valeur par clé."""
    ecarts, v = [], {}
    for l in lignes:
        k = (l["mesure"], l["regime"], l["categorie"], l["annee"])
        if k in v:
            ecarts.append(f"ACAPS AMO effectifs : doublon {k}")
        v[k] = l["valeur"]
    for (m, r, c, a), x in v.items():
        if r == "Total" and c == "ensemble":
            s = sum(y for (mm, rr, cc, aa), y in v.items() if mm == m and aa == a and rr != "Total" and cc == "ensemble")
            tol = 0.11 if m == "taux_couverture" else 0.5
            if abs(s - x) > tol:
                ecarts.append(f"ACAPS AMO {m} {a} : Total {x:g} ≠ Σ {s:g}")
        if m == "ayants_droit" and c == "ensemble" and r != "Total":
            cj, en = v.get((m, r, "conjoints", a)), v.get((m, r, "enfants", a))
            if cj is not None and en is not None and abs(cj + en - x) > 0.5:
                ecarts.append(f"ACAPS AMO ayants droit {r} {a} : {x:g} ≠ {cj:g} + {en:g}")
    def eff(m, regimes, a):
        return sum(v.get((m, r, "ensemble", a), 0.0) for r in regimes)
    groupes = {"AMO-CNOPS": ("AMO-CNOPS",), "AMO-TNS": ("AMO-TNS",),
               "CNSS+Etudiants": ("AMO-CNSS", "AMO-Etudiants"), "Total": ("Total",)}
    for a in sorted({k[3] for k in v}):
        for g, rs in groupes.items():
            if not any(("assures", r, "ensemble", a) in v for r in rs):
                continue
            b, t = eff("beneficiaires", rs, a), eff("assures", rs, a) + eff("ayants_droit", rs, a)
            if abs(b - t) > 0.5 and (g, a) not in ACAPS_AMO_EFF_ECARTS_DOCUMENT:
                ecarts.append(f"ACAPS AMO bénéficiaires {g} {a} : {b:g} ≠ assurés + ayants droit {t:g}")
    return ecarts


# Réserves de l'AMO de base, 2012-2023 : ACAPS PS 2023, tab. 41 à 44, p. 36 du PDF (couche texte).
# Rupture de 2022 (note 20) : « Excédents cumulés » désigne dès 2022 les excédents non affectés, à la
# suite de la circulaire de l'ACAPS PS/9/21 du 26 septembre 2021 ; la réserve de sécurité absorbe
# l'essentiel des excédents. Libellé « Excédents cumulés20 » : appel de note collé (tab. 41).
ACAPS_AMO_RES_PAGE = 36
ACAPS_AMO_RES_TABLEAUX = {41: "AMO-CNSS", 42: "AMO-CNOPS", 43: "AMO-Etudiants", 44: "AMO-TNS"}
ACAPS_AMO_RES_POSTES = {"Excédents cumulés": "excedents_cumules", "Réserves techniques": "reserves_techniques",
                        "PPAP": "ppap", "Réserve de sécurité": "reserve_securite", "Total": "total"}


def lire_acaps_amo_reserves() -> list[dict]:
    pdf = ACAPS_PS[0]
    out, tab, entetes = [], None, []
    for l in _texte(pdf)[ACAPS_AMO_RES_PAGE - 1]:
        m = re.match(r"\s*Tableau (\d+)\.", l)
        if m:
            tab, entetes = int(m.group(1)), []
            continue
        if tab not in ACAPS_AMO_RES_TABLEAUX:
            continue
        if re.fullmatch(r"\s*(20\d\d\s+)+20\d\d\s*", l):
            entetes = [(int(x.group()), x.end()) for x in re.finditer(r"20\d\d", l)]
            continue
        if not entetes or not l.strip():
            continue
        lib = re.split(r"\s{2,}", l.strip())[0]
        poste = ACAPS_AMO_RES_POSTES.get(re.sub(r"\d+$", "", lib))
        if poste is None:
            continue
        decal = l.index(lib) + len(lib)
        for x in _AMO_NOMBRE.finditer(l[decal:]):
            brut = x.group().replace(" ", "")
            if brut == "-":
                continue
            fin = decal + x.end()
            annee = min(entetes, key=lambda e: abs(e[1] - fin))[0]
            out.append({"source": pdf, "page_pdf": ACAPS_AMO_RES_PAGE, "tableau": tab,
                        "regime": ACAPS_AMO_RES_TABLEAUX[tab], "poste": poste, "annee": annee,
                        "valeur_mdh": float(brut.replace(".", "").replace(",", ".")),
                        "imprime": x.group().strip()})
    return out


def controler_acaps_amo_reserves(lignes: list[dict], tolerance: float = 0.15) -> list[str]:
    """Réserves techniques = PPAP + réserve de sécurité ; total = excédents cumulés + réserves
    techniques ; cinq postes par (régime, année) ; une valeur par clé."""
    ecarts, v = [], {}
    for l in lignes:
        k = (l["regime"], l["poste"], l["annee"])
        if k in v:
            ecarts.append(f"ACAPS AMO réserves : doublon {k}")
        v[k] = l["valeur_mdh"]
    for r, a in sorted({(k[0], k[2]) for k in v}):
        g = {p: v.get((r, p, a)) for p in ACAPS_AMO_RES_POSTES.values()}
        if None in g.values():
            ecarts.append(f"ACAPS AMO réserves {r} {a} : poste manquant {g}")
            continue
        if abs(g["ppap"] + g["reserve_securite"] - g["reserves_techniques"]) > tolerance:
            ecarts.append(f"ACAPS AMO réserves {r} {a} : techniques {g['reserves_techniques']} ≠ PPAP + sécurité")
        if abs(g["excedents_cumules"] + g["reserves_techniques"] - g["total"]) > tolerance:
            ecarts.append(f"ACAPS AMO réserves {r} {a} : total {g['total']} ≠ excédents + techniques")
    return ecarts


# Effectifs des régimes de retraite 2012-2023 : ACAPS PS 2023, tab. 1 à 6, p. 24-25 du PDF. Série
# contrôlée du dépôt de sources morocco (scripts/maroc_acaps_effectifs.py, repris de mena le 30/12, Q361 a, couche texte, quatre écarts du
# document relus sur l'image, diagnostic-maroc-acaps-effectifs.csv) ; figée ici telle quelle.
SERIES_MENA = Path(os.environ.get("SERIES_MENA", SOURCES / "morocco" / "sources" / "series"))
# Écarts imprimés dans le document (relus sur l'image par sources-mena) : (tableau, groupe, année)
ACAPS_EFFECTIFS_ECARTS_DOCUMENT = {("2", "", 2016), ("6", "", 2017)}


def lire_acaps_effectifs() -> list[dict]:
    out = []
    with open(SERIES_MENA / "maroc-acaps-effectifs-retraite.csv", encoding="utf-8") as f:
        for l in csv.DictReader(f):
            out.append({"source": "acaps-rapport-prevoyance-sociale-2023-fr.pdf", "page_pdf": int(l["page_pdf"]),
                        "tableau": l["tableau"], "groupe": l["groupe"], "ligne": l["ligne"],
                        "annee": int(l["annee"]), "valeur": float(l["valeur"]), "unite": l["unite"]})
    return out


def controler_acaps_effectifs(lignes: list[dict]) -> list[str]:
    """Totaux = sommes (tab. 1, 2, 5, 6 ; par groupe et toutes catégories), hors écarts du document."""
    ecarts = []
    v = {(l["tableau"], l["groupe"], l["ligne"], l["annee"]): l["valeur"] for l in lignes}
    for tab in ("1", "2", "5", "6"):
        groupes = {g for (t, g, _, _) in v if t == tab}
        for g in groupes:
            for a in range(2012, 2024):
                tot = v.get((tab, g, "total", a))
                if tot is None:
                    continue
                if g == "" and len(groupes) > 1:
                    s = sum(x for (t, gg, li, aa), x in v.items() if t == tab and gg and li == "total" and aa == a)
                else:
                    s = sum(x for (t, gg, li, aa), x in v.items() if t == tab and gg == g and li != "total" and aa == a)
                if s and abs(tot - s) > 0.5 and (tab, g, a) not in ACAPS_EFFECTIFS_ECARTS_DOCUMENT:
                    ecarts.append(f"ACAPS effectifs tab. {tab} {g or 'ensemble'} {a} : total − Σ = {tot - s:.0f}")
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


# Évolution 2014-2022 (feuille Partie2, tab. EV 1 à EV 3) et concentration 2001-2022 (feuille
# Partie4, tab. Inég 1-2). Note 2 du tableur : ces évolutions suivent la nomenclature analytique
# antérieure à la COICOP 2022 (les niveaux ne s'enchainent pas avec SD 01). Sous-groupes imprimés
# sous leur groupe (EV 1-2) : repérés par ENNVM_SOUS_GROUPES, exclus des sommes.
ENNVM_EV_FEUILLE = "Partie2-Evolution de la DAMP"
ENNVM_INEG_FEUILLE = "Partie4-Inégalités"
ENNVM_SOUS_GROUPES = {"Hygiène", "Soins médicaux", "Enseignement", "Loisirs et culture", "Transport",
                      "Communication"}
# EV 5 : groupes et sous-groupes de la dépense non alimentaire, par milieu (disposition de EV 3).
ENNVM_EV5_SOUS_GROUPES = {"Hygiène": "Hygiène et soins de santé",
                          "Soins médicaux": "Hygiène et soins de santé",
                          "Transport": "Transport et communication",
                          "Communication": "Transport et communication",
                          "Culture et loisirs": "Loisirs et culture et enseignement",
                          "Enseignement": "Loisirs et culture et enseignement"}
ENNVM_EV5_TOTAUX = {"Dépense alimentaire", "Dépenses non alimentaires"}
# Écarts du document (accroissement annuel moyen 2014/2022, national) : EV 4 et EV 5 impriment
# 2,7 et 2,8 (soins médicaux), -10,9 et -11,0 (culture et loisirs).
ENNVM_EV4_EV5_ECARTS_DOCUMENT = {("Soins médicaux", "accroissement_annuel"),
                                 ("Culture et loisirs", "accroissement_annuel")}


def _nombre_xl(x) -> float:
    return float(str(x).replace("\u202f", "").replace("\xa0", "").replace(" ", ""))


def lire_ennvm_evolution() -> list[dict]:
    """EV 1 (DAMP, DH courants) et EV 2 (CB, %) par groupe, milieu et année ; EV 3 (totaux :
    dépense totale, alimentaire, non alimentaire) et EV 5 (groupes et sous-groupes, par milieu) :
    niveaux 2014, 2019, 2022 et accroissements ; EV 4 (groupes, national) : niveaux 2014 et 2022,
    accroissements 2014/2022."""
    df = pd.read_excel(CORPUS / ENNVM_XLSX, sheet_name=ENNVM_EV_FEUILLE, header=None)
    out, tab, cols, agregat = [], None, {}, None
    base = {"source": ENNVM_XLSX, "feuille": ENNVM_EV_FEUILLE}
    for i, r in df.iterrows():
        c0 = str(r[0]).strip() if pd.notna(r[0]) else ""
        m = re.match(r"Tableau (EV \d)", c0)
        if m:
            tab, cols, milieux = m.group(1), {}, {}
            continue
        if tab not in ("EV 1", "EV 2", "EV 3", "EV 4", "EV 5"):
            continue
        vals = {j: str(v).strip() for j, v in enumerate(r) if pd.notna(v) and str(v).strip()}
        if tab in ("EV 1", "EV 2"):
            if 0 not in vals and "2014" in vals.values():
                cols = {j: (max(k for k in milieux if k <= j), int(v)) for j, v in vals.items()
                        if re.fullmatch(r"20\d\d", v) and j < 7}
                cols = {j: (milieux[k], a) for j, (k, a) in cols.items()}
                continue
            if set(vals.values()) & {"Urbain", "Rural"} and 0 not in vals:
                milieux = {j: v for j, v in vals.items() if v in ("Urbain", "Rural", "National")}
                continue
            if cols and c0 and c0 not in ("DAMP",):
                for j, (mil, a) in cols.items():
                    if j in vals:
                        out.append({**base, "ligne": i + 1, "tableau": tab, "agregat": c0,
                                    "niveau": "sous-groupe" if c0 in ENNVM_SOUS_GROUPES else
                                    ("total" if c0 == "Total" else "groupe"),
                                    "milieu": mil, "mesure": "DAMP" if tab == "EV 1" else "CB",
                                    "periode": str(a), "valeur": _nombre_xl(vals[j])})
        elif tab == "EV 4":
            if 0 not in vals and "2014/2022" in vals.values():
                cols = {1: ("DAMP", "2014"), 2: ("DAMP", "2022"), 3: ("accroissement_total", "2014/2022"),
                        4: ("accroissement_annuel", "2014/2022"), 5: ("accroissement_annuel_reel", "2014/2022")}
                continue
            if cols and c0:
                for j, (mes, p) in cols.items():
                    out.append({**base, "ligne": i + 1, "tableau": tab, "agregat": c0,
                                "niveau": "total" if c0 == "Dépense totale" else "groupe",
                                "milieu": "National", "mesure": mes, "periode": p,
                                "valeur": _nombre_xl(vals[j])})
        else:  # EV 3 et EV 5
            if 0 not in vals and "2014/2019" in vals.values():
                mes = ["DAMP"] * 3 + ["accroissement_total"] * 3 + ["accroissement_annuel"] * 3 + \
                      ["accroissement_annuel_reel"] * 3
                cols = {j: (mes[j - 1], vals[j]) for j in range(1, 13)}
                continue
            if len(vals) == 1 and 0 in vals:
                agregat = c0
                continue
            if cols and c0 in ("Urbain", "Rural", "National"):
                for j, (mes, p) in cols.items():
                    niv = ("total" if tab == "EV 3" or agregat in ENNVM_EV5_TOTAUX else
                           "sous-groupe" if agregat in ENNVM_EV5_SOUS_GROUPES else "groupe")
                    out.append({**base, "ligne": i + 1, "tableau": tab, "agregat": agregat,
                                "niveau": niv, "milieu": c0, "mesure": mes, "periode": p,
                                "valeur": _nombre_xl(vals[j])})
    return out


def controler_ennvm_evolution(lignes: list[dict]) -> list[str]:
    """EV 1 : Σ des groupes = total (±4 DH) ; EV 2 : Σ des CB = 100 (±0,6) ; EV 3 : niveaux = EV 1
    (total, alimentation) ; accroissement total 2014/2022 = rapport des niveaux (±0,15 point)."""
    ecarts, v, s = [], {}, {}
    for l in lignes:
        k = (l["tableau"], l["agregat"], l["milieu"], l["mesure"], l["periode"])
        if k in v:
            ecarts.append(f"ENNVM évolution : doublon {k}")
        v[k] = l["valeur"]
        if l["niveau"] == "groupe" and l["tableau"] in ("EV 1", "EV 2"):
            kk = (l["tableau"], l["milieu"], l["periode"])
            s[kk] = s.get(kk, 0.0) + l["valeur"]
    for (t, mil, p), x in s.items():
        tot = v.get((t, "Total", mil, "DAMP" if t == "EV 1" else "CB", p))
        if tot is None or abs(x - tot) > (4 if t == "EV 1" else 0.6):
            ecarts.append(f"ENNVM {t} {mil} {p} : Σ groupes {x:g} ≠ total {tot}")
    for ag3, ag1 in (("Dépense Totale", "Total"), ("Dépense alimentaire", "Alimentation")):
        for mil in ("Urbain", "Rural", "National"):
            for a in ("2014", "2022"):
                x3, x1 = v.get(("EV 3", ag3, mil, "DAMP", a)), v.get(("EV 1", ag1, mil, "DAMP", a))
                if x3 is None or x1 is None or abs(x3 - x1) > 0.5:
                    ecarts.append(f"ENNVM EV 3 / EV 1 {ag3} {mil} {a} : {x3} ≠ {x1}")
    for (t, ag, mil, mes, p), x in v.items():
        if t in ("EV 3", "EV 4", "EV 5") and mes == "accroissement_total":
            a0, a1 = p.split("/")
            n0, n1 = v.get((t, ag, mil, "DAMP", a0)), v.get((t, ag, mil, "DAMP", a1))
            # tolérance : arrondi de l'accroissement (0,05) et des niveaux au dirham (±0,5 DH)
            tol = 0.05 + 50 * (1 / n0 + n1 / n0 ** 2)
            if abs(100 * (n1 / n0 - 1) - x) > max(tol, 0.15):
                ecarts.append(f"ENNVM {t} {ag} {mil} {p} : accroissement {x} ≠ {100 * (n1 / n0 - 1):.2f}")
    # EV 4 : Σ des groupes = dépense totale (±4 DH) ; = EV 5 national (niveaux et accroissements).
    for a in ("2014", "2022"):
        sg = sum(x for (t, ag, mil, mes, p), x in v.items()
                 if t == "EV 4" and mes == "DAMP" and p == a and ag != "Dépense totale")
        tot = v.get(("EV 4", "Dépense totale", "National", "DAMP", a))
        if tot is None or abs(sg - tot) > 4:
            ecarts.append(f"ENNVM EV 4 {a} : Σ groupes {sg:g} ≠ total {tot}")
    for (t, ag, mil, mes, p), x in v.items():
        if t == "EV 4" and ag != "Dépense totale":
            ag5 = "Dépense alimentaire" if ag == "Alimentation" else ag
            y = v.get(("EV 5", ag5, "National", mes, p))
            if (y is None or abs(x - y) > 0.05) and (ag, mes) not in ENNVM_EV4_EV5_ECARTS_DOCUMENT:
                ecarts.append(f"ENNVM EV 4 / EV 5 {ag} {mes} {p} : {x} ≠ {y}")
    # EV 5 : Σ des groupes non alimentaires = dépenses non alimentaires ; Σ des sous-groupes = groupe
    # (±4 DH) ; dépense alimentaire et non alimentaire = EV 3.
    for mil in ("Urbain", "Rural", "National"):
        for a in ("2014", "2019", "2022"):
            n = lambda ag: v.get(("EV 5", ag, mil, "DAMP", a))
            groupes = {ag for (t, ag, *_ ) in v if t == "EV 5"} - ENNVM_EV5_TOTAUX - set(ENNVM_EV5_SOUS_GROUPES)
            sg, tot = sum(n(g) or 0 for g in groupes), n("Dépenses non alimentaires")
            if tot is None or abs(sg - tot) > 4:
                ecarts.append(f"ENNVM EV 5 {mil} {a} : Σ groupes {sg:g} ≠ non alimentaire {tot}")
            for parent in set(ENNVM_EV5_SOUS_GROUPES.values()):
                ss = sum(n(f) or 0 for f, pp in ENNVM_EV5_SOUS_GROUPES.items() if pp == parent)
                if n(parent) is None or abs(ss - n(parent)) > 4:
                    ecarts.append(f"ENNVM EV 5 {parent} {mil} {a} : Σ sous-groupes {ss:g} ≠ {n(parent)}")
            for ag in ENNVM_EV5_TOTAUX:
                x3 = v.get(("EV 3", ag, mil, "DAMP", a))
                if x3 is None or n(ag) is None or abs(x3 - n(ag)) > 0.5:
                    ecarts.append(f"ENNVM EV 5 / EV 3 {ag} {mil} {a} : {n(ag)} ≠ {x3}")
    return ecarts


def lire_ennvm_inegalites() -> list[dict]:
    """Inég 1 (quintiles) et Inég 2 (déciles) : part de chaque classe dans la masse des dépenses
    (%), par milieu, en 2001, 2007, 2014 et 2022 (année lue dans le libellé de ligne)."""
    df = pd.read_excel(CORPUS / ENNVM_XLSX, sheet_name=ENNVM_INEG_FEUILLE, header=None)
    out, tab, milieu, classes = [], None, None, {}
    for i, r in df.iterrows():
        vals = {j: str(v).strip() for j, v in enumerate(r) if pd.notna(v) and str(v).strip()}
        if not vals:
            continue
        c0 = vals.get(0, "")
        m = re.match(r"Tab[Il]eau (Inég \d)", c0)
        if m:
            tab = m.group(1)
            continue
        if c0 in ("National", "Urbain", "Rural") and len(vals) == 1:
            milieu = c0
            continue
        if 0 not in vals and "Total" in vals.values():
            classes = vals
            continue
        a = re.search(r"(20\d\d)$", c0)
        if tab and classes and c0.startswith("Part dans la masse") and a:
            for j, cl in classes.items():
                out.append({"source": ENNVM_XLSX, "feuille": ENNVM_INEG_FEUILLE, "ligne": i + 1,
                            "tableau": tab, "milieu": milieu, "classe": cl, "annee": int(a.group(1)),
                            "part_pct": _nombre_xl(vals[j])})
    return out


def controler_ennvm_inegalites(lignes: list[dict]) -> list[str]:
    """Σ des classes = 100 (±0,3, arrondis : note 4 du tableur) ; total imprimé = 100 ; 5 ou 10
    classes par (tableau, milieu, année) ; 4 années × 3 milieux par tableau."""
    ecarts, g = [], {}
    for l in lignes:
        g.setdefault((l["tableau"], l["milieu"], l["annee"]), {})[l["classe"]] = l["part_pct"]
    for k, d in g.items():
        n = 5 if k[0] == "Inég 1" else 10
        s = sum(x for c, x in d.items() if c != "Total")
        if len(d) != n + 1 or d.get("Total") != 100 or abs(s - 100) > 0.3:
            ecarts.append(f"ENNVM {k} : {len(d) - 1} classes, Σ = {s:.1f}, total {d.get('Total')}")
    if len(g) != 24:
        ecarts.append(f"ENNVM inégalités : {len(g)} groupes (24 attendus)")
    return ecarts


# ── HCP, indice des prix à la consommation (base 2017) ─────────────────────────
# Classeur lié depuis hcp.ma (article a2513, « IPC 2017 par grandes divisions ») ; feuille annuelle
# (moyennes annuelles, 2017 = 100), lue telle quelle. Aucun raccord avec les bases 2006 ou 1989 (ICV) :
# le HCP n'en publie pas avec ce classeur.
HCP_IPC_XLSX = "hcp-ipc-2017-grandes-divisions.xlsx"
HCP_IPC_FEUILLE = "annuel (Base 100  2017)"
HCP_IPC_COLONNES = {"Alimentation": "alimentation", "Produits Non Alimentaires": "non_alimentaire",
                    "Indice Général": "ensemble"}


def lire_hcp_ipc() -> list[dict]:
    """IPC annuel base 2017 : une ligne par (année, agrégat), valeur lue (une décimale)."""
    df = pd.read_excel(CORPUS / HCP_IPC_XLSX, sheet_name=HCP_IPC_FEUILLE, header=None)
    entete = next(i for i in range(len(df)) if str(df.iloc[i, 1]).strip() == "Années")
    cols = {j: HCP_IPC_COLONNES[str(df.iloc[entete, j]).strip()] for j in range(2, df.shape[1])
            if str(df.iloc[entete, j]).strip() in HCP_IPC_COLONNES}
    out = []
    for i in range(entete + 1, len(df)):
        a = df.iloc[i, 1]
        if not re.fullmatch(r"\d{4}", str(a).strip()):
            continue
        for j, agregat in cols.items():
            out.append({"source": HCP_IPC_XLSX, "feuille": HCP_IPC_FEUILLE, "ligne": i + 1,
                        "agregat": agregat, "annee": int(a), "indice": float(df.iloc[i, j])})
    return sorted(out, key=lambda l: (l["agregat"], l["annee"]))


def controler_hcp_ipc(lignes: list[dict]) -> list[str]:
    """2017 = 100 pour chaque agrégat ; années continues ; trois agrégats par année."""
    ecarts, g = [], {}
    for l in lignes:
        g.setdefault(l["agregat"], {})[l["annee"]] = l["indice"]
    for ag, d in g.items():
        if d.get(2017) != 100:
            ecarts.append(f"IPC HCP {ag} : 2017 = {d.get(2017)} (100 attendu)")
        if sorted(d) != list(range(min(d), max(d) + 1)):
            ecarts.append(f"IPC HCP {ag} : années discontinues {sorted(d)}")
    if set(g) != set(HCP_IPC_COLONNES.values()):
        ecarts.append(f"IPC HCP : agrégats {sorted(g)}")
    return ecarts


def ecrire(nom: str, lignes: list[dict]) -> None:
    SORTIE.mkdir(parents=True, exist_ok=True)
    with open(SORTIE / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)
    print(f"{nom} : {len(lignes)} valeurs")


def main() -> int:
    ecrire("hcp-b111-ressources-emplois.csv", lire_hcp("hcp-cn-b14-dcn2022-b111.xlsx"))
    ecrire("hcp-b441-administrations-publiques.csv", lire_hcp("hcp-cn-adm-publiques-2014-b441.xlsx"))
    pib_long = lire_pib_long()
    ecrire("hcp-pib-long.csv", pib_long)
    ecrire("wdi-pib.csv", lire_wdi_pib())
    ecrire("undata-pib-scn68.csv", lire_undata_pib())
    prelevements = lire_prelevements_long()
    ecrire("hcp-prelevements-long.csv", prelevements)
    ecrire("rcar-salaire-plafond.csv", lire_rcar_plafond())

    ecrire("hcp-s13-distribution-secondaire-pdf.csv",
           [l for f, pg, ed in HCP_PDF_S13 for l in lire_s13_pdf(f, pg, ed)])
    ecrire("hcp-s13-affectation-primaire-pdf.csv",
           [l for f, pg, ed in HCP_PDF_S13_PRIMAIRE for l in lire_s13_d2_pdf(f, pg, ed)])

    menages = [l for l in lire_hcp("hcp-cn-menages-2014-b451.xlsx")
               if l["compte"] == "Compte de distribution secondaire du revenu"]
    for l in menages:
        l.update(edition="Base 2014, tableur B451", page_pdf="", statut="")
    menages += [l for f, pg, ed in HCP_PDF_S14 for l in lire_s14_pdf(f, pg, ed)]
    ecarts_s14 = (controler_s14(menages) + controler_pib_long(pib_long)
                  + controler_prelevements_long(prelevements, pib_long))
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
    # Totaux des éditions de décembre 2020 à 2025 (p. 4) : dénominateurs « recettes de l'État »
    # (finances locales). Le détail par impôt n'est relevé que pour décembre 2025 (contrôlé ci-dessous).
    bmsfp_totaux = []
    for an in range(2020, 2026):
        lus = lire_tableau(f"tgr-bmsfp-{an}-12-fr.pdf", "RECETTES ORDINAIRES", BMSFP_TOTAUX,
                           [str(an - 1), f"LF {an}", str(an)], n_lignes=80)
        for l in lus:
            l["edition"] = f"décembre {an}"
        bmsfp_totaux += [l for l in lus if an < 2025 or l["poste"] == "recettes_ordinaires"]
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
    effectifs = lire_acaps_effectifs()
    ecrire("acaps-effectifs-retraite.csv", effectifs)
    ecarts_s14 += controler_acaps_effectifs(effectifs)
    amo = lire_acaps_amo()
    ecrire("acaps-amo-regimes.csv", amo)
    ecarts_s14 += controler_acaps_amo(amo)
    amo_eff = lire_acaps_amo_effectifs()
    ecrire("acaps-amo-effectifs.csv", amo_eff)
    ecarts_s14 += controler_acaps_amo_effectifs(amo_eff)
    amo_res = lire_acaps_amo_reserves()
    ecrire("acaps-amo-reserves.csv", amo_res)
    ecarts_s14 += controler_acaps_amo_reserves(amo_res)
    ecarts = ecarts_s14 + controler_acaps(acaps) + controler(bmsfp, CONTROLES["bmsfp"]) + controler(scrt, CONTROLES["scrt"])
    ecrire("tgr-bmsfp-recettes-brutes.csv",
           [{k: l[k] for k in ("source", "edition", "page_pdf", "poste", "colonne", "valeur_mdh")}
            for l in bmsfp + bmsfp_totaux])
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
    evo = lire_ennvm_evolution()
    ecrire("hcp-ennvm-evolution.csv", evo)
    ecarts += controler_ennvm_evolution(evo)
    ineg = lire_ennvm_inegalites()
    ecrire("hcp-ennvm-inegalites.csv", ineg)
    ecarts += controler_ennvm_inegalites(ineg)
    ipc = lire_hcp_ipc()
    ecrire("hcp-ipc-2017.csv", ipc)
    ecarts += controler_hcp_ipc(ipc)
    for e in ecarts:
        print(f"ÉCART : {e}")
    print(f"contrôles : {len(ecarts)} écart(s)")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
