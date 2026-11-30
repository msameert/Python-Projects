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

    col1, col2 = st.columns(2)
    with col1:
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )
        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )
    with col2:
        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )
        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

# Predict button
button_left, button_center, button_right = st.columns([1, 2, 1])
with button_center:
    predict_clicked = st.button("Predict Churn", use_container_width=True)

if predict_clicked:

    customer = pd.DataFrame([{
        "tenure": tenure,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges,
        "Contract": contract,
        "InternetService": internet_service,
        "TechSupport": tech_support,
        "PaymentMethod": payment_method
    }])

    # Convert input into the same format used during training
    customer = pd.get_dummies(customer, drop_first=True)

    # Add any missing columns from training
    customer = customer.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    prediction = model.predict(customer)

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