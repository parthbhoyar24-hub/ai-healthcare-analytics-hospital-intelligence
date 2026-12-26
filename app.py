from pathlib import Path

import pandas as pd
import streamlit as st


# -------------------------------------------------
# Page configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Healthcare Readmission Intelligence",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# -------------------------------------------------
# Custom styling
# -------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f4f8fb;
        color: #123047;
    }

    [data-testid="stAppViewContainer"] {
        background-color: #f4f8fb;
    }

    h1, h2, h3, h4, h5, p, label {
        color: #123047 !important;
    }

    .project-header {
        background: linear-gradient(135deg, #075985, #0f766e);
        padding: 24px 30px;
        border-radius: 14px;
        color: white !important;
        margin-bottom: 18px;
        box-shadow: 0 3px 10px rgba(15, 70, 90, 0.18);
    }

    .project-header h1 {
        color: white !important;
        margin: 0;
        font-size: 2.2rem;
    }

    .project-header p {
        color: #e0f2fe !important;
        margin: 6px 0 0;
        font-size: 1rem;
    }

    [data-testid="stMetric"] {
        background-color: #ffffff !important;
        border: 1px solid #8ee6e6;
        border-radius: 12px;
        padding: 18px;
        min-height: 115px;
        box-shadow: 0 2px 8px rgba(15, 70, 90, 0.10);
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricLabel"] p {
        color: #475569 !important;
    }

    [data-testid="stMetricValue"] {
        color: #075985 !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricValue"] div {
        color: #075985 !important;
    }

    button[data-baseweb="tab"] {
        color: #075985 !important;
        font-weight: 600 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #0f766e !important;
        border-bottom-color: #0f766e !important;
    }

    .section-heading {
        background-color: #dff7f7;
        color: #075985 !important;
        padding: 10px 14px;
        border-left: 5px solid #0faaa8;
        border-radius: 7px;
        margin-top: 20px;
        margin-bottom: 12px;
        font-weight: 700;
    }

    [data-testid="stDataFrame"] {
        background-color: white;
        border-radius: 10px;
        border: 1px solid #d7e6ec;
    }

    .operational-note {
        background-color: #fff7ed;
        color: #9a3412 !important;
        border-left: 6px solid #f59e0b;
        border-radius: 10px;
        padding: 14px 18px;
        margin-top: 16px;
        font-weight: 600;
    }

    .operational-note p {
        color: #9a3412 !important;
        margin: 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -------------------------------------------------
# Project paths
# -------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent
DASHBOARD_FOLDER = PROJECT_ROOT / "assets" / "dashboard_data"


# -------------------------------------------------
# Load data
# -------------------------------------------------
@st.cache_data
def load_csv(file_name):
    file_path = DASHBOARD_FOLDER / file_name

    if not file_path.exists():
        st.error(f"Required file not found: {file_path}")
        st.stop()

    return pd.read_csv(file_path)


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
    result = kpi_summary.loc[
        kpi_summary["metric"] == metric_name,
        "value"
    ]

    if result.empty:
        return 0

    return result.iloc[0]


# -------------------------------------------------
# Header
# -------------------------------------------------
st.markdown(
    """
    <div class="project-header">
        <h1>🏥 Healthcare Readmission Intelligence</h1>
        <p>
            Validated aggregated analytics for hospital operational understanding
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.info(
    "This application uses aggregated project data only. "
    "It is not a clinical decision-support system."
)


# -------------------------------------------------
# KPI cards
# -------------------------------------------------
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


# -------------------------------------------------
# Application tabs
# -------------------------------------------------
overview_tab, patterns_tab, model_tab, roi_tab = st.tabs(
    [
        "Executive Overview",
        "Readmission Patterns",
        "Model and Responsible AI",
        "ROI Calculator"
    ]
)


# -------------------------------------------------
# Tab 1: Executive Overview
# -------------------------------------------------
with overview_tab:
    st.markdown(
        '<div class="section-heading">Executive Overview</div>',
        unsafe_allow_html=True
    )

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

    age_chart = age_summary.set_index(
        "age"
    )[["readmission_rate_percentage"]]

    st.bar_chart(age_chart)

    st.subheader("Readmission Rate by Length of Stay")

    stay_chart = stay_summary.set_index(
        "stay_group"
    )[["readmission_rate_percentage"]]

    st.bar_chart(stay_chart)


# -------------------------------------------------
# Tab 2: Readmission Patterns
# -------------------------------------------------
with patterns_tab:
    st.markdown(
        """
        <div class="section-heading">
            Readmission Patterns and Patient Characteristics
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Readmission Rate by Gender")

        gender_chart = gender_summary.set_index(
            "gender"
        )[["readmission_rate_percentage"]]

        st.bar_chart(gender_chart)

    with col2:
        st.subheader("Readmission Rate by Race")

        race_chart = race_summary.set_index(
            "race"
        )[["readmission_rate_percentage"]]

        st.bar_chart(race_chart)

    st.subheader("Readmission Rate by Previous Inpatient Visits")

    inpatient_chart = inpatient_summary.set_index(
        "number_inpatient"
    )[["readmission_rate_percentage"]]

    st.line_chart(inpatient_chart)

    st.markdown(
        """
        <div class="operational-note">
            ⚠️ Rates for groups with many previous inpatient visits may be
            unstable because those groups contain fewer encounters.
        </div>
        """,
        unsafe_allow_html=True
    )


# -------------------------------------------------
# Tab 3: Model and Responsible AI
# -------------------------------------------------
with model_tab:
    st.markdown(
        """
        <div class="section-heading">
            Predictive Model and Responsible AI
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Model Performance Comparison")

    st.dataframe(
        model_performance,
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("ROC-AUC Comparison")

        roc_chart = model_performance.set_index(
            "model"
        )[["roc_auc"]]

        st.bar_chart(roc_chart)

    with col2:
        st.subheader("PR-AUC Comparison")

        pr_chart = model_performance.set_index(
            "model"
        )[["pr_auc"]]

        st.bar_chart(pr_chart)

    st.subheader("Precision and Recall")

    precision_recall_chart = model_performance.set_index(
        "model"
    )[["precision", "recall"]]

    st.bar_chart(precision_recall_chart)

    st.subheader("Fairness Evaluation")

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
        - Results are based on historical data and may not generalize to other hospitals.
        - The model should support operational analysis, not replace clinical judgment.
        - Ongoing monitoring and validation are required before real-world deployment.
        """
    )


# -------------------------------------------------
# Tab 4: ROI Calculator
# -------------------------------------------------
with roi_tab:
    st.markdown(
        """
        <div class="section-heading">
            Illustrative Operational ROI Calculator
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        This calculator provides an illustrative operational estimate.
        It does not represent actual hospital financial results.
        Replace the assumptions with validated institutional data before using
        it for business decisions.
        """
    )

    st.subheader("Enter Assumptions")

    input_col1, input_col2 = st.columns(2)

    with input_col1:
        annual_encounters = st.number_input(
            "Estimated annual encounters",
            min_value=1,
            value=max(1, round(total_encounters / 10)),
            step=100
        )

        current_rate = st.number_input(
            "Current 30-day readmission rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(readmission_rate),
            step=0.1
        )

        expected_reduction = st.number_input(
            "Expected reduction in readmission rate (percentage points)",
            min_value=0.0,
            max_value=current_rate,
            value=1.0,
            step=0.1
        )

    with input_col2:
        cost_per_readmission = st.number_input(
            "Estimated cost per readmission",
            min_value=0.0,
            value=5000.0,
            step=500.0
        )

        implementation_cost = st.number_input(
            "Estimated annual implementation cost",
            min_value=0.0,
            value=50000.0,
            step=5000.0
        )

    projected_rate = max(
        0.0,
        current_rate - expected_reduction
    )

    current_annual_readmissions = (
        annual_encounters * current_rate / 100
    )

    projected_annual_readmissions = (
        annual_encounters * projected_rate / 100
    )

    avoided_readmissions = max(
        0.0,
        current_annual_readmissions - projected_annual_readmissions
    )

    gross_savings = (
        avoided_readmissions * cost_per_readmission
    )

    net_benefit = gross_savings - implementation_cost

    if implementation_cost > 0:
        roi_percentage = (
            net_benefit / implementation_cost
        ) * 100
    else:
        roi_percentage = 0.0

    st.subheader("Illustrative Results")

    result_col1, result_col2, result_col3, result_col4 = st.columns(4)

    result_col1.metric(
        "Projected Readmission Rate",
        f"{projected_rate:.2f}%"
    )

    result_col2.metric(
        "Estimated Avoided Readmissions",
        f"{avoided_readmissions:,.1f}"
    )

    result_col3.metric(
        "Estimated Gross Savings",
        f"{gross_savings:,.0f}"
    )

    result_col4.metric(
        "Estimated ROI",
        f"{roi_percentage:.2f}%"
    )

    st.metric(
        "Estimated Net Benefit",
        f"{net_benefit:,.0f}"
    )

    st.markdown(
        """
        <div class="operational-note">
            ⚠️ ROI outputs are scenario estimates based on user-entered
            assumptions. They are not validated financial projections and
            should not be used without institutional cost and outcome data.
        </div>
        """,
        unsafe_allow_html=True
    )