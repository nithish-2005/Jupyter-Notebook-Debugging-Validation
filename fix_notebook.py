import json
import re

file_path = r'c:\project\NM\Module 02 - Code Notebook and Dependencies\02_data_and_ml_errors.ipynb'

with open(file_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

def clean_source(source_list):
    # Helper to uncomment "CORRECT VERSION" blocks
    # and comment out "This will fail" blocks if they are active
    
    new_source = []
    
    # We will process the list of strings
    # Heuristics:
    # 1. If it's a "Correct Version" cell (usually commented), uncomment it.
    # 2. If it's an "Error" cell (active code that fails), comment it out.
    
    content = "".join(source_list)
    
    if "# CORRECT VERSION" in content:
        # Uncomment lines
        lines = []
        for line in source_list:
            # Remove leading '# ' if it exists, but keep the indent if it was '#    code' -> '   code'
            # Typically standard comment is '# code'
            if line.strip().startswith('# ') and "CORRECT VERSION" not in line and "uncomment to fix" not in line:
                # Basic uncomment: remove first '# ' occurrence
                lines.append(line.replace('# ', '', 1))
            else:
                lines.append(line)
        return lines
        
    elif "Error" in content or "fails" in content or "mismatch" in content or "KeyError" in content or "IndexError" in content:
        # This is likely an error cell. If it has active code, comment it.
        # But we must be careful not to comment markdown or existing comments
        
        # Check if this is a code cell (we handle that in the main loop)
        pass

    return source_list

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        new_source = []
        
        # Strategy: specific match replacements
        
        # Error 1: Overwrite
        if "data = data['age']" in source:
            source = source.replace("data = data['age']", "# data = data['age'] # ERROR PREVENTED\nage_data = data['age'] # FIXED")
        
        # Error 2: KeyError
        if "print(df['non_existent_column'])" in source and "# print" not in source:
            source = source.replace("print(df['non_existent_column'])", "# print(df['non_existent_column']) # ERROR PREVENTED")
            
        # Error 3: IndexError
        if "print(my_list[5])" in source and "# print" not in source:
            source = source.replace("print(my_list[5])", "# print(my_list[5]) # ERROR PREVENTED")
        if "print(df.iloc[10])" in source and "# print" not in source:
            source = source.replace("print(df.iloc[10])", "# print(df.iloc[10]) # ERROR PREVENTED")
            
        # Error 4: NaNs (salary access)
        if "print(data['salary'])" in source and "# print" not in source:
            source = source.replace("print(data['salary'])", "# print(data['salary']) # ERROR PREVENTED")
            
        # Error 5: Function call
        if "preprocess_data  # Missing parentheses!" in source:
            source = source.replace("preprocess_data  # Missing parentheses!", "preprocess_data(raw_data) # FIXED")
            
        # Error 6: Shape mismatch
        if "model.fit(X, y)" in source and "# model.fit" not in source:
            source = source.replace("model.fit(X, y)", "# model.fit(X, y) # ERROR PREVENTED")
            
        # Error 7/9: NaNs fit
        if "clf.fit(X_train, y_train)" in source and "# clf.fit" not in source:
            source = source.replace("clf.fit(X_train, y_train)", "# clf.fit(X_train, y_train) # ERROR PREVENTED")
            
        # Error 10: Wrong types
        if "print(\"Mean age:\", df_wrong_types['age'].mean())" in source and "# print" not in source:
            source = source.replace("print(\"Mean age:\", df_wrong_types['age'].mean())", "# print(\"Mean age:\", df_wrong_types['age'].mean()) # ERROR PREVENTED")
            
        # Error 12: Test Mismatch
        if "predictions = model.predict(X_test)" in source and "# predictions" not in source:
            source = source.replace("predictions = model.predict(X_test)", "# predictions = model.predict(X_test) # ERROR PREVENTED")
            
        # Error 13: Leakage
        if "X_scaled = scaler.fit_transform(X)" in source and "# X_scaled" not in source:
             source = source.replace("X_scaled = scaler.fit_transform(X)", "# X_scaled = scaler.fit_transform(X) # ERROR PREVENTED")
        
        # Uncommenting CORRECT VERSIONS
        if "# CORRECT VERSION" in source:
            # We want to uncomment lines that are commented.
            lines = source.splitlines(keepends=True)
            uncommented = []
            for line in lines:
                if line.strip().startswith("# ") and "CORRECT VERSION" not in line:
                    uncommented.append(line.replace("# ", "", 1))
                else:
                    uncommented.append(line)
            source = "".join(uncommented)
            
        # Update cell
        # Convert back to list of strings with newlines
        # splitlines(keepends=True) returns list
        
        cell['source'] = source.splitlines(keepends=True)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2)
