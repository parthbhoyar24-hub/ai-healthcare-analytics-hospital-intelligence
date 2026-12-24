from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

raw_file = PROJECT_ROOT / "data" / "raw" / "diabetic_data.csv"
cleaned_file = PROJECT_ROOT / "data" / "cleaned" / "diabetic_data_cleaned.csv"
documentation_folder = PROJECT_ROOT / "documentation"

# --------------------------------------------------
# 2. Load raw and cleaned datasets
# --------------------------------------------------

raw_df = pd.read_csv(
    raw_file,
    na_values=["?"],
    low_memory=False
)

cleaned_df = pd.read_csv(
    cleaned_file,
    low_memory=False
)

print("Raw and cleaned datasets loaded.")

# --------------------------------------------------
# 3. Create validation checks
# --------------------------------------------------

validation_results = []

def add_check(check_name, result, status, explanation):
    validation_results.append({
        "check_name": check_name,
        "result": result,
        "status": status,
        "explanation": explanation
    })

# Row count check
row_count_match = len(raw_df) == len(cleaned_df)

add_check(
    "Row count preserved",
    f"Raw: {len(raw_df)}, Cleaned: {len(cleaned_df)}",
    "PASS" if row_count_match else "FAIL",
    "The cleaning process should not unexpectedly remove valid records."
)

# Original columns preserved
original_columns_preserved = set(raw_df.columns).issubset(set(cleaned_df.columns))

add_check(
    "Original columns preserved",
    original_columns_preserved,
    "PASS" if original_columns_preserved else "FAIL",
    "All original columns should remain in the cleaned dataset."
)

# New columns check
new_columns_present = (
    "readmission_30d" in cleaned_df.columns
    and "readmission_group" in cleaned_df.columns
)

add_check(
    "New analytical columns created",
    new_columns_present,
    "PASS" if new_columns_present else "FAIL",
    "The readmission target and explanatory group should exist."
)

# Exact duplicate check
exact_duplicates = int(cleaned_df.duplicated().sum())

add_check(
    "Exact duplicate rows",
    exact_duplicates,
    "PASS" if exact_duplicates == 0 else "REVIEW",
    "Exact duplicate rows should be investigated."
)

# Encounter ID uniqueness
duplicate_encounters = int(
    cleaned_df["encounter_id"].duplicated().sum()
)

add_check(
    "Duplicate encounter IDs",
    duplicate_encounters,
    "PASS" if duplicate_encounters == 0 else "FAIL",
    "Each encounter should have a unique encounter ID."
)

# Missing encounter IDs
missing_encounters = int(
    cleaned_df["encounter_id"].isna().sum()
)

add_check(
    "Missing encounter IDs",
    missing_encounters,
    "PASS" if missing_encounters == 0 else "FAIL",
    "Encounter IDs are required to identify hospital encounters."
)

# Missing patient IDs
missing_patients = int(
    cleaned_df["patient_nbr"].isna().sum()
)

add_check(
    "Missing patient IDs",
    missing_patients,
    "PASS" if missing_patients == 0 else "FAIL",
    "Patient IDs are required for patient-level analysis."
)

# Target values
valid_target_values = cleaned_df["readmission_30d"].isin([0, 1]).all()

add_check(
    "Readmission target values",
    "Only 0 and 1 found" if valid_target_values else "Invalid values found",
    "PASS" if valid_target_values else "FAIL",
    "The machine-learning target must be binary."
)

# Target consistency
expected_positive_count = (cleaned_df["readmitted"] == "<30").sum()
actual_positive_count = (cleaned_df["readmission_30d"] == 1).sum()

target_consistent = expected_positive_count == actual_positive_count

add_check(
    "Readmission target consistency",
    f"Expected: {expected_positive_count}, Actual: {actual_positive_count}",
    "PASS" if target_consistent else "FAIL",
    "All <30 records should be converted to target value 1."
)

# Readmission group missing values
missing_groups = int(
    cleaned_df["readmission_group"].isna().sum()
)

add_check(
    "Missing readmission groups",
    missing_groups,
    "PASS" if missing_groups == 0 else "FAIL",
    "Every readmission category should have a descriptive label."
)

# --------------------------------------------------
# 4. Save validation report
# --------------------------------------------------

validation_report = pd.DataFrame(validation_results)

validation_file = documentation_folder / "cleaned_validation_report.csv"
validation_report.to_csv(validation_file, index=False)

# --------------------------------------------------
# 5. Save missing-value report
# --------------------------------------------------

missing_report = pd.DataFrame({
    "column_name": cleaned_df.columns,
    "missing_values": cleaned_df.isna().sum().values,
    "missing_percentage": (
        cleaned_df.isna().mean().values * 100
    ).round(2)
})

missing_report = missing_report.sort_values(
    by="missing_values",
    ascending=False
)

missing_file = documentation_folder / "cleaned_missing_values_report.csv"
missing_report.to_csv(missing_file, index=False)

# --------------------------------------------------
# 6. Display results
# --------------------------------------------------

print("\nValidation Results:")
print(validation_report.to_string(index=False))

print("\nValidation report saved at:")
print(validation_file)

print("\nMissing-value report saved at:")
print(missing_file)