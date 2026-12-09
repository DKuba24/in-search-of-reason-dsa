"""
merger.py

Merges the partial .csv files of ONE platform into a single .csv file,
keeping only the columns listed in `columns` below.

HOW TO USE
  1. Create a folder for one platform and put merger.py in it.
  2. Inside it create a subfolder called "data" and put there the partial .csv
     files extracted from the archives downloaded with Statement_downloader.py.
  3. Run:  python merger.py
  4. The result is PlatformData.csv. Rename it to the name the notebook expects
     (e.g. RedditData.csv) and place it next to the notebook before running it.
"""
import os
import pandas as pd

# Directory containing the CSV files
csv_dir = './data'
# Output file
output_file = './PlatformData.csv'

# Limited list of columns to load.
# NOTE: 'category' is not used in any of the analyses and can be removed from this list to save memory.
# The 2024 study files were merged with a slightly different list (see README, section "Data").
columns = ['decision_ground',
        'decision_ground_reference_url',
        'illegal_content_legal_ground',
        'illegal_content_explanation',
        'incompatible_content_ground',
        'incompatible_content_explanation',
        'incompatible_content_illegal',
        'decision_facts',
        'category',
        'automated_detection',
        'automated_decision']

# List to hold DataFrames
data_frames = []

# Iterate through all files in the directory
for file in os.listdir(csv_dir):
    if file.endswith('.csv'):
        file_path = os.path.join(csv_dir, file)
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path, usecols=columns, dtype='category')
        # Append the DataFrame to the list
        data_frames.append(df)
        print(f'{file} added')

# Concatenate all DataFrames
print('Concatenating now...')
merged_df = pd.concat(data_frames, ignore_index=True)

# Write the concatenated DataFrame to a new CSV file
merged_df.to_csv(output_file, index=False)

print(f'Merged {len(data_frames)} files into {output_file}')
