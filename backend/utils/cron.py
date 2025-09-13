import httpx
from apscheduler.schedulers.background import BackgroundScheduler

sched = BackgroundScheduler()
sched.start()

endpoints = "http://localhost:8000"


def check_drug_alerts():
    with httpx.Client() as client:
        try:
            response = client.get(f"{endpoints}/cron")
            if response.status_code == 200:
                print("Drug alerts checked successfully.")
            else:
                print(f"Failed to check drug alerts: {response.status_code}")
        except httpx.RequestError as e:
            print(f"An error occurred while checking drug alerts: {e}")


# every 1 minute, make request to check drug alerts
sched.add_job(check_drug_alerts, "interval", minutes=1, id="check_drug_alerts")

try:
    import time

    while True:
        time.sleep(1000000)
except (KeyboardInterrupt, SystemExit):
    sched.shutdown()
    print("Scheduler shut down successfully.")
