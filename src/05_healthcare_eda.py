from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------
# 1. Define paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

input_file = (
    PROJECT_ROOT
    / "data"
    / "cleaned"
    / "diabetic_data_analysis_ready.csv"
)

output_folder = PROJECT_ROOT / "assets" / "eda"
output_folder.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Load data
# --------------------------------------------------

df = pd.read_csv(input_file, low_memory=False)

print("Analysis-ready dataset loaded.")
print("Rows:", len(df))
print("Columns:", len(df.columns))

sns.set_theme(style="whitegrid")

# --------------------------------------------------
# 3. Readmission distribution
# --------------------------------------------------

readmission_counts = df["readmission_group"].value_counts()

plt.figure(figsize=(8, 5))
sns.barplot(
    x=readmission_counts.index,
    y=readmission_counts.values
)
plt.title("Readmission Distribution")
plt.xlabel("Readmission Group")
plt.ylabel("Number of Encounters")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output_folder / "readmission_distribution.png", dpi=300)
plt.close()

# --------------------------------------------------
# 4. Readmission rate by age group
# --------------------------------------------------

age_order = [
    "[0-10)", "[10-20)", "[20-30)", "[30-40)", "[40-50)",
    "[50-60)", "[60-70)", "[70-80)", "[80-90)", "[90-100)"
]

age_summary = (
    df.groupby("age", observed=False)
    .agg(
        total_encounters=("encounter_id", "count"),
        readmitted_within_30_days=("readmission_30d", "sum")
    )
    .reset_index()
)

age_summary["readmission_rate"] = (
    age_summary["readmitted_within_30_days"]
    / age_summary["total_encounters"]
    * 100
)

age_summary["age"] = pd.Categorical(
    age_summary["age"],
    categories=age_order,
    ordered=True
)

age_summary = age_summary.sort_values("age")

plt.figure(figsize=(10, 5))
sns.barplot(
    data=age_summary,
    x="age",
    y="readmission_rate"
)
plt.title("30-Day Readmission Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Readmission Rate (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output_folder / "readmission_by_age.png", dpi=300)
plt.close()

# --------------------------------------------------
# 5. Hospital stay distribution
# --------------------------------------------------

plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="time_in_hospital",
    bins=14,
    discrete=True
)
plt.title("Distribution of Hospital Stay Length")
plt.xlabel("Days in Hospital")
plt.ylabel("Number of Encounters")
plt.tight_layout()
plt.savefig(output_folder / "hospital_stay_distribution.png", dpi=300)
plt.close()

# --------------------------------------------------
# 6. Readmission rate by length of stay
# --------------------------------------------------

df["stay_group"] = pd.cut(
    df["time_in_hospital"],
    bins=[0, 3, 7, 14],
    labels=["1-3 days", "4-7 days", "8-14 days"]
)

stay_summary = (
    df.groupby("stay_group", observed=False)
    .agg(
        total_encounters=("encounter_id", "count"),
        readmitted_within_30_days=("readmission_30d", "sum")
    )
    .reset_index()
)

stay_summary["readmission_rate"] = (
    stay_summary["readmitted_within_30_days"]
    / stay_summary["total_encounters"]
    * 100
)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=stay_summary,
    x="stay_group",
    y="readmission_rate"
)
plt.title("30-Day Readmission Rate by Length of Stay")
plt.xlabel("Length-of-Stay Group")
plt.ylabel("Readmission Rate (%)")
plt.tight_layout()
plt.savefig(output_folder / "readmission_by_stay_group.png", dpi=300)
plt.close()

# --------------------------------------------------
# 7. Previous inpatient visits and readmission
# --------------------------------------------------

inpatient_summary = (
    df.groupby("number_inpatient")
    .agg(
        total_encounters=("encounter_id", "count"),
        readmitted_within_30_days=("readmission_30d", "sum")
    )
    .reset_index()
)

inpatient_summary["readmission_rate"] = (
    inpatient_summary["readmitted_within_30_days"]
    / inpatient_summary["total_encounters"]
    * 100
)

inpatient_summary = inpatient_summary[
    inpatient_summary["total_encounters"] >= 100
]

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=inpatient_summary,
    x="number_inpatient",
    y="readmission_rate",
    marker="o"
)
plt.title("30-Day Readmission Rate by Previous Inpatient Visits")
plt.xlabel("Previous Inpatient Visits")
plt.ylabel("Readmission Rate (%)")
plt.tight_layout()
plt.savefig(output_folder / "readmission_by_previous_inpatient.png", dpi=300)
plt.close()

# --------------------------------------------------
# 8. Save summary tables
# --------------------------------------------------

age_summary.to_csv(
    output_folder / "age_readmission_summary.csv",
    index=False
)

stay_summary.to_csv(
    output_folder / "stay_readmission_summary.csv",
    index=False
)

inpatient_summary.to_csv(
    output_folder / "inpatient_readmission_summary.csv",
    index=False
)

print("\nEDA completed successfully.")
print("Charts and summary files saved to:")
print(output_folder)