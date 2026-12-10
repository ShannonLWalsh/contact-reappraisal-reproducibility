# Results map (independent of paper pagination)

All paths are relative to the repository root. Read the frozen aggregate values in `expected/`, or inspect regenerated equivalents in their module folders after running `run_all.py`. Table numbering in the associated manuscript can change without altering these outputs.

| Scientific result or diagnostic | Reference directory and files |
|---|---|
| Taschler observed-score correlation matrices, standard deviations and covariances | `expected/contact_taschler/`: `correlations_study1.tsv`, `correlations_study2.tsv`, `descriptives.tsv`, `covariance_study1.tsv`, `covariance_study2.tsv` |
| Gaussian fit discrepancy under alternative structural restrictions | `expected/contact_taschler/`: `model_fit.tsv`, `nested_comparisons.tsv`, `residual_covariance.tsv`, `conditional_independence_checks.tsv`, `equivalence.tsv` |
| Path estimates, specific and total indirect associations | `expected/contact_taschler/`: `paths.tsv`, `indirect_effects.tsv`, `retention_contrasts.tsv` |
| Bivariate and joint associations, direct comparisons, printed path arithmetic | `expected/contact_taschler/`: `bivariate.tsv`, `joint_regressions.tsv`, `contrasts.tsv`, `published_path_arithmetic.tsv` |
| Rounding, product interaction and attrition/skewness diagnostics | `expected/contact_taschler/`: `rounding_sensitivity.tsv`, `product_term_exploratory.tsv`; `expected/contact_revision/`: `tw_centered_product.tsv`, `tw_distribution_attrition.tsv` |
| Nicol archive sample and published-result comparisons | `expected/contact_nicol/`: `sample_audit.tsv`, `reproduction_ledger.tsv` |
| Nicol joint regressions, contrasts, mediation and group differences | `expected/contact_nicol/`: `joint_regressions.tsv`, `contrasts.tsv`, `mediation.tsv`, `gender_interactions.tsv`, `sensitivity.tsv` |
| Psychometric checks, alternative scores and one-factor diagnostic fits | `expected/contact_nicol_psychometrics/`: `items.tsv`, `scale_summary.tsv`, `fit.tsv`, `loadings.tsv`, `invariance.tsv`, `regression_sensitivity.tsv`, `parallel_analysis.tsv`, `raw_range_audit.tsv`, `reverse_checks.tsv` |
| Demographic/response-time and reliability sensitivities | `expected/contact_revision/`: `nicol_added_regressions.tsv`, `nicol_attenuation.tsv` |
| Restandardised bootstrap and hypothetical shared-factor model | `expected/contact_phase9/`: `bootstrap_standardised.tsv`, `hypothetical_shared_factor.tsv` |
| Coefficient/contrast and shared-factor sensitivity graphics | `figures/make_figures.py`; `figures/reference/` (PNG/PDF/SVG), using the two preceding TSVs |
| Contextual evidence, source and extraction provenance | `evidence/verification/`: `report_inventory.tsv`, `study_appraisal.tsv`, `estimate_ledger.tsv`, `causal_table_recheck.tsv`, `bhatnagar_extract.tsv`, `family_checks_updated.tsv`; `evidence/` audit files |

The revision module also emits `contact_revision/nicol_distribution.tsv` at runtime; it has no frozen counterpart among the original 42 comparisons, so it is not counted as a matched reference table. Module `environment.json` files record local execution metadata and are not reference comparisons. Figure generation uses the same data but binary graphics may differ across fonts, versions or PDF metadata. See `external_verification.md` for the cross-platform diagnostic difference.
