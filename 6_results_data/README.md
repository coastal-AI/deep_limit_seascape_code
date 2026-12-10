# Results data (CSV)

Rules:
- Notebooks 1-7 write data only: maps in `5_results_maps`, CSV tables here, new geojsons in `1_input_data`.
- Notebook 8 makes every figure and LaTeX table (in `7_figures_tables`) from these files; no number is typed by hand.
- Every CSV here has a stated use below: a figure or table, a sentence in the paper, the input to a later notebook, or a record.
- Method settings that a caption mentions are saved as columns of the CSV (e.g. `interval_level`), so captions always match the analysis.

Names follow `part_level_content`: `map_` for the map part of the paper, `landscape_` for the landscape part.
Site columns: `site` = geodatabase name (YYYYMMDD_NAME_AUV), `site_id` = paper name (e.g. AL_SHADED_I).

## Map

| Table | Notebook | Content | Used in |
|---|---|---|---|
| `map_sieving_summary.csv` | 3 | Posidonia area before and after the 10-cell sieve, per site and model | methods sentence (sieving effect) |
| `map_accuracy_area.csv` | 4 | Design-based accuracy and error-adjusted Posidonia proportion and area (Olofsson et al. 2014) per site, model and domain (mosaic, landscape500, landscape50) | paper accuracy table and text (notebook 8); input to notebook 7 |
| `map_diver_cover.csv` | 7 | Diver cover (mean, SD and SE of the 10 quadrats) and map cover (adjusted with SE, and mapped) as Posidonia proportions, one row per transect (12) | AUV vs diver figure (notebook 8) |
| `map_diver_correlation.csv` | 7 | Spearman rho and p between diver and adjusted map cover, for transects (n = 12) and site means (n = 4, consistency check: cite rho only) | results text; figure caption |
| `map_diver_odr.csv` | 7 | ODR fits (both SEs) of the Michaelis-Menten (M, K) and power (c, b) curves, with chi2, chi2/df, AIC and delta AIC | AUV vs diver figure (ODR curves); results text (plateau vs no plateau) |
| `map_diver_bayes_parameters.csv` | 7 | Bayesian measurement-error Michaelis-Menten: M, K, sigma_e and sigma_site for 2 models (with/without site effect) x 3 prior sets, with R-hat, ESS, divergences; priors and sampling settings as columns | results text; supplementary table (prior sensitivity) |
| `map_diver_bayes_curve.csv` | 7 | Bayesian Michaelis-Menten common-curve band and prediction band (median and 95%) over diver cover, default priors, both models | AUV vs diver figure (notebook 8) |

## Landscape

| Table | Notebook | Content | Used in |
|---|---|---|---|
| `landscape_patch_metrics.csv` | 5 | All 9 pylandstats patch metrics, one row per Posidonia patch | input to notebooks 6 and 8 |
| `landscape_class_metrics.csv` | 5 | All 66 pylandstats class metrics for Posidonia, one row per site | input to notebooks 6 and 8 |
| `landscape_level_metrics.csv` | 5 | 8 landscape-level metrics (both classes), one row per site; not used in the paper | input to the metric selection (notebook 6) |
| `landscape_patch_correlations.csv` | 6 | Spearman correlations among the patch metrics, per site (metric selection) | supplementary figure (notebook 8) |
| `landscape_patch_summary.csv` | 6 | n, median, IQR, skewness and Shapiro-Wilk test of AREA, SHAPE and ENN per site | supplementary table (notebook 8) |
| `landscape_patch_tests.csv` | 6 | Levene and Kruskal-Wallis tests per metric | supplementary table (notebook 8) |
| `landscape_patch_cumulative.csv` | 6 | Patches ranked by area with cumulative % of seagrass area; `reaches_90_percent` marks the patch at which 90% is reached | figure (notebook 8), results text (patches holding 90%) |
| `landscape_class_values.csv` | 6 | The six selected habitat-level metrics (AREA_MD, SHAPE_MD, ENN_MD, PLAND, LPI, NP), one row per site | bar plots and optional supplementary table (notebook 8) |
| `landscape_class_ratios.csv` | 6 | Ratios of the six metrics for the four design contrasts (impacted/control within limit type, sharp/shaded within pressure status) | results text (fold changes) |
| `landscape_pca_variance.csv` | 6 | Explained and cumulative variance of PC1-PC3 | PCA figure axis labels and results text (notebook 8) |
| `landscape_pca_scores.csv` | 6 | Site scores on PC1-PC3 (PC1 positive at sharp sites, PC2 positive at control sites) | PCA figure (notebook 8) |
| `landscape_pca_loadings.csv` | 6 | Correlation of each of the six metrics with PC1-PC3 | PCA and loadings figures (notebook 8), results text |
| `landscape_patch_pairwise.csv` | 6 | Six site pairs per metric: Dunn's p (Bonferroni), rank-biserial r with Bonferroni-adjusted bootstrap interval; method settings as columns | supplementary table (notebook 8), results text |
