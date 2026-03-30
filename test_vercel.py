import requests

url = "https://equitylab.vercel.app/run-analysis"
data = {
    'stock_ticker': 'RELIANCE.NS',
    'analysis_types': ['fundamental', 'technical'],
    'weight_roe': '50',
    'weight_pe_ratio': '50'
}

print(f"Sending POST to {url}...")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    response = requests.post(url, data=data, headers=headers, timeout=30)
    print(f"Status Code: {response.status_code}")
    print("Response Headers:")
    for k, v in response.headers.items():
        print(f"  {k}: {v}")
    print("Response Body:")
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
