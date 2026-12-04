import os
import papermill as pm
from utils import sites, runs_dir

# Full model: train on all sites and map all sites
pm.execute_notebook(
    '2_model_training_inference.ipynb',
    os.path.join(runs_dir, 'run_full.ipynb'),
    parameters={'training_sites': sites, 'mapping_sites': sites,
                'model_name': 'full_model', 'model_type': 'full', 'retrain': True},
    iopub_timeout=600   # the tile-cutting cell prints many progress updates
)
