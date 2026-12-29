<!-- Depuis le 29/12/2026 (décision de l'auteur), le dépôt de travail est openfisca/openfisca-morocco
     (https://github.com/openfisca/openfisca-morocco) ; les liens MasterSwords1/… ci-dessous sont l'historique daté (GitHub redirige). -->
<!-- Projet de ticket pour https://github.com/MasterSwords1/openfisca-morocco (commit relu : 9adcd14).
     Publié le 2026-12-14 : https://github.com/MasterSwords1/openfisca-morocco/issues/131 -->

**Title:** Parameter review against the Bulletin officiel: ASD minimum now published (Décret 2.26.838), sources for SMIG, family allowances and training tax

Hello, and thanks for the careful, well-sourced model. We maintain a documentation project on Moroccan social and tax policy (public-policy-guides, Morocco) and cross-checked your parameters against the Bulletin officiel (Arabic general edition). Most values match. A few points, by priority:

### 1. Décret 2.26.838 is published — ASD minimum and flat allowance at 600 DH
`prestations_sociales/aide_sociale_directe.yaml` (comment before the back-to-school block) and `docs/aide-sociale-directe-notes/amendments.md` describe it as an unpublished draft.
It is in **BO n° 7567 of 7 December 2026, p. 8986** (décret of 25 November 2026):
- art. 1 rewrites art. 2, 2nd paragraph, of Décret 2.23.1067: the monthly minimum becomes **600 DH**;
- art. 2 rewrites point (b) of the annex: flat allowance (الإعانة الجزافية) **600 DH**;
- art. 3 only orders publication. **The decree sets no effective date.** "1 January 2027" comes from the Council of Government communiqué and the press (12 Nov 2026), not from the text. Whatever date you choose (publication, 2026-12-07, or 2027-01-01), it is worth stating that it is a modelling choice.

### 2. `plancher_mensuel` (500 DH) has a primary source
The page-level note says the clause was not verified in a primary text. It is **Décret 2.23.1067, art. 2, 2nd paragraph** (BO n° 7253 of 4 December 2023, p. 10237-10238): the amount paid to the head of household cannot be lower than 500 DH per month.

### 3. Back-to-school aid: "six children" limit not found in Décret 2.24.706
Décret 2.24.706 (BO n° 7321 of 29 July 2024, p. 4864) only adds the two rows (200 / 300 DH) and the note that the aid is paid in September and is not counted in the household total. It says nothing about six children. Loi 58-23 caps the monthly child allowance at six children, but the back-to-school aid was created later. If the limit comes only from the ANSS page, the reference could say so.

### 4. Décret 2.25.1064: minimum sum at majority
Art. 13 sets a minimum of **10 000 DH** paid out at majority (BO n° 7468, p. 9966-9967). This could be a parameter next to `aide_speciale_enfant_place.montant_mensuel`.

### 5. Training tax (taxe de formation professionnelle): legal basis
`cotisations/cnss.yaml` cites "Loi n° 30-97". The 1.6 % rate is set by **Décret n° 2-73-633 of 22 May 1974**, art. 3 as amended by **Décret n° 2-86-820 of 31 December 1986**. Base: all gross pay including benefits in kind (art. 4); paid by employers only (art. 5); collected by the CNSS (art. 6). Source: CNSS consolidated compendium of social security texts (Nov. 2024), p. 74.

### 6. SMIG decrees: BO references
`code_travail/smig.yaml` lists the decrees "sans folio". BO references (Arabic edition), all amounts matching yours:

| Décret | BO | Page | Hourly SMIG |
|---|---|---|---|
| 2.04.421 (4 June 2004) | 5219, 7 June 2004 | 2508 | 9.66 from 1 July 2004 (art. 1 also prints 9.22, undated) |
| 2.08.292 (9 July 2008) | 5649, 21 July 2008 | 2233-2234 | 10.14 (1/7/2008), 10.64 (1/7/2009); separate textile schedule |
| 2.11.247 (2011) | 5959 (secondary sources, not checked) | – | 11.70, 12.24 |
| 2.14.343 (2014) | 6272, 10 July 2014 | 5716 | 12.85 (1/7/2014), 13.46 (1/7/2015) |
| 2.19.424 (2019) | 6790 (secondary sources, not checked) | – | 14.13, 14.81 |
| 2.22.606 (7 Sept. 2022) | 7125, 12 Sept. 2022 | 6045 | 15.55 (1/9/2022) |
| 2.23.799 (13 Oct. 2023) | 7240, 19 Oct. 2023 | 8037 | 16.29 (1/9/2023) |
| 2.24.1122 (3 Jan. 2025) | 7367, 6 Jan. 2025 | 62 | 17.10 (1/1/2025) |
| 2.25.983 (29 Dec. 2025) | 7469, 29 Dec. 2025 | 10038 | 17.92 (1/1/2026) |

### 7. Possible extensions (history)
- Family allowances (CNSS): 200 DH (ranks 1-3) and 36 DH (ranks 4-6) from 1 July 2008 (Décret 2.08.358, BO n° 5649, p. 2235); eligibility requires a monthly wage of at least 60 % of the SMIG (art. 2) and 108 contribution days over six months (dahir 1-72-184, art. 40).
- AMO rate history before 2016: 5 % (2005), 5.85 % (from 12 July 2007).

Confirmed as matching: RSU threshold 9.743001; ASD schedule 2023/2025/2026; back-to-school 200/300 DH; exceptional bonus 12 months (Décret 2.26.434, BO 7530); placed-children aid 500 DH; family allowances 300/100 DH (Décret 2.23.715, effect 1 January 2023); age limits of Décret 2.72.541 art. 6; CNSS rates and 6 000 DH ceiling.

If you reply to this issue telling us which of these points you would like to take on, we are happy to open a pull request covering them (parameters, references and tests).
