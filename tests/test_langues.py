"""Pages arabes : libellés des tableaux traduits (data/libelles-ar.yml), langue tirée du dossier."""

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import tableaux_ma as tm  # noqa: E402


@pytest.fixture
def page_ar(monkeypatch):
    monkeypatch.chdir(RACINE / "site" / "ar")
    assert tm.langue() == "ar"


def test_langue_fr_par_defaut(monkeypatch):
    monkeypatch.chdir(RACINE / "site" / "fr")
    assert tm.langue() == "fr"
    assert tm.traduire("Année") == "Année"


def test_marques_gardees(page_ar):
    assert tm.traduire("Secteurs 2025") == "القطاعات المؤسساتية 2025"
    assert tm.traduire("PIB**") == "الناتج الداخلي الإجمالي**"


@pytest.mark.parametrize("tableau", [
    lambda: tm.hcp("hcp-b111-ressources-emplois.csv"),
    lambda: tm.s1_editions("B.1", "production"),
    lambda: tm.emplois_editions(),
    lambda: tm.s14_editions("B.6", "emplois"),
    lambda: tm.s14_editions("D.5", "emplois"),
    lambda: tm.s14_editions("D.61", "emplois"),
    lambda: tm.s14_editions("D.62", "ressources"),
    lambda: tm.s13_editions("D.61", "ressources"),
    lambda: tm.s13_editions("D.62", "emplois"),
    lambda: tm.s1_editions("D.12", "exploitation"),
    lambda: tm.scrt_compensation(),
    lambda: tm.acaps("cotisations"),
    lambda: tm.acaps("prestations"),
    lambda: tm.eep_caisses("cmr"),
    lambda: tm.eep_caisses("cnss-rg"),
    lambda: tm.eep_caisses("cnss-amo"),
    lambda: tm.compensation_produits(),
    lambda: tm.hcp("hcp-b441-administrations-publiques.csv",
                   compte="Compte d’affectation des revenus primaires",
                   codes=[("ressources", "D.3", "Subventions (en moins)"),
                          ("ressources", "D.31", "Subventions sur les produits"),
                          ("ressources", "D.39", "Autres subventions sur la production")]),
])
def test_pages_ar_sans_francais(page_ar, tableau):
    """Tableaux des pages arabes (cadre, compensation, caisses, fiscalité, cotisations, prestations) : en-têtes et libellés tous dans la table arabe."""
    df = tm._traduire_df(tableau())
    textes = list(df.columns) + [v for c in df.select_dtypes(exclude="number") for v in df[c]]
    latins = [s for s in textes if any("a" <= ch.lower() <= "z" for ch in str(s))]
    assert latins == []
