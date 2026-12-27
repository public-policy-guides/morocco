"""Tableaux des pages, lus dans data/series/ (instantanés écrits par scripts/series_ma.py).

Aucun calcul : les tableaux reprennent les valeurs publiées. L'outillage générique (langue,
libellés traduits, enveloppe `tableau_riche`) vient du socle ; ce module garde les lecteurs
propres au Maroc. Appel depuis une page de volume ::

    import sys; sys.path.insert(0, "../../../scripts")
    import tableaux_ma as tm
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from matplotlib.ticker import FuncFormatter
from ppg_core import figtools_riche as fr
from ppg_core import quarto
from ppg_core.format import number

RACINE = Path(__file__).resolve().parent.parent
SERIES = RACINE / "data" / "series"
POLICE_AR = RACINE / "scripts" / "fonts" / "NotoNaskhArabic-Regular.ttf"  # licence OFL, comme le précis tunisien

from ppg_core import libelles
from ppg_core.libelles import langue_depuis_cwd as langue
from ppg_core.libelles import traduire
from ppg_core.libelles import traduire_df as _traduire_df  # noqa: F401  (réexporté pour les tests)
from ppg_core.tableaux import tableau_riche

libelles.set_libelles(RACINE / "data")  # data/libelles-<langue>.yml


fr.set_lang_resolver(langue)
if POLICE_AR.exists():
    fr.set_font_ar(POLICE_AR)


def lire(nom: str) -> pd.DataFrame:
    return pd.read_csv(SERIES / nom)


def riche(df: pd.DataFrame, serie: str | tuple[str, ...], *, slug: str, caption: str, decimales: int = 0,
          fig=None, sources_md: str = "", note_lecture: str = ""):
    """Tableau riche du socle (provenance tirée de catalog.yml ; `serie` : id du catalogue)."""
    return tableau_riche(df, serie, slug=slug, caption=caption, decimales=decimales, fig=fig,
                         sources_md=sources_md, note_lecture=note_lecture,
                         catalogue=RACINE / "catalog.yml")


def figure(df: pd.DataFrame, *, ylabel: str, lignes: list[str] | None = None,
           en_colonnes: bool = False, comparaison: tuple[str, ...] = ()):
    """Courbes d'un tableau large. Par défaut une courbe par ligne (libellé en 1re colonne,
    années en colonnes) ; `en_colonnes` : une courbe par colonne, années en 1re colonne (les
    marques « * » des années sont ôtées). `lignes` : libellés à tracer (toutes sinon) ;
    `comparaison` : libellés tracés en tirets fins (séries de contrôle, ex. WDI)."""
    t = df.set_index(df.columns[0])
    if not en_colonnes:
        t = t.T
    t.index = [int(str(a).rstrip("*")) for a in t.index]
    cols = lignes or list(t.columns)
    if POLICE_AR.exists():
        fr.apply_lang_font()
    fig = quarto.figure_series(list(t.index),
                               {fr.fig_text(traduire(c.strip())): list(t[c]) for c in cols},
                               xlabel=fr.fig_text(traduire("Année")), ylabel=fr.fig_text(ylabel))
    ax = fig.axes[0]
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: graduation(v)))
    if comparaison:
        tirets = {fr.fig_text(traduire(c.strip())) for c in comparaison}
        leg = ax.get_legend()
        for ligne in ax.get_lines() + (list(leg.legend_handles) if leg else []):
            if ligne.get_label() in tirets:
                ligne.set_linestyle((0, (4, 2)))
                ligne.set_linewidth(1.2)
                ligne.set_zorder(3)
    return fig


def graduation(v: float) -> str:
    """Graduation de l'axe des valeurs : séparateur de milliers (espace insécable, présent dans
    les polices des figures, à la place de l'espace fine du socle), virgule décimale."""
    if float(v).is_integer():
        return number(v, decimals=0, thousands="\u00a0")
    return f"{v:g}".replace(".", ",")


def hcp(nom: str, codes: list[tuple[str, str, str]] | None = None, compte: str | None = None,
        libelles: dict[tuple[str, str], str] | None = None) -> pd.DataFrame:
    """Tableau HCP (format long) en large : une ligne par (côté, code, opération), années en
    colonnes. `codes` : liste de (côté, code, opération) à garder, dans cet ordre."""
    df = lire(nom)
    if compte:
        df = df[df["compte"] == compte]
    df = df.assign(cle=list(zip(df["cote"].fillna(""), df["code"].fillna(""),
                                df["operation"])))
    large = df.pivot_table(index="cle", columns="annee", values="valeur_mdh", sort=False)
    if codes:
        large = large.loc[[c for c in codes if c in large.index]]
    libelles = libelles or {}
    large.index = [libelles.get((c[1], c[2]), c[2])
                   for c in large.index]
    large.columns = [str(a) for a in large.columns]
    return large.reset_index(names="Opération")


EDITIONS_S13 = [("Tableur B441", "hcp-b441"),
                ("Comptes des secteurs institutionnels 2022", "hcp-secteurs-2022"),
                ("Comptes nationaux provisoires 2024", "hcp-provisoires-2024"),
                ("Comptes des secteurs institutionnels 2025", "hcp-secteurs-2025")]
