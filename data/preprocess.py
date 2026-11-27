import requests
import pandas as pd

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.ngxpulse.ng/",
}

url = "https://koboterminal.com/api/ngxdata/market/history"

params = {
    "from": "2026-01-01",
    "to": "2026-11-26"
}

response = requests.get(
    url,
    headers=HEADERS,
    params=params,
    timeout=30
)

print("Status:", response.status_code)
print(response.text[:2000])