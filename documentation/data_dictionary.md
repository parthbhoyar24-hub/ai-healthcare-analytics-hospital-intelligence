# Healthcare Dataset Data Dictionary

Dataset: Diabetes 130-US Hospitals for Years 1999–2008

## Patient and Encounter Information

| Column | Meaning |
|---|---|
| encounter_id | Unique identifier for each hospital encounter |
| patient_nbr | Unique identifier for each patient |
| race | Patient's recorded race |
| gender | Patient's recorded gender |
| age | Patient's age group |
| weight | Patient's weight category, when available |
| payer_code | Code representing the patient's payer or insurance |
| medical_specialty | Medical specialty involved in the encounter |

## Admission and Hospital Stay

| Column | Meaning |
|---|---|
| admission_type_id | Code representing the type of admission |
| discharge_disposition_id | Code representing the patient's discharge destination |
| admission_source_id | Code representing how the patient was admitted or referred |
| time_in_hospital | Number of days the patient stayed in the hospital |

The meanings of the ID columns are provided in IDS_mapping.csv.

## Procedures and Utilization

| Column | Meaning |
|---|---|
| num_lab_procedures | Number of laboratory procedures performed |
| num_procedures | Number of non-laboratory procedures performed |
| num_medications | Number of medications administered |
| number_outpatient | Number of outpatient visits in the previous year |
| number_emergency | Number of emergency visits in the previous year |
| number_inpatient | Number of inpatient visits in the previous year |
| number_diagnoses | Number of diagnoses recorded for the encounter |

## Diagnosis Information

| Column | Meaning |
|---|---|
| diag_1 | Primary diagnosis code |
| diag_2 | Secondary diagnosis code |
| diag_3 | Third diagnosis code |

Diagnosis codes will later be grouped into broader diagnosis categories for analysis.

## Laboratory Results

| Column | Meaning |
|---|---|
| max_glu_serum | Maximum glucose serum test result category |
| A1Cresult | HbA1c laboratory test result category |

These columns contain categorical values such as `None`, `Norm`, `>7` or `>8`.

## Diabetes Medication Information

| Column | Meaning |
|---|---|
| metformin | Change in metformin medication |
| repaglinide | Change in repaglinide medication |
| nateglinide | Change in nateglinide medication |
| chlorpropamide | Change in chlorpropamide medication |
| glimepiride | Change in glimepiride medication |
| acetohexamide | Change in acetohexamide medication |
| glipizide | Change in glipizide medication |
| glyburide | Change in glyburide medication |
| tolbutamide | Change in tolbutamide medication |
| pioglitazone | Change in pioglitazone medication |
| rosiglitazone | Change in rosiglitazone medication |
| acarbose | Change in acarbose medication |
| miglitol | Change in miglitol medication |
| troglitazone | Change in troglitazone medication |
| tolazamide | Change in tolazamide medication |
| examide | Recorded status of examide medication |
| citoglipton | Recorded status of citoglipton medication |
| insulin | Change in insulin medication |
| glyburide-metformin | Change in combined glyburide-metformin medication |
| glipizide-metformin | Change in combined glipizide-metformin medication |
| glimepiride-pioglitazone | Change in combined glimepiride-pioglitazone medication |
| metformin-rosiglitazone | Change in combined metformin-rosiglitazone medication |
| metformin-pioglitazone | Change in combined metformin-pioglitazone medication |

Medication values generally indicate whether the medication was not used, unchanged, increased, decreased or newly prescribed.

## Medication and Readmission Outcome

| Column | Meaning |
|---|---|
| change | Indicates whether the patient's diabetes medication was changed |
| diabetesMed | Indicates whether the patient was prescribed diabetes medication |
| readmitted | Indicates whether the patient was readmitted and when |

The `readmitted` column contains:

- `NO`: The patient was not readmitted
- `>30`: The patient was readmitted after 30 days
- `<30`: The patient was readmitted within 30 days

For machine learning, `<30` will be treated as the positive readmission class.

## Important Data Limitation

This dataset contains hospital encounter records, not complete longitudinal medical histories. It should be used for educational healthcare analytics and operational analysis, not medical diagnosis or treatment recommendations.