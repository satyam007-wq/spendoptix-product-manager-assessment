# SpendOptix — Junior Product Manager Assessment

Purpose: Assess the reliability and planner-readiness of a 16-row advertising-inventory sample.

**Headline finding:** Inventory trust—not inventory discovery—is the primary problem; three rows should be rejected or held, representing about 37% of summed listed reach before audience overlap.

Start here: docs/submission.md

Files:
- `data/raw_inventory.csv` — original inventory
- `data/cleaned_inventory.csv` — normalized inventory and QA status
- `data/audience_split_audit.csv` — TV9 Hindi audience audit
- `docs/source_log.md` — verification sources and notes
- `src/validate_inventory.py` — offline validation
- `src/check_app_ads.py` — optional app-ads check
- `tests/test_validate_inventory.py` — validation tests


## Run the checks

Requires Python 3.9+. Run from the repository root (use `python3` if `python` is not found). The commands only read data and print results.

```bash
python src/validate_inventory.py
python -m unittest discover -s tests -v
python src/check_app_ads.py ndtv.com
```

**Expected results**

1. **Validator:** 0 errors, 7 warnings. Rows 7, 8, 12, 13 and 15 lack an app store/bundle ID, row 14's language is not targetable, and household income totals 101%. These are data issues, not code failures.
2. **Tests:** 3 tests pass. They check the 101% warning, source-value preservation and detection of a changed source value.
3. **App-ads check (needs internet):** matches Google DIRECT seller IDs in app-ads.txt against Google's sellers.json. It prints the matches, reports zero IDs, or says it could not complete the check.

These scripts do not prove that any row can be bought.
