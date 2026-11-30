import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Load the trained model
model_path = Path(__file__).resolve().parent / "model.pkl"
with open(model_path, "rb") as file:
    saved_data = pickle.load(file)

model = saved_data["model"]
metrics = saved_data["metrics"]

st.title("Customer Churn Prediction Model")
st.write("By : M. Sameer and Talal bajwa")
st.caption("Estimate whether a customer is likely to leave.")

with st.container(border=True):
    st.subheader("Customer details")

    col1, col2, col3 = st.columns(3)
    with col1:
        tenure = st.number_input("Tenure (months)", min_value=0, max_value=72, value=12)
    with col2:
        monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
    with col3:
        total_charges = st.number_input("Total Charges", min_value=0.0, value=840.0)

    col1, col2, col3 = st.columns(3)
    with col1:
        gender = st.selectbox("Gender", ["Female", "Male"])
    with col2:
        senior_citizen = st.selectbox("Senior Citizen", [0, 1])
    with col3:
        partner = st.selectbox("Partner", ["No", "Yes"])

    col1, col2, col3 = st.columns(3)
    with col1:
        dependents = st.selectbox("Dependents", ["No", "Yes"])
    with col2:
        phone_service = st.selectbox("Phone Service", ["No", "Yes"])
    with col3:
        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["No", "No phone service", "Yes"]
        )

    col1, col2, col3 = st.columns(3)
    with col1:
        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )
    with col2:
        online_security = st.selectbox(
            "Online Security",
            ["No", "No internet service", "Yes"]
        )
    with col3:
        online_backup = st.selectbox(
            "Online Backup",
            ["No", "No internet service", "Yes"]
        )

    col1, col2, col3 = st.columns(3)
    with col1:
        device_protection = st.selectbox(
            "Device Protection",
            ["No", "No internet service", "Yes"]
        )
    with col2:
        tech_support = st.selectbox(
            "Tech Support",
            ["No", "No internet service", "Yes"]
        )
    with col3:
        streaming_tv = st.selectbox(
            "Streaming TV",
            ["No", "No internet service", "Yes"]
        )

    col1, col2, col3 = st.columns(3)
    with col1:
        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["No", "No internet service", "Yes"]
        )
    with col2:
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )
    with col3:
        paperless_billing = st.selectbox("Paperless Billing", ["No", "Yes"])

    col1, col2, col3 = st.columns(3)
    with col1:
        payment_method = st.selectbox(
            "Payment Method",
            [
                "Bank transfer (automatic)",
                "Credit card (automatic)",
                "Electronic check",
                "Mailed check"
            ]
        )

# Predict button
button_left, button_center, button_right = st.columns([1, 2, 1])
with button_center:
    predict_clicked = st.button("Predict Churn", use_container_width=True)

if predict_clicked:

    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges,
    }])

    category_options = {
        "gender": ["Female", "Male"],
        "Partner": ["No", "Yes"],
        "Dependents": ["No", "Yes"],
        "PhoneService": ["No", "Yes"],
        "MultipleLines": ["No", "No phone service", "Yes"],
        "InternetService": ["DSL", "Fiber optic", "No"],
        "OnlineSecurity": ["No", "No internet service", "Yes"],
        "OnlineBackup": ["No", "No internet service", "Yes"],
        "DeviceProtection": ["No", "No internet service", "Yes"],
        "TechSupport": ["No", "No internet service", "Yes"],
        "StreamingTV": ["No", "No internet service", "Yes"],
        "StreamingMovies": ["No", "No internet service", "Yes"],
        "Contract": ["Month-to-month", "One year", "Two year"],
        "PaperlessBilling": ["No", "Yes"],
        "PaymentMethod": [
            "Bank transfer (automatic)",
            "Credit card (automatic)",
            "Electronic check",
            "Mailed check"
        ]
    }
    for column, categories in category_options.items():
        customer[column] = pd.Categorical(customer[column], categories=categories)

    customer = pd.get_dummies(customer, drop_first=True)

    # Keep the exact training columns and their order
    customer = customer.reindex(columns=model.feature_names_in_)

    st.write("Input columns:", len(customer.columns))
    st.write("Model columns:", len(model.feature_names_in_))

    missing_columns = set(model.feature_names_in_) - set(customer.columns)
    extra_columns = set(customer.columns) - set(model.feature_names_in_)

    st.write("Missing columns:", missing_columns)
    st.write("Extra columns:", extra_columns)

    dataset_path = (
        Path(__file__).resolve().parent.parent
        / "churn_dataset"
        / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    )
    source_data = pd.read_csv(dataset_path)
    source_row = source_data.loc[
        source_data["customerID"] == "3668-QPYBK"
    ]

    if source_row.empty:
        st.error("Customer 3668-QPYBK was not found in the original dataset.")
    else:
        actual_customer = source_row.drop(
            columns=["customerID", "Churn"]
        ).copy()
        actual_customer["TotalCharges"] = pd.to_numeric(
            actual_customer["TotalCharges"],
            errors="coerce"
        )
        for column, categories in category_options.items():
            actual_customer[column] = pd.Categorical(
                actual_customer[column],
                categories=categories
            )

        actual_customer = pd.get_dummies(actual_customer, drop_first=True)
        actual_customer = actual_customer.reindex(
            columns=model.feature_names_in_
        )

        comparison = pd.DataFrame({
            "Original dataset": actual_customer.iloc[0],
            "Streamlit input": customer.iloc[0]
        })
        differences = comparison[
            comparison["Original dataset"] != comparison["Streamlit input"]
        ]

        st.subheader("Encoding verification for 3668-QPYBK")
        st.write("Differing feature values:", len(differences))
        st.write("Features with different values:")
        st.dataframe(differences)
        st.write("Actual encoded dataset row:")
        st.dataframe(actual_customer)
        st.write("Encoded Streamlit input:")
        st.dataframe(customer)

    prediction = model.predict(customer)
    probability = model.predict_proba(customer)[0]

    st.write("Model classes:", model.classes_)
    st.write("Prediction probabilities:", probability)

    with st.container(border=True):
        st.subheader("Prediction result")
        if prediction[0] == "Yes":
            st.error("High churn risk: this customer is likely to leave.")
        else:
            st.success("Low churn risk: this customer is likely to stay.")

    with st.container(border=True):
        st.subheader("Model performance")
        st.caption("Scores show overall performance on the test data.")
        metric_columns = st.columns(4)
        metric_values = [
            ("Accuracy", "accuracy"),
            ("Precision", "precision"),
            ("Recall", "recall"),
            ("F1 score", "f1_score")
        ]
        for column, (label, key) in zip(metric_columns, metric_values):
            column.metric(label, f"{metrics[key]:.1%}")

# Run from the terminal: streamlit run app.py