"""
Shared settings for the SDL-CNN notebooks.
Load at the top of each notebook with: from utils import *
"""

# Folders (relative to 2_code, where the notebooks are run)
data_dir = '../1_input_data'
models_dir = '../3_model_weights'
runs_dir = '../4_model_runs'
maps_dir = '../5_results_maps'
results_dir = '../6_results_data'
figures_tables_dir = '../7_figures_tables'

# Sites (geodatabase IDs)
sites = [
    '20231018_ALICANTE_AUV',
    '20231017_TABARCA_AUV',
    '20231031_VIRGEN_AUV',
    '20230329_FRAILE_AUV'
]

# Site ID used in the paper (tables and figures)
site_id_map = {
    '20231018_ALICANTE_AUV': 'AL_SHADED_I',
    '20231017_TABARCA_AUV': 'TA_SHADED_C',
    '20231031_VIRGEN_AUV': 'VI_SHARP_C',
    '20230329_FRAILE_AUV': 'FR_SHARP_I'
}

# Deep-limit type
limit_map = {
    '20231018_ALICANTE_AUV': 'SHADED',
    '20231017_TABARCA_AUV': 'SHADED',
    '20231031_VIRGEN_AUV': 'SHARP',
    '20230329_FRAILE_AUV': 'SHARP'
}

# Pressure status: C = control, I = impacted
impact_control_map = {
    '20231018_ALICANTE_AUV': 'I',
    '20231017_TABARCA_AUV': 'C',
    '20231031_VIRGEN_AUV': 'C',
    '20230329_FRAILE_AUV': 'I'
}

# Depth of the limit (m)
depth_map = {
    '20231018_ALICANTE_AUV': 22,
    '20231017_TABARCA_AUV': 27,
    '20231031_VIRGEN_AUV': 20,
    '20230329_FRAILE_AUV': 24
}

# Site name used in the paper
site_name_map = {
    '20231018_ALICANTE_AUV': 'Alicante',
    '20231017_TABARCA_AUV': 'Tabarca',
    '20231031_VIRGEN_AUV': 'Virgen',
    '20230329_FRAILE_AUV': 'Fraile'
}

# Site latitude (decimal degrees, WGS84)
latitude_map = {
    '20231018_ALICANTE_AUV': 38.33,
    '20231017_TABARCA_AUV': 38.156,
    '20231031_VIRGEN_AUV': 37.4221,
    '20230329_FRAILE_AUV': 37.4165
}

# Site longitude (decimal degrees, WGS84; negative = west)
longitude_map = {
    '20231018_ALICANTE_AUV': -0.459,
    '20231017_TABARCA_AUV': -0.468,
    '20231031_VIRGEN_AUV': -1.499,
    '20230329_FRAILE_AUV': -1.5346
}

# Photogrammetry, from the Metashape processing reports (1_input_data/{site}_0_report.pdf)
n_images_map = {
    '20231018_ALICANTE_AUV': 11737,
    '20231017_TABARCA_AUV': 9966,
    '20231031_VIRGEN_AUV': 8589,
    '20230329_FRAILE_AUV': 4216
}

reprojection_error_map = {        # pix
    '20231018_ALICANTE_AUV': 0.583,
    '20231017_TABARCA_AUV': 0.511,
    '20231031_VIRGEN_AUV': 0.667,
    '20230329_FRAILE_AUV': 0.626
}

native_resolution_map = {         # mm/pix (ground resolution)
    '20231018_ALICANTE_AUV': 2.31,
    '20231017_TABARCA_AUV': 3.25,
    '20231031_VIRGEN_AUV': 2.28,
    '20230329_FRAILE_AUV': 2.38
}

# Deep-limit markers used as check points in Metashape (Table 4 of the reports)
n_check_points_map = {
    '20231018_ALICANTE_AUV': 3,
    '20231017_TABARCA_AUV': 3,
    '20231031_VIRGEN_AUV': 3,
    '20230329_FRAILE_AUV': 6
}

# Horizontal RMSE between orthomosaic and surface-GNSS marker positions (cm):
# 'XY error' of the check points in the Metashape reports (Table 4, Check points RMSE)
rmse_h_map = {
    '20231018_ALICANTE_AUV': 8.0,
    '20231017_TABARCA_AUV': 4.3,
    '20231031_VIRGEN_AUV': 16.3,
    '20230329_FRAILE_AUV': 25.7
}

# Seagrass Accumulated Pressure Index
seagrapi_map = {
    '20231018_ALICANTE_AUV': 5,
    '20231017_TABARCA_AUV': 0,
    '20231031_VIRGEN_AUV': 0,
    '20230329_FRAILE_AUV': 1
}

# Posidonia Oceanica Status Index
posi_map = {
    '20231018_ALICANTE_AUV': 0.4,
    '20231017_TABARCA_AUV': 0.85,
    '20231031_VIRGEN_AUV': 1,
    '20230329_FRAILE_AUV': 0.73
}

# Class codes in the maps (as written by the model)
other = 0
posidonia = 1
nodata = 255

# Map colours: other, Posidonia (no data is left transparent)
map_colors = ['yellow', 'green']

# Pressure status colours (Okabe-Ito palette, colour-blind safe)
impact_control_colors = {'C': '#009E73', 'I': '#D55E00'}

# Limit type: markers (PCA), hatches (bar plots) and line styles (line plots)
limit_markers = {'SHADED': 'o', 'SHARP': 'D'}
limit_hatches = {'SHADED': '...', 'SHARP': '///'}
limit_linestyles = {'SHADED': '--', 'SHARP': '-'}

# Supplementary variables in the PCA
supplementary_colors = {'Depth': '#0072B2', 'SEAGRAPI': '#E69F00', 'POSI': '#CC79A7'}

# Landscape metrics used in the paper (abbreviations as in FRAGSTATS)
patch_metrics_used = ['AREA', 'SHAPE', 'ENN']
habitat_metrics_used = ['AREA_MD', 'SHAPE_MD', 'ENN_MD', 'PLAND', 'LPI', 'NP']

# Metric full name
metric_name_map = {
    'AREA': 'Patch area',
    'SHAPE': 'Shape index',
    'ENN': 'Euclidean nearest-neighbour distance',
    'AREA_MD': 'Median patch area',
    'SHAPE_MD': 'Median shape index',
    'ENN_MD': 'Median Euclidean nearest-neighbour distance',
    'PLAND': 'Proportion of landscape',
    'LPI': 'Largest patch index',
    'NP': 'Number of patches'
}

# Metric units (LaTeX and matplotlib mathtext)
metric_unit_map = {
    'AREA': 'm$^{2}$',
    'SHAPE': '–',
    'ENN': 'm',
    'AREA_MD': 'm$^{2}$',
    'SHAPE_MD': '–',
    'ENN_MD': 'm',
    'PLAND': '%',
    'LPI': '%',
    'NP': 'count'
}

# Metric description (what it measures)
metric_description_map = {
    'AREA': 'Patch size',
    'SHAPE': 'Patch shape complexity',
    'ENN': 'Patch isolation',
    'AREA_MD': 'Median patch size',
    'SHAPE_MD': 'Median patch shape complexity',
    'ENN_MD': 'Median patch isolation',
    'PLAND': 'Share of the 500 m² limit region occupied by seagrass',
    'LPI': 'Dominance of the largest patch',
    'NP': 'Patch abundance'
}
