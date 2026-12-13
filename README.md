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


## Conclusion

**SpendOptix should make inventory trustworthy before making it easier to search.**

- **What I found:** Facebook and WhatsApp are rejected as listed, and Netflix is held pending India eligibility. These 3 of 16 rows carry 390M of 1,060M summed listed reach (37%, before audience overlap).
- **What it means for planners:** the sample cannot confirm an exact match for Hindi news on mobile, women 25–34 in Uttar Pradesh, under ₹100. Candidates should be shown with their missing data clearly labelled.
- **What I would build first:** a sellability gate that marks inventory as verified, held or rejected, with the evidence and last-checked date behind each status.
- **How I would measure it:** the share of inventory verified (0 of 16 today) and the share of planned lines that fail DV360 activation (baseline to be measured).
- **What I would validate next:** with the supply team, the property IDs, seller accounts, India deal eligibility and state-level audience data.

The trade-off is that less reach may be shown as ready to plan. I would accept that to avoid presenting unconfirmed inventory as buyable.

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
