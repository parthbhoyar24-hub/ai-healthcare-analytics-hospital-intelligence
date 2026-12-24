# Missing-Value Decisions

## Columns Excluded from the Core Analysis

The following columns contain excessive missing values and will not be used in the core machine-learning model:

- weight
- max_glu_serum
- A1Cresult
- medical_specialty
- payer_code

These columns are retained in the original and structurally cleaned datasets for transparency. They are excluded because their high missingness may reduce analytical reliability.

## Columns Assigned an Unknown Category

The following columns contain limited missing values:

- race
- diag_1
- diag_2
- diag_3

Their missing values will be represented as `Unknown` instead of deleting the records.

## Reason for This Approach

Rows are not deleted because every hospital encounter may contain useful information. Columns with excessive missingness are excluded from the core model, while columns with limited missingness are retained using an explicit `Unknown` category.

Missingness may reflect how healthcare information was recorded and should not automatically be interpreted as a patient characteristic.

## Important Limitation

The dataset does not provide complete information for every clinical or administrative field. Therefore, model results may be affected by missing data and historical data-collection practices.