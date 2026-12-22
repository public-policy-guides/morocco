"""Encadrés « Dans les comptes » des dispositifs du Maroc (socle.encadre_comptes).

Un fichier site/fr/encadres-comptes/<ref>.md par rattachement de plan-macro.yml qui porte une
opération ; inclus par la section « Dans les comptes » du chapitre domicile
(`{{< include ../encadres-comptes/<ref>.md >}}`).

Chiffres : HCP, « Comptes nationaux des secteurs institutionnels » (base 2014), lus par la porte du
dépôt (`tableaux_ma.lire`, data/series/hcp-secteurs-comptes-pdf.csv, catalogue
ma.hcp_s*_sequence_editions). Édition : la dernière ; année de référence : la plus récente de cette
édition sans étoile (ni « * » semi-définitif ni « ** » provisoire). Les éditions ne sont jamais
raccordées. Montant du guide : la série que le chapitre domicile publie pour l'année de référence
(`MONTANTS_GUIDE`), sinon « ne chiffre pas encore ».

    uv run python scripts/encadres_comptes.py              # écrit les encadrés
    uv run python scripts/encadres_comptes.py --verifier   # échoue si un encadré n'est pas à jour

Idempotent : même entrée, même sortie (aucune date d'exécution écrite).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from socle import encadre_comptes as ec
from socle import plan as socle_plan

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tableaux_ma as tm  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "site" / "fr"
SORTIE = FR / "encadres-comptes"
COMPTES = "hcp-secteurs-comptes-pdf.csv"
EDITION = "Comptes des secteurs institutionnels {}"
CLE_EDITION = "hcp-secteurs-{}"          # clé de citation (site/fr/references.json)

# Secteurs du HCP → clé du socle et nom affiché (ordre des flux).
SECTEURS = {"S.11": ("snf", "sociétés non financières"), "S.12": ("sf", "sociétés financières"),
            "S.13": ("apu", "administrations publiques"), "S.14": ("menages", "ménages"),
            "S.15": ("isblsm", "institutions sans but lucratif au service des ménages"),
            "S.2": ("rdm", "reste du monde")}


def _montant_scrt(poste: str, an: int):
    """Recette nette de l'État (SCRT), réalisation de l'année, prise dans la dernière édition qui la
    publie (règle du chapitre fiscalité, § sec-fiscalite-scrt)."""
    t = tm.lire("mef-scrt-recettes-nettes.csv")
    t = t[(t["poste"] == poste) & (t["colonne"] == str(an))]
    if t.empty:
        return None
    ligne = t.sort_values("source").iloc[-1]
    return (nombre_entier(ligne["valeur_mdh"]),
            f"en recettes nettes de l'État [@{SCRT_CLE[ligne['edition']]}, p. {ligne['page_pdf']} du PDF]")


def _montant_acaps_cotisations(an: int):
    """Cotisations des régimes de l'AMO de base (ACAPS, tableaux 30 à 40), somme des régimes."""
    t = tm.lire("acaps-amo-regimes.csv").drop_duplicates()
    t = t[(t["poste"] == "cotisations") & (t["annee"] == an)]
    if t.empty:
        return None
    return (ec.nombre_fr(t["valeur_mdh"].sum()),
            "en cotisations des régimes de base, hors AMO Tadamon et AMO Achamil (somme des "
            "régimes, calcul du guide) [@acaps-ps-2023, tableaux 30 à 40, p. 32-34 du PDF]")


SCRT_CLE = {"décembre 2021": "mef-scrt-2021-12", "décembre 2022": "mef-scrt-2022-12",
            "décembre 2023": "mef-scrt-2023-12", "décembre 2024": "mef-scrt-2024-12"}


def nombre_entier(v: float) -> str:
    """Les comptes du HCP sont imprimés en millions entiers : pas de décimale ajoutée."""
    return f"{round(float(v)):,d}".replace(",", "\u202f")


# Montant que le guide publie pour le dispositif (série du chapitre domicile) : ref → fonction(an).
MONTANTS_GUIDE = {"impot-revenu": lambda an: _montant_scrt("ir", an),
                  "amo": _montant_acaps_cotisations}

# Lien de l'encadré vers la longue période des comptes dans le chapitre domicile.
LIENS = {"impot-revenu": ("#sec-fiscalite-menages", "les impôts payés par les ménages, par édition"),
         "amo": ("../cotisations_sociales/index.html#sec-cotisations-sociales-d61",
                 "les cotisations reçues par les administrations publiques, par édition"),
         "allocations-familiales": ("#sec-prestations-sociales-d62",
                                    "les prestations versées par les administrations publiques, par édition"),
         "aide-sociale-directe": ("#sec-prestations-sociales-d62",
                                  "les prestations versées par les administrations publiques, par édition")}