COURTS = {"Tableur B441": "Tableur (2014-2020)",
          "Comptes des secteurs institutionnels 2022": "Secteurs 2022",
          "Comptes nationaux provisoires 2024": "Provisoires 2024",
          "Comptes des secteurs institutionnels 2025": "Secteurs 2025"}


def s13_editions(code: str, cote: str) -> pd.DataFrame:
    """Une opération des administrations publiques (S.13), une colonne par édition du HCP :
    les révisions se lisent d'une colonne à l'autre. 2024 : semi-définitif ; 2025 : provisoire."""
    primaire = code == "D.2"   # D.2 : compte d'affectation des revenus primaires
    compte = "Compte d’affectation des revenus primaires" if primaire else \
        "Compte de distribution secondaire du revenu"
    x = lire("hcp-b441-administrations-publiques.csv")
    x = x[(x.code == code) & (x.cote == cote) & (x.compte == compte)].assign(
        edition="Tableur B441")
    p = lire("hcp-s13-affectation-primaire-pdf.csv" if primaire
             else "hcp-s13-distribution-secondaire-pdf.csv")
    p = p[(p.code == code) & (p.cote == cote)]
    d = pd.concat([x[["edition", "annee", "valeur_mdh"]], p[["edition", "annee", "valeur_mdh"]]])
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh")
    t = t[[e for e, _ in EDITIONS_S13 if e in t.columns]].rename(columns=COURTS)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


EDITIONS_S14 = ["Base 2014, tableur B451"] + [f"Comptes des secteurs institutionnels {a}"
                                               for a in (2022, 2023, 2024, 2025)]
COURTS_S14 = {"Base 2014, tableur B451": "Tableur (2014-2020)",
              **{f"Comptes des secteurs institutionnels {a}": f"Secteurs {a}"
                 for a in (2022, 2023, 2024, 2025)}}
SOURCES_S14 = ("HCP, tableau B451 [@hcp-b451] ; comptes des secteurs institutionnels 2022 "
               "[@hcp-secteurs-2022], 2023 [@hcp-secteurs-2023], 2024 [@hcp-secteurs-2024] et 2025 "
               "[@hcp-secteurs-2025].")


def s14_editions(code: str, cote: str) -> pd.DataFrame:
    """Une opération des ménages (S.14), compte de distribution secondaire du revenu, une
    colonne par édition du HCP (jamais raccordées). 2024 : semi-définitif ; 2025 : provisoire."""
    d = lire("hcp-s14-distribution-secondaire.csv")
    d = d[(d.code == code) & (d.cote == cote)]
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh")
    t = t[[e for e in EDITIONS_S14 if e in t.columns]].rename(columns=COURTS_S14)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


def s1_editions(code: str, compte: str = "production") -> pd.DataFrame:
    """Une opération de l'économie totale (S.1), comptes de production ou d'exploitation (`compte` :
    mot du titre du compte), une colonne par édition « secteurs » du HCP (2020-2025)."""
    d = lire("hcp-s1-production-exploitation-pdf.csv")
    d = d[(d.code == code) & d.compte.str.contains(compte)]
    t = d.pivot_table(index="annee", columns="edition", values="valeur_mdh", aggfunc="first")
    t = t[[e for e in EDITIONS_S14 if e in t.columns]].rename(columns=COURTS_S14)
    t.index = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.index]
    return t.reset_index(names="Année")


SOURCES_S1 = ("HCP, comptes des secteurs institutionnels 2022 [@hcp-secteurs-2022], 2023 "
              "[@hcp-secteurs-2023], 2024 [@hcp-secteurs-2024] et 2025 [@hcp-secteurs-2025], comptes "
              "de l'économie totale.")


EMPLOIS_LIBELLES = {"P.3": "Consommation finale", "P.51": "FBCF", "P.52": "Variation des stocks",
                    "P.53": "Objets de valeur", "P.6": "Exportations", "P.7": "Importations",
                    "B.1": "PIB"}


def emplois_editions() -> pd.DataFrame:
    """Emplois du PIB (S.1, reste du monde) et PIB (B.1 de S.1), une ligne par édition « secteurs »
    du HCP et par année : valeurs lues, éditions jamais raccordées."""
    e = lire("hcp-emplois-pib-pdf.csv")[["edition", "annee", "code", "valeur_mdh"]]
    p = lire("hcp-s1-production-exploitation-pdf.csv")
    p = p[(p.code == "B.1") & p.compte.str.contains("production")][["edition", "annee", "code", "valeur_mdh"]]
    t = pd.concat([e, p]).pivot_table(index=["edition", "annee"], columns="code",
                                      values="valeur_mdh", aggfunc="first")
    t = t[list(EMPLOIS_LIBELLES)].rename(columns=EMPLOIS_LIBELLES).reset_index()
    t["edition"] = t.edition.map(COURTS_S14)
    t["annee"] = [f"{a}{'*' if a == 2024 else '**' if a == 2025 else ''}" for a in t.annee]
    return t.rename(columns={"edition": "Édition", "annee": "Année"})


def acaps(tableau: str) -> pd.DataFrame:
    d = lire("acaps-regimes-base.csv")
    d = d[d.tableau == tableau]
    t = d.pivot_table(index="regime", columns="annee", values="valeur_mdh", sort=False)
    t.columns = [str(c) for c in t.columns]
    t.index = [{"REGIMES INTERNES": "Régimes internes", "TOTAL": "Total"}.get(i, i) for i in t.index]
    return t.reset_index(names="Régime")


