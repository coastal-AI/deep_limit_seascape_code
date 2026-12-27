# Result maps

Not stored in Git. Download from Zenodo (DOI: 10.5281/zenodo.25699920) and place the files in this folder, or make them again with notebooks 2-4.

One set per site and model (`{model}` = `full` or `loo`), at 16.25 mm/pixel, EPSG:25830:

| File | Content | Made by |
|---|---|---|
| `{site}_{model}_prob.tif` | Probability of *P. oceanica* (0-1; float32, no data = NaN) | notebook 2 |
| `{site}_{model}_bin.tif` | Binary map at p = 0.5 (0 non-*P. oceanica*, 1 *P. oceanica*, 255 no data) | notebook 2 |
| `{site}_{model}_bin_sieved.tif` | Binary map with patches under 10 cells removed | notebook 3 |
| `{site}_full_bin_sieved_landscape500.tif` | Sieved full-model map clipped to the 500 m² limit region for landscape analysis | notebook 3 |
| `{site}_full_entropy.tif` | Model uncertainty: Shannon entropy of the full-model probability (0-1) | notebook 4 |

Read by notebooks 3-8.
