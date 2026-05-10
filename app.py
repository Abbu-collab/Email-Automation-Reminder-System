import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Email Automation Dashboard",
    layout="wide"
)

st.title("📧 Email Automation & Reminder System")

st.subheader("📂 Contacts Data")

contacts_path = "data/contacts.csv"

if os.path.exists(contacts_path):
    contacts_df = pd.read_csv(contacts_path)
    st.dataframe(contacts_df)
else:
    st.warning("contacts.csv not found")


st.subheader("⏰ Reminder Data")

reminders_path = "data/reminders.csv"

if os.path.exists(reminders_path):
    reminders_df = pd.read_csv(reminders_path)
    st.dataframe(reminders_df)
else:
    st.warning("reminders.csv not found")


st.subheader("📊 Generated Email Report")

report_path = "outputs/email_report.csv"

if os.path.exists(report_path):
    report_df = pd.read_csv(report_path)
    st.dataframe(report_df)
else:
    st.info("No report generated yet")


st.subheader("📝 Automation Logs")

log_path = "logs/automation.log"

if os.path.exists(log_path):

    with open(log_path, "r") as file:
        logs = file.read()

    st.text_area(
        "Log Output",
        logs,
        height=300
    )

else:
    st.info("No logs available")