REGIMES_ACAPS = {"cnss": "CNSS", "cmr_rpc": "CMR-RPC", "rcar_rg": "RCAR-RG",
                 "regimes_internes": "Régimes internes", "cimr": "CIMR", "rcar_rc": "RCAR-RC",
                 "total": "Total"}
# Libellés imprimés (tab. 3 et 4, p. 25 du PDF)
COUVERTURE_ACAPS = {"salaries_public": "Salariés du secteur public (CMR, RCAR et RI)",
                    "salaries_prives_cnss": "Salariés du secteur privé couverts par la CNSS",
                    "salaries_prives_non_couverts": "Salariés du secteur privé non couverts (évasion sociale)",
                    "non_salaries": "Non-salariés", "actifs_occupes": "Actifs occupés",
                    "actifs_occupes_couverts": "Actifs occupés couverts",
                    "taux_couverture": "Taux de couverture des régimes de base (%)"}


def acaps_effectifs(tableau: int, groupe: str = "") -> pd.DataFrame:
    """ACAPS PS 2023, tab. 1 (cotisants), 2 (bénéficiaires ; `groupe` : retraites, conjoints,
    orphelins, ou "" pour le total), 3 (couverture), 4 (rapport démographique), 5 et 6 (cotisants
    et bénéficiaires des régimes complémentaires, mêmes groupes que le tab. 2) : régimes en
    lignes, années en colonnes."""
    d = lire("acaps-effectifs-retraite.csv").fillna({"groupe": ""})
    d = d[(d.tableau == tableau) & (d.groupe == groupe)]
    t = d.pivot_table(index="ligne", columns="annee", values="valeur", sort=False)
    t.columns = [str(c) for c in t.columns]
    noms = COUVERTURE_ACAPS if tableau == 3 else REGIMES_ACAPS
    if "total" in t.index:
        t = pd.concat([t.drop("total"), t.loc[["total"]]])
    t.index = [noms.get(i, i) for i in t.index]
    if tableau == 4:
        t.index = ["Ensemble des régimes" if i == "Total" else i for i in t.index]
    return t.reset_index(names="En millions" if tableau == 3 else "Régime")


def acaps_amo(poste: str) -> pd.DataFrame:
    """ACAPS PS 2023, tab. 30-40 : `poste` = cotisations, prestations (prestations et frais),
    ressources, depenses (totaux), solde_technique, solde_financier, solde_global. Régimes en
    lignes, années en colonnes ; aucun total calculé (les soldes portent le total imprimé)."""
    d = lire("acaps-amo-regimes.csv")
    if poste in ("ressources", "depenses"):
        d = d[(d.cote == poste) & (d.poste == "total")]
    elif poste.startswith("solde"):
        d = d[d.cote == poste]
    else:
        d = d[d.poste == poste]
    t = d.pivot_table(index="regime", columns="annee", values="valeur_mdh", sort=False)
    ordre = [r for r in ("AMO-CNSS", "AMO-CNOPS", "AMO-Etudiants", "AMO-TNS", "Total") if r in t.index]
    t = t.loc[ordre]
    t.columns = [str(c) for c in t.columns]
    t.index = [{"AMO-Etudiants": "AMO-Étudiants"}.get(i, i) for i in t.index]
    return t.reset_index(names="Régime")


def acaps_amo_effectifs(mesure: str) -> pd.DataFrame:
    """ACAPS PS 2023, tab. 26-29 : `mesure` = beneficiaires, assures, ayants_droit (régimes
    seuls, sans le détail conjoints / enfants) ou taux_couverture (%). Régimes en lignes, années en
    colonnes ; totaux imprimés."""
    d = lire("acaps-amo-effectifs.csv")
    d = d[(d.mesure == mesure) & (d.categorie == "ensemble")]
    t = d.pivot_table(index="regime", columns="annee", values="valeur", sort=False)
    ordre = [r for r in ("AMO-CNOPS", "AMO-CNSS", "AMO-Etudiants", "AMO-TNS", "Total") if r in t.index]
    t = t.loc[ordre]
    t.columns = [str(c) for c in t.columns]
    t.index = [{"AMO-Etudiants": "AMO-Étudiants", "Total": "Ensemble" if mesure == "taux_couverture" else "Total"}.get(i, i)
               for i in t.index]
    return t.reset_index(names="Régime")


def acaps_amo_reserves(poste: str) -> pd.DataFrame:
    """ACAPS PS 2023, tab. 41-44 : `poste` = excedents_cumules, reserves_techniques, ppap,
    reserve_securite ou total (millions de dirhams). Régimes en lignes, années en colonnes ; pas
    de total des régimes (non imprimé)."""
    d = lire("acaps-amo-reserves.csv")
    d = d[d.poste == poste]
    t = d.pivot_table(index="regime", columns="annee", values="valeur_mdh", sort=False)
    t = t.loc[[r for r in ("AMO-CNOPS", "AMO-CNSS", "AMO-Etudiants", "AMO-TNS") if r in t.index]]
    t.columns = [str(c) for c in t.columns]
    t.index = [{"AMO-Etudiants": "AMO-Étudiants"}.get(i, i) for i in t.index]
    return t.reset_index(names="Régime")


