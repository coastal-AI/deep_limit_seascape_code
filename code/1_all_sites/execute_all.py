import papermill as pm

# Define the path of the notebook and output directory
input_notebook = 'b_class_pytorch.ipynb'
output_dir = 'output/'

# List of parameter values you want to run the notebook with
parameter_values = ['1_Tabarca', '2_Fraile', '3_Alicante', '4_Virgen']

for value in parameter_values:
    print("Executing %s" % value)
    # Define the output notebook path based on the parameter value
    output_notebook = f'{output_dir}/output_notebook_{value}.ipynb'
    
    # Execute the notebook with the current parameter value
    pm.execute_notebook(
        input_notebook,
        output_notebook,
        parameters={'base_dir': value+'_data'}
    )
