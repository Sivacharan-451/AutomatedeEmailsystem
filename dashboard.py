
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Email Analytics Dashboard",
    page_icon="📧",
    layout="wide"
)

st.title("📧 Automated Email System")
st.subheader("Email Analytics Dashboard")

REPORT_FILE = "reports/email_report.csv"

if not os.path.exists(REPORT_FILE):
    st.warning("No email report found. Run bulk_email.py first.")
    st.stop()

df = pd.read_csv(REPORT_FILE)

if df.empty:
    st.info("The email report is empty.")
    st.stop()

# Calculate statistics
total = len(df)

successful = (df["status"] == "SUCCESS").sum()
failed = (df["status"] == "FAILED").sum()
skipped = (df["status"] == "SKIPPED").sum()

success_rate = (successful / total) * 100 if total else 0

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Emails", total)
col2.metric("Successful", int(successful))
col3.metric("Failed", int(failed))
col4.metric("Skipped", int(skipped))

st.divider()

st.subheader("Email Success Rate")

st.progress(int(success_rate))
st.write(f"Success Rate: {success_rate:.2f}%")

# Pie chart
st.subheader("Email Status Distribution")

status_counts = df["status"].value_counts()

fig, ax = plt.subplots()

ax.pie(
    status_counts.values,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Email Status Distribution")

st.pyplot(fig)

# Full report
st.subheader("Email Sending Report")

st.dataframe(df, use_container_width=True)

# Download report
csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Email Report",
    data=csv_data,
    file_name="email_report.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")
