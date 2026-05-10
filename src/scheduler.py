import schedule
import time


def start_scheduler(job_function):

    schedule.every(1).minutes.do(job_function)

    print("Scheduler started...")

    while True:
        schedule.run_pending()
        time.sleep(1)