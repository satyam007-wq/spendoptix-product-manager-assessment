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

Run:
```bash
python src/validate_inventory.py
python -m unittest discover -s tests -v
python src/check_app_ads.py ndtv.com
```
