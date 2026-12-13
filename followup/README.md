# Post-review correction and diagnostic addendum (13 December 2026)

An external critic proposed listwise deletion as the explanation for the 11 Study 1 correlation discrepancies. Recomputed against the checksum-verified original SPSS archive, all 28 printed correlations reproduce to rounding tolerance when all eight variables are complete (N=94; one missing-age record removed). Pairwise deletion matches 17/28. Maximum absolute discrepancies are .029204 and .004914, respectively. This is strong evidence for listwise deletion, not proof of the unavailable original syntax. The earlier reproduction ledger and claim audits remain historical snapshots; the earlier interpretation of unresolved correlation reporting discrepancies is superseded. Other descriptive/scoring issues remain.

The 95-record focal regression is retained. The complete-case quantity, quality and quality-minus-quantity estimates are .0352, .1939 and .1587; all-95 values are .0342, .1954 and .1612. Other selected additive specifications now have covariance-based HC3 direct contrast intervals; 32 previously reported slope/interval combinations match. Civilian intervals exclude zero in the displayed specifications, but are nominal, retrospective, and mutually dependent. This is not a formal specification curve. The military time exclusion leaves the sample unchanged. The 10% alternative shared-factor scenarios show the dependence of the contrast on chosen loadings; none estimates actual bias. Coarse quality bins and item-rest figures report aggregate descriptions only.

## Run separately from the original pipeline

```sh
python followup/checks.py /path/to/z9juc-osfstorage-archive.zip
python followup/equal_width_bins.py /path/to/z9juc-osfstorage-archive.zip
python followup/make_figures.py
python followup/make_figures.py --checks-dir followup/generated --output-dir followup/generated_figures
```

Install the existing pinned analysis and plotting dependencies first. The first command checks the three original input member checksums and writes six aggregate TSV files in `followup/generated/`. Compare them with `followup/expected/` (minor floating-point variation across platforms is possible). The original 42-table workflow and historical comparison records remain unchanged and retain their original tolerances. The figures command reads the new frozen aggregate results and the original frozen output tables; the final command uses freshly regenerated diagnostic tables plus the unchanged original frozen values. The previous `figures/make_figures.py` still redraws the two historical v1.0 figures. Figure S1 now compares alternative loading scenarios; Figure 1 uses a single structural schematic. Figure S2 omits one duplicate row from the plot only, Figure S3 uses equal-width bins, and Figure S4 uses discrete markers. See `output_inventory.tsv` for the archived table row counts and the supplement's Table S8 for analytical families and multiplicity treatment.

## Source observations and presentation

- Taschler & West (2017), p. 476, describes seven quality items but lists eight descriptors. The administered set is unknown; the summary-statistic reconstructions are unaffected.
- Nicol & Mayrand Nicol (2024): original-style male anxiety indirect estimates .030627 and .030674, with nominal intervals [.002859, .071609] and [−.000892, .066207] respectively. Different significance classifications do not establish different mechanisms; raw units differ, so similarity does not establish equivalence.
- The new Case A figure is a schematic of inferred observed-score models, not the original latent model or identified causal ordering; Case B overlays both uncertainty procedures. Full methodological limitations remain.

The critic's reported computations have not been independently inspected; these checks were performed on the archived inputs and our own code. No new participant data, source publications or main manuscript are distributed. Ethics, data-use/redistribution permissions, privacy clearance and licensing remain unconfirmed; repository visibility is not evidence that these requirements have been settled.

### Version 1.1.1 display refinement

Run `python followup/equal_width_bins.py PATH_TO_ORIGINAL_OSF_ZIP` after the six-table check, before generating figures with `--checks-dir followup/generated`. It verifies input checksums and writes `quality_bins_equal_width.tsv` (36 rows); previous coarse bins remain available. No models or inferential results are changed. All six current graphics can be generated with `python followup/make_figures.py` from frozen aggregate tables.
