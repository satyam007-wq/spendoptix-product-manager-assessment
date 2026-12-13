# SpendOptix — Junior Product Manager take-home

An evidence-led review of a 16-row advertising-inventory export, focused on inventory trust and a Hindi-news planner brief.

## Assignment brief and my understanding

The way I understood this assignment was that SpendOptix wanted to evaluate how reliable its advertising inventory data was and how that data could be made more useful for media planners.

I was given a sample inventory dataset containing 16 rows, along with a separate TV9 Hindi audience split.

My task was to identify data-quality issues, assess the reliability of the inventory, verify selected publishers using publicly available information, and think about how the product should respond to a specific advertiser's targeting requirements.

I approached the assignment from three perspectives:

1. **Data quality** — identifying issues with publisher identity, reach, audience demographics, language, CPM and inventory availability.
2. **Verification** — checking publicly available ads.txt information and other publisher evidence for JioHotstar, Netflix and NDTV, while distinguishing declared sellers from confirmed campaign eligibility.
3. **Product experience** — considering how a media planner should see relevant inventory when some targeting information is missing or unverified.

My overall objective was to make sure the platform doesn't simply show inventory as available, but helps planners understand whether it is actually reliable and suitable for their campaign.

## What is included

- `data/raw_inventory.csv` — the 16 supplied rows, preserved as received.
- `data/cleaned_inventory.csv` — normalized staging data with source fields, candidate classifications, evidence status and QA disposition kept separate.
- `data/audience_split_audit.csv` — supplied TV9 Hindi audience split and arithmetic audit.
- `docs/submission.md` — concise assignment response.
- `docs/source_log.md` — public evidence, links and limitations.
- `src/validate_inventory.py` — offline checks for source integrity, schema, numeric values, classifications and audience totals.
- `src/check_app_ads.py` — optional live check of Google DIRECT seller IDs in one app-ads.txt file against Google's sellers.json.

## Run the checks

Requires Python 3.9+; no third-party packages.

```bash
python src/validate_inventory.py
python -m unittest discover -s tests -v
```

The optional supply-file check requires internet access and a publisher domain:

```bash
python src/check_app_ads.py ndtv.com
```

The app-ads check is deliberately narrow: it compares Google DIRECT account IDs only. It does not validate every seller, the full SupplyChain object, an active deal, reach, price or delivery.

## Important interpretation

This is a discovery export, not an authoritative inventory feed. Raw values are retained. A candidate correction is not treated as verified targeting data. The planner must distinguish **verified match**, **partial match / data missing**, and **not eligible as listed**. Public authorization files do not prove reach, CPM, current delivery or campaign eligibility.

## Production recommendation

Give every inventory SKU a stable property/app ID, placement ID, environment, format, geography, measurement window, reach methodology, seller account and timestamped ads.txt/app-ads.txt + sellers.json/SChain result. Store provenance and confidence at the field level; never infer audience intersections from separate demographic percentages without a validated joint distribution.
