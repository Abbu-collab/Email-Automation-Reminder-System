import smtplib
from email.message import EmailMessage
from src.logger_setup import logger


def send_email(
        sender_email,
        sender_password,
        receiver_email,
        subject,
        body,
        dry_run=True
):

    if dry_run:
        print(f"[DRY RUN] Email would be sent to {receiver_email}")
        logger.info(f"DRY RUN email simulated for {receiver_email}")
        return "DRY RUN SUCCESS"

    try:
        msg = EmailMessage()

        msg['Subject'] = subject
        msg['From'] = sender_email
        msg['To'] = receiver_email

        msg.set_content(body)

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)

        print(f"Email sent to {receiver_email}")

        logger.info(f"Email sent successfully to {receiver_email}")

        return "SUCCESS"

    except Exception as e:
        logger.error(f"Failed to send email to {receiver_email}: {e}")

        print(f"Failed to send email to {receiver_email}")

        return f"FAILED: {e}"