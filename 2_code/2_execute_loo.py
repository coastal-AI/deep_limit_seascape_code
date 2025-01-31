import papermill as pm

# Define the path of the notebook and output directory
input_notebook = 'b_class_pytorch_all.ipynb'

# List of parameter values you want to run the notebook with
regions = ['20230329_FRAILE_AUV','20231017_TABARCA_AUV','20231018_ALICANTE_AUV','20231031_VIRGEN_AUV']
modelnames = ['resnet']
patch_sizes = [60]
strides_training = [5]
stride_testing = 5

for modelname in modelnames:
    for patch_size in patch_sizes:
        for stride_training in strides_training: 
            #I want to perform a leave-one-out cross-validation
            for region in regions:
                regions_test = [region]
                regions_train = [x for x in regions if x != region]
        
                print("Executing with patch_size %d, stride training %d and stride testing %d with model %s" % (patch_size,stride_training,stride_testing,modelname))
                print("Testing with region %s" % region)
                print("Training with regions %s" % regions_train)
                # Define the output notebook path based on the parameter value
                output_notebook = f'../3_results/output_notebook_rt{region}_ps{patch_size}_str{stride_training}_sts{stride_testing}_{modelname}.ipynb'
                
                # Execute the notebook with the current parameter value
                pm.execute_notebook(
                    input_notebook,
                    output_notebook,
                    parameters={'training_prefix':'loo_'+region,'base_dirs_train': regions_train, 'base_dirs_test':regions_test , 'patch_size': patch_size, 'stride_training':stride_training,'stride_testing': stride_testing, 'modelname':modelname}
                )
