import json
import os
import sys

def run_notebook(notebook_path):
    print(f"Running notebook: {notebook_path}")
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # Dictionary to maintain state between cells (mocking kernel state)
    context = {} 
    
    # Pre-populate context with necessary imports if needed, though most should be in cells
    # Also need to handle standard library imports if they are implicit, but they are explicit usually.
    
    failed = False
    
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            
            # Skip empty cells
            if not source.strip():
                continue
                
            # Skip cells that are entirely commented out
            lines = source.splitlines()
            if all(line.strip().startswith('#') or not line.strip() for line in lines):
                continue

            try:
                # Remove magics for simple execution
                code_lines = [line for line in lines if not line.strip().startswith('%') and not line.strip().startswith('!')]
                code = "\n".join(code_lines)
                
                # Execute the code
                exec(code, context)
                
            except Exception as e:
                print(f"  [ERROR] Cell {i} failed: {e}")
                print(f"  Code causing error:\n{source}")
                failed = True
                # Break on first failure or continue? Let's continue to see all errors
                # break 

    if not failed:
        print(f"  [SUCCESS] Notebook {notebook_path} ran successfully without errors.")
    else:
        print(f"  [FAILURE] Notebook {notebook_path} encountered errors.")

if __name__ == "__main__":
    # Base directory
    base_dir = r'c:\project\NM\Module 02 - Code Notebook and Dependencies'
    
    nb1 = os.path.join(base_dir, '01_notebook_errors.ipynb')
    nb2 = os.path.join(base_dir, '02_data_and_ml_errors.ipynb')
    
    if os.path.exists(nb1):
        run_notebook(nb1)
    else:
        print(f"Notebook not found: {nb1}")
        
    if os.path.exists(nb2):
        run_notebook(nb2)
    else:
        print(f"Notebook not found: {nb2}")
