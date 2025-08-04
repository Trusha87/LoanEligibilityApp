import streamlit as st

def show_accuracy(accuracy):
    st.metric("Model Accuracy", f"{accuracy*100:.2f}%")
