# Repository packaging and fresh-directory test

Prepared for initial analysis release 1.0.0. Executed the assembled repository in a fresh temporary directory with the original externally supplied OSF ZIP and the existing Python environment (not a fresh OS or dependency installation).

| Check | Result |
|---|---|
| Source package manifests | 62/62 replication entries and 12/12 evidence entries matched before repackaging |
| Analysis scripts, runner, validator and frozen outputs | 51/51 byte-identical to Phase 12 companion |
| Historical contextual evidence TSVs | 11/11 byte-identical to Phase 12 companion |
| Source archive | ZIP SHA-256 matched recorded value; three SAV member hashes passed runner gate |
| Execution | All 5 modules completed, exit status 0 |
| Strict output comparisons | 42/42 matched with unchanged original tolerances; `repository_run_comparison.tsv` |
| Additional distribution summary | Generated, not included in the 42 frozen comparisons |
| Figure input reference files | Both byte-identical to prior typeset edition |
| Figure reference-mode redraw | Both PNG images pixel-identical to archived figure PNGs |
| Figure regenerated-mode redraw | Both PNG images pixel-identical to reference-mode redraw |
| Generated figures | PNG, PDF and SVG for both figures successfully written |
| Git ignore rules | Tested with Git in temporary checkout; generated outputs ignored, frozen reference outputs retained |
| Raw archive copying | No source archive copied into run directory |
| Standard-reader validation | Historical Windows result 304/304 preserved; not rerun here because pyreadstat is unavailable |

No change to the original analytical scripts or tolerance. Only the figure script input/output routing was adapted; the plotting instructions are unchanged. The pixel test was performed in the same software/font environment; exact binary image equality is not promised on other systems. Full Windows fit.tsv was not supplied, so the exact historical gradient discrepancy row remains unidentified. This is a package test, not independent source transcription, questionnaire validation, or ethics/rights clearance.

## Environment

- Python: 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
- Platform: Linux x86_64
- numpy: 2.3.5
- pandas: 2.2.3
- scipy: 1.17.0
- statsmodels: 0.14.6
- matplotlib: 3.10.8
