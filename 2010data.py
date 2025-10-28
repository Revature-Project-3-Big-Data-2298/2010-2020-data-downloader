#https://api.census.gov/data/2010/dec/pl/variables.html


import requests, csv, os

BASE = "https://api.census.gov/data/2010/dec/pl"

PARAMS = {"get": "NAME,P001001", "for": "state:*"}

r = requests.get(BASE, params=PARAMS, timeout=60)
r.raise_for_status()

os.makedirs("data/2010", exist_ok=True)
with open("data/2010/p1_total_states_2010.csv", "w", newline="") as f:
    csv.writer(f).writerows(r.json())

