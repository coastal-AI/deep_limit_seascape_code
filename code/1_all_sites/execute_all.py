import papermill as pm

# Define the path of the notebook and output directory
input_notebook = 'b_class_pytorch_all.ipynb'

# List of parameter values you want to run the notebook with
region_values = ['1_Tabarca', '2_Fraile', '3_Alicante', '4_Virgen']
modelnames = ['resnet','simplecnn']
patch_sizes = [28]
strides = [3,7,14,28]

for modelname in modelnames:
    for region in region_values:
        for patch_size in patch_sizes:
            for stride in strides: 
                print("Executing region %s with patch_size %d and stride %d with model %s" % (region, patch_size,stride,modelname))
                # Define the output notebook path based on the parameter value
                output_notebook = f'{region}_results/output_notebook_{region}_ps{patch_size}_s{stride}_{modelname}.ipynb'
                
                # Execute the notebook with the current parameter value
                pm.execute_notebook(
                    input_notebook,
                    output_notebook,
                    parameters={'base_dirs_train': [region,], 'base_dirs_test':[region,] , 'patch_size': patch_size, 'stride': stride, 'modelname':modelname}
                )
