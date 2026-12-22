"""Comptes des secteurs institutionnels (HCP, base 2014, SCN 2008), séquence complète, quatre éditions.

Lit, dans les PDF « Comptes nationaux des secteurs institutionnels » 2022-2025 (couche texte,
pdftotext -layout), toutes les pages de comptes (S.1, S.11-S.15, S.2) : production, exploitation,
revenus primaires, distribution secondaire, redistribution en nature, utilisation, utilisation
ajustée, capital. Valeurs LUES, jamais calculées ; les sommes ne servent qu'aux contrôles.

    uv run python scripts/series_ma_secteurs.py      # écrit data/series/hcp-secteurs-comptes-pdf.csv
                                                     # + data/series/hcp-secteurs-controles.csv
Pages repérées par leur pied de page (« Comptes des … ») et leur en-tête « Code / Opérations »,
jamais par un numéro codé en dur. Une colonne `statut` porte les étoiles de l'année (* semi-définitif,
** provisoire). Les éditions ne sont jamais raccordées.
"""
from __future__ import annotations

import csv
import math
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from series_ma import CORPUS, SORTIE  # noqa: E402

EDITIONS = {2022: "hcp-cn-secteurs-2022-fr.pdf", 2023: "hcp-cn-secteurs-2023-fr.pdf",
            2024: "hcp-cn-secteurs-2024-fr.pdf", 2025: "hcp-cn-secteurs-2025-fr.pdf"}
NOM_EDITION = "Comptes des secteurs institutionnels {}"
PIED = [("économie totale", "S.1"), ("sociétés non financières", "S.11"),
        ("sociétés financières", "S.12"), ("administrations", "S.13"), ("ménages", "S.14"),
        ("isblsm", "S.15"), ("reste du monde", "S.2")]
NOMBRE = re.compile(r"^-?\s?\d+(?: \d{3})*$")
CODE = re.compile(r"^([A-Z]{1,2}\.\d+(?:\.\d+)?[a-z]?(?:/[A-Z]\.\d+)?)\b\s*(.*)$")
ANNEES = re.compile(r"(20\d\d)(\*{0,2})")
ANNEES_POS = ANNEES


SCN = {"B.1": "B.1g", "B.2": "B.2g", "B.3": "B.3g", "B.2/B.3": "B.2g/B.3g", "B.5": "B.5g",
       "B.6": "B.6g", "B.7": "B.7g", "B.8": "B.8g", "P.51": "P.51g"}
SOUS_P1 = {"production marchande": "P.11", "production pour usage final propre": "P.12",
           "production non marchande": "P.13"}


def code_scn(code: str, lib: str, secteur: str) -> str:
    """Code SCN 2008 de l'opération. L'imprimé réutilise « P.1 » pour les sous-postes de la
    production (marchande, non marchande) ; B.1 est le PIB pour S.1 (B.1*g), sinon la VAB (B.1g)."""
    l = lib.lower()
    if code == "P.1" and l in SOUS_P1:
        return SOUS_P1[l]
    if code == "B.1" and secteur == "S.1" and "produit int" in l:
        return "B.1*g"
    return SCN.get(code, code)


def secteur_page(lignes: list[str]) -> str | None:
    pied = " ".join(l.strip().lower() for l in lignes[-12:] if l.strip())
    pied = re.sub(r"\s+", " ", pied)
    for cle, s in PIED:
        if re.search(r"comptes? (de l[’']|des? |du )?" + cle, pied):
            return s
    return None


