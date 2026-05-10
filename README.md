# Email Automation & Reminder System

## Overview

A Python-based automation system that sends reminder emails automatically using CSV files, SMTP, and scheduling.

---

## Features

- Email automation
- Personalized templates
- CSV-based reminders
- Logging system
- CSV report generation
- Dry-run testing mode
- Streamlit dashboard

---

## Technologies Used

- Python
- Pandas
- smtplib
- schedule
- dotenv
- Streamlit

---

## Folder Structure

```text
data/
templates/
src/
logs/
outputs/
```

---

## Setup Instructions

### Clone Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env`

```txt
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
DRY_RUN=True
```

---

## Run Project

```bash
python main.py
```

---

## Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

## Output Files

- logs/automation.log
- outputs/email_report.csv

---

## Learning Outcomes

- Python automation
- SMTP email handling
- Scheduling systems
- Logging/report generation
- Streamlit dashboards
- GitHub project management