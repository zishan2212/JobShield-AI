import kagglehub
import shutil
from pathlib import Path

# Download dataset
path = kagglehub.dataset_download(
    "shivamb/real-or-fake-fake-jobposting-prediction"
)

print("Downloaded location:", path)

# Search for CSV files, including subfolders
download_folder = Path(path)
csv_files = list(download_folder.rglob("*.csv"))

# Create local datasets folder
destination_folder = Path("datasets")
destination_folder.mkdir(exist_ok=True)

if csv_files:
    for file in csv_files:
        destination = destination_folder / file.name
        shutil.copy2(file, destination)
        print("Successfully copied:", destination)
else:
    print("No CSV files found!")
    print("Files available:", list(download_folder.rglob("*")))

    import pandas as pd

# Load dataset
df = pd.read_csv("datasets/fake_job_postings.csv")

# Display dataset information
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- FRAUD DISTRIBUTION ---")
print(df["fraudulent"].value_counts())