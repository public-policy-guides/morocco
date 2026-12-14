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
    # HCP, ménages (S.14) : B451 D.61 2019 ; secteurs 2023 p. 24 D.61 2022 ; secteurs 2025 p. 24 B.6 2025
    ("hcp-s14-distribution-secondaire.csv",
     dict(code="D.61", annee=2019, edition="Base 2014, tableur B451"), 94010),
    ("hcp-s14-distribution-secondaire.csv",
     dict(code="D.61", annee=2022, edition="Comptes des secteurs institutionnels 2023"), 111480),
    ("hcp-s14-distribution-secondaire.csv",
     dict(code="B.6", cote="emplois", annee=2025, edition="Comptes des secteurs institutionnels 2025"), 1130192),
    # HCP, économie totale (S.1) : secteurs 2025 p. 12 B.1 2025 ; secteurs 2023 p. 12 D.12 2022
    ("hcp-s1-production-exploitation-pdf.csv",
     dict(code="B.1", compte="Compte de production", annee=2025,
          edition="Comptes des secteurs institutionnels 2025"), 1720201),
    ("hcp-s1-production-exploitation-pdf.csv",
     dict(code="D.12", annee=2022, edition="Comptes des secteurs institutionnels 2023"), 68361),
    # HCP, emplois du PIB : secteurs 2025 p. 15 P.51 2025 ; p. 28 P.7 2025 ; secteurs 2023 p. 15 P.53 2021
    ("hcp-emplois-pib-pdf.csv",
     dict(code="P.51", annee=2025, edition="Comptes des secteurs institutionnels 2025"), 481964),
    ("hcp-emplois-pib-pdf.csv",
     dict(code="P.7", annee=2025, edition="Comptes des secteurs institutionnels 2025"), 874349),
    ("hcp-emplois-pib-pdf.csv",
     dict(code="P.53", annee=2021, edition="Comptes des secteurs institutionnels 2023"), 2089),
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


@pytest.mark.parametrize("edition,colonne,attendu", [
    # SCRT, tableau de synthèse, ligne « Compensation » (millions de DH)
    ("décembre 2020", "2020", 13532),
    ("décembre 2022", "2022", 42115),
    ("décembre 2023", "2022", 41791),
    ("décembre 2024", "2024", 25470),
])
def test_scrt_compensation(edition, colonne, attendu):
    assert val("mef-scrt-compensation.csv", edition=edition, colonne=colonne) == attendu


def test_compensation_produits():
    """Rapports sur la compensation (PLF 2026, 2027) : sommes du butane = totaux écrits."""
    d = pd.read_csv(S / "mef-compensation-produits.csv")
    b = d[(d["produit"] == "butane") & d["statut"].isna()]
    assert round(b[(b.edition == "PLF 2026") & b.annee.between(2012, 2024)].valeur_mmdh.sum(), 1) == 167.2
    assert round(b[(b.edition == "PLF 2027") & b.annee.between(2015, 2025)].valeur_mmdh.sum(), 1) == 137.8
    f = d[(d["produit"] == "ble_farine") & (d.annee == 2021)]
    assert f.valeur_mmdh.tolist() == [1.53]


@pytest.mark.parametrize("regime", ["cmr", "cnss-rg", "cnss-amo"])
def test_eep_solde_boucle(regime):
    """Fiches EEP : cotisations − prestations = solde technique, à l'arrondi près (AMO 2024 : écart
    publié de 112, consigné au relevé)."""
    C = S.parent / "seriescache"
    v = {p: pd.read_csv(C / f"ma-eep-{regime}-{p}.csv").set_index("periode").valeur
         for p in ("cotisations", "prestations", "solde")}
    e = (v["cotisations"] - v["prestations"] - v["solde"]).abs()
    tol = 100 if regime != "cmr" else 3
    hors = e[e > tol]
    assert list(hors.index) == ([2024] if regime == "cnss-amo" else []), hors


def valeur(nom, **filtres):
    d = pd.read_csv(S / nom, dtype=str, keep_default_na=False)
    for k, v in filtres.items():
        d = d[d[k] == v]
    assert len(d) == 1, (nom, filtres, len(d))
    return float(d["valeur"].iloc[0])


@pytest.mark.parametrize("nom,filtres,attendu", [
    # CNS 2022, tab. 2.2 p. 51 : total ; ménages, paiements directs
    ("ms-cns-2022.csv", dict(tableau="2.2", poste="Total", colonne="montant"), 81673.9),
    ("ms-cns-2022.csv", dict(tableau="2.2", groupe="Contributions directes (hors assurance maladie)",
                             poste="Ménages", colonne="montant"), 31034.4),
    # CNS 2022, tab. 4.1 p. 71 (lu sur l'image) ; tab. 4.2 p. 73
    ("ms-cns-2022.csv", dict(tableau="4.1", poste="Total", colonne="beneficiaires"), 31296233),
    ("ms-cns-2022.csv", dict(tableau="4.1", poste="AMO-Solidaire", colonne="part_population"), 26.51),
    ("ms-cns-2022.csv", dict(tableau="4.2", poste="Total", colonne="total"), 24099179381),
    # ENNVM 2022/2023, SD 01 : DAMP rurale ; SD 12 : CB alimentation C1, DAMP C5
    ("hcp-ennvm-2022-structure.csv", dict(tableau="SD 01", categorie="Rural", mesure="DAMP",
                                          groupe="Dépense annuelle par personne"), 13010),
    ("hcp-ennvm-2022-structure.csv", dict(tableau="SD 12", milieu="National", categorie="C1", mesure="CB",
                                          groupe="1-Aliments et boissons non alcoolisées"), 46),
    ("hcp-ennvm-2022-structure.csv", dict(tableau="SD 12", milieu="National", categorie="C5", mesure="DAMP",
                                          groupe="Dépense annuelle par personne"), 49633.55),
])
def test_temoins_sante_consommation(nom, filtres, attendu):
    assert valeur(nom, **filtres) == pytest.approx(attendu)
