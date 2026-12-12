"""Chiffres-témoins des séries figées (data/series), relus dans les documents sources."""

from pathlib import Path

import pandas as pd
import pytest

S = Path(__file__).resolve().parent.parent / "data" / "series"


def val(nom, **filtres):
    d = pd.read_csv(S / nom)
    for k, v in filtres.items():
        d = d[d[k] == v]
    assert len(d) == 1, (nom, filtres, len(d))
    return d["valeur_mdh"].iloc[0]


@pytest.mark.parametrize("nom,filtres,attendu", [
    # HCP B111 : PIB 2014, prix courants
    ("hcp-b111-ressources-emplois.csv", dict(code="B.1", annee=2014), 1001454),
    # HCP B441 : cotisations sociales reçues par S.13, 2020
    ("hcp-b441-administrations-publiques.csv", dict(code="D.61", annee=2020), 68234),
    # HCP, secteurs 2025, p. 21 : D.61 2025 (provisoire)
    ("hcp-s13-distribution-secondaire-pdf.csv",
     dict(code="D.61", annee=2025, edition="Comptes des secteurs institutionnels 2025"), 115371),
    # HCP, provisoires 2024, p. 46 : D.61 2022 révisé
    ("hcp-s13-distribution-secondaire-pdf.csv",
     dict(code="D.61", annee=2022, edition="Comptes nationaux provisoires 2024"), 89830),
    # TGR, BMSFP décembre 2025, p. 3 : recettes fiscales brutes 2025, IS 2025
    ("tgr-bmsfp-recettes-brutes.csv", dict(poste="recettes_fiscales", colonne="2025"), 358918),
    ("tgr-bmsfp-recettes-brutes.csv", dict(poste="is", colonne="2025"), 94791),
    # SCRT : IR 2021 (édition 2021) ; recettes fiscales 2024 (édition 2024)
    ("mef-scrt-recettes-nettes.csv", dict(poste="ir", colonne="2021", edition="décembre 2021"), 44163),
    ("mef-scrt-recettes-nettes.csv",
     dict(poste="recettes_fiscales", colonne="2024", edition="décembre 2024"), 300147),
    # ACAPS PS 2023, tab. 10 : total des cotisations 2023
    ("acaps-regimes-base.csv", dict(tableau="cotisations", regime="TOTAL", annee=2023), 67287.1),
])
def test_temoin(nom, filtres, attendu):
    assert val(nom, **filtres) == attendu
