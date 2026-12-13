#!/usr/bin/env python3
"""Offline QA for the raw export, cleaned staging file and audience audit."""
import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_REQUIRED = ["row", "site_or_app", "platform", "environment", "media_type",
                "reach_m", "floor_cpm_inr", "language"]
CLEAN_REQUIRED = ["source_row", "source_label", "reach_m_source",
                  "floor_cpm_inr_source", "languages_source",
                  "languages_normalized_pipe", "language_verification_status",
                  "dv360_status", "qa_disposition"]
AUDIENCE_REQUIRED = ["dimension", "segment", "share", "unit"]
ALLOWED_DV360 = {"unverified", "unsupported_as_listed", "india_eligibility_unconfirmed"}
SOURCE_MAP = {
    "row": "source_row",
    "site_or_app": "source_label",
    "reach_m": "reach_m_source",
    "floor_cpm_inr": "floor_cpm_inr_source",
    "language": "languages_source",
}


def read_csv(path, required, findings, label):
    try:
        with Path(path).open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = sorted(set(required) - set(reader.fieldnames or []))
            if missing:
                findings.append(("ERROR", label, f"missing columns: {', '.join(missing)}"))
                return []
            return list(reader)
    except OSError as exc:
        findings.append(("ERROR", label, f"cannot read file: {exc}"))
        return []


def check_inventory(raw_path, clean_path):
    findings = []
    raw = read_csv(raw_path, RAW_REQUIRED, findings, "raw_inventory")
    clean = read_csv(clean_path, CLEAN_REQUIRED, findings, "cleaned_inventory")
    if not raw or not clean:
        return findings

    raw_ids = [r["row"].strip() for r in raw]
    clean_ids = [r["source_row"].strip() for r in clean]
    if len(raw_ids) != len(set(raw_ids)):
        findings.append(("ERROR", "raw_inventory", "duplicate source row IDs"))
    if len(clean_ids) != len(set(clean_ids)):
        findings.append(("ERROR", "cleaned_inventory", "duplicate source row IDs"))
    if set(raw_ids) != set(clean_ids):
        findings.append(("ERROR", "source_integrity", "raw and cleaned row IDs do not match"))

    clean_by_id = {r["source_row"].strip(): r for r in clean}
    for raw_row in raw:
        rid = raw_row["row"].strip()
        cleaned = clean_by_id.get(rid)
        if not cleaned:
            continue
        for raw_field, clean_field in SOURCE_MAP.items():
            if raw_row[raw_field].strip() != cleaned[clean_field].strip():
                findings.append(("ERROR", f"row {rid}", f"source value changed: {raw_field} -> {clean_field}"))
        for field in ("reach_m_source", "floor_cpm_inr_source"):
            try:
                value = float(cleaned[field])
                if value <= 0:
                    findings.append(("ERROR", f"row {rid}", f"{field} must be > 0"))
            except (TypeError, ValueError):
                findings.append(("ERROR", f"row {rid}", f"invalid numeric {field}={cleaned[field]!r}"))
        if cleaned["dv360_status"] not in ALLOWED_DV360:
            findings.append(("ERROR", f"row {rid}", f"unknown dv360_status={cleaned['dv360_status']!r}"))
        if not cleaned["qa_disposition"].strip():
            findings.append(("ERROR", f"row {rid}", "qa_disposition is blank"))
        if cleaned["language_verification_status"] == "candidate_not_verified" and not cleaned["language_candidate_pipe"].strip():
            findings.append(("ERROR", f"row {rid}", "unverified language candidate has no candidate value"))
        if cleaned["languages_normalized_pipe"].strip().lower() == "unknown":
            findings.append(("WARN", f"row {rid}", "language is not currently targetable"))
        if "App" in cleaned["environment_normalized"] and "identity missing" in cleaned["property_or_app_id"].lower():
            findings.append(("WARN", f"row {rid}", "app store/bundle identity is missing"))
    if len(raw) != 16:
        findings.append(("WARN", "raw_inventory", f"expected 16 sample rows; found {len(raw)}"))
    return findings


def check_audience(path):
    findings = []
    rows = read_csv(path, AUDIENCE_REQUIRED, findings, "audience_split_audit")
    if not rows:
        return findings
    totals = defaultdict(float)
    for line, row in enumerate(rows, start=2):
        try:
            totals[row["dimension"]] += float(row["share"])
        except (TypeError, ValueError):
            findings.append(("ERROR", f"audience line {line}", f"invalid share={row['share']!r}"))
    for dimension, total in totals.items():
        if abs(total - 100) <= 0.01:
            continue
        level = "WARN" if dimension == "household_income" and abs(total - 101) <= 0.01 else "ERROR"
        findings.append((level, "audience", f"{dimension} totals {total:g}%, not 100%"))
    return findings


def run(raw_path=None, clean_path=None, audience_path=None):
    raw_path = raw_path or ROOT / "data" / "raw_inventory.csv"
    clean_path = clean_path or ROOT / "data" / "cleaned_inventory.csv"
    audience_path = audience_path or ROOT / "data" / "audience_split_audit.csv"
    findings = check_inventory(raw_path, clean_path)
    findings.extend(check_audience(audience_path))
    return findings


def main():
    findings = run()
    errors = [item for item in findings if item[0] == "ERROR"]
    warnings = [item for item in findings if item[0] == "WARN"]
    print(f"QA complete | errors: {len(errors)} | warnings: {len(warnings)} | findings: {len(findings)}")
    for level, subject, message in findings:
        print(f"[{level}] {subject}: {message}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
