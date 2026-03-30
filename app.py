import streamlit as st
from datetime import datetime

st.set_page_config(page_title="AI Workforce Evaluation System")

st.title("AI Workforce Evaluation System")

name = st.text_input("Employee Name")
role = st.text_input("Role")
dept = st.text_input("Department")
period = st.text_input("Review Period")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
text_input = st.text_area("Or paste text")

if st.button("Generate Report"):
    if not name:
        st.warning("Enter employee name")
    else:
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{now}.txt"

        with open(filename, "w") as f:
            f.write("Employee Report\n")
            f.write(name)

        st.success("Report generated successfully")