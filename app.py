# import pandas as pd
# #import numpy as np
# import seaborn as sns
# #import matplotlib.pyplot as plt
# from ydata_profiling import ProfileReport

# df = sns.load_dataset('diamonds')
# profile = ProfileReport(df, title="Y-Data Profiling Report of diamonds dataset")
# profile.to_file("your_report.html5")

import streamlit as st
import pandas as pd
import seaborn as sns
import io
from ydata_profiling import ProfileReport
import streamlit.components.v1 as components

def main():
    st.set_page_config(page_title="Data Profiling with created by Iqbal", layout="wide")
    st.title("📊Data Profiling created By Iqbal")

    st.sidebar.header("🗃️Upload Your Data")
    uploaded_file = st.sidebar.file_uploader("Drag and drop your CSV or Excel file here", type=["csv", "xlsx"])

    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            st.success("File uploaded successfully!")
            st.write("### Data Head")
            st.dataframe(df.head())
            generate_report(df, uploaded_file.name)
        except Exception as e:
            st.error(f"Error loading file: {e}")
            st.info("Please ensure your file is a valid CSV or Excel format.")
    else:
        st.sidebar.header("Or use a Sample Dataset")
        sample_dataset_name = st.sidebar.selectbox(
            "Choose a sample dataset:",
            ["None", "Diamonds (Seaborn)", "Tips (Seaborn)", "Iris (Seaborn)"]
        )

        if sample_dataset_name != "None":
            if sample_dataset_name == "Diamonds (Seaborn)":
                df = sns.load_dataset('diamonds')
            elif sample_dataset_name == "Tips (Seaborn)":
                df = sns.load_dataset('tips')
            elif sample_dataset_name == "Iris (Seaborn)":
                df = sns.load_dataset('iris')

            st.write(f"### Sample Data Head: {sample_dataset_name}")
            st.dataframe(df.head())
            generate_report(df, sample_dataset_name)
        else:
            st.info("Upload a file or select a sample dataset to generate a profiling report.")

def generate_report(df, dataset_name):
    st.write(f"### Generating YData-Profiling Report for {dataset_name}...")
    with st.spinner("This might take a moment..."):
        try:
            profile = ProfileReport(df, title=f"Y-Data Profiling Report of {dataset_name}", explorative=True)
            report_html = profile.to_html()
            st.success("Report generated successfully!")

            st.write("### Data Profiling Report")
            components.html(report_html, height=1000, scrolling=True)



        except Exception as e:
            st.error(f"Error generating report: {e}")
            st.info("Please check your dataset for any issues that might prevent profiling.")

# define function download_report(report_html, dataset_name):
def download_report(report_html, dataset_name):
    st.download_button(
        label="Download Report",
        data=report_html,
        file_name=f"ydata_profiling_report_{dataset_name}.html",
        mime="text/html"
    )

if __name__ == "__main__":
    main()
