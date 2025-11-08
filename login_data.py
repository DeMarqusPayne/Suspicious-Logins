# make_logins.py

import pandas as pd
import random
from datetime import datetime, timedelta
import pytz

# 1) make fake client IDs (SSN-ish)
def generate_ssn():
    start = random.randint(100, 999)
    mid = random.randint(10, 99)
    end = random.randint(1000, 9999)
    return f"Z{start}{mid}{end}"

num_clients = 10
logins_per_client = 10  # keep it small for now

client_id = [generate_ssn() for _ in range(num_clients)]

# 2) date range for logins (Jan 1–Jan 10, 2025 just to keep it simple)
base_date = datetime(2025, 1, 1, 0, 0, 0)

# 3) timezone objects
utc = pytz.utc
eastern = pytz.timezone("US/Eastern")

rows = []

for client in client_id:
    # give this client one "main" IP
    main_ip = f"52.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

    for _ in range(logins_per_client):
        # pick a random time in those 10 days
        day_offset = random.randint(0, 9)
        hour_offset = random.randint(0, 23)
        minute_offset = random.randint(0, 59)

        naive_time = base_date + timedelta(days=day_offset,
                                           hours=hour_offset,
                                           minutes=minute_offset)

        # make it UTC-aware
        login_time_utc = utc.localize(naive_time)
        # convert to Eastern
        login_time_est = login_time_utc.astimezone(eastern)

        # for now just use the main IP (super consistent)
        ip_address = main_ip

        rows.append({
            "client_id": client,
            "login_time_utc": login_time_utc.isoformat(sep=" "),
            "login_time_est": login_time_est.isoformat(sep=" "),
            "ip_address": ip_address
        })

# 4) turn into a DataFrame and save
df = pd.DataFrame(rows)
df.to_csv("login_data.csv", index=False)

print("Saved", len(df), "rows to basic_login_data.csv")
print(df.head())
