#!/usr/bin/env python3
"""Lightweight QA checks for the SpendOptix sample inventory CSV."""
import csv, sys
from collections import defaultdict
from pathlib import Path

REQUIRED = ["source_row", "source_label", "platform_normalized",
            "environment_normalized", "media_type_normalized",
            "reach_m_source", "floor_cpm_inr_source", "languages_normalized_pipe"]

def main(path):
    path = Path(path)
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit(f"Missing required columns: {', '.join(missing)}")
        rows = list(reader)

    errors, warnings = [], []
    seen_ids = set()
    for line, row in enumerate(rows, start=2):
        rid = row["source_row"].strip()
        if not rid or rid in seen_ids:
            errors.append(f"Line {line}: blank or duplicate source_row {rid!r}")
        seen_ids.add(rid)
        for field in ("reach_m_source", "floor_cpm_inr_source"):
            try:
                value = float(row[field])
                if value <= 0:
                    errors.append(f"Line {line}: {field} must be > 0")
            except (TypeError, ValueError):
                errors.append(f"Line {line}: invalid numeric {field}={row[field]!r}")
        if row["platform_normalized"] == "CTV" and row["media_type_normalized"] != "Video":
            warnings.append(f"Line {line}: CTV is not Video; check taxonomy")
        if row["platform_normalized"] == "App" and row["property_or_app_domain"] == "App identity missing":
            warnings.append(f"Line {line}: app store URL + bundle/package ID + app-ads.txt domain required")
        if row["languages_normalized_pipe"].lower() in {"multilingual", "english"}:
            warnings.append(f"Line {line}: validate language granularity and share by impression")
    print(f"Rows checked: {len(rows)}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in errors + warnings:
        print(("[ERROR] " if item in errors else "[WARN] ") + item)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "data/cleaned_inventory.csv"))
