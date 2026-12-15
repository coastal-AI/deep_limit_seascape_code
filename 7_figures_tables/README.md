# Figures and tables

Everything here is made by notebook 8 (`8_figures_tables.ipynb`) from the files in `1_input_data`, `5_results_maps` and `6_results_data`, and the site settings in `2_code/utils.py`, except where noted. Earlier versions are in `old/`.

Tables (`..._table.tex`) hold only the `tabular`; the table environment, caption and label are written in the manuscript around `\input{tables/...}`, as for figures.

Names: label `fig:<name>` or `tab:<name>`; files `<name>.ext`, `<name>_A.ext` for panels, `<name>_table.tex` for tables; the same name in the notebook 8 heading.

| File | Content | Where in the paper |
|---|---|---|
| `study_sites.jpg` | Study sites map, made in GIS (not by notebook 8) | fig:study_sites |
| `study_sites_table.tex` | Site ID, name, latitude and longitude, depth, limit type and classification | tab:study_sites |
| `cnn_overview_A.pdf`, `cnn_overview_B-F.png` | SDL-CNN training and inference panels, made outside the notebooks (not by notebook 8) | fig:cnn_overview |
| `landscape_metrics_used_table.tex` | Landscape metrics used: name, abbreviation, units and description, grouped by level (from `utils.py`) | tab:landscape_metrics_used |

Further figures and tables are added here as notebook 8 is rebuilt, one by one.
