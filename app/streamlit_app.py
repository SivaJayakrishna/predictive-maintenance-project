import streamlit as st
import joblib
import pandas as pd

# -----------------------------------------
# PAGE CONFIG
# -----------------------------------------

st.set_page_config(
    page_title="Predictive Maintenance Dashboard",
    page_icon="🔧",
    layout="wide"
)

# -----------------------------------------
# LOAD MODEL
# -----------------------------------------

model = joblib.load("models/random_forest_model.pkl")

# -----------------------------------------
# SIDEBAR
# -----------------------------------------

st.sidebar.title("🔧 Predictive Maintenance")

st.sidebar.markdown("---")

st.sidebar.header("About")

st.sidebar.write(
    """
Predict industrial machine failures using a trained
Random Forest Machine Learning model.

This application was developed as a Machine Learning
portfolio project.
"""
)

st.sidebar.markdown("---")

st.sidebar.header("Model")

st.sidebar.success("Random Forest Classifier")

st.sidebar.metric("Accuracy", "98.85%")
st.sidebar.metric("Precision", "90.91%")
st.sidebar.metric("Recall", "73.53%")
st.sidebar.metric("F1 Score", "81.30%")

st.sidebar.markdown("---")

st.sidebar.header("Dataset")

st.sidebar.write(
"""
AI4I 2020 Predictive Maintenance Dataset

10000 Records

Industrial Sensor Data
"""
)

# -----------------------------------------
# TITLE
# -----------------------------------------

st.title("🔧 Predictive Maintenance Dashboard")

st.write(
"""
Predict machine failures using sensor measurements and
machine operating conditions.
"""
)

st.markdown("---")

# -----------------------------------------
# TABS
# -----------------------------------------

prediction_tab, model_tab, about_tab = st.tabs(
[
"Prediction",
"Model Information",
"About Project"
]
)

# =====================================================
# PREDICTION TAB
# =====================================================

with prediction_tab:

    st.header("Machine Parameters")

    left, right = st.columns(2)

    with left:

        machine_type_text = st.selectbox(
            "Machine Type",
            [
                "Low (L)",
                "Medium (M)",
                "High (H)"
            ]
        )

        air_temp = st.number_input(
            "Air Temperature (K)",
            value=300.0,
            step=0.1
        )

        rotational_speed = st.slider(
            "Rotational Speed (rpm)",
            min_value=1000,
            max_value=3000,
            value=1500
        )

    with right:

        process_temp = st.number_input(
            "Process Temperature (K)",
            value=310.0,
            step=0.1
        )

        torque = st.slider(
            "Torque (Nm)",
            min_value=0.0,
            max_value=100.0,
            value=40.0
        )

        tool_wear = st.slider(
            "Tool Wear (minutes)",
            min_value=0,
            max_value=300,
            value=100
        )

    type_mapping = {
        "Low (L)":0,
        "Medium (M)":1,
        "High (H)":2
    }

    machine_type = type_mapping[machine_type_text]

    temp_difference = process_temp - air_temp

    st.info(
        f"Temperature Difference: {temp_difference:.2f} K"
    )

    st.markdown("---")

    predict = st.button(
        "Predict Machine Failure",
        use_container_width=True
    )

    if predict:

        input_data = pd.DataFrame({

            "Type":[machine_type],
            "Air temperature [K]":[air_temp],
            "Process temperature [K]":[process_temp],
            "Rotational speed [rpm]":[rotational_speed],
            "Torque [Nm]":[torque],
            "Tool wear [min]":[tool_wear],
            "Temp_Difference":[temp_difference]

        })

        prediction = model.predict(input_data)

        probability = model.predict_proba(input_data)

        failure_probability = probability[0][1] * 100

        st.subheader("Prediction Result")

        # -----------------------------------------
        # Risk Level
        # -----------------------------------------

        if failure_probability < 30:

            st.success("🟢 LOW RISK")

            st.write(
                """
                The machine is currently operating under
                normal conditions.

                Immediate maintenance is not required,
                but regular inspections are recommended.
                """
            )

        elif failure_probability < 70:

            st.warning("🟡 MEDIUM RISK")

            st.write(
                """
                The machine is showing signs of increased
                failure risk.

                Preventive maintenance should be scheduled
                soon.
                """
            )

        else:

            st.error("🔴 HIGH RISK")

            st.write(
                """
                High probability of machine failure.

                Immediate inspection and maintenance
                is recommended.
                """
            )

        st.markdown("---")

        metric1, metric2 = st.columns(2)

        with metric1:

            st.metric(
                "Failure Probability",
                f"{failure_probability:.2f}%"
            )

        with metric2:

            prediction_text = (
                "Failure"
                if prediction[0] == 1
                else "No Failure"
            )

            st.metric(
                "Prediction",
                prediction_text
            )

        st.progress(failure_probability / 100)

        st.markdown("---")

        st.subheader("Input Summary")

        summary = pd.DataFrame({

            "Feature":[
                "Machine Type",
                "Air Temperature",
                "Process Temperature",
                "Rotational Speed",
                "Torque",
                "Tool Wear",
                "Temperature Difference"
            ],

            "Value":[
                machine_type_text,
                f"{air_temp:.2f} K",
                f"{process_temp:.2f} K",
                f"{rotational_speed} rpm",
                f"{torque:.2f} Nm",
                f"{tool_wear} min",
                f"{temp_difference:.2f} K"
            ]

        })

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

# =====================================================
# MODEL TAB
# =====================================================

with model_tab:

    st.header("Machine Learning Model")

    st.write(
        """
This application uses a **Random Forest Classifier**
trained on the AI4I 2020 Predictive Maintenance Dataset.
"""
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Model Performance")

        st.metric("Accuracy", "98.85%")
        st.metric("Precision", "90.91%")

    with col2:

        st.subheader("Evaluation Metrics")

        st.metric("Recall", "73.53%")
        st.metric("F1 Score", "81.30%")

    st.markdown("---")

    st.subheader("Important Features")

    st.write(
        """
According to the trained Random Forest model,
the most influential features are:

1. Torque
2. Rotational Speed
3. Tool Wear
4. Temperature Difference
5. Air Temperature
6. Process Temperature
7. Machine Type
"""
    )

    st.info(
        """
These features contributed the most towards
predicting machine failures.
"""
    )

# =====================================================
# ABOUT TAB
# =====================================================

with about_tab:

    st.header("Project Overview")

    st.write(
        """
### Objective

The objective of this project is to predict
industrial machine failures using Machine Learning.

Predictive Maintenance helps industries reduce
unexpected breakdowns, maintenance costs and
production downtime.
"""
    )

    st.markdown("---")

    st.subheader("Dataset")

    st.write(
        """
AI4I 2020 Predictive Maintenance Dataset

• 10,000 machine records

• Industrial sensor measurements

• Machine operating conditions

• Binary classification problem
"""
    )

    st.markdown("---")

    st.subheader("Technologies Used")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        st.success("Python")
        st.success("Pandas")
        st.success("NumPy")

    with tech2:

        st.success("Scikit-Learn")
        st.success("Matplotlib")
        st.success("Seaborn")

    with tech3:

        st.success("Streamlit")
        st.success("Joblib")
        st.success("GitHub")

    st.markdown("---")

    st.subheader("Project Workflow")

    st.write(
        """
Data Collection

↓

Data Cleaning

↓

Exploratory Data Analysis

↓

Feature Engineering

↓

Model Training

↓

Model Evaluation

↓

Streamlit Deployment
"""
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "Developed by Siva Jayakrishna | Predictive Maintenance Portfolio Project"
)