def lire_page(lignes, no, secteur, pdf, edition):
    """Lignes (compte, cote, code, libellé, années) d'une page de comptes."""
    ent = next(l for l in lignes if re.match(r"\s*Code\s+Op", l))
    annees = ANNEES.findall(ent)
    compte, cote, sous, out, pending, pre = "", "", "", [], None, []
    corps = lignes[lignes.index(ent) + 1:]
    for l in corps:
        t = l.strip()
        if not t:
            continue
        if t.startswith("(*"):
            break
        if t in ("Ressources", "Emplois"):
            if t == "Ressources" and cote == "emplois":   # nouveau bloc (ex. capital b) sans « b) »)
                sous = "b" if not sous else chr(ord(sous) + 1)
            cote, pre, pending = t.lower(), [], None
            continue
        if t.startswith("Compte ") and not re.search(r"\d\s*$", t):
            if not compte or not t.startswith(("Compte de capital",)) or compte != "Compte de capital":
                compte = t
            sous, cote, pre = "", "", []
            if t.startswith("Compte de capital"):
                compte = "Compte de capital"
            continue
        m = re.match(r"^([ab])\) ", t)
        if m:
            sous = m.group(1)
            cote, pre = "", []
            continue
        cellules = [(m.group(0), m.end()) for m in re.finditer(r"(?:\S+ ?)+(?<! )", l)]
        morceaux = [c for c, _ in cellules]
        nums = [c for c, _ in cellules if NOMBRE.match(c.replace("- ", "-"))]
        fins = [e for c, e in cellules if NOMBRE.match(c.replace("- ", "-"))]
        txt = [c for c, _ in cellules if c not in nums]
        code, lib = None, " ".join(txt)
        if txt:
            m = CODE.match(txt[0])
            if m and (len(txt[0]) < 12 or m.group(2) == "" or True):
                code, lib = m.group(1), " ".join(([m.group(2)] if m.group(2) else []) + txt[1:])
        if code and not nums:
            pending = (code, " ".join(pre + ([lib] if lib else [])))
            pre = []
            continue
        if nums and not code and pending:
            code, lib = pending[0], (pending[1] + " " + lib).strip()
            pending = None
        if code and nums:
            assign = "ordre"
            if len(nums) != len(annees):   # cellule(s) vide(s) : lecture par position
                assign = "position"
                cols = [m.end() for m in ANNEES_POS.finditer(ent)]
                placees = [None] * len(annees)
                for n, e in zip(nums, fins):
                    j = min(range(len(cols)), key=lambda i: abs(cols[i] - e))
                    placees[j] = n
                if len([x for x in placees if x]) != len(nums):
                    raise ValueError(f"{pdf} p. {no} {code}: {nums} pour {annees}")
                nums = placees
            if sous == "b" and not compte.startswith("Compte de capital"):
                sous = ""
            out.append((compte + (f" ({sous})" if sous else ""), cote, code,
                        " ".join(pre + [lib]).strip(), nums, assign))
            pre, pending = [], None
        elif not code and not nums:
            pre.append(lib)
    return annees, out


lectures_pied: list[str] = []


def lire_edition(an):
    pdf = EDITIONS[an]
    txt = subprocess.run(["pdftotext", "-layout", str(CORPUS / pdf), "-"], check=True,
                         capture_output=True, text=True).stdout
    lignes_tot, pages, suiv = [], defaultdict(list), ""
    for no, p in enumerate(txt.split("\f"), 1):
        L = p.splitlines()
        if not any(re.match(r"\s*Code\s+Op", l) for l in L):
            continue
        s = secteur_page(L)
        if s == "S.12" and re.search(r"non financi", " ".join(L[-12:]).lower()):
            s = "S.11"
        if s is None:   # pied de page illisible (texte entremêlé) : S.11 suit S.1 dans toutes les éditions
            if suiv == "S.1" or suiv == "S.11":
                s = "S.11"
                lectures_pied.append(f"{an} p. {no} : pied illisible, secteur S.11 déduit de l'ordre")
            else:
                continue
        suiv = s
        annees, rows = lire_page(L, no, s, pdf, NOM_EDITION.format(an))
        pages[s].append(no)
        for compte, cote, code, lib, nums, assign in rows:
            for k, ((a, et), n) in enumerate(zip(annees, nums)):
                if n is None:
                    continue
                lignes_tot.append({"source": pdf, "edition": NOM_EDITION.format(an), "page_pdf": no,
                                   "secteur": s, "compte": compte, "cote": cote, "code": code,
                                   "code_scn": code_scn(code, lib, s),
                                   "operation": lib, "annee": int(a), "statut": et, "assignation": assign,
                                   "valeur_mdh": int(n.replace("- ", "-").replace(" ", ""))})
    return lignes_tot, pages


