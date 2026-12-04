import os
import papermill as pm
from utils import sites, runs_dir

# Leave-one-site-out: train on three sites and map the fourth
for site in sites:
    training = [s for s in sites if s != site]
    print(f"Leaving out {site}, training with {training}")
    pm.execute_notebook(
        '2_model_training_inference.ipynb',
        os.path.join(runs_dir, f'run_loo_{site}.ipynb'),
        parameters={'training_sites': training, 'mapping_sites': [site],
                    'model_name': f'loo_model_{site}', 'model_type': 'loo', 'retrain': True},
        iopub_timeout=600   # the tile-cutting cell prints many progress updates
    )
