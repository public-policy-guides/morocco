"""Montant que le guide publie pour un dispositif, cité dans son encadré « Dans les comptes ».

Crochet de `ppg-accounts-boxes` (clé `accounts_boxes.guide_amounts` de plan-macro.yml) : la série
que le chapitre domicile publie pour l'année de référence des comptes, sinon None (« ne chiffre pas
encore »).
"""
from __future__ import annotations

import tableaux_ma as tm
from socle import encadre_comptes as ec

SCRT_CLE = {"décembre 2021": "mef-scrt-2021-12", "décembre 2022": "mef-scrt-2022-12",
            "décembre 2023": "mef-scrt-2023-12", "décembre 2024": "mef-scrt-2024-12"}
UNITE = "millions de dirhams"


def nombre_entier(v: float) -> str:
    """Les montants sont imprimés en millions entiers : pas de décimale ajoutée."""
    return f"{round(float(v)):,d}".replace(",", "\u202f")


def _scrt(poste: str, an: int) -> str | None:
    """Recette nette de l'État (SCRT), réalisation de l'année, prise dans la dernière édition qui la
    publie (règle du chapitre fiscalité, § sec-fiscalite-scrt)."""
    t = tm.lire("mef-scrt-recettes-nettes.csv")
    t = t[(t["poste"] == poste) & (t["colonne"] == str(an))]
    if t.empty:
        return None
    ligne = t.sort_values("source").iloc[-1]
    return (f"{nombre_entier(ligne['valeur_mdh'])} {UNITE} en recettes nettes de l'État "
            f"[@{SCRT_CLE[ligne['edition']]}, p. {ligne['page_pdf']} du PDF]")


def _acaps_cotisations(an: int) -> str | None:
    """Cotisations des régimes de l'AMO de base (ACAPS, tableaux 30 à 40), somme des régimes."""
    t = tm.lire("acaps-amo-regimes.csv").drop_duplicates()
    t = t[(t["poste"] == "cotisations") & (t["annee"] == an)]
    if t.empty:
        return None
    return (f"{ec.nombre_fr(t['valeur_mdh'].sum())} {UNITE} en cotisations des régimes de base, "
            "hors AMO Tadamon et AMO Achamil (somme des régimes, calcul du guide) "
            "[@acaps-ps-2023, tableaux 30 à 40, p. 32-34 du PDF]")


def guide_amount(ref: str, an: int) -> str | None:
    if ref == "impot-revenu":
        return _scrt("ir", an)
    if ref == "amo":
        return _acaps_cotisations(an)
    return None
