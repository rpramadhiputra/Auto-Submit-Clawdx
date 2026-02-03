import requests
import time

URL = "https://cykturyqcklvelzjcelw.supabase.co/rest/v1/whitelist_entries"

headers = {
    "apikey": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImN5a3R1cnlxY2tsdmVsempjZWx3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk4NTM2ODEsImV4cCI6MjA4NTQyOTY4MX0.Oa7JcQOb3gF9qV3Vafz-Nn2IJiT1KWsVREGNpj0GbnE",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImN5a3R1cnlxY2tsdmVsempjZWx3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk4NTM2ODEsImV4cCI6MjA4NTQyOTY4MX0.Oa7JcQOb3gF9qV3Vafz-Nn2IJiT1KWsVREGNpj0GbnE"
}

with open("wallet.txt", "r") as f:
    wallets = [line.strip() for line in f if line.strip()]

print(f"🔍 Total wallet dicek: {len(wallets)}\n")

for i, wallet in enumerate(wallets, start=1):
    params = {
        "select": "eth_address",
        "eth_address": f"eq.{wallet}"
    }

    res = requests.get(URL, headers=headers, params=params)

    if res.status_code == 200 and res.json():
        status = "✅ ELIGIBLE"
    else:
        status = "❌ NOT ELIGIBLE"

    print(f"[{i}/{len(wallets)}] {wallet} -> {status}")
    time.sleep(1)
