import requests
import sys
import json

try:
    value = float(sys.argv[1])
except (ValueError,IndexError):
    sys.exit("Error: Not a float or missing argument")
try:
    response = requests.get("https://api.coincap.io/v2/assets/bitcoin")
    response = response.json()
except requests.RequestException:
    print("oops")

resp = float(response.get("data",{})["priceUsd"])
cost = value*resp
print(f"${cost:,.4f}")
