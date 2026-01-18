import requests
import sys

def fetch_bitcoin_price():
    try:
        response = requests.get("https://api.coincap.io/v2/assets/bitcoin", timeout=5)
        return float(response.json().get("data", {}).get("priceUsd", 0))
    except (requests.RequestException, ValueError, TypeError):
        sys.exit("Error: Unable to fetch Bitcoin price")

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python script.py <amount>")

    try:
        value = float(sys.argv[1])
    except ValueError:
        sys.exit("Error: Not a valid float")

    price = fetch_bitcoin_price()
    print(f"${value * price:,.4f}")

if __name__ == "__main__":
    main()