def scrt_compensation() -> pd.DataFrame:
    """Ligne « Compensation » de la SCRT : une ligne par année réalisée, une colonne par édition
    de décembre (les prévisions de loi de finances sont écartées)."""
    d = lire("mef-scrt-compensation.csv")
    d = d[d.colonne.str.fullmatch(r"\d{4}")]
    t = d.pivot_table(index="colonne", columns="edition", values="valeur_mdh", sort=False)
    t = t[sorted(t.columns, key=lambda e: int(e.split()[-1]))]
    t.columns = [f"SCRT {e}" for e in t.columns]
    return t.reset_index(names="Année")


PRODUITS = {"butane": "Gaz butane", "sucre_consommation": "Sucre (consommation)",
            "sucre_importation": "Sucre brut (importation)",
            "ble_farine": "Blé tendre et farine nationale"}


def compensation_produits() -> pd.DataFrame:
    """Charge par produit (milliards de DH), édition PLF 2027 ; butane 2012-2014 lu dans
    l'édition PLF 2026 (les deux éditions concordent sur les années communes). Prévisions
    janvier-août écartées."""
    d = lire("mef-compensation-produits.csv")
    d = d[d.statut.isna() | (d.statut == "")]
    d = d[(d.edition == "PLF 2027") | ((d.produit == "butane") & (d.annee < 2015))]
    t = d.pivot_table(index="produit", columns="annee", values="valeur_mmdh", sort=False)
    t = t.loc[[p for p in PRODUITS if p in t.index]]
    t.index = [PRODUITS[p] for p in t.index]
    t.columns = [str(c) for c in t.columns]
    return t.reset_index(names="Produit")


CACHE = RACINE / "data" / "seriescache"
REGIMES_EEP = {"cmr": "CMR", "cnss-rg": "CNSS, régime général", "cnss-amo": "CNSS, AMO"}
POSTES_EEP = {"cotisations": "cotisations et contributions", "prestations": "pensions et prestations",
              "solde": "solde technique"}


def eep_series(regime: str) -> list[str]:
    """Ids catalogue des trois relevés d'un régime (fiches EEP)."""
    return [f"ma.eep_{regime.replace('-', '_')}_{p}" for p in POSTES_EEP]


def eep_caisses(regime: str) -> pd.DataFrame:
    """Fiche signalétique d'une caisse (rapport EEP annexé au PLF) : cotisations, prestations,
    solde technique, une colonne par année (relevés data/releves/, cache data/seriescache/)."""
    lignes = {}
    for p, lib in POSTES_EEP.items():
        c = pd.read_csv(CACHE / f"ma-eep-{regime}-{p}.csv")
        lignes[lib[0].upper() + lib[1:]] = dict(zip(c.periode.astype(str), c.valeur))
    return pd.DataFrame(lignes).T.reset_index(names=REGIMES_EEP[regime])


def cns(tableau: str) -> pd.DataFrame:
    """Comptes nationaux de la santé 2022, tableau 2.2, 4.1 ou 4.2, tel qu'imprimé."""
    d = pd.read_csv(SERIES / "ms-cns-2022.csv", dtype={"tableau": str, "groupe": str},
                    keep_default_na=False)
    d = d[d.tableau == tableau]
    if tableau == "2.2":
        m = d[d.colonne == "montant"].reset_index(drop=True)
        t = pd.DataFrame({"groupe": m.groupe.replace("", "Ensemble"), "poste": m.poste,
                          "montant": m.valeur, "part": d[d.colonne == "part"].valeur.to_numpy()})
        return t.rename(columns={"groupe": "Mode de financement", "poste": "Financeur",
                                 "montant": "Millions de dirhams", "part": "Part (%)"})
    noms = {"adherents": "Adhérents", "ayants_droit": "Ayants droit", "beneficiaires": "Bénéficiaires",
            "beneficiaires_par_adherent": "Bénéficiaires par adhérent",
            "part_population": "Part de la population (%)",
            "prestations": "Prestations", "administration": "Administration", "total": "Total",
            "prestations_par_beneficiaire": "Prestations par bénéficiaire"}
    t = d.pivot_table(index="poste", columns="colonne", values="valeur", sort=False)
    t = t[[c for c in noms if c in t.columns]]
    if tableau == "4.2":   # dirhams → millions de dirhams, sauf la colonne par bénéficiaire
        for c in ("prestations", "administration", "total"):
            t[c] = t[c] / 1e6
    for c in ("adherents", "ayants_droit", "beneficiaires", "prestations_par_beneficiaire"):
        if c in t.columns:
            t[c] = t[c].round().astype("Int64")
    return t.rename(columns=noms).reset_index(names="Organisme")


ENNVM_GROUPES_COURTS = {
    "4": "4-Logement, eau, électricité, gaz et combustibles",
    "5": "5-Ameublement et équipement ménager",
    "13": "13-Soins personnels, protection sociale, divers",
    "14": "14-Paiements fiscaux, transferts, remboursements de prêts",
}


def _groupe_court(g: str) -> str:
    if g.startswith("Dépense annuelle"):
        return "Dépense annuelle par personne"
    return ENNVM_GROUPES_COURTS.get(g.split("-")[0], g.replace(" (S)", ""))


