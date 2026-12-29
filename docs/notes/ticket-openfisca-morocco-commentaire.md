<!-- Depuis le 29/12/2026 (décision de l'auteur), le dépôt de travail est openfisca/openfisca-morocco
     (https://github.com/openfisca/openfisca-morocco) ; les liens MasterSwords1/… ci-dessous sont l'historique daté (GitHub redirige). -->
<!-- Commentaire PUBLIÉ le 2026-12-15 : https://github.com/MasterSwords1/openfisca-morocco/issues/131#issuecomment-7725182898 -->

Follow-up: we went through **all** parameter files (tax, labour code, social), looking for the legal text that sets each dated value and reading the value in the Bulletin officiel. Full per-parameter tables (text, article, BO number, date, page, URL, reading mode) are available on request (CSV).

**No value discrepancy found** across the ~160 parameters. The issues are references and dates.

### Wrong references
- **TVA (all of `tva/`) and dividend rates** cite *BO n° 7253 (Ar)*, which carries the ASD decrees. The texts are:
  - VAT: Finance Act 2024 (loi 55-23), **BO n° 7259 bis of 25 Dec. 2023**: art. 99 rewritten (A 20 %, B 10 %) p. 2931; transitional rates art. 247-XXXXI B-H p. 2938-2939 (all 19 transitional rates match).
  - Dividends: Finance Act 2025 (loi 60-24), art. 8, **BO n° 7362 bis, p. 2989** (art. 247-XXXVII-C), which also sets **12.5 % for amounts distributed from 1 January 2025** (step missing in the model).
- **`impot_revenu/regimes_professionnels.yaml`** cites *BO 5487 bis (2007)* for 47 of 48 parameters; that BO predates both regimes. Correct sources:
  - CPU rate 10 %, thresholds, additional duties: Finance Act 2021 (loi 65-20), art. 6, **BO 6944 bis, p. 2048 and 2057** (effective 1 Jan. 2021);
  - CPU coefficients (25): Finance Act 2022 (loi 76-21), art. 6-I, **BO 7049 bis, p. 2618** (1 Jan. 2022);
  - auto-entrepreneur 0.5 % / 1 %: Finance Act 2019 (loi 80-18), art. 7, **BO 6736 bis, p. 1972** (1 Jan. 2019; 1 % / 2 % before);
  - auto-entrepreneur thresholds 500 000 / 200 000 DH: Finance Act 2014 (loi 110-13), art. 4, **BO 6217 bis, p. 2900, 2909**.
  - The 15 % management-centre allowance (art. 38-III) is indeed in BO 5487 bis, p. 25.
- **`smig.heures_mensuelles`**: art. 356 gives no hours; working time is **art. 184** of the Labour Code (BO 5167, p. 4027): 2 288 h/year or 44 h/week, i.e. 190.67 h/month (191 is a rounding, not a legal figure).
- **Art. 160 bis threshold (40 000 DH)**, marked "sans folio": BO 7362 bis, p. 2986.
- Minor: VAT 7 % (Finance Act 2005, art. 15) is on BO 5278 bis p. 2127, not 2126.

### Dates
- **Labour Code parameters** (`indemnite_licenciement`, `prime_anciennete`) are dated 2004-07-01; the Code is generally reported as entering into force on **8 June 2004**, six months after BO 5167 of 8 Dec. 2003 (e.g. an ACAPS note on the repeal of loi 7-80; art. 586 does not state the date and we have not found the text that sets it). Values (art. 52-53, 350) match.
- **Foncier 20 % liberatory option** (73-II-F-12°, 64-IV): effective **1 January 2025** (BO 7362 bis, p. 2982, 2993), not 2026.
- Many tax parameters use a 2026-01-01 anchor (stated in some headers). If you want history, legal effective dates are in our tables, e.g.:
  - **IS**: 20 / 35 / 40 % and the 100 M DH threshold are reached on 1 Jan. 2026 at the end of the art. 247-XXXVII-A path (Finance Act 2023, BO 7154 bis, p. 2153, 2164-2165); transitional 2023-2025 rates (e.g. 32 / 33 / 34 %, 37.75 / 38.5 / 39.25 %) are not modelled;
  - **minimum contribution** 0.25 % / 0.15 %: exercises opened from 1 Jan. 2023 (BO 7154 bis, p. 2158, 2170); 3 000 DH minimum: Finance Act 2014, BO 6217 bis p. 2903;
  - **registration duties**: bare land 4 % from 2012 (BO 6048, p. 1996), 5 % from Finance Act 2017 (BO 6577 bis, p. 693); 2 % and 300 000 DH effective 1 July 2026 (BO 7465 bis, p. 3836, 3842).

### SMIG
Two decrees remain unread in the BO: 2.11.247 (2011, BO 5959 according to secondary sources) and 2.19.424 (2019; the BO number 6790 is doubtful). The other seven are listed in the issue above.

Our offer stands: tell us which points you want and we will open a pull request.
