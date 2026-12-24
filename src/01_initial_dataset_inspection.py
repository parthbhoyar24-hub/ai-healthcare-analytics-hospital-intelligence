from pathlib import Path
import pandas as pd

# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# File locations
raw_file = PROJECT_ROOT / "data" / "raw" / "diabetic_data.csv"
documentation_folder = PROJECT_ROOT / "documentation"
documentation_folder.mkdir(exist_ok=True)

# Load the dataset
df = pd.read_csv(raw_file, na_values=["?"], low_memory=False)
# df = pd.read_csv(raw_file, na_values=["?"])

print("Dataset loaded successfully!")

# Basic shape
print("\nDataset shape:")
print(df.shape)

# Rows and columns
print("\nNumber of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

# Column names
print("\nColumn names:")
for column in df.columns:
    print(column)

# Data types
print("\nData types:")
print(df.dtypes)

# Missing values
missing_values = df.isnull().sum().sort_values(ascending=False)

print("\nTop missing-value columns:")
print(missing_values.head(15))

# Duplicate rows
print("\nExact duplicate rows:", df.duplicated().sum())

# Unique encounters and patients
print("\nUnique encounters:", df["encounter_id"].nunique())
print("Unique patients:", df["patient_nbr"].nunique())

# Readmission distribution
print("\nReadmission distribution:")
print(df["readmitted"].value_counts(dropna=False))

# Save initial profile
profile = pd.DataFrame({
    "column_name": df.columns,
    "data_type": df.dtypes.astype(str).values,
    "missing_values": df.isnull().sum().values,
    "unique_values": df.nunique().values
})

profile_file = documentation_folder / "raw_data_profile.csv"
profile.to_csv(profile_file, index=False)

print("\nInitial profile saved to:")
print(profile_file)