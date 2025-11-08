"""
This script merges all CSV files in the specified folder into a single DataFrame. 
You can import this funtion with `from one_file import merge_csv_folder`
"""
import os
import pandas as pd

def merge_csv_folder(folder_path):
    """Return a DataFrame merging all CSV files in the specified folder."""
    csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]
    dataframes = []

    for file in csv_files:
        file_path = os.path.join(folder_path, file)
        df = pd.read_csv(file_path)
        dataframes.append(df)

    merged_df = pd.concat(dataframes, ignore_index=True)
    print(f'Merged pd with len {len(merged_df)}')
    return merged_df