def controler(lignes):
    """Équilibre de chaque compte : solde = Σ ressources − Σ emplois (hors solde), à l'arrondi
    (0,5 par valeur imprimée en jeu). Et somme des secteurs = S.1 pour les opérations additives."""
    res = []
    blocs = defaultdict(list)
    for l in lignes:
        blocs[(l["edition"], l["secteur"], l["compte"], l["page_pdf"], l["annee"])].append(l)
    for cle, L in blocs.items():
        codes = {l["code_scn"] for l in L}
        # opérations de premier niveau : on écarte les sous-postes (D.41 sous D.4, P.71 sous P.7)
        def haut(l):
            c = l["code_scn"]
            return not (len(c) > 3 and (c[:-1] in codes or (c[:-2] in codes and c[-2] == ".")))
        L = [l for l in L if haut(l)]
        regle = ""
        if cle[2] == "Compte de capital" and any(l["code_scn"] == "B.10.1" and l["cote"] == "ressources" for l in L):
            # S.13, S.1, S.2 : B.10.1 est un sous-total placé dans les ressources ; on le contrôle
            # (B.10.1 = Σ ressources hors B.10.1), puis B.9 = B.10.1 − Σ emplois hors B.9.
            b10 = next(l for l in L if l["code_scn"] == "B.10.1")
            r0 = sum(l["valeur_mdh"] for l in L if l["cote"] == "ressources" and l is not b10)
            res.append({"controle": "sous_total_B.10.1", "edition": cle[0], "secteur": cle[1],
                        "compte": cle[2], "page_pdf": cle[3], "annee": cle[4], "solde": "B.10.1",
                        "imprime": b10["valeur_mdh"], "calcule": r0, "ecart": b10["valeur_mdh"] - r0,
                        "tolerance": math.ceil(0.5 * len(L)),
                        "resultat": "ok" if abs(b10["valeur_mdh"] - r0) <= math.ceil(0.5 * len(L)) else "ECART"})
            L = [l for l in L if not (l["cote"] == "ressources" and l is not b10)]
            regle = "B.10.1"
        emp_b = [l for l in L if l["cote"] == "emplois" and l["code"].startswith("B.")]
        res_b = [l for l in L if l["cote"] == "ressources" and l["code"].startswith("B.")]
        if emp_b:
            solde = emp_b[-1]
            r = sum(l["valeur_mdh"] for l in L if l["cote"] == "ressources")
            e = sum(l["valeur_mdh"] for l in L if l["cote"] == "emplois" and l is not solde)
            calcul = r - e
        elif res_b:
            solde = res_b[-1]
            r = sum(l["valeur_mdh"] for l in L if l["cote"] == "ressources" and l is not solde)
            e = sum(l["valeur_mdh"] for l in L if l["cote"] == "emplois")
            calcul = e - r
        else:
            continue
        if cle[1] == "S.1" and cle[2] == "Compte de production":
            continue   # contrôlé par pib_S1
        n = len(L)
        tol = math.ceil(0.5 * n)
        ecart = solde["valeur_mdh"] - calcul
        res.append({"controle": "equilibre_compte", "edition": cle[0], "secteur": cle[1],
                    "compte": cle[2], "page_pdf": cle[3], "annee": cle[4], "solde": solde["code"],
                    "imprime": solde["valeur_mdh"], "calcule": calcul, "ecart": ecart,
                    "tolerance": tol, "resultat": "ok" if abs(ecart) <= tol else "ECART"})
    # PIB de S.1 : B.1*g = P.1 − P.2 + D.21 + D.31 (D.31 imprimé négatif)
    pib = defaultdict(dict)
    for l in lignes:
        if l["secteur"] == "S.1" and l["code_scn"] in ("P.1", "P.2", "D.21", "D.31", "B.1*g"):
            pib[(l["edition"], l["annee"])].setdefault(l["code_scn"], l["valeur_mdh"])
    for (ed, a), v in pib.items():
        if len(v) == 5:
            c = v["P.1"] - v["P.2"] + v["D.21"] + v["D.31"]
            res.append({"controle": "pib_S1", "edition": ed, "secteur": "S.1", "compte": "Compte de production",
                        "page_pdf": "", "annee": a, "solde": "B.1*g", "imprime": v["B.1*g"], "calcule": c,
                        "ecart": v["B.1*g"] - c, "tolerance": 2,
                        "resultat": "ok" if abs(v["B.1*g"] - c) <= 2 else "ECART"})
    # sous-postes D.4 : D.4 = D.41 + D.42 + D.43 + D.44 + D.45 (chaque côté)
    d4 = defaultdict(dict)
    for l in lignes:
        if l["code_scn"].startswith("D.4") and l["compte"].startswith("Compte d’affectation"):
            d4[(l["edition"], l["secteur"], l["cote"], l["annee"])].setdefault(l["code_scn"], l["valeur_mdh"])
    for (ed, sec, cote, a), v in d4.items():
        if "D.4" in v and len(v) > 1:
            c = sum(x for k, x in v.items() if k != "D.4")
            res.append({"controle": "sous_postes_D.4", "edition": ed, "secteur": sec, "compte": cote,
                        "page_pdf": "", "annee": a, "solde": "D.4", "imprime": v["D.4"], "calcule": c,
                        "ecart": v["D.4"] - c, "tolerance": math.ceil(0.5 * len(v)),
                        "resultat": "ok" if abs(v["D.4"] - c) <= math.ceil(0.5 * len(v)) else "ECART"})
    # somme des secteurs S.11..S.15 = S.1 (opérations d'un même compte, même côté)
    cum = defaultdict(dict)
    for l in lignes:
        if l["code"].startswith(("P.", "D.21", "D.31", "B.1", "B.11")):
            continue
        k = (l["edition"], l["compte"], l["cote"], l["code"], l["annee"], l["operation"][:20])
        cum[k].setdefault(l["secteur"], l["valeur_mdh"])
    for k, v in cum.items():
        if "S.1" in v and all(s in v for s in ("S.11", "S.12", "S.13", "S.14", "S.15")):
            s = sum(v[x] for x in ("S.11", "S.12", "S.13", "S.14", "S.15"))
            tol = 3
            res.append({"controle": "somme_secteurs", "edition": k[0], "secteur": "S.1",
                        "compte": k[1], "page_pdf": "", "annee": k[4], "solde": k[3],
                        "imprime": v["S.1"], "calcule": s, "ecart": v["S.1"] - s, "tolerance": tol,
                        "resultat": "ok" if abs(v["S.1"] - s) <= tol else "ECART"})
    return res


