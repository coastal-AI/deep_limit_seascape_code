# Fine-scale mapping of *Posidonia oceanica* deep limits

Code for the paper *Fine-scale mapping of* Posidonia oceanica *deep limits: new approaches for monitoring and assessing meadow status* (García-González et al., in prep.).

AUV photogrammetry orthomosaics of four *P. oceanica* deep limits (two sharp and two shaded; one control and one impacted site of each type) are classified with a convolutional neural network (SDL-CNN), assessed for accuracy against a spatially balanced reference sample, compared with diver cover, and described with landscape metrics at the patch and habitat levels.

## Repository structure

| Folder | Content | In Git |
|---|---|---|
| `1_input_data/` | Orthomosaics, site masks, Metashape reports, training polygons, reference points, sampling areas, deep-limit markers, diver quadrat data | No, on Zenodo (see its README) |
| `2_code/` | Notebooks 1-8, `utils.py` (site settings and paths), papermill scripts, Metashape scripts | Yes |
| `3_model_weights/` | SDL-CNN weights: full model and four leave-one-site-out models | No, on Zenodo (see its README) |
| `4_model_runs/` | Executed copies of notebook 2, one per model run | Yes |
| `5_results_maps/` | Probability, binary, sieved, 500 m² and entropy maps | No, on Zenodo (see its README) |
| `6_results_data/` | CSV results of notebooks 3-7 (see its README) | Yes |
| `7_figures_tables/` | Every figure and LaTeX table of the paper, made by notebook 8 (see its README) | Yes |
| `docs/` | Interactive results dashboard (GitHub Pages), built by `build_assets.py` and `build_dashboard.py` | Yes |

## Workflow

| Step | Code (`2_code/`) | Does | Writes |
|---|---|---|---|
| 0 | `0_metashape_*` | Photogrammetry in Agisoft Metashape (batch process, tie-point filtering) | orthomosaics |
| 1 | `1_reference_sample` | 4,000 random points per site, 400 selected with GRTS; labelled afterwards by visual interpretation in QGIS | `1_input_data/{site}_3_validation*.geojson` |
| 2 | `2_model_training_inference`, run with `2_run_full.py` and `2_run_loo.py` | Train the SDL-CNN and map every site: full model and leave-one-site-out models (`loo`; LOO in the paper) | `3_model_weights/`, `4_model_runs/`, `5_results_maps/{site}_{full,loo}_{prob,bin}.tif` |
| 3 | `3_postprocessing` | Sieve patches under 10 cells; clip to the 500 m² limit region for landscape analysis | `5_results_maps/*_sieved*.tif`, `map_sieving_summary.csv` |
| 4 | `4_map_accuracy_assessment` | Area-weighted accuracy and area estimates (Olofsson et al. 2014); model uncertainty (entropy) | `map_accuracy_area.csv`, `map_reference_agreement.csv`, `{site}_full_entropy.tif` |
| 5 | `5_landscape_metrics` | Patch, habitat and landscape-level metrics (pylandstats) | `landscape_{patch,habitat,landscape}_metrics.csv` |
| 6 | `6_landscape_analysis` | Metric selection, patch-level comparisons, cumulative area, habitat-level values, PCA | `landscape_*.csv` |
| 7 | `7_diver_AUV_comparison` | AUV map cover against diver cover: candidate curves (orthogonal distance regression) and Bayesian Michaelis-Menten model | `map_diver_auv_*.csv` |
| 8 | `8_figures_tables` | Every figure and table of the paper, from saved files only | `7_figures_tables/` |

Notebooks 1-7 write data only; notebook 8 makes all figures and tables and recomputes nothing.

## How the SDL-CNN works

The Seagrass Deep Limit CNN is a ResNet-18, pretrained and with its last layer adapted to two classes, that classifies small tiles of the orthomosaics (3.25 mm/pixel) as *P. oceanica* or non-*P. oceanica*.

- **Tiles.** 60 × 60 pixels, i.e. 195 × 195 mm on the seabed: large enough for the network to recognise the basic features of *P. oceanica*.
- **Training.** At each site, about 20 *P. oceanica* and 20 non-*P. oceanica* regions were drawn by hand (`{site}_4_training.geojson`). All 60 × 60 tiles that fit in a region (stride 5 pixels) take its label.
- **Mapping.** The whole orthomosaic is classified with a stride of 5 pixels, so tiles overlap and most pixels receive several predictions. The probability of *P. oceanica* is the mean of these predictions, giving maps at 16.25 mm/pixel (3.25 mm × 5). The binary map uses a threshold of 0.5.
- **Models.** The full model is trained on all four sites. Each leave-one-site-out model is trained on three sites and maps the fourth, to test how the method transfers to a site it has not seen.

## Reproducing the results

1. Download the data from Zenodo (DOI: 10.5281/zenodo.25699919) and place them in the repository root, so that `1_input_data/`, `3_model_weights/` and `5_results_maps/` are filled (see the README in each folder).
2. Create the environment (below).
3. Run notebooks 3-8 in order from `2_code/` to reproduce every result, figure and table from the stored maps and weights. Retraining and remapping with the SDL-CNN (step 2) is optional and best done on a GPU: `python 2_run_full.py` and `python 2_run_loo.py`.

## Environment

All notebooks run in one conda environment (tested on macOS arm64 with Python 3.13):

```
conda env create -f environment.yml
conda activate deep_limit_seascape
pip install --no-deps --ignore-requires-python git+https://github.com/jgrss/pygrts@421404851109c669bc101f573fec9f730fd6a3bd
```

The last line installs pygrts 1.4.1, used only by notebook 1. It is not on PyPI and declares Python < 3.11, but runs on 3.13. Metashape (step 0) is a separate commercial program.

## Dashboard

The results can be explored in an interactive dashboard: https://coastal-ai.github.io/deep_limit_seascape_code/

## Citation

If you use this code or data, please cite the paper and the Zenodo record (DOI: 10.5281/zenodo.25699919), which archives the data, model weights, maps and code.

## License

Copyright (C) 2025-2026 Pablo González-González, Fernando García-González, the Spanish Institute of Oceanography (IEO-CSIC) and the University of Oviedo.

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed WITHOUT ANY WARRANTY; see `LICENSE` for details. The data on Zenodo are under CC BY 4.0.
