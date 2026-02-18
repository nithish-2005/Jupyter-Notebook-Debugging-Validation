import json
path = r'c:\project\NM\Module 02 - Code Notebook and Dependencies\02_data_and_ml_errors.ipynb'
with open(path, 'r', encoding='utf-8') as f: nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        # Pass 1: Fix missed iloc
        for i in range(len(cell['source'])):
            if 'print(df.iloc[10])' in cell['source'][i] and not cell['source'][i].strip().startswith('#'):
                cell['source'][i] = "# " + cell['source'][i]
        
        # Pass 2: Fix indentation
        new_source = []
        for i, line in enumerate(cell['source']):
            new_source.append(line)
            clean_line = line.split('#')[0].strip()
            if clean_line.endswith(':'):
                if i + 1 < len(cell['source']):
                    next_line = cell['source'][i+1]
                    if next_line.strip().startswith('#') or not next_line.strip():
                        # Detect indent
                        indent_len = len(line) - len(line.lstrip())
                        new_source.append(" " * (indent_len + 4) + "pass\n")
        cell['source'] = new_source

with open(path, 'w', encoding='utf-8') as f: json.dump(nb, f, indent=1)
