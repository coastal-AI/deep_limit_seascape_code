# Figures and tables

Everything here is made by notebook 8 (`8_figures_tables.ipynb`) from the files in `1_input_data`, `5_results_maps` and `6_results_data`, and the site settings in `2_code/utils.py`, except where noted.

Tables (`..._table.tex`) hold only the `tabular`; the table environment, caption and label are written in the manuscript around `\input{tables/...}`, as for figures.

Names: label `fig:<name>` or `tab:<name>`; files `<name>.ext`, `<name>_A.ext` for panels, `<name>_table.tex` for tables; the same name in the notebook 8 heading.

| File | Content | Where in the paper |
|---|---|---|
| `study_sites.jpg` | Study sites map, made in GIS (not by notebook 8) | fig:study_sites |
| `study_sites_table.tex` | Site ID, name, latitude and longitude, depth, limit type and classification | tab:study_sites |
| `cnn_overview_A.pdf`, `cnn_overview_B-F.png` | SDL-CNN training and inference panels, made outside the notebooks (not by notebook 8) | fig:cnn_overview |
| `landscape_metrics_used_table.tex` | Landscape metrics used: name, abbreviation, units and description, grouped by level (from `utils.py`) | tab:landscape_metrics_used |
| `multiscale_mapping_A-F.jpg` | Multiscale mapping at Tabarca: location, Sentinel-2, orthomosaic over Sentinel-2, full orthomosaic, two close-ups; made in GIS (not by notebook 8) | fig:multiscale_mapping |
| `photogrammetry_table.tex` | Photogrammetry per site: number of images, reprojection error, native resolution, map-cell area, check points and their horizontal RMSE (RMSE values and check-point counts from the Metashape reports, in `utils.py`) | tab:photogrammetry |
| `habitat_maps.png` | Habitat maps, one row per site: orthomosaic with training polygons; model uncertainty (entropy) with reference points as agreement, omission or commission; habitat map with the 500 m² and 50 m² sampling areas, diver quadrats and meadow deep-limit markers (also reads `map_reference_agreement.csv` and `{site}_full_entropy.tif` from notebook 4) | fig:habitat_maps |
| `map_accuracy_table.tex` | Map accuracy (OA, UA, PA) and mapped and error-adjusted P. oceanica area, in three blocks: full model whole map, leave-one-site-out whole map, full model 500 m² limit area (from `map_accuracy_area.csv`) | tab:map_accuracy |
| `workflow.png` | Full pipeline of the study, made outside the notebooks (not by notebook 8) | fig:workflow (supplement) |
| `sampling_design.png` | Spatially balanced reference sample per site: 4,000 candidate points and the 400 GRTS-selected reference points over the site outline (from `{site}_1_mask`, `_3_validation4000` and `_3_validation400` geojsons) | fig:sampling_design (supplement) |
| `misclassified_tiles.pdf` | Examples of incorrectly classified tiles, made outside the notebooks (not by notebook 8) | fig:misclassified_tiles (supplement) |
| `error_matrices_table.tex` | Area-weighted error matrices (% of area, point counts in parentheses) for the same three blocks | tab:error_matrices (supplement) |
| `auv_diver_cover.png` | AUV map cover against diver cover: 12 transects (mean ± SE), 120 quadrats, Bayesian Michaelis–Menten curve with site effect and its 95% interval, dashed beyond the observed range (from `map_diver_auv_cover.csv`, `map_diver_auv_bayes_curve.csv` and `field_data_per_quadrat.csv`) | fig:auv_diver_cover |
| `patch_maps.png` | Patch maps of the 500 m² areas (8-neighbour patches, largest in purple) above the cumulative patch-area curves, with the 90% threshold and the total number of patches (from `{site}_full_bin_sieved_landscape500.tif` and `landscape_patch_cumulative.csv`) | fig:patch_maps |
| `patch_rainclouds_A.png`, `patch_rainclouds_B.png`, `patch_rainclouds_C.png` | Patch-level rainclouds of AREA, SHAPE and ENN per site (half-violin, boxplot, points; log axis), with the control–impacted rank-biserial r and its Bonferroni-adjusted 99.2% bootstrap interval for each limit type (from `landscape_patch_metrics.csv` and `landscape_patch_pairwise.csv`) | fig:patch_rainclouds (a)–(c) |
| `pca.png` | PCA of the six habitat-level metrics: site scores on PC1 and PC2 with metric loadings as arrows (from `landscape_habitat_pca_scores.csv`, `landscape_habitat_pca_loadings.csv` and `landscape_habitat_pca_variance.csv`) | fig:pca |
| `habitat_barplots_A.png` to `habitat_barplots_F.png` | Habitat-level metrics per site as bars: AREA_MD, PLAND, LPI, SHAPE_MD, NP, ENN_MD (from `landscape_habitat_values.csv`) | fig:habitat_barplots (a)–(f) |
| `curve_comparison_table.tex` | ODR fits of the eight candidate curves, grouped by family, with AIC differences (from `map_diver_auv_odr.csv`) | tab:curve_comparison (supplement) |
| `bayes_estimates_table.tex` | Bayesian Michaelis–Menten estimates with and without a site effect, medians and 95% intervals (from `map_diver_auv_bayes_parameters.csv`) | tab:bayes_estimates (supplement) |
| `landscape_patch_pairwise_table.tex` | Pairwise patch-level comparisons: Dunn p, significance, rank-biserial r with its Bonferroni-adjusted bootstrap interval, magnitude (from `landscape_patch_pairwise.csv`) | tab:dunn_posthoc (supplement) |
| `pca_loadings_table.tex` | Loadings of the six habitat-level metrics on PC1–PC3 and variance explained (from `landscape_habitat_pca_loadings.csv` and `landscape_habitat_pca_variance.csv`) | tab:pca_loadings (supplement) |
| `landscape_patch_summary_table.tex` | Patch-level metrics per site: n, median (Q1–Q3), skewness, Shapiro–Wilk (from `landscape_patch_summary.csv`) | tab:patch_summary (supplement) |
| `landscape_patch_tests_table.tex` | Levene and Kruskal–Wallis tests per patch-level metric (from `landscape_patch_tests.csv`) | tab:patch_tests (supplement) |

Further figures and tables are added here as notebook 8 is rebuilt, one by one.
