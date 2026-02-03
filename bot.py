import requests
import time

URL = "https://cykturyqcklvelzjcelw.supabase.co/rest/v1/whitelist_entries"

headers = {
    "apikey": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImN5a3R1cnlxY2tsdmVsempjZWx3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk4NTM2ODEsImV4cCI6MjA4NTQyOTY4MX0.Oa7JcQOb3gF9qV3Vafz-Nn2IJiT1KWsVREGNpj0GbnE",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImN5a3R1cnlxY2tsdmVsempjZWx3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk4NTM2ODEsImV4cCI6MjA4NTQyOTY4MX0.Oa7JcQOb3gF9qV3Vafz-Nn2IJiT1KWsVREGNpj0GbnE",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}

# baca wallet.txt
with open("wallet.txt", "r") as f:
    wallets = [line.strip() for line in f if line.strip()]

print(f"🚀 Total wallet: {len(wallets)}\n")

for i, wallet in enumerate(wallets, start=1):
    payload = {
        "eth_address": wallet
    }

    res = requests.post(URL, headers=headers, json=payload)

    if res.status_code in (201, 204):
        status = "✅ SUCCESS"
    elif res.status_code == 409:
        status = "⚠️ ALREADY REGISTERED"
    elif res.status_code == 429:
        status = "⛔ RATE LIMITED"
    else:
        status = f"❌ FAILED ({res.status_code})"

    print(f"[{i}/{len(wallets)}] {wallet} -> {status}")

    time.sleep(2)  # delay aman
