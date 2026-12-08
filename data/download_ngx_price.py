import requests
import pandas as pd

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://www.ngxpulse.ng/",
}

def get_asi_history(from_date="2020-01-01", to_date=None):
    url = "https://koboterminal.com/api/ngxdata/indices/asi/history"
    params = {"from": from_date}
    if to_date:
        params["to"] = to_date

    resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    df = pd.DataFrame(data["history"])
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    return df

def get_asi_snapshot():
    url = "https://koboterminal.com/api/ngxdata/indices/ASI"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.json()["data"]

if __name__ == "__main__":
    df = get_asi_history(from_date="2020-01-01")
    print(df.tail())
    df.to_csv("raw/ngx_asi_history.csv", index=False)

    snapshot = get_asi_snapshot()
    print(snapshot)