ENNVM_EV_COURTS = {"Equipements ménagers": "Équipements ménagers",
                   "Autres dépenses de biens et services": "Autres biens et services",
                   "Culture et loisirs": "Loisirs et culture", "Dépense totale": "Total"}


def ennvm_evolution(mesure: str = "DAMP") -> pd.DataFrame:
    """ENNVM, tab. EV 1 (DAMP, DH courants) ou EV 2 (CB, %), 2014 et 2022, ancienne nomenclature
    analytique (note 2 du tableur) : groupes et sous-groupes en lignes (« dont » pour les
    sous-groupes), colonnes « milieu année »."""
    d = lire("hcp-ennvm-evolution.csv")
    d = d[d.tableau.isin(["EV 1", "EV 2"]) & (d.mesure == mesure)]
    d = d.assign(col=d.milieu.map(traduire) + " " + d.periode.astype(str),
                 lib=[("— " if n == "sous-groupe" else "") + ENNVM_EV_COURTS.get(a, a)
                      for a, n in zip(d.agregat, d.niveau)])
    t = d.pivot_table(index="lib", columns="col", values="valeur", sort=False)
    t = t[list(dict.fromkeys(d.col))]
    t.columns.name = None
    t = t.reset_index(names="Groupe de dépense")
    t["Groupe de dépense"] = [("— " + traduire(x[2:])) if x.startswith("— ") else traduire(x)
                              for x in t["Groupe de dépense"]]
    return t


def ennvm_croissance_groupes() -> pd.DataFrame:
    """ENNVM, tab. EV 4 (national) : dépense annuelle moyenne par personne par groupe en 2014 et en
    2022 (DH courants), accroissement total, annuel moyen nominal et réel 2014/2022 (%)."""
    d = lire("hcp-ennvm-evolution.csv")
    d = d[d.tableau == "EV 4"]
    noms = {("DAMP", "2014"): "2014", ("DAMP", "2022"): "2022",
            ("accroissement_total", "2014/2022"): "Accroissement total 2014/2022 (%)",
            ("accroissement_annuel", "2014/2022"): "Nominal 2014/2022 (%/an)",
            ("accroissement_annuel_reel", "2014/2022"): "Réel 2014/2022 (%/an)"}
    d = d.assign(col=[noms[(m, str(p))] for m, p in zip(d.mesure, d.periode)],
                 lib=[ENNVM_EV_COURTS.get(a, a) for a in d.agregat])
    t = d.pivot_table(index="lib", columns="col", values="valeur", sort=False)
    t = t[list(noms.values())]
    t.columns.name = None
    t = t.reset_index(names="Groupe de dépense")
    t["Groupe de dépense"] = [traduire(x) for x in t["Groupe de dépense"]]
    return t


def ennvm_croissance() -> pd.DataFrame:
    """ENNVM, tab. EV 3 : accroissement annuel moyen nominal et réel (%) de la dépense totale par
    personne, par période (2014/2019, 2019/2022, 2014/2022) et par milieu."""
    d = lire("hcp-ennvm-evolution.csv")
    d = d[(d.tableau == "EV 3") & (d.agregat == "Dépense Totale")]
    noms = {"accroissement_annuel": "Nominal {p} (%/an)",
            "accroissement_annuel_reel": "Réel {p} (%/an)"}
    d = d[d.mesure.isin(noms)]
    d = d.assign(col=[noms[m].format(p=p) for m, p in zip(d.mesure, d.periode)])
    t = d.pivot_table(index="milieu", columns="col", values="valeur", sort=False)
    t = t[list(dict.fromkeys(d.col))]
    t.columns.name = None
    return t.reset_index(names="Milieu")


def ennvm_inegalites(tableau: str = "Inég 1", milieu: str = "National") -> pd.DataFrame:
    """ENNVM, tab. Inég 1 (quintiles) ou Inég 2 (déciles) : part de chaque classe dans la masse
    des dépenses (%), 2001, 2007, 2014, 2022 ; années en lignes, classes en colonnes (total imprimé)."""
    d = lire("hcp-ennvm-inegalites.csv")
    d = d[(d.tableau == tableau) & (d.milieu == milieu)]
    t = d.pivot_table(index="annee", columns="classe", values="part_pct", sort=False)
    t = t[list(dict.fromkeys(d.classe))]
    t.columns.name = None
    t.index = [str(i) for i in t.index]
    return t.reset_index(names="Année")


def ennvm(tableau: str, mesure: str, milieu: str = "Ensemble") -> pd.DataFrame:
    """ENNVM 2022/2023 : DAMP (DH) ou coefficients budgétaires (%) par groupe ; SD 01 par milieu,
    SD 12 par quintile de dépense du `milieu` (National, Urbain, Rural)."""
    d = lire("hcp-ennvm-2022-structure.csv")
    d = d[(d.tableau == tableau) & (d.mesure == mesure) & (d.milieu == milieu)]
    t = d.pivot_table(index="groupe", columns="categorie", values="valeur", sort=False)
    t = t[list(dict.fromkeys(d.categorie))]
    t.index = [_groupe_court(g) for g in t.index]
    t.columns.name = None
    return t.reset_index(names="Groupe de dépense")


