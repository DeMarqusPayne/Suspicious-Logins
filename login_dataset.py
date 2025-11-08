# Import libraries
import pandas as pd
import pytz
import random
from datetime import datetime, timedelta

num_clients = 10
num_logins_per_client = 50
num_logins = num_logins_per_client

#Generate fake client IDs (SSNs)
def generate_SSN():
    first_part = random.randint (100,999)
    mid_part = random.randint (10,99)
    last_part = random.randint (1000,9999)
    return f"Z{first_part}{mid_part}{last_part}"

client_id = [generate_SSN() for _ in range(num_clients)]

#Above code created a list of clients and fake SSNs
#Now I will add login and timestamp rows

#Timestamps and Timezones
base_date = datetime(2025, 1, 1, 0, 0, 0)

utc = pytz.utc
eastern = pytz.timezone("US/Eastern")

#Will start to generate logins and suspcious logins for each client

#Making a shared ip list to show possible links. Running it 6 times
shared_ips = [f"34.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,254)}"
              for _ in range(6)
                ]
#Adding countries to use for later projects (detection,ofac). Adding US states for future.
countries = ["United States", "Russia", "Portugal", "China", "Bangladesh", "United Kingdom"]
home_countries = ["United States", "United Kingdom", "Portugal"]
states = ["Georgia", "Florida", "New York", "California", "Ohio", "North Carolina", "Texas", "Illinois"]

rows = []
for client in client_id:
    main_ip = f"52.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,254)}"
    home_country = random.choice(home_countries)
    shared_ip = random.choice(shared_ips)
    

    for _ in range(num_logins):
        day_offset = random.randint(0,364)
        hours_offset = random.randint(0,23)
        minutes_offset = random.randint(0,59)

        naive_time = base_date + timedelta(days = day_offset,
                                           hours = hours_offset,
                                           minutes = minutes_offset)
        
        login_time_utc = utc.localize(naive_time)
        login_time_est = login_time_utc.astimezone(eastern)

        ip_address = main_ip

        chance = random.randint(0,100)
        
        if chance <= 85:
            ip_type = "main"
        elif chance <= 95:
            ip_type = "shared"
        else: ip_type = "unrecognized"

        if ip_type == "main":
            login_country = home_country
            ip_address = main_ip
            is_suspicious = False

        elif ip_type == "shared":
            ip_address = shared_ip
            login_country = random.choice(countries)
            is_suspicious = True

        else: 
            ip_address = f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,254)}"
            is_suspicious = True
            login_country = random.choice(countries)


        ip_classification = ip_type
        suspicious_activity = is_suspicious

        #adding rows to rows
        rows.append ({
                    "client_id": client,
                    "login_time_utc": login_time_utc.isoformat(sep=" "),
                    "login_time_est": login_time_est.isoformat(sep=" "),
                    "ip_address": ip_address,
                    "login_country": login_country,
                    "ip_type": ip_classification,
                    "is_suspcious": suspicious_activity
                    })
        
""""
for row in rows[:]:
    print (row)
    """


#Make dataframe and CSV
df = pd.DataFrame(rows)
df.to_csv("suspicious_login_dataset.csv", index=False)

