"""Dispositifs du Maroc : chargement par socle.dispositif et valeurs-témoins relues sur l'image."""
from pathlib import Path

import pytest
from socle import dispositif as d

RACINE = Path(__file__).resolve().parents[1] / "dispositifs"


@pytest.mark.parametrize("nom", ["amo", "aide-sociale-directe", "allocations-familiales"])
def test_charge(nom):
    disp = d.charger(RACINE / f"{nom}.yml")
    assert disp.id == nom
    assert all(e.statut in d.STATUTS for e in disp.etapes)


def test_asd_bareme():
    disp = d.charger(RACINE / "aide-sociale-directe.yml")
    p = disp.parametre("enfant-scolarise-1-3").valeurs
    assert list(p.values()) == [200, 250, 300]          # BO 7253, p. 10238
    assert disp.parametre("complement-orphelin").valeurs["2026-01-01"] == 100
    assert disp.parametre("seuil").valeurs["2023-12-01"] == 9.743001  # 2-23-1068
    art16 = next(e for e in disp.etapes if e.id == "loi-58-23-art-16")
    assert "p. 10225" in art16.textes[0].article                       # BO 7253, image p. 5


def test_amo_taux():
    disp = d.charger(RACINE / "amo.yml")
    assert disp.parametre("taux-cnss-salaries").valeurs["2016-01-01"] == 6.37  # BO 6310
    assert disp.parametre("taux-cnops").valeurs["2005-08-18"] == 5              # BO 5344


def test_af_montants():
    disp = d.charger(RACINE / "allocations-familiales.yml")
    assert list(disp.parametre("af-enfants-1-3").valeurs.values()) == [200, 300]     # BO 5649, 6808
    assert disp.parametre("af-enfants-suivants").valeurs["2023-01-01"] == 100       # BO 7453
    art40 = next(e for e in disp.etapes if e.id == "dahir-1-72-184-art-40")
    assert "six enfants" in art40.nature                                             # ACAPS 2014, p. 13-14
