# SpendOptix — Junior Product Manager take-home

A compact, evidence-led response to the SpendOptix inventory trust assignment.

## Contents
- `data/cleaned_inventory.csv` — normalized 16-row sample with source values preserved and explicit QA dispositions.
- `data/audience_split_audit.csv` — audience arithmetic and interpretation audit.
- `docs/submission.md` — written product/data-quality response.
- The two-page PDF is also available as a separate attachment from the submission package; the Markdown version is included here for review.
- `docs/source_log.md` — verification evidence, URLs and limitations.
- `src/validate_inventory.py` — lightweight local QA script.

## Run
Requires Python 3.9+; no third-party packages.

```bash
python src/validate_inventory.py data/cleaned_inventory.csv
```

## Important interpretation
The sample is a discovery export, not an authoritative inventory feed. This package does **not** silently overwrite reach, CPM or audience values. Original figures remain in `*_source` columns. Where a claim cannot be verified from public evidence, it is marked for review rather than treated as fact.

## Suggested next step for production
Join every inventory row to a stable property/app ID, a placement ID, a country/geo, a measurement window, a reach methodology/version, a seller account and a current ads.txt/app-ads.txt + sellers.json validation result. Treat each unique supply path × environment × format × geo as an inventory SKU.