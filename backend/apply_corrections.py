import json
import requests

API_URL = "http://127.0.0.1:8000/api/marks/corrections/"

with open("corrections.json", "r", encoding="utf-8") as file:
    corrections = json.load(file)

accepted = 0
rejected = 0

for correction in corrections:
    response = requests.post(API_URL, json=correction)

    print("------------------------------------")
    print("Request:", correction)
    print("Status:", response.status_code)
    print("Response:", response.json())

    if response.status_code == 200:
        accepted += 1
    else:
        rejected += 1

print("\n========== SUMMARY ==========")
print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")