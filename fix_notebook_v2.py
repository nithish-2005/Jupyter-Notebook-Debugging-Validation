import json
import os

file_path = r'c:\project\NM\Module 02 - Code Notebook and Dependencies\02_data_and_ml_errors.ipynb'

with open(file_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        new_source = []
        for line in cell['source']:
            # Fix Error 12: The print statement uses 'predictions' which is now undefined
            if 'print("Predictions:", predictions)' in line and not line.strip().startswith('#'):
                 new_source.append("# " + line)
            # Fix Error 13: The split uses 'X_scaled' which is now undefined
            elif 'train_test_split(X_scaled' in line and not line.strip().startswith('#'):
                 new_source.append("# " + line)
            else:
                 new_source.append(line)
        cell['source'] = new_source

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
