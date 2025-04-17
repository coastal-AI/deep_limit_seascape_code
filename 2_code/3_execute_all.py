import papermill as pm

# Define the path of the notebook and output directory
input_notebook = 'b_class_pytorch_all.ipynb'

# List of parameter values you want to run the notebook with
region_values = ['20230329_FRAILE_AUV','20231017_TABARCA_AUV','20231018_ALICANTE_AUV','20231031_VIRGEN_AUV']
modelnames = ['resnet']
patch_sizes = [60]
strides_training = [5]
stride_testing = 5
training_prefix = 'general_model_v3'

for modelname in modelnames:
    for patch_size in patch_sizes:
        for stride_training in strides_training: 
            print("Executing with patch_size %d, stride training %d and stride testing %d with model %s" % (patch_size,stride_training,stride_testing,modelname))
            # Define the output notebook path based on the parameter value
            output_notebook = f'../3_results/output_notebook_general_ps{patch_size}_str{stride_training}_sts{stride_testing}_{modelname}.ipynb'
            
            # Execute the notebook with the current parameter value
            pm.execute_notebook(
                input_notebook,
                output_notebook,
                parameters={'training_prefix':training_prefix,'base_dirs_train': region_values, 'base_dirs_test':region_values , 'patch_size': patch_size, 'stride_training':stride_training,'stride_testing': stride_testing, 'modelname':modelname}
            )
