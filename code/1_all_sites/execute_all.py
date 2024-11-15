import papermill as pm

# Define the path of the notebook and output directory
input_notebook = 'b_class_pytorch.ipynb'
output_dir = 'output/'

# List of parameter values you want to run the notebook with
region_values = ['1_Tabarca', '2_Fraile', '3_Alicante', '4_Virgen']
patch_sizes = [10, 14, 28]

for region in region_values:
    for patch_size in patch_sizes:
        print("Executing region %s with patch_size %d" % (region, patch_size))
        # Define the output notebook path based on the parameter value
        output_notebook = f'{output_dir}/output_notebook_{region}_{patch_size}.ipynb'
        
        # Execute the notebook with the current parameter value
        pm.execute_notebook(
            input_notebook,
            output_notebook,
            parameters={'base_dir': region+'_data', 'patch_size': patch_size}
        )
