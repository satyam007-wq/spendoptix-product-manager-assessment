#!/usr/bin/env python3
"""Compare Google DIRECT app-ads.txt seller IDs with Google's sellers.json.

This is a narrow helper, not a complete ads.txt/app-ads.txt or SupplyChain audit.
"""
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

SELLERS_URL = "https://realtimebidding.google.com/sellers.json"
DOMAIN_RE = re.compile(r"^(?=.{1,253}$)(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}$")


def fetch(url):
    request = Request(url, headers={"User-Agent": "SpendOptix-Inventory-QA/1.0"})
    with urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8", errors="replace")


def google_direct_ids(app_ads_text):
    ids = set()
    for line in app_ads_text.splitlines():
        record = line.split("#", 1)[0].strip()
        parts = [part.strip() for part in record.split(",")]
        if len(parts) >= 3 and parts[0].lower() == "google.com" and parts[2].upper() == "DIRECT":
            if parts[1]:
                ids.add(parts[1])
    return sorted(ids)


def main(domain):
    if not DOMAIN_RE.fullmatch(domain):
        print(f"Invalid domain: {domain!r}", file=sys.stderr)
        return 2
    app_ads_url = f"https://{domain}/app-ads.txt"
    try:
        app_ads_text = fetch(app_ads_url)
        sellers_payload = json.loads(fetch(SELLERS_URL))
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Could not complete check: {exc}", file=sys.stderr)
        return 2

    sellers = sellers_payload.get("sellers", [])
    if not isinstance(sellers, list):
        print("Unexpected sellers.json format: 'sellers' is not a list", file=sys.stderr)
        return 2
    seller_by_id = {str(item.get("seller_id", "")): item for item in sellers if isinstance(item, dict)}
    ids = google_direct_ids(app_ads_text)
    print(f"Checked {app_ads_url}")
    print(f"Google DIRECT IDs found: {len(ids)}")
    if not ids:
        print("No Google DIRECT IDs found. This does not mean the app has no authorized sellers.")
    for seller_id in ids:
        seller = seller_by_id.get(seller_id)
        if seller is None:
            print(f"{seller_id}: NOT FOUND in Google's sellers.json snapshot")
        else:
            print(f"{seller_id}: {seller.get('seller_type', 'unknown')} | "
                  f"{seller.get('name', 'confidential')} | {seller.get('domain', '-')}")
    print("Scope: Google DIRECT IDs only; not a full seller, schain, deal, reach or delivery validation.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python src/check_app_ads.py publisher-domain.com", file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
