
import streamlit as st
import joblib
import pandas as pd
from pathlib import Path

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: #FAFAFA;
}

h1 {
    color: #00C8FF;
    font-weight: 700;
}

h2, h3 {
    color: #FFFFFF;
}

.stButton > button {
    background-color: #00A6D6;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #007FA3;
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #1C2633;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD TRAINED MODEL
# -----------------------------
@st.cache_resource
def load_model():
    model_path = (
        Path(__file__).resolve().parent.parent
        / "models"
        / "customer_churn_model.pkl"
    )
    return joblib.load(model_path)

try:
    model = load_model()
except Exception as e:
    st.error(f"Model could not be loaded: {e}")
    st.stop()

# -----------------------------
# SIDEBAR NAVIGATION
# -----------------------------
st.sidebar.title("📊 Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Churn Prediction", "About Project"]
)

st.sidebar.markdown("---")
st.sidebar.info("Telecom Customer Churn Prediction using Machine Learning")

# -----------------------------
# HOME PAGE
# -----------------------------
if page == "Home":

    st.title("📊 Telecom Customer Churn Prediction")

    st.subheader("Welcome to the Customer Churn Prediction System")

    st.write("""
    This application uses Machine Learning to predict whether
    a telecom customer is likely to leave the service or continue
    using it.
    """)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("ML Algorithm", "Random Forest")

    with col2:
        st.metric("Model Accuracy", "94.57%")

    with col3:
        st.metric("Model Type", "Classification")

    st.markdown("---")

    st.subheader("🎯 Project Objective")

    st.write("""
    The main objective of this project is to identify customers
    who are likely to discontinue telecom services.

    Early identification of churn helps telecom companies improve
    customer satisfaction and customer retention.
    """)

    st.subheader("🚀 How to Use")

    st.write("""
    1. Open the Churn Prediction page from the sidebar.
    2. Enter the customer's details.
    3. Click on Predict Churn.
    4. View the prediction and churn probability.
    """)

# -----------------------------
# CHURN PREDICTION PAGE
# -----------------------------
elif page == "Churn Prediction":

    st.title("🔍 Customer Churn Prediction")

    st.write("Enter customer details to predict the possibility of churn.")

    st.markdown("---")

    st.subheader("👤 Customer Details")

    col1, col2 = st.columns(2)

    with col1:
        account_length = st.number_input(
            "Account Length", min_value=0, value=100
        )

        international_plan = st.selectbox(
            "International Plan", ["No", "Yes"]
        )

        voicemail_plan = st.selectbox(
            "Voice Mail Plan", ["No", "Yes"]
        )

        voicemail_messages = st.number_input(
            "Number Vmail Messages", min_value=0, value=0
        )

        day_minutes = st.number_input(
            "Total Day Minutes", min_value=0.0, value=180.0
        )

        day_calls = st.number_input(
            "Total Day Calls", min_value=0, value=100
        )

        day_charge = st.number_input(
            "Total Day Charge", min_value=0.0, value=30.0
        )

        eve_minutes = st.number_input(
            "Total Eve Minutes", min_value=0.0, value=200.0
        )

        eve_calls = st.number_input(
            "Total Eve Calls", min_value=0, value=100
        )

    with col2:
        eve_charge = st.number_input(
            "Total Eve Charge", min_value=0.0, value=17.0
        )

        night_minutes = st.number_input(
            "Total Night Minutes", min_value=0.0, value=200.0
        )

        night_calls = st.number_input(
            "Total Night Calls", min_value=0, value=100
        )

        night_charge = st.number_input(
            "Total Night Charge", min_value=0.0, value=9.0
        )

        intl_minutes = st.number_input(
            "Total Intl Minutes", min_value=0.0, value=10.0
        )

        intl_calls = st.number_input(
            "Total Intl Calls", min_value=0, value=4
        )

        intl_charge = st.number_input(
            "Total Intl Charge", min_value=0.0, value=3.0
        )

        service_calls = st.number_input(
            "Customer Service Calls", min_value=0, value=1
        )

    st.markdown("---")

    if st.button("🔮 Predict Churn", type="primary"):

        input_data = pd.DataFrame([{
            "Account length": account_length,
            "International plan": international_plan,
            "Voice mail plan": voicemail_plan,
            "Number vmail messages": voicemail_messages,
            "Total day minutes": day_minutes,
            "Total day calls": day_calls,
            "Total day charge": day_charge,
            "Total eve minutes": eve_minutes,
            "Total eve calls": eve_calls,
            "Total eve charge": eve_charge,
            "Total night minutes": night_minutes,
            "Total night calls": night_calls,
            "Total night charge": night_charge,
            "Total intl minutes": intl_minutes,
            "Total intl calls": intl_calls,
            "Total intl charge": intl_charge,
            "Customer service calls": service_calls
        }])

        try:
            prediction = model.predict(input_data)[0]

            classes = list(model.classes_)
            churn_index = classes.index(True)

            probability = (
                model.predict_proba(input_data)[0][churn_index] * 100
            )

            st.markdown("---")
            st.subheader("📊 Prediction Result")

            if prediction:
                st.error("⚠️ Customer is likely to Churn!")
            else:
                st.success("✅ Customer is likely to Stay!")

            st.metric(
                "Churn Probability",
                f"{probability:.2f}%"
            )

            st.progress(int(round(probability)))

            st.caption(
                "Note: This probability is the model's estimate, "
                "not a guarantee of customer behaviour."
            )

        except Exception as e:
            st.error(f"Prediction failed: {e}")

# -----------------------------
# ABOUT PROJECT PAGE
# -----------------------------
elif page == "About Project":

    st.title("ℹ️ About the Project")

    st.subheader("Telecom Customer Churn Prediction")

    st.write("""
    This project uses Machine Learning to predict whether a
    telecom customer is likely to leave the service.
    """)

    st.markdown("---")

    st.subheader("🎯 Problem Statement")

    st.write("""
    Customer churn is a major challenge for telecom companies.
    Identifying customers who may discontinue their services
    helps companies take preventive actions.
    """)

    st.subheader("🤖 Machine Learning Algorithm")

    st.write("""
    **Random Forest Classifier**

    Random Forest is an ensemble learning algorithm that combines
    multiple decision trees to make predictions.
    """)

    st.subheader("🛠️ Technologies Used")

    st.write("""
    - Python
    - Pandas
    - Scikit-learn
    - Joblib
    - Streamlit
    - Machine Learning
    """)

    st.subheader("📌 Project Features")

    st.write("""
    - Customer data input
    - Churn prediction
    - Churn probability calculation
    - Interactive web application
    - Machine Learning model integration
    """)

    st.markdown("---")

    st.caption("Telecom Customer Churn Prediction | Machine Learning Project")
