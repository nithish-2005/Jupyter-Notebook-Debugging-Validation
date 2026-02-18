import sys
import os

# Insert 'fake_modules' directory to the beginning of sys.path
# This forces Python to look in 'fake_modules' first when importing 'pandas'
sys.path.insert(0, 'fake_modules')

try:
    import pandas as pd
    print(f"Successfully imported pandas from: {pd.__file__}")
    
    print("\n--- Testing Fake Functions ---")
    print("Calling pd.DataFrame():")
    pd.DataFrame()
    
    print("\nCalling pd.read_csv():")
    pd.read_csv()
    
except Exception as e:
    print(f"An error occurred: {e}")
