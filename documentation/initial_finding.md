# Initial Dataset Findings

## Dataset Size

The dataset contains 101,766 hospital encounters and 50 columns.

## Patient and Encounter Grain

Each row represents one hospital encounter. There are 101,766 unique encounters and 71,518 unique patients. Therefore, some patients have multiple encounters.

Repeated patients will not automatically be removed because they may represent valid hospital visits.

## Duplicate Records

There are no exact duplicate rows.

## Readmission Target

The dataset contains three readmission categories:

- NO: 54,864 records
- >30: 35,545 records
- <30: 11,357 records

For machine learning, `<30` will be treated as the positive class, representing readmission within 30 days.

## Missing Values

The highest missing-value columns are:

- weight
- max_glu_serum
- A1Cresult
- medical_specialty
- payer_code

Missing values will be investigated before deciding whether to remove, group or impute the columns.

## Initial Data Quality Conclusion

The dataset is suitable for healthcare analytics, readmission analysis and machine learning. Further cleaning and validation are required before modelling.