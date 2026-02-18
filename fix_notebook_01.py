import json
import os

file_path = r'c:\project\NM\Module 02 - Code Notebook and Dependencies\01_notebook_errors.ipynb'

with open(file_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source_lines = cell['source']
        new_source = []
        
        # Turn list of lines into single string for check, but process line by line or block
        full_text = "".join(source_lines)
        
        if "def greet(name):" in full_text:
            # Fix indentation
            new_source = [
                "def greet(name):\n",
                "    print(f\"Hello, {name}!\")  # Fixed Indentation\n",
                "\n",
                "greet(\"Alice\")"
            ]
        
        elif "# Run this cell SECOND" in full_text:
            # Comment out the failing access
            new_source = ["# " + line for line in source_lines]
            
        elif "os.chdir" in full_text:
            # Comment out directory change to avoid breaking subsequent cells
            new_source = ["# " + line if not line.startswith("#") else line for line in source_lines]
            new_source.insert(0, "# commented out os.chdir to prevent path errors in script run\n")
            
        elif "pd.read_csv('sample_data.csv')" in full_text:
             new_source = ["# " + line if not line.startswith("#") else line for line in source_lines]
             new_source.append("\n# Fixed path:\nimport pandas as pd\npd.read_csv('data/sample_data.csv')")
             
        elif "pd.read_csv('data/Sample_Data.csv')" in full_text:
             new_source = ["# " + line if not line.startswith("#") else line for line in source_lines]
        
        elif "pd.read_csv('data/wrong_format.txt')" in full_text:
             new_source = ["# " + line if not line.startswith("#") else line for line in source_lines]
             
        elif "import nomodulelikethis" in full_text:
             new_source = ["# " + line for line in source_lines]
             
        elif "sys.path.append('fake_modules')" in full_text:
             new_source = ["# " + line for line in source_lines]
             
        else:
            new_source = source_lines
            
        cell['source'] = new_source

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
