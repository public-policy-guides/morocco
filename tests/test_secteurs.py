"""Séquence des comptes par secteur institutionnel (HCP, éditions 2022-2025) : témoins relus sur les
pages citées et absence d'échec de contrôle. Les valeurs sont lues, jamais calculées."""
import csv
from pathlib import Path

import pytest

D = Path(__file__).resolve().parent.parent / "data" / "series"


def lire(nom):
    with open(D / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def val(secteur, edition, code_scn, annee, compte="", cote=""):
    L = [x for x in lire("hcp-secteurs-comptes-pdf.csv")
         if x["secteur"] == secteur and x["edition"].endswith(edition) and x["code_scn"] == code_scn
         and x["annee"] == str(annee) and compte in x["compte"] and (not cote or x["cote"] == cote)]
    assert len(L) == 1, L
    return int(L[0]["valeur_mdh"])


@pytest.mark.parametrize("args,attendu", [
    # édition 2025, p. 24 (S.14) : B.6g 2025, B.8g 2025 ; p. 25 B.9 2025
    ((("S.14", "2025", "B.6g", 2025, "distribution secondaire", "emplois")), 1130192),
    ((("S.14", "2025", "B.8g", 2025, "utilisation du revenu disponible", "emplois")), 168122),
    ((("S.14", "2025", "B.9", 2025)), 33907),
    # édition 2025, p. 22 (S.13) : B.9 2025 ; p. 28 (S.2) B.9 2025
    ((("S.13", "2025", "B.9", 2025)), -22465),
    ((("S.2", "2025", "B.9", 2025)), 42019),
    # édition 2022, p. 16 (S.11) : K.2 2022 (cellule « -3177 ») ; p. 15 B.5g 2022
    ((("S.11", "2022", "K.2", 2022)), -3177),
    ((("S.11", "2022", "B.5g", 2022, "revenus primaires", "emplois")), 280482),
    # édition 2022, p. 23 (S.14) : B.7g 2022 (incohérence de la publication, valeur lue)
    ((("S.14", "2022", "B.7g", 2022, "revenu en nature", "emplois")), 1015000),
    # édition 2025, p. 12 (S.1) : PIB 2025
    ((("S.1", "2025", "B.1*g", 2025, "Compte de production", "emplois")), 1720201),
])
def test_temoins(args, attendu):
    assert val(*args) == attendu


def test_pages_par_edition():
    """4 pages S.1, 2 S.11, 2 S.12, 3 S.13, 3 S.14, 2 S.15, 2 S.2 par édition (repérées par pied de page)."""
    pages = {}
    for x in lire("hcp-secteurs-comptes-pdf.csv"):
        pages.setdefault((x["edition"], x["secteur"]), set()).add(x["page_pdf"])
    attendu = {"S.1": 4, "S.11": 2, "S.12": 2, "S.13": 3, "S.14": 3, "S.15": 2, "S.2": 2}
    for (ed, s), p in pages.items():
        assert len(p) == attendu[s], (ed, s, p)


def test_aucun_echec_de_controle():
    c = lire("hcp-secteurs-controles.csv")
    assert len(c) > 800
    assert [x for x in c if x["resultat"] in ("ÉCHEC", "ECART")] == []
    # écarts classés : seulement incohérences de la publication ou cas expliqués
    assert {x["resultat"] for x in c} <= {"ok", "incohérence de la publication", "expliqué"}


def test_coherence_avec_series_existantes():
    """Mêmes valeurs que hcp-s14-distribution-secondaire.csv (extraction antérieure)."""
    ex = {(x["edition"], x["cote"], x["code"], x["annee"]): x["valeur_mdh"]
          for x in lire("hcp-s14-distribution-secondaire.csv") if x["page_pdf"]}
    n = 0
    for x in lire("hcp-secteurs-comptes-pdf.csv"):
        if x["secteur"] == "S.14" and x["compte"] == "Compte de distribution secondaire du revenu":
            k = (x["edition"], x["cote"], x["code"], x["annee"])
            if k in ex:
                n += 1
                assert ex[k] == x["valeur_mdh"], k
    assert n > 50
