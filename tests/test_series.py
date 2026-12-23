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
    # HCP, S.13, D.2 reçus : secteurs 2025 p. 20 (2025, provisoire) ; secteurs 2022 p. 19 (2020)
    ("hcp-s13-affectation-primaire-pdf.csv",
     dict(code="D.2", annee=2025, edition="Comptes des secteurs institutionnels 2025"), 234568),
    ("hcp-s13-affectation-primaire-pdf.csv",
     dict(code="D.2", annee=2020, edition="Comptes des secteurs institutionnels 2022"), 140425),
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
    # TGR, BMSFP déc. 2020 et déc. 2023, p. 4 : totaux (dénominateurs des finances locales)
    ("tgr-bmsfp-recettes-brutes.csv",
     dict(poste="recettes_fiscales", colonne="2019", edition="décembre 2020"), 218419),
    ("tgr-bmsfp-recettes-brutes.csv",
     dict(poste="recettes_ordinaires", colonne="2022", edition="décembre 2023"), 306404),
    # SCRT : IR 2021 (édition 2021) ; recettes fiscales 2024 (édition 2024)
    ("mef-scrt-recettes-nettes.csv", dict(poste="ir", colonne="2021", edition="décembre 2021"), 44163),
    ("mef-scrt-recettes-nettes.csv",
     dict(poste="recettes_fiscales", colonne="2024", edition="décembre 2024"), 300147),
    # ACAPS PS 2023, tab. 10 : total des cotisations 2023
    ("acaps-regimes-base.csv", dict(tableau="cotisations", regime="TOTAL", annee=2023), 67287.1),
    # ACAPS PS 2023, tab. 30, 33, 36, 40 (relus sur l'image, p. 32-35) ; 36 : écart du document
    ("acaps-amo-regimes.csv", dict(tableau=30, poste="cotisations", annee=2023), 11206.1),
    ("acaps-amo-regimes.csv", dict(tableau=33, poste="prestations", annee=2021), 6645.6),
    ("acaps-amo-regimes.csv", dict(tableau=36, poste="cotisations", annee=2022), 2467.7),
    ("acaps-amo-regimes.csv", dict(tableau=40, regime="AMO-TNS", annee=2023), -270.5),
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


@pytest.mark.parametrize("tableau,groupe,ligne,annee,attendu", [
    # ACAPS PS 2023, cahier statistique, relus sur l'image (p. 24-25 du PDF)
    (1, "", "total", 2023, 4827189),
    (1, "", "rcar_rg", 2021, 118649),
    (2, "orphelins", "cnss", 2019, 37342),
    (2, "", "total", 2016, 988100),       # total imprimé, ≠ somme (écart du document)
    (3, "", "taux_couverture", 2023, 49.12),
    (4, "", "rcar_rg", 2015, 1.52),       # imprimé, ≠ quotient 1,60 (écart du document)
    (5, "", "cimr", 2023, 430265),
    (5, "", "rcar_rc", 2020, 21123),
    (6, "retraites", "rcar_rc", 2012, 1334),
    (6, "", "total", 2017, 176106),      # total imprimé, ≠ somme 176 123 (écart du document)
])
def test_acaps_effectifs(tableau, groupe, ligne, annee, attendu):
    d = pd.read_csv(S / "acaps-effectifs-retraite.csv").fillna({"groupe": ""})
    d = d[(d.tableau == tableau) & (d.groupe == groupe) & (d.ligne == ligne) & (d.annee == annee)]
    assert len(d) == 1
    assert d["valeur"].iloc[0] == pytest.approx(attendu)


@pytest.mark.parametrize("mesure,regime,categorie,annee,attendu", [
    # ACAPS PS 2023, cahier statistique, tab. 26-29, relus sur l'image (p. 31-32 du PDF)
    ("beneficiaires", "Total", "ensemble", 2023, 16416769),
    ("beneficiaires", "AMO-TNS", "ensemble", 2023, 3302935),
    ("assures", "AMO-CNOPS", "ensemble", 2019, 1313459),      # imprimé sans séparateur
    ("assures", "AMO-Etudiants", "ensemble", 2012, 2739),     # colonne vide au tab. 26
    ("ayants_droit", "AMO-CNSS", "enfants", 2023, 3880576),
    ("beneficiaires", "Total", "ensemble", 2021, 11326085),   # ≠ assurés + ayants droit (écart du document)
    ("taux_couverture", "Total", "ensemble", 2023, 44.28),
    ("taux_couverture", "AMO-TNS", "ensemble", 2023, 8.9),
])
def test_acaps_amo_effectifs(mesure, regime, categorie, annee, attendu):
    d = pd.read_csv(S / "acaps-amo-effectifs.csv")
    d = d[(d.mesure == mesure) & (d.regime == regime) & (d.categorie == categorie) & (d.annee == annee)]
    assert len(d) == 1
    assert d["valeur"].iloc[0] == pytest.approx(attendu)