FL_PROPRES = ["taxe_services_communaux", "taxe_professionnelle", "taxe_habitation",
              "terrains_urbains_non_batis", "operations_construction", "operations_lotissement",
              "debits_boissons", "extraction_carrieres", "taxe_sejour", "services_portuaires",
              "autres_impots_indirects"]


def _derniere_edition(nom: str) -> pd.DataFrame:
    """Réalisations annuelles (colonnes « AAAA », hors « LF ») d'une série BMSFP ou SCRT, chaque
    année prise dans la dernière édition qui la publie. Postes en lignes, années (int) en colonnes."""
    b = lire(nom)
    b = b[b.colonne.astype(str).str.fullmatch(r"\d{4}")].copy()
    b["annee"], b["ed"] = b.colonne.astype(int), b.edition.str[-4:].astype(int)
    b = b.sort_values("ed").drop_duplicates(["poste", "annee"], keep="last")
    return b.pivot_table(index="poste", columns="annee", values="valeur_mdh")


def pib_composite() -> pd.Series:
    """PIB courant par année : dernière édition des comptes des secteurs du HCP (S1, 2020-2025),
    complété avant 2020 par le B111 (site DCN2022, 2014-2025), de même base 2014 ; le B111
    DCN2022 donne les mêmes valeurs sur 2020-2025."""
    p = lire("hcp-s1-production-exploitation-pdf.csv")
    p = p[(p.code == "B.1") & p.compte.str.contains("production")].copy()
    p["ed"] = p.edition.str[-4:].astype(int)
    pib = p.sort_values("ed").groupby("annee").valeur_mdh.last()
    b111 = lire("hcp-b111-ressources-emplois.csv")
    b111 = b111[b111.code == "B.1"].set_index("annee").valeur_mdh
    return pd.concat([b111[b111.index < pib.index.min()], pib])


def pib_long(wdi: bool = True) -> pd.DataFrame:
    """PIB courant, toutes les bases ensemble, sans raccord : années en lignes, une colonne par série
    (bases du HCP et rétropolations, puis séries SCN 1968 des Nations unies), WDI en dernière colonne
    (comparaison) ; millions de DH."""
    p = lire("hcp-pib-long.csv")
    ordre = list(dict.fromkeys(p.serie))
    t = p.pivot(index="annee", columns="serie", values="valeur_mdh")[ordre]
    u = lire("undata-pib-scn68.csv")
    t = t.join(u.pivot(index="annee", columns="serie", values="valeur_mdh")[list(dict.fromkeys(u.serie))],
               how="outer")
    if wdi:
        w = lire("wdi-pib.csv")
        t = t.join(w.set_index("annee").valeur_mdh.rename(w.serie.iloc[0]).round(), how="outer")
    t.columns = [c[0].upper() + c[1:] for c in t.columns]
    return t.rename_axis("Année").reset_index()


PRELEVEMENTS_LIB = {"D.2": "Impôts sur la production et les importations",
                    "D.5": "Impôts courants sur le revenu et le patrimoine",
                    "D.61": "Cotisations sociales"}


def prelevements_long(codes: tuple[str, ...] = ("D.2", "D.5", "D.61"), libelles: dict | None = None,
                      bases: dict | None = None, annee: str = "Année", sep: str = ", ") -> pd.DataFrame:
    """Prélèvements en % du PIB de la même base, chaque base à part, sans raccord : années en
    lignes, une colonne par (opération, base). D.2 : tableaux « PIB, les trois approches » des bases
    1998, 2007 et 2014 ; D.5 et D.61 : ressources de l'économie totale (S.1), bases 1998 et 2014.
    Le PIB est celui du tableau des trois approches de la même base. `libelles` (code → libellé) et
    `bases` (« base 1998 » → libellé) traduisent les en-têtes."""
    libelles, bases = libelles or PRELEVEMENTS_LIB, bases or {}
    d = lire("hcp-prelevements-long.csv")
    pib = d[d.code == "B.1"].set_index(["serie", "annee"]).valeur_mdh
    cols = {}
    for code in codes:
        for serie, g in d[d.code == code].groupby("serie", sort=False):
            v = g.set_index("annee").valeur_mdh
            cols[f"{libelles[code]}{sep}{bases.get(serie, serie)}"] = v / pib.loc[serie].reindex(v.index) * 100
    t = pd.DataFrame(cols).sort_index()
    return t.rename_axis(annee).reset_index()


def rcar_plafond() -> pd.DataFrame:
    """RCAR, salaire plafond du régime général, 1978-2025 (data.gov.ma) : années en lignes, plafond
    annuel et mensuel en DH."""
    d = lire("rcar-salaire-plafond.csv")
    return pd.DataFrame({"Année": d.annee, "Salaire annuel plafond (DH)": d.plafond_annuel_dh,
                         "Salaire mensuel plafond (DH)": d.plafond_mensuel_dh})


