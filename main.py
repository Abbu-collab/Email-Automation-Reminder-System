import os
from dotenv import load_dotenv
from datetime import datetime

from src.utils import (
    load_contacts,
    load_reminders,
    load_template
)

from src.email_sender import send_email
from src.report_generator import generate_report
from src.scheduler import start_scheduler


# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

DRY_RUN = os.getenv("DRY_RUN", "True") == "True"


# Load Data
contacts_df = load_contacts("data/contacts.csv")
reminders_df = load_reminders("data/reminders.csv")

template = load_template(
    "templates/email_template.txt"
)


def process_reminders():

    report_data = []

    for _, reminder in reminders_df.iterrows():

        try:
            contact = contacts_df[
                contacts_df['id'] == reminder['contact_id']
            ].iloc[0]

            personalized_message = template.format(
                name=contact['name'],
                message=reminder['message'],
                date=reminder['date']
            )

            status = send_email(
                EMAIL_ADDRESS,
                EMAIL_PASSWORD,
                contact['email'],
                reminder['subject'],
                personalized_message,
                DRY_RUN
            )

            report_data.append({
                "Name": contact['name'],
                "Email": contact['email'],
                "Subject": reminder['subject'],
                "Status": status,
                "Timestamp": datetime.now()
            })

        except Exception as e:

            report_data.append({
                "Name": "UNKNOWN",
                "Email": "UNKNOWN",
                "Subject": "UNKNOWN",
                "Status": f"FAILED: {e}",
                "Timestamp": datetime.now()
            })

    generate_report(report_data)


if __name__ == "__main__":

    print("Email Automation System Started")

    process_reminders()

    # Uncomment below for continuous scheduling
    # start_scheduler(process_reminders)