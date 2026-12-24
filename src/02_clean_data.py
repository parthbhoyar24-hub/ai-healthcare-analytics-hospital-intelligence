from pathlib import Path
import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

raw_file = PROJECT_ROOT / "data" / "raw" / "diabetic_data.csv"
cleaned_folder = PROJECT_ROOT / "data" / "cleaned"
documentation_folder = PROJECT_ROOT / "documentation"

cleaned_folder.mkdir(exist_ok=True)
documentation_folder.mkdir(exist_ok=True)

cleaned_file = cleaned_folder / "diabetic_data_cleaned.csv"
cleaning_log_file = documentation_folder / "cleaning_log.csv"

# --------------------------------------------------
# 2. Load raw data
# --------------------------------------------------

df = pd.read_csv(
    raw_file,
    na_values=["?"],
    low_memory=False
)

original_rows = len(df)
original_columns = len(df.columns)
original_missing_values = int(df.isna().sum().sum())

print("Raw dataset loaded successfully!")
print("Original rows:", original_rows)
print("Original columns:", original_columns)
print("Original missing values:", original_missing_values)

# --------------------------------------------------
# 3. Standardize text columns
# --------------------------------------------------

text_columns = df.select_dtypes(include=["object"]).columns

for column in text_columns:
    df[column] = df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

print("Text values standardized.")

# --------------------------------------------------
# 4. Convert numeric columns to numeric data types
# --------------------------------------------------

numeric_columns = [
    "encounter_id",
    "patient_nbr",
    "admission_type_id",
    "discharge_disposition_id",
    "admission_source_id",
    "time_in_hospital",
    "num_lab_procedures",
    "num_procedures",
    "num_medications",
    "number_outpatient",
    "number_emergency",
    "number_inpatient",
    "number_diagnoses"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

print("Numeric columns converted.")

# --------------------------------------------------
# 5. Check exact duplicate rows
# --------------------------------------------------

duplicate_rows = int(df.duplicated().sum())

if duplicate_rows > 0:
    df = df.drop_duplicates().copy()

print("Exact duplicate rows found:", duplicate_rows)
print("Exact duplicates removed:", duplicate_rows)

# --------------------------------------------------
# 6. Validate encounter and patient identifiers
# --------------------------------------------------

duplicate_encounter_ids = int(df["encounter_id"].duplicated().sum())
missing_encounter_ids = int(df["encounter_id"].isna().sum())
missing_patient_ids = int(df["patient_nbr"].isna().sum())

print("Duplicate encounter IDs:", duplicate_encounter_ids)
print("Missing encounter IDs:", missing_encounter_ids)
print("Missing patient IDs:", missing_patient_ids)

# --------------------------------------------------
# 7. Create readmission target
# --------------------------------------------------

# Positive class:
# 1 = readmitted within 30 days
# 0 = not readmitted within 30 days

df["readmission_30d"] = np.where(
    df["readmitted"] == "<30",
    1,
    0
)

print("Created readmission_30d target column.")

# --------------------------------------------------
# 8. Create an explanatory readmission group
# --------------------------------------------------

df["readmission_group"] = df["readmitted"].map({
    "NO": "No Readmission",
    ">30": "Readmitted After 30 Days",
    "<30": "Readmitted Within 30 Days"
})

print("Created readmission_group column.")

# --------------------------------------------------
# 9. Save cleaned data
# --------------------------------------------------

df.to_csv(cleaned_file, index=False)

# --------------------------------------------------
# 10. Create cleaning log
# --------------------------------------------------

cleaning_log = pd.DataFrame({
    "check_or_action": [
        "Original rows",
        "Original columns",
        "Original missing values",
        "Question marks converted to missing values",
        "Text columns standardized",
        "Numeric columns converted",
        "Exact duplicate rows found",
        "Exact duplicate rows removed",
        "Duplicate encounter IDs",
        "Missing encounter IDs",
        "Missing patient IDs",
        "New readmission target created",
        "Final rows",
        "Final columns",
        "Final missing values"
    ],
    "result": [
        original_rows,
        original_columns,
        original_missing_values,
        "Yes",
        "Yes",
        "Yes",
        duplicate_rows,
        duplicate_rows,
        duplicate_encounter_ids,
        missing_encounter_ids,
        missing_patient_ids,
        "Yes",
        len(df),
        len(df.columns),
        int(df.isna().sum().sum())
    ]
})

cleaning_log.to_csv(cleaning_log_file, index=False)

# --------------------------------------------------
# 11. Print final summary
# --------------------------------------------------

print("\nCleaning completed successfully!")
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Final missing values:", int(df.isna().sum().sum()))
print("Cleaned file saved at:", cleaned_file)
print("Cleaning log saved at:", cleaning_log_file)

print("\nReadmission target distribution:")
print(df["readmission_30d"].value_counts())

print("\nReadmission group distribution:")
print(df["readmission_group"].value_counts())