def pib_normalisation() -> pd.Series:
    """PIB retenu pour les ratios : pour chaque année, la base la plus récente qui la couvre (base
    2014 de 2014 à 2025, sa rétropolation de 1980 à 2013, puis les séries SCN 1968 des Nations unies :
    série 20 de 1969 à 1979, série 10 de 1960 à 1968) ; ni raccord ni coefficient ; ruptures en 1980 et 1969."""
    t = lire("hcp-pib-long.csv").pivot(index="annee", columns="serie", values="valeur_mdh")
    u = lire("undata-pib-scn68.csv").pivot(index="annee", columns="serie", values="valeur_mdh")
    n = t["base 2014"].combine_first(t["base 2014 rétropolée"])
    for serie in ("SCN 1968, série 20 (Nations unies)", "SCN 1968, série 10 (Nations unies)"):
        n = n.combine_first(u[serie])
    return n.sort_index()


def poids_fiscalite() -> pd.DataFrame:
    """Ce que pèsent les impôts de l'État, en % du PIB : recettes fiscales brutes (BMSFP, clé
    `brutes`, 2019-2025) et nettes (SCRT, clé `nettes`, 2020-2024), puis les recettes nettes de
    l'impôt sur les sociétés, de l'impôt sur le revenu, de la TVA et des taxes intérieures de
    consommation (clés `is`, `ir`, `tva`, `tic`). Chaque année dans la dernière édition qui la publie."""
    brut = _derniere_edition("tgr-bmsfp-recettes-brutes.csv").loc["recettes_fiscales"]
    net = _derniere_edition("mef-scrt-recettes-nettes.csv")
    pib = pib_composite()
    ans = sorted(set(brut.index) | set(net.columns))
    lignes = {"brutes": brut, "nettes": net.loc["recettes_fiscales"]}
    lignes |= {k: net.loc[k] for k in ("is", "ir", "tva", "tic")}
    t = pd.DataFrame({k: v.reindex(ans) / pib.reindex(ans) * 100 for k, v in lignes.items()}).T
    t.columns = [str(a) for a in t.columns]
    return t


def poids_compensation() -> pd.DataFrame:
    """Ce que pèse la compensation : charge de la SCRT en % du PIB (clé `pib`, 2019-2024) et des
    recettes fiscales nettes de la SCRT (clé `fiscales`, 2020-2024). Chaque année dans la dernière
    édition qui la publie ; PIB composite (`pib_composite`)."""
    c = _derniere_edition("mef-scrt-compensation.csv").loc["compensation"]
    net = _derniere_edition("mef-scrt-recettes-nettes.csv").loc["recettes_fiscales"]
    ans = list(c.index)
    t = pd.DataFrame({"pib": c / pib_composite().reindex(ans) * 100,
                      "fiscales": c / net.reindex(ans) * 100}).T
    t.columns = [str(a) for a in t.columns]
    return t


def poids_s13(codes: dict[str, tuple[str, str]]) -> pd.DataFrame:
    """Opérations des administrations publiques (S.13) en % du PIB : `codes` associe une clé de
    ligne à (code, côté). Chaque année est prise dans la dernière édition qui la publie (ordre
    d'`EDITIONS_S13`) ; PIB composite (`pib_composite`). Années (str) en colonnes."""
    pib, lignes = pib_composite(), {}
    for cle, (code, cote) in codes.items():
        t = s13_editions(code, cote).set_index("Année")
        t.index = [int(str(a).rstrip("*")) for a in t.index]
        v = t.ffill(axis=1).iloc[:, -1]          # colonnes rangées de la plus ancienne à la plus récente
        lignes[cle] = v / pib.reindex(v.index) * 100
    t = pd.DataFrame(lignes).T
    t.columns = [str(a) for a in t.columns]
    return t


def poids_caisses() -> pd.DataFrame:
    """Ce que pèsent les régimes de base (ACAPS, ligne « Total ») : cotisations (clé `cotisations`)
    et prestations (clé `prestations`) en % du PIB composite, années communes (2014-2023)."""
    d = lire("acaps-regimes-base.csv")
    d = d[d.regime == "TOTAL"].pivot_table(index="tableau", columns="annee", values="valeur_mdh")
    pib = pib_composite()
    ans = [a for a in d.columns if a in pib.index]
    t = d[ans].div(pib.reindex(ans)) * 100
    t = t.loc[["cotisations", "prestations"]]
    t.columns = [str(a) for a in t.columns]
    return t


def poids_amo() -> pd.DataFrame:
    """Ce que pèse l'AMO de base (ACAPS, tab. 30-37) : cotisations et prestations (clés
    `cotisations`, `prestations`), somme des quatre régimes (CNSS, CNOPS, étudiants, non-salariés),
    en % du PIB composite, années communes (2014-2023). La somme recoupe le solde technique total
    imprimé (tab. 38) à moins d'un million de dirhams près."""
    d = lire("acaps-amo-regimes.csv")
    d = d[(d.regime != "Total") & d.poste.isin(["cotisations", "prestations"])]
    d = d.pivot_table(index="poste", columns="annee", values="valeur_mdh", aggfunc="sum")
    pib = pib_composite()
    ans = [a for a in d.columns if a in pib.index]
    t = d[ans].div(pib.reindex(ans)) * 100
    t.columns = [str(a) for a in t.columns]
    return t.loc[["cotisations", "prestations"]]


