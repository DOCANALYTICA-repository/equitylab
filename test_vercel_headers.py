import requests
import json

url = "https://equitylab.vercel.app/api/debug-env"

print(f"Sending GET to {url}...")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    response = requests.get(url, headers=headers, timeout=30)
    print(f"Status Code: {response.status_code}")
    print("Response Body:")
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
