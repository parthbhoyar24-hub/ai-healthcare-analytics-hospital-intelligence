# AI-Powered Healthcare Analytics and Hospital Operational Intelligence

An end-to-end healthcare analytics project analyzing hospital encounter data to understand patterns associated with 30-day readmission.

## Live Application

[Open the Streamlit Operational Dashboard](https://ai-healthcare-analytics-hospital-intelligence-fuuqwnxixlsh664h.streamlit.app/)

## Project Objective

The project analyzes hospital encounter data to identify:

- 30-day readmission patterns
- Age-group differences
- Length-of-stay patterns
- Previous inpatient-utilization patterns
- Gender and race-group patterns
- Machine-learning model performance
- Fairness and responsible-AI considerations
- Illustrative operational ROI scenarios

## Dataset

**Diabetes 130-US Hospitals for Years 1999–2008**

- Original records: 101,766
- Original columns: 50
- Analysis-ready columns: 47
- Unique patients: 71,518
- Unique encounters: 101,766

## Key Findings

- Total encounters: 101,766
- Readmitted within 30 days: 11,357
- 30-day readmission rate: 11.16%
- Average hospital stay: 4.40 days
- Median hospital stay: 4 days
- Average lab procedures: 43.10
- Average medications: 16.02

The `[20-30)` age group had the highest observed readmission rate at approximately 14.24%.

The `8-14 days` length-of-stay group had the highest observed readmission rate at approximately 13.37%.

## Machine Learning

The project used a patient-wise train/test split to prevent the same patient from appearing in both datasets.

Models evaluated:

- Dummy Classifier
- Logistic Regression
- Random Forest

Random Forest test metrics:

- Accuracy: 0.67
- Precision: 0.16
- Recall: 0.52
- F1-score: 0.25
- ROC-AUC: 0.65
- PR-AUC: 0.18

The model performed better than random guessing but is not clinically validated.

## Responsible AI

The project includes:

- Fairness evaluation by age, gender, and race
- Privacy protection
- Aggregated-data-only design
- Medical safety restrictions
- Model limitations
- Responsible-use guidance

The model must not be used for:

- Diagnosis
- Treatment recommendations
- Medication recommendations
- Individual patient decisions
- Clinical decision-making

Observed associations do not prove causation.

## Dashboards

### Power BI

The Power BI dashboard contains three pages:

1. Executive Overview
2. Readmission Patterns
3. Model and Responsible AI

### Streamlit

The Streamlit application contains four sections:

1. Executive Overview
2. Readmission Patterns
3. Model and Responsible AI
4. Illustrative ROI Calculator

## Technology Stack

- Python
- Pandas
- NumPy
- SciPy
- Scikit-learn
- Matplotlib
- Seaborn
- MySQL
- Power BI
- Streamlit
- Git and GitHub
- Jupyter Notebook

## Project Structure

```text
ai-healthcare-analytics-hospital-intelligence/
│
├── assets/
│   └── dashboard_data/
├── data/
│   ├── raw/
│   └── cleaned/
├── documentation/
├── excel/
├── models/
├── notebooks/
├── powerbi/
├── prompts/
├── sql/
├── src/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore