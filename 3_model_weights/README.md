# Model weights

Not stored in Git. Download from Zenodo (DOI: 10.5281/zenodo.25699919) and place the files in this folder, or train them again with notebook 2 (`2_code/2_run_full.py` and `2_code/2_run_loo.py`; a GPU is recommended).

| File | Content |
|---|---|
| `full_model.pth` | SDL-CNN (ResNet-18) trained on the training polygons of all four sites |
| `loo_model_{site}.pth` | Leave-one-site-out model: trained on the other three sites, used to map `{site}` |

Written by notebook 2, used by notebook 2 to map the sites.
