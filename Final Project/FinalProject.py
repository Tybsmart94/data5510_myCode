#Imports
import requests
import json

url = "https://data.alpaca.markets/v2/stocks/TSLA/quotes"

headers = {
    "APCA-API-KEY-ID": "PK5YXMPDDIUFIEBHO24RHIVG5Q".strip(),
    "APCA-API-SECRET-KEY": "GYRcVMprX9fkP4my7FsH9PpxGH6wafg4BCFZ6sBwBmT3".strip()
}

params = {
    # "timeframe": "1Day",
    "start": "2026-01-01",
    "end": "2026-01-31",
    "limit": 1000,
    "feed": "iex"
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

print(json.dumps(data, indent=4))

# print("Status Code:", response.status_code)
# print("Response:", response.text)