# ACAPS PS 2023, tab. 41-44, p. 36 : témoins relus sur l'image (2026-12-14).
@pytest.mark.parametrize("regime, poste, annee, attendu", [
    ("AMO-CNSS", "total", 2012, 13099.0),
    ("AMO-CNSS", "total", 2023, 47657.7),
    ("AMO-CNSS", "excedents_cumules", 2021, 38787.9),
    ("AMO-CNSS", "reserve_securite", 2022, 39826.2),
    ("AMO-CNOPS", "excedents_cumules", 2023, -1281.4),
    ("AMO-CNOPS", "total", 2020, 10725.8),
    ("AMO-Etudiants", "reserve_securite", 2022, 374.0),
    ("AMO-TNS", "total", 2021, 45.6),
    ("AMO-TNS", "reserves_techniques", 2023, 711.3),
])
def test_acaps_amo_reserves(regime, poste, annee, attendu):
    d = pd.read_csv(S / "acaps-amo-reserves.csv")
    d = d[(d.regime == regime) & (d.poste == poste) & (d.annee == annee)]
    assert len(d) == 1
    assert d["valeur_mdh"].iloc[0] == pytest.approx(attendu)


@pytest.mark.skipif(__import__("shutil").which("pdftotext") is None,
                    reason="pdftotext (poppler-utils) absent, as in CI")
def test_acaps_amo_reserves_controles():
    import sys; sys.path.insert(0, str(S.parents[1] / "scripts"))
    import series_ma
    lignes = series_ma.lire_acaps_amo_reserves()
    assert len(lignes) == 175
    assert series_ma.controler_acaps_amo_reserves(lignes) == []


# HCP ENNVM 2022/2023, tableur : EV 1-5 (feuille Partie2) et Inég 1-2 (feuille Partie4).
@pytest.mark.parametrize("tableau, agregat, milieu, mesure, periode, attendu", [
    ("EV 1", "Total", "National", "DAMP", "2014", 15876),
    ("EV 1", "Alimentation", "Urbain", "DAMP", "2022", 8752),
    ("EV 2", "Alimentation", "National", "CB", "2022", 38.2),
    ("EV 2", "Loisirs et culture", "National", "CB", "2014", 1.9),
    ("EV 3", "Dépense Totale", "National", "DAMP", "2019", 20389),
    ("EV 3", "Dépense Totale", "Rural", "accroissement_annuel_reel", "2019/2022", -4.4),
    ("EV 4", "Culture et loisirs", "National", "DAMP", "2022", 109),
    ("EV 4", "Hygiène", "National", "accroissement_annuel_reel", "2014/2022", 6.2),
    ("EV 4", "Dépense totale", "National", "DAMP", "2014", 15876),
    ("EV 5", "Habillement", "Urbain", "DAMP", "2019", 1068),
    ("EV 5", "Habitation et énergie", "Urbain", "accroissement_total", "2019/2022", 31.5),
    ("EV 5", "Hygiène et soins de santé", "Rural", "DAMP", "2022", 1232),
])
def test_ennvm_evolution(tableau, agregat, milieu, mesure, periode, attendu):
    d = pd.read_csv(S / "hcp-ennvm-evolution.csv", dtype={"periode": str})
    d = d[(d.tableau == tableau) & (d.agregat == agregat) & (d.milieu == milieu) & (d.mesure == mesure)
          & (d.periode == periode)]
    assert len(d) == 1
    assert d["valeur"].iloc[0] == pytest.approx(attendu)


@pytest.mark.parametrize("tableau, milieu, classe, annee, attendu", [
    ("Inég 1", "National", "C5", 2022, 48.1),
    ("Inég 1", "Rural", "C5", 2022, 40.0),
    ("Inég 2", "National", "D10", 2022, 33.0),
    ("Inég 2", "National", "D1", 2001, 2.6),
])
def test_ennvm_inegalites(tableau, milieu, classe, annee, attendu):
    d = pd.read_csv(S / "hcp-ennvm-inegalites.csv")
    d = d[(d.tableau == tableau) & (d.milieu == milieu) & (d.classe == classe) & (d.annee == annee)]
    assert len(d) == 1
    assert d["part_pct"].iloc[0] == pytest.approx(attendu)
