# Input data

Not stored in Git. Download from Zenodo (DOI: 10.5281/zenodo.25699920) and place the files in this folder.

One set of files per site (`{site}` = `20231018_ALICANTE_AUV`, `20231017_TABARCA_AUV`, `20231031_VIRGEN_AUV`, `20230329_FRAILE_AUV`), all in ETRS89 / UTM zone 30N (EPSG:25830):

| File | Content | Made by |
|---|---|---|
| `{site}_0_report.pdf` | Agisoft Metashape processing report | Metashape |
| `{site}_1_mask.geojson` | Outline of the surveyed area | Metashape |
| `{site}_2_mosaic.tif` | AUV orthomosaic, RGB, 3.25 mm/pixel | Metashape |
| `{site}_3_validation4000.geojson` | 4,000 random candidate points | notebook 1 |
| `{site}_3_validation400.geojson` | 400 reference points selected with GRTS | notebook 1 |
| `{site}_3_validation400_annotated.geojson` | The same 400 points, labelled (`label`: 0 non-*P. oceanica*, 1 *P. oceanica*) by visual interpretation | QGIS |
| `{site}_4_training.geojson` | Training polygons (`label`: 0 / 1) | QGIS |
| `{site}_5_landscape500.geojson` | 500 m² limit region for landscape analysis | QGIS |
| `{site}_6_landscape50.geojson` | Three 50 m² transect regions around the diver transects | QGIS |
| `{site}_8_landscape_divers.geojson` | Diver transect lines | QGIS |
| `{site}_9_landscape_markers.geojson` | Meadow deep-limit markers | QGIS |

And for all sites:

| File | Content |
|---|---|
| `field_data_per_quadrat.csv` | Diver cover of *P. oceanica* per quadrat (12 transects, 10 quadrats each) |

Read by notebooks 1-8 (paths in `2_code/utils.py`).
