# Contact with women, sexism and gender attitudes: reproducibility materials

**Author:** Shannon L. Walsh · Independent researcher · [ORCID 0009-0009-7755-0223](https://orcid.org/0009-0009-7755-0223)

**Repository release:** 1.1.0 (post-review update). **Original analysis workflow:** 1.0.0 (unchanged); **post-review addendum:** 1.1.0.

This standalone repository documents two quantitative reappraisals of published research on contact with women and gender attitudes. It contains executable Python code, frozen aggregate reference outputs, analytical figures (revised and historical), contextual evidence records, computational verification documentation and the complete supplementary material. The main working paper is intentionally maintained separately. Cosmetic revisions to the main paper do not require updating this repository.

## Complete supplementary material

The full 23-page companion to the working paper is included, with all eight supplementary tables, Figures S1–S4, detailed methods, results and references. No additional supplementary hosting is needed.

- [Read or download the complete supplement (PDF)](supplement/supplement_v1.0_typeset.pdf)
- [Editable Word version](supplement/supplement_v1.0_typeset.docx) · [Markdown source](supplement/supplement_v1.0_typeset.md)

The PDF is the authoritative typeset copy. GitHub may render the Markdown mathematics differently; the Word file retains native editable equations. See the [supplement index](supplement/README.md) for provenance.

## Important post-review correction

All 28 military correlations in Nicol & Mayrand Nicol (2024) match to rounding precision after listwise deletion over the eight correlation variables (N=94). The original pairwise analysis matched 17/28; the maximum discrepancy falls from .029204 to .004914. The original syntax is unknown. The all-95 focal regressions are retained and other reporting and scoring questions remain. Historical ledgers and claim audits preserve the earlier pairwise output but its interpretation is superseded. See the [post-review diagnostic record](followup/README.md), [aggregate comparison](followup/expected/military_correlations.tsv), and updated supplement.

## Research scope

- **Taschler & West (2017):** reconstruction from rounded observed-score summary statistics, alternative structural restrictions, indirect-association decompositions, rounding and distribution diagnostics. This is not a recovery of the original latent AMOS model.
- **Nicol & Mayrand Nicol (2024):** reproduction from the authors' archived SPSS files; joint quantity/quality regressions, direct contrasts, score and psychometric diagnostics, bootstrap and measurement sensitivity analyses. These are observational associations, not causal mediation or intervention estimates.
- **Contextual evidence:** non-exhaustive, purposive study inventory and extraction ledgers. These are historical AI-assisted research records, not an independently verified systematic review or an automatically reproducible literature search.

## Quick start

Use Python 3.13 (the frozen analysis environment used 3.13.5). Open a terminal in the extracted repository or Git checkout, create an isolated environment, and install the pinned analytical dependencies.

```sh
python -m venv .venv
```

Activate it on Windows PowerShell with `.venv\Scripts\Activate.ps1`, or on macOS/Linux with `source .venv/bin/activate`. Then run:

```sh
python -m pip install -r requirements.txt
```

Download the original Nicol SPSS archive from [OSF](https://osf.io/z9juc/) and keep it outside the repository. See [data provenance](docs/DATA_AND_RIGHTS.md) for source citations and hash checks. Replace the example paths below with the actual location on your computer.

```sh
python run_all.py "/path/to/z9juc-osfstorage-archive.zip"
```

On Windows, for example:

```powershell
python run_all.py "C:/test/z9juc-osfstorage-archive.zip"
Import-Csv .\comparison.tsv -Delimiter "`t" | Where-Object { $_.status -ne "match" } | Format-List
```

The runner verifies all three SAV member hashes before running five analysis modules. Aggregate outputs are written next to their scripts and compared to 42 frozen reference TSVs under `expected/`. The report is `comparison.tsv`; module logs are written at the repository root. No raw-data copy is created. The strict comparison uses the original numeric tolerances (`rtol=1e-4`, `atol=2e-6`, with matching NaNs) and compares strings, shapes and column names. A differing table returns exit status 2; examine its details rather than relaxing thresholds. One additional distribution summary is generated but has no frozen comparison target. The `.gitignore` excludes local outputs, caches and common raw-data formats; keep source files outside the checkout regardless.

The Taschler reappraisal alone needs no OSF data:

```sh
python contact_taschler/analyze.py
```

### Independent standard-reader check (optional)

```sh
python -m pip install pyreadstat
python validate_standard_reader.py "/path/to/z9juc-osfstorage-archive.zip"
```

This compares numerical fields, missingness and Study 2 filter counts in original row order and writes only aggregate flags to `standard_reader_check.tsv`. The standard library version used by the author was not recorded in the supplied verification report. The optional dependency is intentionally separate from the pinned analysis dependencies. The check is not a validation of questionnaire wording or score validity.

### Regenerate the original historical figures (no raw data needed)

```sh
python -m pip install -r requirements-figures.txt
python figures/make_figures.py
```

By default, the script reads `expected/contact_phase9/bootstrap_standardised.tsv` and `hypothetical_shared_factor.tsv`, and creates the coefficient/contrast and shared-factor figures as PNG, PDF and SVG in `figures/generated/`. To redraw using a fresh analysis run, use `python figures/make_figures.py --source regenerated`. The figure code performs no model fitting. Frozen reference graphics are in `figures/reference/`. Fonts or PDF metadata can change graphic bytes without altering results.

![Joint regression slopes and direct quality-minus-quantity contrasts](figures/reference/figure_1_nicol_slopes.png)

*Nominal restandardised percentile bootstrap intervals. The military quality coefficient is sensitive to inferential method. The associations do not identify causal effects.*

![Sensitivity of coefficient contrasts to assumed shared variance](figures/reference/figure_S1_shared_factor.png)

*Illustrative equal-loading shared-factor scenarios, not empirically estimated bias. Connecting lines guide the eye.*

### Reproduce the post-review checks and current figures

```sh
python followup/checks.py /path/to/z9juc-osfstorage-archive.zip
python followup/make_figures.py
```

The first command requires the original SPSS archive and writes aggregate diagnostics only. The second requires no raw data and draws the five new/revised graphics from frozen tables. Use `--checks-dir followup/generated --output-dir followup/generated_figures` for freshly regenerated diagnostics. Figure S1 remains the original shared-factor graphic. See [addendum instructions](followup/README.md). Current figures are in `followup/figures/`; `figures/reference/` remains a historical snapshot.

![Current Case B slopes and contrasts](followup/figures/figure_caseB_slopes.png)

*Nominal HC3 and restandardised bootstrap intervals; not causal effects.*

## Verification record

| Check | Result |
|---|---|
| Fresh-directory test of the unchanged analysis workflow (release 1.0.0) | Five modules completed; 42/42 frozen tables matched |
| Post-review listwise check | 28/28 printed military correlations match at N=94 |
| Post-review regression check | 17 additive specifications; 32/32 previous slope/interval comparisons matched |
| Earlier reference-environment execution | Five modules completed; 42/42 frozen tables matched |
| Figure redraw in this environment | Both figures pixel-identical to frozen PNGs, from reference and regenerated outputs |
| Author's Windows standard-reader comparison | 304/304 passed (303 numeric-field comparisons and one filter-count check) |
| Author's Windows analytical run | 5/5 completed; 41/42 strict table matches |
| Sole Windows discrepancy | `gradient_max` in `contact_nicol_psychometrics/fit.tsv`; all compared substantive fields matched |

The largest reported Windows gradient was 0.000222064751 versus 0.000222523255 in the reference run. The supplied psychometric log shows no convergence/boundary exceptions. The complete Windows `fit.tsv` was not supplied, so the exact discrepant row is unknown. The tolerances have not been changed. Original author-supplied comparison records and selected aggregate logs are in `external_windows/`; see [external verification](external_verification.md). The original package run is recorded in [`verification/repository_run_comparison.tsv`](verification/repository_run_comparison.tsv) and [`verification/package_test.md`](verification/package_test.md). This is repeatability and cross-reader agreement, not independent validation of original latent specifications, scoring instructions, all source transcriptions, or causal assumptions.

## Repository contents

| Directory/file | Purpose |
|---|---|
| `contact_taschler/` | Summary-statistic reappraisal |
| `contact_nicol/` | Analysis of externally obtained participant-level data |
| `contact_nicol_psychometrics/` | Scale and covariance-model diagnostics |
| `contact_revision/` | Additional specification and distribution sensitivities |
| `contact_phase9/` | Restandardised bootstrap and illustrative shared-factor analysis |
| `expected/` | 42 frozen aggregate comparison tables |
| `figures/` | Historical figure code and reference graphics |
| `followup/` | Post-review correction, aggregate diagnostics, current figure code, figures and output inventory |
| `evidence/` | Frozen contextual inventory, appraisals, estimates and historical audits |
| `supplement/` | Complete supplementary document (PDF, Word and Markdown) |
| `external_windows/`, `verification/` | Archived and package-level verification records |
| `docs/` | Data/rights guidance, results map and source manifest provenance |
| `run_all.py`, `validate_standard_reader.py` | Execution and optional comparison entry points |
| `requirements*.txt`, `runtime.txt` | Recorded analytical and plotting environment |
| `CITATION.cff`, `CHANGELOG.md` | Citation and analysis-version history |
| `SHA256SUMS.txt` | Exact package-file hashes at preparation |

See the [results map](docs/RESULTS_MAP.md) to identify a specific result without relying on manuscript numbering. Evidence audits are preserved historical snapshots; they need not be updated for changes in typography.

## Scientific limits and transparency

These analyses are retrospective and illustrative. The Taschler Gaussian-resampling intervals depend on a working distribution incompatible with observed outcome moments; structural fit is not evidence of causal ordering. Nicol's observed-score results are subject to cross-sectional confounding, shared evaluation, scoring uncertainty and limitations of measurement comparability. Shared-factor sensitivity is hypothetical. The contextual literature collection is non-exhaustive and no pooled effect is claimed. Original study design and data limitations remain.

OpenAI ChatGPT was used extensively to assist in literature discovery, evidence extraction, analysis and code, interpretation, drafting and simulated critical review. The human author directed the project, acquired sources and datasets, sought external assessments, and executed external computational verification. Independent human claim-by-claim verification has not been comprehensively established. No formal journal peer review or original author endorsement is implied.

## Citation, versioning and rights

Use the citation information in `CITATION.cff` and cite the original studies listed in [data provenance](docs/DATA_AND_RIGHTS.md). Repository: https://github.com/ShannonLWalsh/contact-reappraisal-reproducibility. No repository DOI is asserted. Cite a versioned release or commit hash in the separate paper. If a separate archive DOI is assigned later, add it to the citation metadata. Do not attach the main manuscript to this repository. The supplement is maintained as a versioned snapshot, and the original analytical workflow remains 1.0.0, with a separate 1.1.0 diagnostic addendum. Cosmetic edits to the main paper alone do not require a repository update; substantive supplement revisions do. See [CHANGELOG](CHANGELOG.md) and [supplement packaging verification](verification/supplement_inclusion.md).

**Release status and outstanding requirements:** The author reports that the GitHub repository has been created. Author ethics determination, data-use and redistribution permissions, licence and privacy clearance remain unconfirmed. Repository visibility does not establish these requirements; the author must review and resolve them before further public dissemination. No confirmation of live repository visibility or rights status is asserted. No open-source or data licence has been granted. Review [data and rights](docs/DATA_AND_RIGHTS.md) and choose an appropriate licence only if rights permit. Source publications and participant data are deliberately excluded.