def reference(t) -> tuple[int, int]:
    """(édition, année) : la dernière édition ; son année la plus récente sans étoile."""
    eds = sorted({int(re.search(r"(\d{4})$", e).group(1)) for e in t["edition"]})
    ed = eds[-1]
    u = t[(t["edition"] == EDITION.format(ed)) & (t["statut"].fillna("") == "")]
    return ed, int(u["annee"].max())


def flux_operation(t, ed: int, an: int, code: str) -> list[tuple[str, str, str, float, int]]:
    """(secteur HCP, clé, côté, montant, page) de l'opération, secteurs principaux (hors S.1)."""
    u = t[(t["edition"] == EDITION.format(ed)) & (t["annee"] == an) & (t["code_scn"] == code)
          & (t["secteur"].isin(list(SECTEURS)))]
    out = []
    for s in SECTEURS:
        for cote in ("emplois", "ressources"):
            v = u[(u["secteur"] == s) & (u["cote"] == cote)]
            if len(v) > 1:
                raise ValueError(f"{code} {s} {cote} : {len(v)} lignes ({ed}, {an})")
            if len(v) == 1 and str(v.iloc[0]["valeur_mdh"]).strip() not in ("", "nan"):
                out.append((s, SECTEURS[s][0], cote, float(v.iloc[0]["valeur_mdh"]),
                            int(v.iloc[0]["page_pdf"])))
    return out


def encadre_de(r: socle_plan.Rattachement, t, ed: int, an: int) -> str:
    fl = flux_operation(t, ed, an, r.operation)
    if not fl:
        raise ValueError(f"{r.ref} : opération {r.operation} absente de l'édition {ed}, année {an}")
    flux = [ec.Flux(SECTEURS[s][1], m, cote) for s, _, cote, m, _ in fl]
    cle = ec.secteur_compare(r.cote, r.secteur_verse, r.secteur_recoit)
    comp = None
    if cle:
        v = [m for _, k, cote, m, _ in fl if k == cle and cote == r.cote]
        comp = ec.Comparaison(cle, v[0], r.cote) if v else None
    m = MONTANTS_GUIDE.get(r.ref, lambda an: None)(an)
    montant = None if m is None else f"{m[0]} millions de dirhams {m[1]}"
    lien, lien_texte = LIENS.get(r.ref, (None, None))
    texte = ec.encadre(code_scn=r.operation, libelle_operation=r.libelle_operation or r.operation,
                       annee=an, edition=f"{ed} des comptes des secteurs institutionnels du HCP",
                       flux=flux, comparaison=comp, montant_reference=montant,
                       unite_flux="en millions de dirhams", unite="millions de dirhams",
                       lien=lien, lien_texte=lien_texte, nombre=nombre_entier)
    pages = sorted({p for *_, p in fl})
    pp = f"p. {pages[0]}" if len(pages) == 1 else "p. " + ", ".join(map(str, pages))
    source = (f"Source : HCP, comptes des secteurs institutionnels {ed}, {pp} du PDF "
              f"[@{CLE_EDITION.format(ed)}].")
    return texte.replace("\n:::\n", f"\n\n{source}\n:::\n")


def engendrer() -> dict[Path, str]:
    plan = socle_plan.charger(RACINE / "plan-macro.yml")
    t = tm.lire(COMPTES)
    ed, an = reference(t)
    return {SORTIE / f"{r.ref}.md": encadre_de(r, t, ed, an)
            for r in plan.rattachements if r.operation}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--verifier", action="store_true", help="n'écrit rien ; échoue si un encadré diffère")
    a = ap.parse_args(argv)
    sorties = engendrer()
    ecarts = [p for p, txt in sorties.items()
              if not p.exists() or p.read_text(encoding="utf-8") != txt]
    if a.verifier:
        for p in ecarts:
            print(f"pas à jour : {p.relative_to(RACINE)}")
        return 1 if ecarts else 0
    SORTIE.mkdir(parents=True, exist_ok=True)
    for p in ecarts:
        p.write_text(sorties[p], encoding="utf-8")
    print(f"{len(sorties)} encadrés, {len(ecarts)} réécrits ({SORTIE.relative_to(RACINE)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
