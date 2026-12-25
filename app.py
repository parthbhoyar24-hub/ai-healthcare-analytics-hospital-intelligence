from pathlib import Path

import pandas as pd
import streamlit as st


# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Healthcare Readmission Intelligence",
    page_icon="🏥",
    layout="wide"
)


# -----------------------------
# Styling
# -----------------------------
st.markdown(
    """
    <style>
    .main {
        background-color: #f7fbfc;
    }

    h1, h2, h3 {
        color: #075985;
    }

    .stMetric {
        background-color: white;
        padding: 12px;
        border-radius: 10px;
        border: 1px solid #9ee7e7;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Load dashboard data
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parent
DASHBOARD_FOLDER = PROJECT_ROOT / "assets" / "dashboard_data"


@st.cache_data
def load_csv(file_name):
    return pd.read_csv(DASHBOARD_FOLDER / file_name)


kpi_summary = load_csv("kpi_summary.csv")
readmission_summary = load_csv("readmission_summary.csv")
age_summary = load_csv("age_readmission_summary.csv")
stay_summary = load_csv("length_of_stay_summary.csv")
inpatient_summary = load_csv("previous_inpatient_summary.csv")
gender_summary = load_csv("gender_readmission_summary.csv")
race_summary = load_csv("race_readmission_summary.csv")
model_performance = load_csv("model_performance.csv")
fairness_summary = load_csv("fairness_summary.csv")


def get_kpi(metric_name):
    value = kpi_summary.loc[
        kpi_summary["metric"] == metric_name,
        "value"
    ]

    if value.empty:
        return 0

    return value.iloc[0]


# -----------------------------
# Header
# -----------------------------
st.title("🏥 Healthcare Readmission Intelligence")
st.caption(
    "Validated aggregated analytics for hospital operational understanding"
)

st.info(
    "This application uses aggregated project data only. "
    "It is not a clinical decision-support system."
)


# -----------------------------
# KPI cards
# -----------------------------
total_encounters = int(get_kpi("Total Encounters"))
unique_patients = int(get_kpi("Unique Patients"))
readmitted_count = int(get_kpi("Readmitted Within 30 Days"))
readmission_rate = float(get_kpi("30-Day Readmission Rate (%)"))
average_stay = float(get_kpi("Average Hospital Stay (Days)"))

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Encounters", f"{total_encounters:,}")
col2.metric("Unique Patients", f"{unique_patients:,}")
col3.metric("Readmitted Within 30 Days", f"{readmitted_count:,}")
col4.metric("30-Day Readmission Rate", f"{readmission_rate:.2f}%")
col5.metric("Average Hospital Stay", f"{average_stay:.2f} days")


# -----------------------------
# Tabs
# -----------------------------
overview_tab, patterns_tab, model_tab = st.tabs(
    [
        "Executive Overview",
        "Readmission Patterns",
        "Model and Responsible AI"
    ]
)


# -----------------------------
# Executive Overview
# -----------------------------
with overview_tab:
    st.header("Executive Overview")

    left_column, right_column = st.columns(2)

    with left_column:
        st.subheader("Readmission Outcomes")

        st.dataframe(
            readmission_summary,
            use_container_width=True,
            hide_index=True
        )

    with right_column:
        st.subheader("Readmission Distribution")

        outcome_chart = readmission_summary.set_index(
            "readmission_group"
        )[["encounter_count"]]

        st.bar_chart(outcome_chart)

    st.subheader("Readmission Rate by Age Group")

    age_chart = age_summary.set_index("age")[
        ["readmission_rate_percentage"]
    ]

    st.bar_chart(age_chart)

    st.subheader("Readmission Rate by Length of Stay")

    stay_chart = stay_summary.set_index("stay_group")[
        ["readmission_rate_percentage"]
    ]

    st.bar_chart(stay_chart)


# -----------------------------
# Readmission Patterns
# -----------------------------
with patterns_tab:
    st.header("Readmission Patterns and Patient Characteristics")

    st.subheader("Readmission Rate by Gender")
    gender_chart = gender_summary.set_index("gender")[
        ["readmission_rate_percentage"]
    ]
    st.bar_chart(gender_chart)

    st.subheader("Readmission Rate by Race")
    race_chart = race_summary.set_index("race")[
        ["readmission_rate_percentage"]
    ]
    st.bar_chart(race_chart)

    st.subheader("Readmission Rate by Previous Inpatient Visits")

    inpatient_chart = inpatient_summary.set_index(
        "number_inpatient"
    )[["readmission_rate_percentage"]]

    st.line_chart(inpatient_chart)

    st.warning(
        "Rates for groups with many previous inpatient visits may be unstable "
        "because those groups contain fewer encounters."
    )


# -----------------------------
# Model and Responsible AI
# -----------------------------
with model_tab:
    st.header("Predictive Model and Responsible AI")

    st.subheader("Model Performance Comparison")

    st.dataframe(
        model_performance,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("ROC-AUC Comparison")

    roc_chart = model_performance.set_index("model")[["roc_auc"]]
    st.bar_chart(roc_chart)

    st.subheader("Precision and Recall")

    precision_recall_chart = model_performance.set_index(
        "model"
    )[["precision", "recall"]]

    st.bar_chart(precision_recall_chart)

    st.subheader("Fairness Summary")

    fairness_group = st.selectbox(
        "Select fairness group",
        ["Age", "Gender", "Race"]
    )

    selected_fairness = fairness_summary[
        fairness_summary["group_type"] == fairness_group
    ]

    st.dataframe(
        selected_fairness,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Responsible AI Limitations")

    st.markdown(
        """
        - The model predicts observed 30-day readmission risk; it does not prove causation.
        - The model is not clinically validated.
        - It must not be used for diagnosis, treatment, or medication decisions.
        - Fairness metrics may vary across demographic groups and sample sizes.
        - The results are based on historical data.
        - The model should support operational analysis, not replace clinical judgment.
        - Ongoing monitoring and validation are required before real-world deployment.
        """
    )


# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Educational healthcare analytics project | "
    "Aggregated and de-identified operational data only"
)