import pandas as pd
import os

# Define the file path
csv_path = r'data/sample_data_processed_20260218_191939.csv'

print(f"Loading data from: {csv_path}")

try:
    # Read the CSV file into a DataFrame
    df = pd.read_csv(csv_path)
    
    # Display the DataFrame
    print("\n--- Data Content ---")
    print(df)
    print("\n--- Data Info ---")
    print(df.info())
    
except FileNotFoundError:
    print(f"Error: File not found at {csv_path}")
except Exception as e:
    print(f"An error occurred: {e}")
