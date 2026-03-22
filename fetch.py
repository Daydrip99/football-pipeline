import requests
import os
import json
from dotenv import load_dotenv
import time


load_dotenv()
API_KEY = os.getenv("API_KEY")


url = "https://v3.football.api-sports.io/fixtures"
params = {"live": "all"}


headers = {
    "x-apisports-key": API_KEY
}

while True:
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    fixtures = data["response"]

    print("\n--- Live matches ---")
    for match in fixtures:
        home = match["teams"]["home"]["name"]
        away = match["teams"]["away"]["name"]
        home_score = match["goals"]["home"]
        away_score = match["goals"]["away"]
        minute = match["fixture"]["status"]["elapsed"]
        print(f"{home} {home_score} - {away_score} {away}  ({minute}')")

        time.sleep(30)

if len(fixtures) == 0:
    print("No live matches right now. Try during a match day!")
else:
    for match in fixtures:
        home = match["teams"]["home"]["name"]
        away = match["teams"]["away"]["name"]
        home_score = match["goals"]["home"]
        away_score = match["goals"]["away"]
        minute = match["fixture"]["status"]["elapsed"]

        print(f"{home} {home_score} - {away_score} {away}  ({minute}')")