# Écarts au-delà de l'arrondi, relus sur la page du PDF et classés (jamais masqués).
#   (édition, secteur, annee, solde) -> (classe, explication)
INCOH = "incohérence de la publication"
EXCEPTIONS = {
    ("2022", "S.13", 2020, "D.4"): ("expliqué", "D.44 (revenu de la propriété attribué aux assurés) non imprimé pour 2020 "
                                    "(cellule vide, laissée vide) ; D.4 − Σ sous-postes = 4 056 = valeur manquante probable, non imputée"),
    ("2022", "S.14", 2022, "B.7"): (INCOH, "B.7 imprimé 1 015 000 ≠ B.6 + D.63 = 1 033 572 (p. 23 de l'édition 2022)"),
    ("2023", "S.13", 2023, "B.7"): (INCOH, "B.7 imprimé 201 174 ≠ B.6 − D.63 (relu p. 21, édition 2023)"),
    ("2023", "S.14", 2023, "B.7"): (INCOH, "B.7 imprimé 1 114 259 ≠ B.6 + D.63 = 1 119 092 (p. 24, édition 2023)"),
    ("2024", "S.14", 2023, "B.7"): (INCOH, "B.7 imprimé 1 110 995 ≠ B.6 + D.63 (p. 25, édition 2024) ; année 2023 révisée"),
    ("2023", "S.2", 2023, "B.12"): (INCOH, "colonne 2023 de S.2 : D.61 reçu 58, D.7 reçu 65 (vs 142 et 6 886 en 2022) ; B.12 imprimé 9 045 (p. 28, édition 2023)"),
    ("2023", "S.13", 2022, "B.10.1"): (INCOH, "B.10.1 imprimé 16 705 ≠ somme des ressources 16 207 ; B.9 imprimé (−37 849) = 16 207 − emplois"),
    ("2023", "S.13", 2022, "B.9"): (INCOH, "conséquence de B.10.1 (498) : B.9 imprimé cohérent avec Σ, pas avec B.10.1 imprimé"),
    ("2024", "S.13", 2024, "B.5"): (INCOH, "D.4 versé imprimé 43 647 ≠ Σ sous-postes 43 654 (7 MDH) ; B.5 suit le calcul sur les sous-postes"),
    ("2025", "S.13", 2024, "B.5"): (INCOH, "D.4 versé imprimé 43 589 ≠ Σ sous-postes 43 596 (7 MDH) ; B.5 suit le calcul sur les sous-postes"),
    ("2024", "S.13", 2024, "D.4"): (INCOH, "D.4 versé imprimé 43 647 ≠ Σ sous-postes 43 654 (7 MDH)"),
    ("2025", "S.13", 2024, "D.4"): (INCOH, "D.4 versé imprimé 43 589 ≠ Σ sous-postes 43 596 (7 MDH)"),
    ("2024", "S.1", 2024, "D.4"): (INCOH, "S.1 D.4 imprimé ≠ Σ secteurs de 7 MDH, reflet de l'écart S.13 D.4 versé"),
    ("2025", "S.1", 2024, "D.4"): (INCOH, "S.1 D.4 imprimé ≠ Σ secteurs de 7 MDH, reflet de l'écart S.13 D.4 versé"),
}


