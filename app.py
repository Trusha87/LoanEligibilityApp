import streamlit as st
from modules.data_loader import load_data, preprocess_data
from modules.model_trainer import train_model
from modules.visualizer import show_accuracy
from modules.utils import log_message, handle_error

st.set_page_config(page_title="Loan Eligibility Prediction", layout="centered")

st.title("Loan Eligibility Prediction App")
st.write("Upload a dataset and train a loan eligibility prediction model.")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        log_message("Dataset loaded.")
        st.write("Preview of data:", df.head())
        
        target = st.selectbox("Select target column (Loan Approved)", df.columns, 
                              index=df.columns.get_loc("Loan_Approved") if "Loan_Approved" in df.columns else 0)
        
        if st.button("Train Model"):
            log_message("Training Logistic Regression model.")
            df_processed = preprocess_data(df)
            model, accuracy = train_model(df_processed, target)
            show_accuracy(accuracy)
            st.success("Model training complete.")
    except Exception as e:
        handle_error(e)
