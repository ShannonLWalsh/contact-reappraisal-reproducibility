# Supplementary methods, results and evidence context

*Companion to Contact with women, sexism and gender attitudes: Two quantitative reappraisals and methodological implications*

*Version 1.1 • 13 December 2026 • Not peer reviewed*

**Shannon L. Walsh** | Independent researcher | ORCID: [0009-0009-7755-0223](https://orcid.org/0009-0009-7755-0223)

This companion preserves the detailed v0.2 analyses and contextual findings moved out of the main text, with post-review corrections and additional diagnostics identified in version 1.1. Historical numerical outputs remain archived. All analyses are retrospective; this is not a completed systematic-review supplement.

## S1. Case A: full methods and diagnostics

## Case study A: Summary-statistic reappraisal

Taschler and West (2017) surveyed 170 men and 280 women. The contact index was the product of mean quantity (1–5) and signed quality (−3 to +3) ratings. HS, BS and RMA were modelled as latent variables using item parcels, and each sexual violence-related outcome had two indicators. We transcribed the printed eight-variable correlation matrices and standard deviations (Taschler & West, 2017, Tables 1–2, pp. 477, 479). The original participant data, indicator covariance matrices, parcel allocations and AMOS files were unavailable. Our models therefore use observed scale scores and are not exact latent-model reproductions. The contact-quality description on p. 476 of Taschler and West (2017) says seven items but lists eight descriptors. The administered set and actual scoring require clarification; this does not change reconstructions from the printed matrices.

Let $C$ denote the product index, $H$ and $B$ the two sexism scores, $R$ rape myth acceptance, and $Y$ the sample-specific outcome. The initial inferred model regresses $H$ and $B$ on $C$, $R$ on $C$, $H$ and $B$, and $Y$ on $H$, $B$ and $R$. It imposes zero H–B residual covariance and no direct C–Y path. The specification is an inference from the published description, reported paths and degrees of freedom; it is not established by those details alone. We compared it with a model freeing the H–B covariance, models adding a direct C–Y path, a reduced model omitting B, a reverse-order reduced model, and a distinct same-degrees-of-freedom alternative. The model freeing the residual covariance and adding a direct path is saturated at the observed-score level.

Recursive equations were fitted algebraically from the correlations. Gaussian likelihood discrepancies were scaled by $N-1$. We generated 20,000 Wishart covariance draws per sample under a plug-in multivariate normal model, recomputed correlations and derived nominal percentile intervals. These are conditional model-based sampling approximations, not participant bootstraps or robust intervals; the product index is itself a deterministic nonlinear function of two other variables, making a joint Gaussian approximation particularly questionable. We also examined 10,000 independent within-rounding-cell perturbations retained when positive definite. Those ranges are sampled sensitivity results, not guaranteed extrema or probability intervals. Joint quantity–quality regressions, dependent coefficient contrasts and age-adjusted variants were calculated. Exploratory product-term regressions included both constituents and used homoskedastic OLS inference, with Holm correction across eight outcomes/sample tests for each age specification. The analysis plan and earlier discoveries were known before these calculations; no result is labelled prospectively confirmatory. Following critical feedback, we added an algebraically centred product parameterisation, path-specific reporting, a skewness lower-bound diagnostic and illustrative attrition power calculations. These additions are retrospective sensitivity analyses.

For a variable $Y$ bounded below by $L$, the Cauchy–Schwarz inequality gives

$$
\mathrm{E}((Y-L)^3)\,\mathrm{E}(Y-L)\geq(\mathrm{E}((Y-L)^2))^2
$$

Hence, writing $\gamma_1$ for skewness, $\mu$ for the mean and $\sigma$ for the moment standard deviation,

$$
\gamma_1\geq\frac{\sigma}{\mu-L}-\frac{\mu-L}{\sigma}
$$

when $\mu>L$ and $\sigma>0$. We use the reported sample SD multiplied by $\sqrt{(N-1)/N}$ to approximate the empirical moment SD. Dropout power is computed for a hypothetical equal-variance, two-sided independent-samples t test at $\alpha=.05$ and $d=.50$; it is not a missingness model.

## Case study A: Reappraising contact, sexism and sexual violence-related outcomes

The contact index correlates .91 and .92 with its quality constituent in the male and female samples. Correlations with HS (−.30 and −.21) and RMA (−.37 and −.18) were larger in magnitude than those with BS (−.05 and −.06) or the distal outcome (−.13 and −.09). A dependent-correlation comparison supported differences in the contact–HS versus contact–BS associations in both samples at the nominal level: −.250 [−.382, −.114] and −.150 [−.248, −.050]. This corroborates an important substantive distinction in the original article. It does not show that BS is impervious to an intervention. The contact measure specifically asks about counter-stereotypical women, but no comparator measures contact with more stereotypically situated women. The original authors explicitly acknowledge this limitation (pp. 481–482). Counter-stereotypicality, status and generalisation beyond particular individuals are not separately tested; subtyping remains possible.

The original latent models including both sexism dimensions fitted poorly ($\chi^2(47)=147.26$ and 213.34). The authors removed BS; the revised latent chi-square values were 43.24 and 25.21, each with 23 degrees of freedom. In the reconstructed observed-score analogue, freeing the H–B residual covariance accounted for almost all of the initial misfit (Table S1). The residual correlations were .583 and .633. This result was stable to printed-correlation rounding. However, the alternative same-df model that frees this covariance and omits C→R shows that degrees of freedom do not uniquely establish the initial latent specification. The omission is a strongly motivated diagnostic hypothesis, not a proven original AMOS error. A second plausible contributor to latent-model misfit is measurement specification. The article parcels HS, BS and RMA into three indicators each under a unidimensionality rationale (p. 477); BS has established paternalism, complementary gender differentiation and heterosexual intimacy components (Glick & Fiske, 1996). Item-to-parcel assignments are unavailable. HS and RMA correlate .59 and .57 (approximately 35% and 32% shared observed variance), motivating discriminant-validity checks but not proving redundancy. The observed-score reconstruction cannot diagnose item-level cross-loadings, multidimensionality or residual measurement dependence.

**Table S1.** *Observed-score structural fit in the two Taschler and West samples.*

| Model | df | Men χ² | Women χ² |
|---|---:|---:|---:|
| Inferred zero residual covariance, no direct path | 2 | 70.306 | 143.970 |
| Free H–B residual covariance | 1 | .253 | 1.352 |
| Free covariance and direct C–Y path | 0 | 0 | 0 |
| Same-df alternative | 2 | 13.310 | 3.295 |
| Reduced (BS omitted) | 1 | .017 | 1.267 |
| Reverse-order reduced | 1 | .017 | 1.267 |

*Note.* H = hostile sexism; B or BS = benevolent sexism; C = contact index; Y = sample-specific outcome; df = degrees of freedom. Model chi-square statistics describe observed-score analogues. Zero indicates saturation, not evidence for the causal model. Fit of the forward and reverse-order reduced models is equal to numerical precision; the implied covariance matrices coincide. Complete specifications and numerical results are provided in the companion analysis tables.

Freeing the covariance does not alter path point estimates in this recursive observed-score specification because the two sexism equations have the same predictor. Deleting BS does alter them. In men, the HS→RMA coefficient changes from .434 to .526; the estimated full-minus-reduced difference is −.092 [−.185, −.003] under model-based resampling. The HS→Y coefficient changes from .196 to .113. The negative adjusted BS relationship with men's hypothetical outcome should not be interpreted as evidence that BS protects against sexual violence. It describes a conditional association among correlated constructs.

The full observed-score model allowing the residual covariance and a direct contact–outcome path yields the following decomposition (Table S2). The male indirect association has a nominal interval excluding zero under the chosen Gaussian assumptions despite imprecision in the total association, whereas the female indirect association is not clearly distinguished from zero. The former finding qualifies a criticism based solely on the non-significant bivariate association: indirect associations can occur in the presence of a weak or countervailing total association. The model-based intervals cannot be used to assign uncertainty to the original latent estimates. Neither fit nor indirect-association significance identifies a causal mediation process in contemporaneous data.

**Table S2.** *Standardised observed-score associations in the full model.*

| Sample | Total [95% interval] | Direct [95% interval] | Indirect [95% interval] |
|---|---|---|---|
| Men (170) | −.130 [−.275, .023] | .039 [−.113, .198] | −.169 [−.260, −.091] |
| Women (280) | −.090 [−.205, .028] | −.069 [−.183, .049] | −.021 [−.067, .023] |

*Note.* Y = sample-specific hypothetical sexual violence-related outcome. Parametric covariance-resampling intervals, nominal and conditional on model assumptions. Indirect is the sum across all specific paths, not a causal natural indirect effect. The two Y variables are not equivalent measures.



Table S3 decomposes the net indirect associations into their specific paths.

**Table S3.** *Specific indirect associations in the full observed-score model.*

| Path | Men β [95% interval] | Women β [95% interval] |
|---|---|---|
| C → HS → RMA → Y | −0.041 [−0.082, −0.013] | −0.035 [−0.064, −0.013] |
| C → HS → Y | −0.062 [−0.137, −0.002] | 0.041 [0.006, 0.089] |
| C → BS → RMA → Y | −0.002 [−0.013, 0.006] | −0.002 [−0.008, 0.002] |
| C → BS → Y | 0.009 [−0.020, 0.045] | −0.002 [−0.018, 0.010] |
| C → RMA → Y | −0.073 [−0.139, −0.023] | −0.024 [−0.061, 0.010] |
| Net indirect | −0.169 [−0.260, −0.091] | −0.021 [−0.067, 0.023] |

*Note.* C = contact index; HS = hostile sexism; BS = benevolent sexism; RMA = rape myth acceptance; Y = sample-specific hypothetical sexual violence-related outcome; β = standardised coefficient. Model-based covariance-resampling intervals are nominal and unadjusted across paths. Y differs by sample.

The female HS-to-outcome path changes from a zero-order $r=.03$ to an adjusted $\beta=-.196$. Consequently the HS-only indirect path is positive (+.041), while the HS–RMA serial path is negative (−.035). The small net association therefore reflects partly offsetting pathways as well as imprecision. In men, the serial HS–RMA path (−.041) represents only about 24% of the net indirect estimate (−.169); the larger negative components bypass one mediator. This ratio is descriptive arithmetic, not a causal proportion mediated.

The published outcome moments imply lower skewness bounds of approximately 1.00 (men, floor 1, $M=1.63$, $\mathrm{SD}=1.021$) and 1.45 (women, floor 0, $M=4.35$, $\mathrm{SD}=8.55$). Exact skewness is unknown, but the normality assumption for the joint observed scores is untenable at the printed moments. The original article reports AMOS without unambiguously identifying the estimator. Normal-theory inference in our reconstruction is demonstrably conditional and cannot substitute for distribution-robust raw-data analyses.

Attrition was 25/195 (12.8%) and 12/292 (4.1%); participants who withdrew had completed the sexual-outcome items but not contact items. The paper reports non-significant comparisons on available variables, with t and p ranges printed in reversed order (pp. 475–478). Power for $d=.50$ is approximately .64 and .39, respectively, and contact itself is unobserved among dropouts. The reported results cannot establish ignorable missingness or the cause of dropout.

The published male reduced-model text reports an RMA→Y coefficient of .22, but Figure 1 in Taschler and West (2017) prints .62. Using the three printed indirect paths gives −.031876 with the text coefficient and −.070196 with the figure coefficient. Rounding sensitivity of those paths supports the text value as consistent with the reported total indirect association (−.03). The female path arithmetic is compatible with its reported total (−.18) at printed precision. These checks indicate a likely male figure reporting discrepancy, not evidence of estimation misconduct.

Separating quantity and quality clarifies the exposure. Standardised quality coefficients for HS and RMA were consistently negative and larger in magnitude than quantity coefficients. Direct contrasts (quality minus quantity) were −.134 [−.378, .117] and −.224 [−.468, .024] for men's HS and RMA, and −.226 [−.428, −.015] and −.258 [−.460, −.048] for women's. Only the two women's contrasts exclude zero at the nominal level; a universal quality advantage is not established. Including the product alongside both main effects yields exploratory evidence for an additional male hypothetical-proclivity association (unstandardised $B=-.2003$, nominal $p=.0057$, Holm $p=.0456$; incremental $R^2=.0446$). Algebraic mean centering changes the standardised product coefficient from −.681 to −.213 and its VIF from 10.39 to 1.01, but leaves the unstandardised interaction, fitted values, p value and $R^2$ unchanged. The quality slope changes from $\beta=+.442$ (at quantity zero, outside its scale) to −.138 (at mean quantity). The uncentred sign does not diagnose a spurious interaction. With age adjustment the uncentred product has $\beta=-.640$ and Holm $p=.0670$. Rounding sensitivity, homoskedastic inference, multiplicity and unavailable influence diagnostics make this a hypothesis for future analysis, not a demonstrated causal synergy.

**Interpretive update:** the full covariance model is saturated and the net indirect is the difference of the total correlation and the conditional coefficient. Specific paths are ordering-dependent. The Gaussian intervals above have demonstrably unmet observed-score normality assumptions. No raw-data robustness or exact latent-model recovery is established. If the female measures were averaged as described, the floor would be .5 rather than zero; the zero floor used in the bound is conservative. The original latent specification, measurement model and scoring remain unresolved.

## S2. Case B: full earlier results and measurement sensitivity

## Case study B: Participant-level reproducibility and sensitivity

The three Nicol and Mayrand Nicol (2024) datasets were obtained from the authors' OSF repository (osf.io/z9juc). Data were read using a purpose-built SPSS system-file decoder for the archived files. We checked the file dimensions, variable dictionaries, stored scores, filters and correspondence with reported statistics. The original SPSS/PROCESS syntax remains unavailable. The human author subsequently validated the specialised reader against pyreadstat in Windows. In the original computing environment, all five modules were rerun with 42/42 aggregate tables matching documented numerical tolerances. The author independently executed the standard-reader validation on Windows. The supplied comparison record confirms that all 304 tests passed (303 numeric-field comparisons plus the Study 2 filter count). In a separate Windows run, all five analytical modules completed; the uploaded table-comparison record shows 41/42 strict matches. The only discrepant field was gradient_max in contact_nicol_psychometrics/fit.tsv; all compared substantive numerical outputs and convergence/boundary indicators matched within the original tolerances. The supplied psychometric log lists no convergence/boundary exceptions. The five largest Windows gradients reported by the author match their reference counterparts within the original tolerance; the largest reported value was 0.000222064751 (reference 0.000222523255). The full Windows fit.tsv was not supplied, so the exact discrepant row has not been located. No tolerance was changed. The archived comparison files and selected console/log summaries establish computational repeatability and agreement between data readers, not independent validation of questionnaire scoring, model assumptions or all source transcriptions. Reproduction was assessed by agreement to reported precision (absolute difference below approximately .005 for two-decimal results). Published one-tailed correlations and separate parallel mediation models were compared with reproduced point estimates and new two-sided inference. The latter models were fitted via OLS equations and 5,000 case-resampling percentile bootstrap draws; exact PROCESS intervals cannot be expected without the original settings and seed. Scale units were reconstructed to match the published figures, while the alternative models use within-sample standardised variables.

For the joint models, we regressed the attitude score on quantity and quality simultaneously, with HC3 robust standard errors, and applied Holm correction across the six primary unadjusted-for-age coefficients. Age-adjusted models and case-bootstrap contrasts between quantity and quality slopes were secondary analyses. Civilian gender differences were evaluated with interactions in pooled, within-group standardised regressions; these are tests of observed-score slopes, not latent equivalence. Parallel mediation models with both contact predictors were used as sensitivity analyses, not as uniquely correct causal models.

Item-level diagnostics included corrected item–rest correlations, Cronbach's alpha, exploratory parallel analysis and normal-theory covariance-based one-factor models. The female attitude item WM11 was examined under archived scoring, harmonised reverse coding and omission. The intended wording was not available, so harmonisation is a sensitivity specification rather than a confirmed correction. Configural and metric models across civilian groups allowed group-specific variances and residuals; equal unstandardised loadings were tested at the metric step. Means were not modelled. The attitude instrument has three theoretical factors and item-to-factor mapping was unavailable; the one-factor models diagnose total-score homogeneity, not the validity of the original multidimensional instrument. No ordinal or scalar invariance analysis was conducted. Additional exploratory sensitivities use within-analysis-sample standardisation, complete-case adjustment for age, work years, categorical education and first language, and exclusion of responses completed in under four minutes. Unadjusted regressions on the same complete cases distinguish sample restriction from adjustment. We also computed alpha-based disattenuation by dividing each off-diagonal correlation by the square root of the product of the relevant alphas, setting the diagonal to one, and fitting the two-predictor regression to the corrected matrix. This is a classical independent-measurement-error sensitivity calculation, not a latent model or correction for common-method variance. No intervals are claimed for the disattenuated contrasts.

## Case study B: Reappraising contact with women leaders and military attitudes

The archived files contained 95, 380 and 374 records. The stored filter in Study 2 selects exactly 367 records, reproducing the reported analytical sample; the sample-size discrepancy is resolved. Study 2 reproduced 20/20 printed civilian path/indirect point estimates to reported precision, and Study 3 reproduced 17/20. Descriptive and correlation checks were generally close in the civilian studies; 11 of 28 Study 1 correlations differed beyond rounding under the original pairwise procedure (maximum .029204). A post-review check using listwise deletion over the eight variables excludes one record with missing age (N = 94): all 28 correlations match within .005 (maximum .004914). The published correlation matrix is thus consistent with listwise deletion, not an unexplained reporting discrepancy; the exact original syntax remains unknown. Using the same 94 records without age adjustment produces quantity .0352, quality .1939 and contrast .1587, close to the 95-record values .0342, .1954 and .1612. Other descriptive discrepancies are not thereby resolved. The male civilian empathy mean/SD in the archive were 4.951/.883 versus the printed 3.15/.50; the archived score nevertheless reproduced the relevant path estimate. The original syntax is needed to resolve smaller discrepancies.

The archived contact quantity score divides a five-item sum by six. Rescaling to the five-item mean largely reproduces printed descriptives, while male quantity mediation appears to use the archived divisor. Female mediation uses summed-score units rather than male mean-score units. The constant rescaling does not alter correlations or standardised regressions, but raw coefficients should not be compared across samples without harmonising scale units.

Table S4 reports the joint quantity–quality regressions using HC3 intervals.

**Table S4.** *Joint quantity–quality standardised regressions predicting favourable military attitudes.*

| Sample | N | Quantity β [95% CI] | Quality β [95% CI] |
|---|---:|---|---|
| Military men | 95 | .034 [−.144, .212] | .195 [−.005, .395] |
| Civilian men | 367 | .094 [−.017, .205] | .319 [.217, .421] |
| Civilian women | 374 | −.006 [−.112, .101] | .241 [.099, .383] |

*Note.* β = standardised regression coefficient; CI = confidence interval; HC3 = heteroskedasticity-consistent standard errors (type 3). HC3 normal-based confidence intervals; no age covariate. Higher scores indicate more favourable attitudes. Only the civilian quality coefficients remain detectable after Holm correction across six coefficients.

The earlier 5,000-resample, restandardised bootstrap quality-minus-quantity slope contrasts were .161 [−.062, .400], .225 [.055, .392], and .247 [.052, .441], respectively. The latter two nominal intervals support differences in conditional associations within the civilian samples; they do not establish differential causal effects. Age adjustment did not materially change the pattern. Additional demographic adjustment and response-time exclusion likewise preserve the civilian quality associations (Table S5). Civilian gender interaction estimates were −.099 [−.253, .055] for quantity and −.077 [−.252, .097] for quality. Neither clearly differs from zero, but wide intervals and measurement concerns preclude equivalence claims.


**Table S5.** *Additional civilian joint regression sensitivities.*

| Sample and specification | N | Quantity β [95% CI] | Quality β [95% CI] |
|---|---:|---|---|
| Men, complete cases, no covariates | 361 | 0.083 [−0.029, 0.195] | 0.322 [0.219, 0.425] |
| Men, demographic adjustment | 361 | 0.093 [−0.022, 0.209] | 0.330 [0.225, 0.435] |
| Men, exclude under 4 min | 352 | 0.109 [−0.007, 0.225] | 0.300 [0.195, 0.404] |
| Women, complete cases, no covariates | 359 | −0.007 [−0.117, 0.102] | 0.238 [0.092, 0.383] |
| Women, demographic adjustment | 359 | −0.023 [−0.136, 0.090] | 0.234 [0.084, 0.383] |
| Women, exclude under 4 min | 358 | 0.008 [−0.097, 0.114] | 0.243 [0.096, 0.389] |

*Note.* β = standardised regression coefficient; CI = confidence interval; HC3 = heteroskedasticity-consistent standard errors (type 3). Exploratory HC3 intervals, within-analysis-sample standardisation. The four-minute threshold is not a validated exclusion rule. Demographic models adjust for age, work years, education and first language.

The alpha-disattenuated quality-minus-quantity contrast increases from .225 to .267 in civilian men, and from .247 to .322 in civilian women under archived scoring (.291 with harmonised WM11 scoring). Thus lower internal consistency of quantity does not explain the contrast under this specific classical-error model; it does not rule out differential measurement error, shared evaluative variance or the questionable use of alpha for a heterogeneous quantity composite. No confidence intervals are attached to the corrected estimates. Quality is negatively skewed (bias-corrected skewness −.831, −.662 and −.952); 17.9%, 14.4% and 17.1% score at least 6.5/7, while only 3.2%, 3.5% and 5.9% reach the exact maximum. Upper-end concentration need not inflate correlations and may restrict their range; these proportions do not establish a severe ceiling effect (Figure S3). The civilian samples include 15 and 16 responses completed in under four minutes, with minima of 2.05 and 2.92 minutes; excluding them does not resolve the shared-method problem or demonstrate those responses were invalid.

Table S6 summarises the original hypotheses and the corresponding evidence.

**Table S6.** *Original hypotheses and corresponding evidence.*

| Hypothesis | Exposure and sample | Assessment |
|---|---|---|
| H1 | Military quantity; anxiety, perspective-taking, empathy | No clear quantity–attitude association; indirect effects untested |
| H2 | Military quality; same mediators | Original one-sided correlation supported; two-sided joint interval includes zero; indirect effects untested |
| H3 | Civilian male quantity; same mediators | Partial support; anxiety indirect interval excludes zero only in separate model |
| H4 | Civilian male quality; same mediators | Partial support; perspective-taking supported; anxiety borderline |
| H5 | Civilian female quality; perspective-taking and empathy | Quality association supported; specified indirect associations uncertain |

*Note.* H1–H5 = original hypotheses of Nicol and Mayrand Nicol (2024); the military joint interval uses HC3 standard errors. The military mediation analyses were not fitted because of sample size. Twelve specific indirect tests were conducted across civilian models; the intervals are nominal, and rounded lower limits of .00 do not establish whether the unrounded limit is positive. H5 did not predict an anxiety pathway. Explanations involving hierarchy and categorisation in the Discussion are plausible hypotheses, not tested mechanisms.

In original-style mediation models, the male quantity–anxiety and quality–perspective-taking indirect associations were reproduced with nominal bootstrap intervals excluding zero. The separate male anxiety indirect estimates are .030627 [.002859, .071609] for quantity and .030674 [−.000892, .066207] for quality. Their near-identical raw point estimates have different nominal significance classifications. Because exposure units differ, neither equality nor a mechanism difference follows from this comparison. When both contact predictors are included, none of the quantity indirect intervals excludes zero. The male quality–perspective-taking association remains detectable (standardised indirect .053 [.009, .116]); none of the six female joint indirect intervals excludes zero. The original suggestion of distinct quantity and quality mechanisms is therefore specification-sensitive. This comparison does not imply the joint model estimates the total effect of increasing quantity, since quantity may affect quality.

The attitude item WM11 has a corrected item–rest correlation of .544 and .592 in the male datasets, but −.628 in the archived female scoring. Harmonising the female item direction increases alpha from .741 to .878 (omission yields .866), and increases the quality slope from .241 to .264 [.127, .401] (omission .257 [.117, .397]). The quality finding survives the potential scoring correction. The actual questionnaire wording remains essential before treating the harmonised coding as definitive.

The one-factor attitude measurement model across civilian groups had CFI=.803 and RMSEA=.157. The metric constraint test produced $\Delta\chi^2=398.78$ (10 df) under archived scoring and 31.85 (10 df) after harmonising the item. The improvement is expected in part from aligning the direction of loadings; it is not independent proof of miskeying. Absolute fit remains poor and metric equivalence was not established. Contact quantity is potentially a composite of different exposure opportunities, not necessarily a reflective factor. Poor single-factor fit must not be used to dismiss that composite or the multidimensional attitude instrument. Anxiety ratings also contain values of 11 despite a reported 1–10 scale; observed reverse-coded pairs sum to 12, compatible with an 11-point instrument. Without the questionnaire, truncation or arbitrary rescaling is unjustified. Anxiety instructions differ across genders. The observed-score group comparisons consequently have limited latent interpretation. The contact instrument targets women in positions of authority or occupational seniority, whereas the outcome concerns women in the military, a deliberate generalisation question rather than a direct measure of military contact among the 741 civilian participants. Cadets were recruited via internal RMC email; hierarchy and perceived expectations may influence response selection or socially desirable responding. The ethics statement reports adult participants, written study information and affirmative electronic consent, without signed consent to preserve anonymity. These facts do not establish coercion or deficient consent.

**Interpretive update:** Table S6's military joint interval statement refers to HC3, not the restandardised bootstrap. Differences in significance between separate and joint indirect models do not establish differences between indirect effects. See Supplementary Section S3 and Table 3 of the main text for the later 20,000-resample restandardised bootstrap and the main manuscript for updated interpretation.

## S3. Additional robustness diagnostics

For standardised regression on $Q$ and $V$ alone, the difference between slopes equals

$$
\beta_V-\beta_Q=\frac{r_{VY}-r_{QY}}{1-r_{QV}}
$$

Bootstrap resamples repeat the SD transformations; the identity holds in each valid replicate. The percentile intervals are nominal, conditional on independent case sampling. Civilian group differences use independent draws. The complete results are in the replication archive (expected/contact_phase9/bootstrap_standardised.tsv). The male civilian upper quality limit .41248646 rounds to .412 at three decimal places (earlier narrative used .413). This is a rounding correction, not a change to the result.

For a hypothetical shared factor $M$ independent of the unit-variance residual constructs $V_0$ and $Y_0$ and of quantity $Q$, let $m$ denote the assumed shared variance fraction. The model is

$$
V=\sqrt{1-m}\,V_0+\sqrt{m}\,M,\qquad Y=\sqrt{1-m}\,Y_0+\sqrt{m}\,M
$$

The adjusted residual correlations are

$$
r(Q,V_0)=\frac{r(Q,V)}{\sqrt{1-m}},\qquad r(Q,Y_0)=\frac{r(Q,Y)}{\sqrt{1-m}}
$$

$$
r(V_0,Y_0)=\frac{r(V,Y)-m}{1-m}
$$

We fit the same two-predictor regression using the adjusted positive-definite matrix. This deliberately restrictive model is not a fitted measurement model; other loadings and correlations change the conclusions. The civilian equality thresholds are .18019 and .17749; neither is an estimate of actual bias. At the same illustrative 10% fraction, assigning the factor instead to quantity and the outcome enlarges the civilian contrasts to .384 and .425; equal loadings on both exposures and the outcome preserve them at .225 and .247. All residual correlation matrices in these scenarios are positive definite. The chosen loadings are not estimated and no empirical plausibility threshold is implied. Complete sensitivity results are in the linked reproducibility repository. Figure S1 plots the calculated contrasts across the assumed shared-variance scenarios.

**Figure S1.** *Sensitivity of the quality-minus-quantity contrast to an assumed equal-loading shared factor.*

![Hypothetical shared-variance sensitivity scenarios](../figures/reference/figure_S1_shared_factor.png)

*Note.* Points are calculated scenarios from the frozen sensitivity table; connecting lines guide the eye. Open symbols on the zero line mark the calculated equality thresholds (14.67%, 18.02% and 17.75% for military men, civilian men and civilian women, respectively). The horizontal axis is assumed shared variance, not an estimate of actual method bias. No uncertainty intervals are implied. Source: reproducibility repository linked in the main manuscript.

### Additional post-review robustness and measurement checks

Figure S2 shows all 17 selected additive joint-regression specifications: archived, age-adjusted, response-time excluded, matched and adjusted demographic samples, WM11 omission/reversal where relevant, and the military listwise check. The new HC3 contrast intervals use the covariance of the two slopes (not their separate intervals); standardisation is within each analysis sample. All 32 previously reported slope-and-interval combinations reproduce. Civilian quality and direct contrasts exclude zero at the nominal level across the displayed specifications, but the military contrasts do not. This is not a formal specification curve, an exhaustive multiverse, or a familywise inference.

**Figure S2.** *Joint quality coefficients and direct contrasts across selected additive specifications.*

![Joint quality coefficients and direct contrasts across selected additive specifications.](../followup/figures/figure_S2_robustness.png)

*Note.* Points and nominal 95% HC3 intervals use within-analysis-sample standardisation; numbers in parentheses are sample sizes. Specifications share participants and are not independent replications. The military time exclusion leaves the sample unchanged. Reversing WM11 is a scoring sensitivity, not a verified correction.

Figure S3 displays the archived quality distributions in coarse score bins. The final category includes all scores from 6.5 through 7; exact maximum proportions are 3.2%, 3.5% and 5.9%, respectively.

**Figure S3.** *Quality-score distributions in the three samples.*

![Quality-score distributions in the three samples.](../followup/figures/figure_S3_quality_distribution.png)

*Note.* Bars show percentages of each sample in labelled categories of unequal width, not probability density. The final category is highlighted. Negative skew and upper-end concentration do not demonstrate a severe ceiling effect.

Figure S4 displays the corrected item–rest correlations for all archived attitude items. WM11 has a negative item–rest correlation only in the female archive; reversing its direction yields +.628. Item wording is still needed before treating harmonisation as definitive.

**Figure S4.** *Corrected attitude item–rest correlations under archived scoring.*

![Corrected attitude item–rest correlations under archived scoring.](../followup/figures/figure_S4_item_rest.png)

*Note.* Correlations between each scored item and the sum of the remaining ten; sample-specific scoring as archived. Lines merely connect item numbers, which are not a continuous scale. Shading highlights WM11.

## S4. Detailed contextual evidence

The following prior summaries and selected study table are retained, with the main-text scope and limitations taking precedence. Tables S1–S7 refer to this supplement; table numbers attached to named publications refer to those publications. No new independent extraction is implied.

## Assigned exposure and actual decisions

The Norwegian military experiments offer evidence of changes following assigned exposure rather than merely selected contact. In Finseraas et al. (2016, Table 8), the mixed-room exposure by female hypothetical leader interaction was .513 (SE .204; approximate 95% CI [.113, .913]); with baseline covariates and a smaller sample, it was .358 (SE .213; [−.059, .775]). The results are consistent with reduced discriminatory evaluations, but a detectable interaction does not itself establish that discrimination was eliminated. The outcome is a hypothetical evaluation, not an actual hiring decision. Allocation was constrained within platoon (two women per room where possible), with candidate gender and information independently varied in the vignette. Room-clustered SEs and platoon/session fixed effects respect important features of the design. Finseraas et al. (2016, Table 7) report balance diagnostics, but non-rejection is not proof of balance. The adjusted analysis drops 32 of 367 observations; it therefore changes both covariates and sample. The interaction in Finseraas et al. (2016, Table 8, columns 3–4) is conditional on the reference information condition; it must not be interpreted as the overall interaction in columns 1–2. The assertion of elimination would require an appropriately precise estimate or equivalence test of the treated candidate-gender contrast, not merely a non-significant remaining gap. The necessary covariance for that contrast is not available from the table alone.

Dahl et al. (2021, Tables IV, VI, and VII) report more favourable short-term attitudes following mixed-gender squad assignment. Adjusted probability differences were 13.33 percentage points for mixed-gender team performance, 8.21 for equal sharing of household work and 13.82 for acceptance of femininity. Three female-leadership outcomes did not show clear immediate effects. Two attitudes reassessed at six months yielded estimates of −1.20 [−12.53, 10.13] and −.53 [−13.66, 12.60] percentage points, respectively (normal intervals from printed clustered SEs). These results do not establish persistent change, but neither do they demonstrate absence of a lasting effect. An additional transcription of all adjusted outcomes in Dahl et al. (2021, Tables IV, VI, and VII) confirms that the occupation assignment effect is +2.21 percentage points [.78, 3.64], and the two wave-3-minus-wave-2 contrasts are −19.39 [−37.81, −.97] and −18.95 [−30.87, −7.03] percentage points, respectively. These latter contrasts give positive evidence of attenuation among respondents with paired observations, not merely a difference in significance across waves. Approximately one-third of baseline attitude outcomes were missing at boot camp end and about one-half at follow-up; the authors report tests of treatment-related and baseline-attitude-related attrition (Dahl et al., 2021, Appendix A4–A5), which are reassuring but do not identify missing outcomes. The three adjusted immediate attitude p values from normal approximations are .011, .044 and .006; Holm correction within just these three gives .022, .044 and .019. These illustrative corrections do not account for the broader outcome family or original finite-cluster inference. The two publications share the 2014 Second Battalion setting; partial participant overlap is probable but not verified, so they should not be counted as independent experimental replications.

Other professional exposure designs provide complementary evidence. Battaglini et al. (2023, Table 3) estimate an approximately 7.8 percentage-point increase in the probability of hiring a female clerk per standard deviation of exposure to female copanelists, conditional on their quasi-random assignment assumptions. The preferred model includes 996 judge-year observations for 174 male judges ($B=.7120$, judge-clustered $\mathrm{SE}=.2603$, per unit fraction). Hiring is actual behaviour, but it does not identify reduced prejudice as the mechanism: information, referral networks and recruitment practices are alternatives. The preferred specification also conditions on subsequent hiring volume, a potentially downstream variable; the target estimand warrants scrutiny. Importantly, the judge-fixed-effects specification without that control gives $B=.7628$ ($\mathrm{SE}=.2623$), compared with .7120 (.2603) with it; all five specifications in Battaglini et al. (2023, Table 3) are positive, with normal-approximation intervals excluding zero. The primary sample nevertheless conditions on having a published case and hiring at least one clerk the following year, so neither specification estimates an unconditional hiring effect if exposure affects entry into that sample. The authors report balance, past-hiring and matched-judge placebo tests, leave-one-out checks and within-court-year permutation inference. These strengthen the identification argument, although they cannot exclude all unmeasured scheduling or publication selection, and permutation validity depends on exchangeability under the actual panel-assignment process. We rechecked printed estimates and design descriptions, not raw panel data or the assignment algorithm. Beaman et al. (2009) find changes in selected leadership stereotypes after exposure to reserved female leadership, but a quota changes policy, governance and information as well as exposure. These studies support context-specific effects, not a general effect of contact on sexism.



Table S7 summarises selected studies and their principal inferential limitations.

**Table S7.** *Selected study characteristics and inferential limitations.*

| Report | Sample / unit | Exposure and design | Outcome | Main limitation |
|---|---|---|---|---|
| Finseraas et al. (2016) | 367 / 335 men | Assigned rooms + vignette | Candidate rating interaction | Clustered inference; adjusted sample changes |
| Dahl et al. (2021) | 522–538 immediate; 369–370 follow-up | Assigned squads | Specific attitudes; occupation | Missing follow-up; same military cohort possible |
| Battaglini et al. (2023) | 174 men; 996 judge-years | Quasi-random copanel exposure | Actual clerk hiring | Conditional sample; mechanism unmeasured |
| Taschler & West (2017) | 170 men; 280 women | Cross-sectional product index | HS, BS, RMA, hypothetical outcomes | Selection, measurement, model specification |
| Nicol & Mayrand Nicol (2024) | 95 / 367 / 374 | Cross-sectional quantity and quality | Military attitudes | Shared evaluative method; scoring |
| Ivarsson et al. (2005) | 1,320 officers recruited | Cross-sectional exposure dimensions | Military attitudes | Residual confounding |
| Baldner et al. (2022), study 1 | 197 employees | Cross-sectional contact | Manager attitudes | Single satisfaction item; selection |
| Kretschmer (2024) | 3,194 adolescents | Longitudinal network model | Gender-role attitudes | Network-model assumptions |
| Hammond et al. (2016) | Four studies; dyads and experiments | Perceived partner beliefs | Benevolent sexism | Perceptions vs actual contact; moderation uncertainty |
| Thomae (2010), study 9 | 209 baseline; 95 both waves | Two-wave romantic contact | HS and BS | Substantial missingness |
| Vázquez et al. (2021) | 384 men / 635 women, studies 1a/b | Rated contact; salience experiments | Warmth; collective action intentions | Measured contact; potential sample dependence |
| Wiley et al. (2021), study 2 | 240 baseline; 153 follow-up | Two-wave feminist contact | Solidarity; equality support | Incomplete mediation sequence |
| Cross, DeBlaere, and Muise (2026), Study 1 | 576 of 725 | Imagined disclosure | Proximal appraisal; sexism | Post-assignment exclusions; not actual contact |
| Perales et al. (2018) | 9,583 persons | Longitudinal parenthood proxy | Gender-role attitudes | Multiple life-course changes |
| Borrell-Porta et al. (2019) | 11,405 persons | Longitudinal co-residence proxy | Breadwinner attitudes | Fertility, co-residence and coding |

*Note.* HS = hostile sexism; BS = benevolent sexism; RMA = rape myth acceptance. Purposively selected anchor studies for the main comparisons, not all studies or independent cohorts. The companion study matrix provides all 62 assessed sample rows, outcome families, source locators, and domain-level appraisal notes.

## Occupational contact in the broader literature

Other research groups report a convergent descriptive distinction between quality and quantity. Ivarsson et al. (2005) report an adjusted quality association ($\beta=.127$) and number-of-contacts association (.070), but not frequency (−.022) or duration (.020) associations in their final military attitude model. In Baldner et al. (2022, Study 1, Table 2), contact quality predicted less negative attitudes towards women managers ($B=-.140$ [−.211, −.069]) in a joint model, while quantity was imprecise (.046 [−.017, .109]). The quality-by-need-for-cognitive-closure interaction was −.103 [−.199, −.006] versus .016 [−.071, .104] for quantity. The coefficients have different units, and a difference between nominal significance levels is not a direct coefficient comparison. Quality was measured with a satisfaction item, particularly vulnerable to evaluative overlap. Duehr and Bono (2006) similarly find associations of satisfaction with female supervisors and managerial trait evaluations, but randomised the rating target rather than supervisor exposure. These observations support repeated conditional associations with contact evaluations, not a common causal effect size.

## Friendship, relationship experience and social influence

Selection and social influence are empirically distinct. Kalmijn (2002) links men's more egalitarian attitudes to other-gender friendship composition, whereas Lenton and Webber (2006) find no clear independent relation between HS/BS towards women and other-gender friendship proportions. A panel sampling frame alone does not establish temporal order. Kretschmer (2024) models friendship and attitude coevolution in 3,194 German adolescents; estimated influence on gender-role attitudes differs between boys (.71) and girls (.07), with a reported detectable contrast (.64). The stochastic actor-oriented model improves consideration of selection but requires assumptions about network processes and unmeasured confounding. Halim et al. (2021) report reciprocal associations in children. Kovacs et al. (1996) distinguish primary from secondary other-gender friendships and find nonuniform stereotype profiles. These studies reject a single interpretation of friendship composition as an exogenous contact dose.

Associations with explicit sexism also differ by context. In de Lemus et al. (2010), romantic experience was associated with higher BS in boys and higher HS in girls after age adjustment. Jenkins et al. (2023) report male correlations of −.33 between female friendship and HS, and +.31 between male friendship and HS; the corresponding BS associations are much smaller. Friendship composition is interdependent and may reflect selection. Mannarini et al. (2025, $N=428$) report quantity correlations with HS and BS of −.089 and −.088, respectively, and .242 with a self-reported bystander-intervention composite. Quantity is not the same exposure as Taschler and West's product index, and the composite does not document actual intervention. Endendijk (2024) reports a moderation involving gender contentedness; the printed other-gender contact–BS correlation has the opposite sign from the text, so we do not use that value directionally. These reports provide related evidence, not independent replications of the complete Taschler and West mediation or female outcome.

Thomae (2010, Study 9) explicitly tests reciprocal romantic-contact paths. Baseline quality predicts later HS with $B=.17$ ($p=.066$) and BS with $B=-.05$ ($p=.612$); the reverse paths are also uncertain. Of 209 men initially recruited, 95 completed both waves; the contact-quality model used FIML for 111 initially partnered participants. The thesis provides no clear evidence of subsequent decreases in sexism with higher quality, but it does not establish reverse causation either. Montañés et al. (2015) report increases in sexism after recalling relationship experiences, but excluded 19 inexperienced participants only in the priming arm. This asymmetric exclusion undermines experimental comparability. Sobol-Sarag et al. (2023) find positive associations of optimal romantic contact with system justification; their experiments manipulate recall or fairness-related arguments, not actual relationship harmony.

Hammond et al. (2016) offer a distinct partner-belief mechanism. Perceived partner BS predicts women's subsequent BS ($B=.23$ [.03, .43]) and change over five waves ($B=.05$ [.01, .09]); male estimates are −.05 [−.25, .16] and −.03 [−.08, .02]. The first gender contrast has $p=.06$; the second is reported detectable. Experiments manipulating perceptions of partners' beliefs provide more direct evidence about perceived normative content, although the fourth experiment's condition-by-gender interaction has $p=.06$ and exclusions were substantial in Study 3A. Close relationships can thus sustain particular beliefs; effects of perceived beliefs should not be equated with the effect of contact frequency.

## Warmth, solidarity and support for change

Vázquez et al. (2021) show that subjective quality relates positively to warmth toward the other gender in both samples ($r=.32$ among women and .31 among men), while associations with women's-rights collective action intentions differ in direction (−.09 and +.23). Their experimental studies manipulate salience of discrimination, not actual contact. Quality–intention correlations differ across those conditions; the association within a condition is still observational and separate significance tests cannot substitute for an interaction. Possible repeated participation further limits treating these studies as independent replications.

Droogendyk (2015, Study 3) found an imprecise primary planned supportive-versus-other recall contrast for collective action ($p=.186$). The additional supportive-versus-low-support contrast was negative ($p=.018$), but should not displace the primary result. Wiley et al. (2021) find baseline-adjusted contact–solidarity ($\beta=.15$) and solidarity–privilege-awareness ($\beta=.36$) associations but no clear longitudinal associations of solidarity with public or domestic equality support (−.03 and .04). The separate longitudinal paths do not observe a complete three-wave mediation chain. Positive interpersonal evaluation, solidarity and support for structural change are therefore not interchangeable outcomes.

Recent studies distinguish disclosure content from contact alone. Cross, DeBlaere, and Muise (2026, Study 1) manipulate imagined disclosure source and find immediate appraisal and perspective-taking effects, but no detectable omnibus effects on modern sexism, protective paternalism or general discrimination awareness. Alternative exploratory mediation sequences fit the findings, limiting causal interpretation. Cross, DeBlaere, Virk, et al. (2026, Table 10) report associations of responsiveness and autonomy support with self-reported allyship ($\beta=.216$ and .162), but not clear adjusted associations with broader or partner-specific discrimination awareness. Confidence interval units in the disclosure study’s Table 10 require verification. Mikołajczak et al. (2026) likewise distinguish fathers' reports of general disclosures from disclosures of gendered unfair treatment; the presence of a daughter itself is not clearly associated with equality support in their first study. The experiments manipulate recall content, not the prior experiences themselves. These results point toward content-specific hypotheses without establishing a uniform contact effect.

## Family exposure proxies

Family-exposure evidence is heterogeneous and measures a different exposure. In Perales et al. (2018), within-person traditionalism on a 0–100 scale increased more for fathers of firstborn daughters (3.20) than fathers of firstborn sons (1.75), with a reported Wald $p=.05$. Borrell-Porta et al. (2019) instead report less traditional attitudes among fathers co-residing with older daughters. Their fully adjusted binary model groups neutral and traditional responses together. For daughters aged 0–5, 6–10 and 11+, the probability differences are −.313, −2.81 and −4.10 percentage points. The latter two approximate p values are .098 and .028, and neither survives our exploratory Holm correction across the three contrasts. This is not a global robustness test of the paper. Shafer and Malhotra (2011) report a modest favourable father effect with limited precision; Clayton et al. (2023) report predominantly null results; Chiba and Ono (2026) report favourable associations on selected outcomes. Parenting changes economic roles, expectations and interests as well as interpersonal exposure. The designs do not isolate interaction quantity or quality, and the differing age contrasts and outcomes should not be pooled as a single contact effect.

## Interpreting sexual violence-related outcomes

The male Taschler and West measure uses two hypothetical likelihood questions conditional on impunity. It does not record actual sexual violence perpetration. The female outcome combines anticipated personal arousal in a hypothetical rape scenario and an estimate of the proportion of other women who would experience arousal. These two components (reported inter-item $r=.51$) concern different referents; an association between them does not establish a validated construct of enjoyment. The measure is not a measure of consent. Neither hypothetical arousal nor involuntary physiological arousal implies willingness, enjoyment or responsibility for assault. Consequently the female outcome should be described as projected arousal, not enjoyment of rape. The male and female samples cannot be treated as parallel measures of the same outcome, and comparative gender claims about their indirect paths would be invalid.

The original surveys used a cover story and sensitive sexual filler items; demand effects were explicitly acknowledged by the authors. The female sample included respondents aged 15–67 (men 18–65). Written informed consent and ethics approval are reported, but minor-specific consent and safeguarding procedures are not detailed. This warrants transparent reporting and age-appropriate measurement, not an inference that safeguards were absent or ethical approval was invalid.

The broader literature offers relevant but indirect context. Trottier et al. (2021; first published online in 2019) report a pooled cross-sectional association between RMA and sexual coercion perpetration of $r=.23$ [.19, .27]. Steele et al. (2022) report a longitudinal pooled OR of 1.52 [.88, 2.62] from four studies (1,755 participants), with substantial heterogeneity. These are different evidence bases and estimands; neither justifies inferring an effect of gendered contact on actual perpetration from an observed association with RMA. Vandervoort et al. (2024) review sexual arousal during nonconsensual sex and underscore the need to distinguish physiological and subjective responses. These sources contextualise the outcome problem rather than establishing a contact intervention effect. The available focal evidence is insufficient to claim violence prevention. Likewise, reported bystander readiness and allyship should not be equated with observed actions.

## S5. Bhatnagar and Swamy and the targeted methodological update

The complete visual transcription is provided in evidence/verification/bhatnagar_extract.tsv. Two recruited samples (101 and 99 male bank managers) contribute restricted-contact analyses, including both manager and clerk contact in Study 2. The caption of Table III in Bhatnagar and Swamy (1995) appears inconsistent with labels and surrounding narrative, and .20* conflicts with the narrative of nonsignificant extent associations in the restricted sample. Printed values and stars are preserved; no new tests of differences are possible without predictor covariances. The new general-contact publications were checked via public publisher/indexed abstracts or available text excerpts, not fully independently appraised; none is a direct gender-contact replication. Their findings qualify the framing, not the quantitative case study estimates.

### S5.1. Retrospective analysis inventory

Table S8 inventories the principal archived analytical families and the post-review additions. The repository also contains a file-by-file inventory of every frozen aggregate output table and its row count. Rows are not independent tests: some are repeated estimates, alternative scoring, algebraic identities, diagnostics or reproduction checks. This is an inventory of preserved analyses, not a complete log of every exploratory idea or specification ever attempted.

**Table S8.** *Archived analytical families and multiplicity treatment.*

| Family / purpose | Scope | Multiplicity / status |
|---|---|---|
| Case A reconstruction | 8 model variants per sample; paths, fit, residual covariance, indirect decompositions, rounding and equivalence | 20,000 Gaussian draws; 10,000 retained rounding perturbations; nominal/conditional, descriptive |
| Case A exposure models | Bivariate, joint, contrasts and product terms; age variants, centering, attrition and skew diagnostics | Holm across 8 product-term tests per age specification; other intervals nominal |
| Case B reproduction | 3 samples; printed descriptives/correlations/alpha; 40 civilian path/indirect estimates | Rounding checks; no inferential familywise claim |
| Case B primary joint | 6 Q/V coefficients; age and gender variants, 5,000- and 20,000-draw standardised contrasts | Holm across 6 primary HC3 coefficients; other intervals nominal |
| Case B mediation | 12 original-style specific indirect effects; 12 joint specific indirect effects; associated paths | 5,000 draws; retrospective model comparisons; nominal intervals |
| Case B measurement | Item/range checks, reliability, parallel analysis, covariance models, scoring, influence, disattenuation | Exploratory; nominal fit tests; no global multiplicity control |
| Case B specification checks | Response time, demographics, scoring; product-term and rank checks; shared-factor scenarios | Selected robustness diagnostics; nominal or deterministic |
| Contextual evidence | 55 report records, 62 appraisal rows, 198 extracted estimates | Purposive; selected outcome-family Holm checks; no pooled/global test |
| Post-review addendum | 28 listwise correlations; 17 additive specs with HC3 contrasts; coarse distribution bins and 12 shared-factor scenarios | Reproduction and retrospective diagnostic; nominal intervals, no new confirmatory family |

*Note.* The inventory preserves the distinction between historical and post-review results. Counts describe selected families, not a global count of hypothesis tests. No analysis was prospectively registered; no retrospective global correction is claimed.

## S6. Full bibliography

Reference identities have been checked against local originals or public bibliographic records; individual metadata fields and publication status have not all been independently cleared; this combined bibliography covers the main and supplementary texts and includes two methodological background references (Campbell et al., 2020; Lee & Hershberger, 1990). It is not an exhaustive list of eligible reports.

Allport, G. W. (1954). *The nature of prejudice*. Addison-Wesley.

Baldner, C., Viola, M., Capozza, D., Vezzali, L., Kruglanski, A. W., & Pierro, A. (2022). Direct and imagined contact moderates the effect of need for cognitive closure on attitudes towards women managers. *Journal of Community & Applied Social Psychology, 32*(6), 1061–1076. <https://doi.org/10.1002/casp.2616>

Bareket, O., & Fiske, S. T. (2023). A systematic review of the ambivalent sexism literature: Hostile sexism protects men’s power; benevolent sexism guards traditional gender roles. *Psychological Bulletin, 149*(11–12), 637–698. <https://doi.org/10.1037/bul0000400>

Battaglini, M., Harris, J. M., & Patacchini, E. (2023). Interactions with powerful female colleagues promote diversity in hiring. *Journal of Labor Economics, 41*(3), 589–614. <https://doi.org/10.1086/720392>

Beaman, L., Chattopadhyay, R., Duflo, E., Pande, R., & Topalova, P. (2009). Powerful women: Does exposure reduce bias? *Quarterly Journal of Economics, 124*(4), 1497–1540. <https://doi.org/10.1162/qjec.2009.124.4.1497>

Bhatnagar, D., & Swamy, R. (1995). Attitudes toward women as managers: Does interaction make a difference? *Human Relations, 48*(11), 1285–1307. <https://doi.org/10.1177/001872679504801103>

Borrell-Porta, M., Costa-Font, J., & Philipp, J. (2019). The mighty girl effect: Does parenting daughters alter attitudes towards gender norms? *Oxford Economic Papers, 71*(1), 25–46. <https://doi.org/10.1093/oep/gpy063>

Campbell, M., McKenzie, J. E., Sowden, A., Katikireddi, S. V., Brennan, S. E., Ellis, S., Hartmann-Boyce, J., Ryan, R., Shepperd, S., Thomas, J., Welch, V., & Thomson, H. (2020). Synthesis without meta-analysis (SWiM) in systematic reviews: Reporting guideline. *BMJ, 368*, Article l6890. <https://doi.org/10.1136/bmj.l6890>

Chiba, D., & Ono, Y. (2026). Do daughters change their fathers? Evidence from the first-daughter effect in Japan. *Public Opinion Quarterly*. Advance online publication. <https://doi.org/10.1093/poq/nfag040>

Clayton, A., de Kadt, D., & Dumas, N. (2023). Daughters do not affect political beliefs in a new democracy. *Journal of Experimental Political Science, 10*, 137–147. <https://doi.org/10.1017/xps.2022.3>

Cross, E. J., DeBlaere, A., & Muise, A. (2026). Leveraging man−woman romantic relationships to promote men’s awareness of sexism and gender discrimination. *Social Psychological and Personality Science, 17*(3), 326–338. <https://doi.org/10.1177/19485506251345111>

Cross, E. J., DeBlaere, A., Virk, T., Sharma, A., & Muise, A. (2026). Women disclosing experiences of sexism to men partners: Prevalence, predictors, and responses. *Personality and Social Psychology Bulletin*. Advance online publication. <https://doi.org/10.1177/01461672261442993>

Dahl, G. B., Kotsadam, A., & Rooth, D.-O. (2021). Does integration change gender attitudes? The effect of randomly assigning women to traditionally male teams. *Quarterly Journal of Economics, 136*(2), 987–1030. <https://doi.org/10.1093/qje/qjaa047>

de Lemus, S., Moya, M., & Glick, P. (2010). When contact correlates with prejudice: Adolescents’ romantic relationship experience predicts greater benevolent sexism in boys and hostile sexism in girls. *Sex Roles, 63*, 214–225. <https://doi.org/10.1007/s11199-010-9786-2>

Droogendyk, L. M. (2015). *The role of supportive contact in increasing collective action engagement among disadvantaged group members* [Doctoral dissertation, Simon Fraser University]. <https://summit.sfu.ca/item/15369>

Duehr, E. E., & Bono, J. E. (2006). Men, women, and managers: Are stereotypes finally changing? *Personnel Psychology, 59*, 815–846. <https://doi.org/10.1111/j.1744-6570.2006.00055.x>

Endendijk, J. J. (2024). When intergroup contact correlates with gender-prejudice beliefs of emerging adults. *British Journal of Developmental Psychology, 42*(1), 97–113. <https://doi.org/10.1111/bjdp.12462>

Finseraas, H., Johnsen, Å. A., Kotsadam, A., & Torsvik, G. (2016). Exposure to female colleagues breaks the glass ceiling—Evidence from a combined vignette and field experiment. *European Economic Review, 90*, 363–374. <https://doi.org/10.1016/j.euroecorev.2015.11.010>

Friehs, M.-T., Schäfer, S. J., Wüst, K., Dürr, C., Engel-Wolters, L., Kalkuhl, S. E., Böttcher, T., Resch, G., Sander, B., Tschekorsky Orloff, L., Woltz, A., van Zalk, M. H. W., Bagci, S. C., Barlow, F. K., Bracegirdle, C., Cernat, V., Hässler, T., Jugert, P., Kotzur, P. F., . . . Christ, O. (2026). A comparative multi-method re-analysis of the longitudinal evidence for causal intergroup contact effects on attitudes. *Communications Psychology, 4*(1), Article 107. <https://doi.org/10.1038/s44271-026-00495-8>

Glick, P., & Fiske, S. T. (1996). The Ambivalent Sexism Inventory: Differentiating hostile and benevolent sexism. *Journal of Personality and Social Psychology, 70*(3), 491–512. <https://doi.org/10.1037/0022-3514.70.3.491>

Halim, M. L. D., Martin, C. L., Andrews, N. C. Z., Zosuls, K. M., & Ruble, D. N. (2021). Enjoying each other’s company: Gaining other-gender friendships promotes positive gender attitudes among ethnically diverse children. *Personality and Social Psychology Bulletin, 47*(12), 1635–1653. <https://doi.org/10.1177/0146167220984407>

Hammond, M. D., Overall, N. C., & Cross, E. J. (2016). Internalizing sexism within close relationships: Perceptions of intimate partners’ benevolent sexism promote women’s endorsement of benevolent sexism. *Journal of Personality and Social Psychology, 110*(2), 214–238. <https://doi.org/10.1037/pspi0000043>

Ivarsson, S., Estrada, A. X., & Berggren, A. W. (2005). Understanding men’s attitudes toward women in the Swedish Armed Forces. *Military Psychology, 17*(4), 269–282. <https://doi.org/10.1207/s15327876mp1704_2>

Jenkins, D. L., Xiao, S. X., & Martin, C. L. (2023). Does the gender of your friends matter for sexist attitudes about women? *Emerging Adulthood, 11*(2), 380–393. <https://doi.org/10.1177/21676968221121165>

Kalmijn, M. (2002). Sex segregation of friendship networks. Individual and structural determinants of having cross-sex friends. *European Sociological Review, 18*(1), 101–117. <https://doi.org/10.1093/esr/18.1.101>

Kovacs, D. M., Parker, J. G., & Hoffman, L. W. (1996). Behavioral, affective, and social correlates of involvement in cross-sex friendship in elementary school. *Child Development, 67*(5), 2269–2286. <https://doi.org/10.1111/j.1467-8624.1996.tb01856.x>

Kretschmer, D. (2024). The gendered influence of cross-gender friends on the development of adolescents’ gender role attitudes. *Sex Roles, 90*, 1218–1233. <https://doi.org/10.1007/s11199-024-01505-x>

Lee, S., & Hershberger, S. (1990). A simple rule for generating equivalent models in covariance structure modeling. *Multivariate Behavioral Research, 25*(3), 313–334. <https://doi.org/10.1207/s15327906mbr2503_4>

Lenton, A. P., & Webber, L. (2006). Cross-sex friendships: Who has more? *Sex Roles, 54*, 809–820. <https://doi.org/10.1007/s11199-006-9048-5>

Lowe, M. (2025). Has intergroup contact delivered? *Annual Review of Economics, 17*, 321–344. <https://doi.org/10.1146/annurev-economics-081324-091109>

Mannarini, T., Verbena, S., De Simone, E., & Rochira, A. (2025). Third-party intervention to address gender microaggressions among college students: The role of system justification beliefs and contact with counter-stereotypical women. *Journal of Community & Applied Social Psychology, 35*, Article e70114. <https://doi.org/10.1002/casp.70114>

Maxwell, S. E., & Cole, D. A. (2007). Bias in cross-sectional analyses of longitudinal mediation. *Psychological Methods, 12*(1), 23–44. <https://doi.org/10.1037/1082-989X.12.1.23>

Meleady, R., Kotzur, P. F., Shulman, D., Hodson, G., Crisp, R. J., Blaylock, D., Hughes, J., Van Zalk, M. H. W., & Schmid, K. (2026). The more, the better? Evidence of parallel growth in intergroup contact quantity and quality over time. *Journal of Personality and Social Psychology*. Advance online publication. <https://doi.org/10.1037/pspi0000538>

Mikołajczak, G., Fisher, A. N., Becker, J. C., Saguy, T., & Ryan, M. K. (2026). From dad to ally: How men’s contact with daughters shapes their support for gender equality. *Social Psychological and Personality Science*. Advance online publication. <https://doi.org/10.1177/19485506261508534>

Mikołajczak, G., Fisher, A. N., & Ryan, M. K. (2025). Intergroup contact in the context of gender: A critical review of the literature and opportunities for future research. *Group Processes & Intergroup Relations, 28*(4), 723–751. <https://doi.org/10.1177/13684302241311544>

Montañés, P., Megías, J. L., de Lemus, S., & Moya, M. (2015). Influence of early romantic relationships on adolescents’ sexism / Sexismo en la adolescencia: Influencia de las primeras relaciones de pareja. *Revista de Psicología Social, 30*(2), 219–240. <https://doi.org/10.1080/21711976.2015.1016756>

Nicol, A. A. M., & Mayrand Nicol, A. (2024). Attitudes towards women in the military and their relation to both quantity and quality contact with female leaders. *Frontiers in Psychology, 15*, Article 1282835. <https://doi.org/10.3389/fpsyg.2024.1282835>

Paluck, E. L., Green, S. A., & Green, D. P. (2019). The contact hypothesis re-evaluated. *Behavioural Public Policy, 3*(2), 129–158. <https://doi.org/10.1017/bpp.2018.25>

Perales, F., Jarallah, Y., & Baxter, J. (2018). Men’s and women’s gender-role attitudes across the transition to parenthood: Accounting for child’s gender. *Social Forces, 97*(1), 251–276. <https://doi.org/10.1093/sf/soy015>

Pettigrew, T. F., & Tropp, L. R. (2006). A meta-analytic test of intergroup contact theory. *Journal of Personality and Social Psychology, 90*(5), 751–783. <https://doi.org/10.1037/0022-3514.90.5.751>

Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology, 88*(5), 879–903. <https://doi.org/10.1037/0021-9010.88.5.879>

Reimer, N. K., & Sengupta, N. K. (2023). Meta-analysis of the ‘ironic’ effects of intergroup contact. *Journal of Personality and Social Psychology, 124*(2), 362–380. <https://doi.org/10.1037/pspi0000404>

Shafer, E. F., & Malhotra, N. (2011). The effect of a child’s sex on support for traditional gender roles. *Social Forces, 90*(1), 209–222. <https://doi.org/10.1093/sf/90.1.209>

Sobol-Sarag, D., Schori-Eyal, N., Fernández, S., & Saguy, T. (2023). The irony of (romantic) harmony: Heterosexual romantic relationships can drive women’s justification of the gender hierarchy. *Group Processes & Intergroup Relations, 26*(5), 1099–1118. <https://doi.org/10.1177/13684302221100403>

Steele, B., Martin, M., Yakubovich, A., Humphreys, D. K., & Nye, E. (2022). Risk and protective factors for men’s sexual violence against women at higher education institutions: A systematic and meta-analytic review of the longitudinal evidence. *Trauma, Violence, & Abuse, 23*(3), 716–732. <https://doi.org/10.1177/1524838020970900>

Taschler, M., & West, K. (2017). Contact with counter-stereotypical women predicts less sexism, less rape myth acceptance, less intention to rape (in men) and less projected enjoyment of rape (in women). *Sex Roles, 76*, 473–484. <https://doi.org/10.1007/s11199-016-0679-x>

Thomae, M. (2010). *Ambivalent sexism as a boundary condition for the contact hypothesis: The case of romantic relationships* [Doctoral dissertation, University of Kent]. <https://doi.org/10.22024/UniKent/01.02.94689>

Trottier, D., Benbouriche, M., & Bonneville, V. (2021). A meta-analysis on the association between rape myth acceptance and sexual coercion perpetration. *Journal of Sex Research, 58*(3), 375–382. <https://doi.org/10.1080/00224499.2019.1704677>

Vandervoort, M., Liosatos, A., Aladhami, H., Suschinsky, K. D., & Lalumière, M. L. (2024). Victim sexual arousal during nonconsensual sex: A scoping review. *Archives of Sexual Behavior, 53*, 2305–2318. <https://doi.org/10.1007/s10508-024-02852-2>

Vázquez, A., López-Rodríguez, L., Gómez, Á., & Dovidio, J. F. (2021). Ambivalent effects of positive contact between women and men on collective actions for women’s rights. *Personality and Social Psychology Bulletin, 47*(9), 1358–1373. <https://doi.org/10.1177/0146167220974162>

Wiley, S., Kirby, C. A., Richards, J., & Stockfisch, A. E. (2021). Positive contact with feminist women as a predictor of feminist solidarity, gender privilege awareness, and public and domestic support for gender equality in straight men. *Sex Roles, 85*, 688–706. <https://doi.org/10.1007/s11199-021-01245-2>
