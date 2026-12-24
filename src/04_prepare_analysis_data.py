from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

cleaned_file = (
    PROJECT_ROOT
    / "data"
    / "cleaned"
    / "diabetic_data_cleaned.csv"
)

cleaned_folder = PROJECT_ROOT / "data" / "cleaned"
documentation_folder = PROJECT_ROOT / "documentation"

analysis_ready_file = (
    cleaned_folder
    / "diabetic_data_analysis_ready.csv"
)

decision_log_file = (
    documentation_folder
    / "analysis_preparation_log.csv"
)

# --------------------------------------------------
# 2. Load cleaned data
# --------------------------------------------------

df = pd.read_csv(cleaned_file, low_memory=False)

print("Cleaned dataset loaded.")
print("Original rows:", len(df))
print("Original columns:", len(df.columns))

# --------------------------------------------------
# 3. Remove columns with excessive missing values
# --------------------------------------------------

columns_to_exclude = [
    "weight",
    "max_glu_serum",
    "A1Cresult",
    "medical_specialty",
    "payer_code"
]

existing_columns_to_exclude = [
    column for column in columns_to_exclude
    if column in df.columns
]

df = df.drop(columns=existing_columns_to_exclude)

print("\nColumns excluded:")
for column in existing_columns_to_exclude:
    print("-", column)

# --------------------------------------------------
# 4. Replace limited categorical missing values
# --------------------------------------------------

categorical_columns_to_fill = [
    "race",
    "diag_1",
    "diag_2",
    "diag_3"
]

for column in categorical_columns_to_fill:
    if column in df.columns:
        df[column] = df[column].fillna("Unknown")

print("\nMissing categorical values replaced with 'Unknown'.")

# --------------------------------------------------
# 5. Check remaining missing values
# --------------------------------------------------

remaining_missing = df.isna().sum()
remaining_missing = remaining_missing[
    remaining_missing > 0
].sort_values(ascending=False)

# --------------------------------------------------
# 6. Save analysis-ready data
# --------------------------------------------------

df.to_csv(analysis_ready_file, index=False)

# --------------------------------------------------
# 7. Create preparation log
# --------------------------------------------------

preparation_log = pd.DataFrame({
    "action": [
        "Input file",
        "Original rows",
        "Original columns",
        "Columns excluded due to excessive missingness",
        "Categorical columns filled with Unknown",
        "Final rows",
        "Final columns",
        "Remaining missing-value columns",
        "Total remaining missing values"
    ],
    "result": [
        str(cleaned_file),
        len(pd.read_csv(cleaned_file, low_memory=False)),
        len(pd.read_csv(cleaned_file, low_memory=False).columns),
        ", ".join(existing_columns_to_exclude),
        ", ".join(categorical_columns_to_fill),
        len(df),
        len(df.columns),
        ", ".join(remaining_missing.index.tolist())
        if len(remaining_missing) > 0
        else "None",
        int(df.isna().sum().sum())
    ]
})

preparation_log.to_csv(decision_log_file, index=False)

# --------------------------------------------------
# 8. Print summary
# --------------------------------------------------

print("\nAnalysis-ready dataset created successfully!")
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Remaining missing values:", int(df.isna().sum().sum()))

if len(remaining_missing) > 0:
    print("\nRemaining missing values by column:")
    print(remaining_missing)

print("\nSaved analysis-ready dataset at:")
print(analysis_ready_file)

print("\nSaved preparation log at:")
print(decision_log_file)