def classer(ctr):
    for c in ctr:
        if c["resultat"] == "ECART":
            k = (c["edition"][-4:], c["secteur"], int(c["annee"]), c["solde"])
            classe, expl = EXCEPTIONS.get(k, ("ÉCHEC", "non expliqué"))
            c["resultat"], c["explication"] = classe, expl
        else:
            c["explication"] = ""
    return ctr


def libelles(lignes):
    """Table de correspondance : libellé imprimé (le plus fréquent) → code imprimé, code SCN 2008."""
    cpt = Counter((l["code"], l["code_scn"], l["operation"]) for l in lignes)
    return [{"code_imprime": c, "code_scn2008": scn, "libelle_imprime": lib, "occurrences": n}
            for (c, scn, lib), n in sorted(cpt.items())]


def ecrire(nom, lignes):
    SORTIE.mkdir(parents=True, exist_ok=True)
    with open(SORTIE / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)


def main() -> int:
    tout, bilan = [], []
    for an in EDITIONS:
        L, pages = lire_edition(an)
        tout += L
        bilan.append(f"{an}: {len(L)} valeurs, pages " +
                     " ".join(f"{s}:{len(p)}" for s, p in sorted(pages.items())))
    ctr = classer(controler(tout))
    ecrire("hcp-secteurs-comptes-pdf.csv", tout)
    ecrire("hcp-secteurs-controles.csv", ctr)
    ecrire("hcp-secteurs-libelles.csv", libelles(tout))
    print("\n".join(bilan + lectures_pied[:1] + [f"{len(lectures_pied)} pied(s) de page déduit(s)"]))
    print(Counter((c["controle"], c["resultat"]) for c in ctr))
    return 0


if __name__ == "__main__":
    sys.exit(main())