def poids_finances_locales() -> pd.DataFrame:
    """Ce que pèsent les finances locales : ressources des collectivités (BMSFL) en % du PIB et des
    recettes fiscales de l'État (BMSFP, hors TVA des collectivités). Une ligne par mesure (clés
    `total_pib`, `propres_pib`, `propres_etat`), années 2019-2024 en colonnes. Chaque année est prise
    dans la dernière édition qui la publie : BMSFL (comme le tableau du rendement), BMSFP de décembre
    (colonne N-1 de l'édition N+1, sinon N), comptes des secteurs du HCP ; PIB 2019 : B111 (2014-2021)."""
    d = lire("tgr-bmsfl-ressources.csv").pivot_table(index="variable", columns="annee",
                                                      values="valeur_mdh")
    total, propres = d.loc["total_recettes"], d.loc[FL_PROPRES].sum()
    etat = _derniere_edition("tgr-bmsfp-recettes-brutes.csv").loc["recettes_fiscales"]
    pib = pib_composite()
    ans = list(total.index)
    t = pd.DataFrame({"total_pib": total / pib.reindex(ans) * 100,
                      "propres_pib": propres / pib.reindex(ans) * 100,
                      "propres_etat": propres / etat.reindex(ans) * 100}).T
    t.columns = [str(a) for a in t.columns]
    return t


# --- salaire minimum légal en dirhams constants (IPC du HCP, base 2017) ----------------------

ANNEE_BASE_CONSTANTS = 2025   # dernière année dont l'IPC annuel est publié


def ipc_hcp() -> dict[int, float]:
    """IPC du HCP base 2017, indice général, moyennes annuelles (série ma.ipc)."""
    d = lire("hcp-ipc-2017.csv")
    d = d[d["agregat"] == "ensemble"]
    return {int(a): float(v) for a, v in zip(d["annee"], d["indice"])}


def smig_smag_constants(base: int = ANNEE_BASE_CONSTANTS) -> pd.DataFrame:
    """SMIG (DH par heure) et SMAG (DH par jour) : moyenne annuelle des montants en vigueur au
    1er de chaque mois (barème des décrets, data/smig-smag.csv), en dirhams courants et en
    dirhams de `base` (IPC du HCP, base 2017, sans raccord avant 2017). Seul calcul : la
    moyenne des douze mois et la division par l'indice."""
    from ppg_core import monnaie_constante
    from ppg_core.frise import moyenne_annuelle_escalier

    bareme = pd.read_csv(RACINE / "data" / "smig-smag.csv", dtype={"date_effet": str})
    ipc = ipc_hcp()
    lignes = []
    for annee in sorted(ipc):
        ligne = {"Année": annee}
        for g, nom in (("smig", "SMIG"), ("smag", "SMAG")):
            b = bareme[bareme["grandeur"] == g]
            m = moyenne_annuelle_escalier(list(zip(b["date_effet"], b["valeur"])), annee)
            ligne[f"{nom} (DH courants)"] = round(m, 2)
            ligne[f"{nom} (DH de {base})"] = round(monnaie_constante.en_monnaie_constante(m, annee, ipc, base), 2)
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def smig_smag_indice_reel(base: int = ANNEE_BASE_CONSTANTS) -> pd.DataFrame:
    """Pouvoir d'achat du SMIG et du SMAG, indice base 100 la première année de l'IPC (2017)."""
    t = smig_smag_constants(base)
    out = pd.DataFrame({"Année": t["Année"]})
    for nom in ("SMIG", "SMAG"):
        col = t[f"{nom} (DH de {base})"]
        out[nom] = (100 * col / col.iloc[0]).round(1)
    return out


AF_RANGS = (("rangs_1_3", "Rangs 1 à 3"), ("rang_4_plus", "Rang 4 et plus"))


def af_montants_courants(debut: int = 2008, fin: int = 2025) -> pd.DataFrame:
    """Allocation familiale de la CNSS par enfant et par mois, selon le rang : moyenne annuelle
    des montants en vigueur au 1er de chaque mois (barème des décrets, data/af-montants.csv, à la
    date d'effet légale, rétroactivité comprise), en dirhams courants."""
    from ppg_core.frise import moyenne_annuelle_escalier

    bareme = pd.read_csv(RACINE / "data" / "af-montants.csv", dtype={"date_effet": str})
    lignes = []
    for annee in range(debut, fin + 1):
        ligne = {"Année": annee}
        for g, nom in AF_RANGS:
            b = bareme[bareme["grandeur"] == g]
            ligne[nom] = round(moyenne_annuelle_escalier(list(zip(b["date_effet"], b["valeur"])), annee), 2)
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def af_montants_constants(base: int = ANNEE_BASE_CONSTANTS) -> pd.DataFrame:
    """Les mêmes montants en dirhams courants et en dirhams de `base` (IPC du HCP, base 2017,
    sans raccord avant 2017). Seul calcul : la moyenne des douze mois et la division par l'indice."""
    from ppg_core import monnaie_constante

    ipc = ipc_hcp()
    t = af_montants_courants(min(ipc), max(ipc))
    lignes = []
    for _, r in t.iterrows():
        annee = int(r["Année"])
        ligne = {"Année": annee}
        for _g, nom in AF_RANGS:
            ligne[f"{nom} (DH courants)"] = r[nom]
            ligne[f"{nom} (DH de {base})"] = round(monnaie_constante.en_monnaie_constante(r[nom], annee, ipc, base), 2)
        lignes.append(ligne)
    return pd.DataFrame(lignes)
