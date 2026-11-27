import requests

url = "https://api.ngnmarket.com/v1/forex/current"

headers = {"Authorization": "Bearer <token>"}

response = requests.get(url, headers=headers)

print(response.text)