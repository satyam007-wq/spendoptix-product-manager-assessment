# SpendOptix — Junior Product Manager Take-Home Assessment

**Prepared:** 13 December 2026  
**Analysis scope:** 16-row advertising-inventory sample export and a separate TV9 Hindi audience split  
**Focus:** Data quality, publisher/supply-path verification, campaign suitability and product recommendations

## 1. Executive summary

This assessment evaluates whether the supplied advertising inventory data is sufficiently reliable and complete for a media planner to use in a campaign plan. I approached the task as both a data-quality exercise and a product problem: identifying what the dataset says, testing what can be supported by evidence, making uncertainty visible, and recommending how SpendOptix should represent that uncertainty in the planner workflow.

**The central finding is that the primary issue is not a shortage of inventory; it is the lack of sufficiently verified, decision-ready inventory information.**

Of the 16 supplied rows, **three should not be included in a plan as currently presented**: Facebook and WhatsApp are rejected as listed, while Netflix is held pending confirmation of India eligibility and its authorized supply path. These three rows account for approximately **390M of 1,059.8M summed listed reach (about 37%) before audience overlap**. This is a sum of the reach values in the export, not deduplicated unique reach.

The campaign brief test also found **no defensible exact match** for Hindi mobile inventory in Uttar Pradesh targeting women aged 25–34 at a CPM below ₹100. The export does not provide the joint audience, state-level reach, adequate property-level language/mobile evidence or confirmed deal eligibility needed to make that claim.

My recommendation is to introduce an inventory verification and sellability layer before prioritising more inventory discovery or search improvements.

## 2. Assignment brief and my understanding

The assignment provided a sample advertising-inventory export containing 16 rows and a separate TV9 Hindi audience split. The objective was to assess data quality, examine the reliability of selected publisher inventory using public information, and consider how the product should respond to an advertiser's targeting requirements.

I interpreted the work through three connected questions:

1. **Can the inventory record be trusted?** Review publisher and property identity, environment, format, language, reach, CPM and missing metadata.
2. **What can be independently supported?** Review public publisher authorization information and other available evidence, while distinguishing domain-level declarations from proof of a specific app, seller account, deal or market eligibility.
3. **Can a planner act on the information?** Test the dataset against a concrete campaign brief and recommend how the product should communicate matches, gaps and restrictions.

The intended outcome was not simply to clean labels or rank publishers. It was to determine whether a planner could make a defensible buying decision from the information supplied.

## 3. Scope and inputs

The analysis is limited to the supplied sample files and the public sources documented in [`docs/source_log.md`](docs/source_log.md).

- **Inventory input:** 16 rows containing publisher/property labels and inventory attributes such as platform, environment, format, reach, CPM and language.
- **Audience input:** a separate TV9 Hindi audience split. It is treated as a separate source and is not assumed to describe all 16 inventory rows.
- **Public verification:** selected checks for JioHotstar, Netflix and NDTV, plus supporting publisher/product and industry-standard references.
- **Campaign test:** Hindi news, mobile, Uttar Pradesh, women aged 25–34, CPM below ₹100.

This is a sample-export assessment. It is not a complete inventory audit, a live ad-server integration test, a measurement study or a confirmation of campaign delivery.

## 4. Methodology

### 4.1 Preserve the source before cleaning

I retained the supplied 16-row dataset in `data/raw_inventory.csv` so that the original inputs remain available for review. I created `data/cleaned_inventory.csv` as a staging layer rather than overwriting source values.

The staging file separates original fields from normalized or candidate fields, including publisher/property identity, taxonomy, evidence status and QA disposition. This makes it possible to distinguish:
- what the source export originally stated;
- what was normalized for analysis;
- what is only a candidate correction; and
- what has or has not been independently verified.

I did not silently revise reach or CPM values. A plausible publisher-language correction is not treated as a verified impression-level targeting attribute.

### 4.2 Audit data quality and planner risk

I reviewed the records for missing identifiers, ambiguous publisher/property naming, inconsistent taxonomy, unclear reach definitions, unsupported market or product claims, incomplete supply-path evidence and commercial fields without sufficient context.

I prioritised issues by their potential to mislead a planner or cause a line item to fail activation, rather than by the number of formatting inconsistencies alone.

### 4.3 Verify selected publishers using public evidence

I reviewed public ads.txt information and relevant publisher/product references for JioHotstar, Netflix and NDTV. I recorded the source URLs, observations and limitations in `docs/source_log.md`.

The key distinction is that ads.txt and app-ads.txt are authorization declarations. They do not independently prove a specific app or placement, seller account, active deal, market eligibility, audience composition, reach, price or delivery. A fuller supply-path check would also require exact seller-account validation against sellers.json and inspection of the OpenRTB SupplyChain (`schain`) object.

### 4.4 Test the campaign brief

I assessed whether the available fields support the requested combination of language, device/environment, geography, age, gender and price. I did not infer a demographic intersection from separate marginal percentages or substitute national/publisher-level figures for missing Uttar Pradesh audience data.

### 4.5 Translate findings into product requirements

I used the audit and campaign test to define how the planner experience should represent inventory confidence, missing targeting dimensions, sellability and the evidence behind each field.

## 5. Key data-quality findings

| Priority | Finding | Planner impact and recommended treatment |
|---|---|---|
| 1 | **Buyability and market eligibility are unclear.** Facebook and WhatsApp rows describe web inventory without a sufficiently specified product/deal path; Netflix India eligibility is not established. | Reject Facebook and WhatsApp as listed; hold Netflix pending confirmation. These are row-level evidence decisions, not universal claims about the publishers. |
| 2 | **Property identity and supply path are incomplete.** App/store identifiers, seller-account details, app-ads.txt and SupplyChain evidence are missing for relevant records. | Require stable property/app and placement IDs and exact seller-account validation before assigning a verified status. |
| 3 | **Reach is not decision-grade.** The export lacks a clear period, geography, methodology, source and deduplication scope. JioHotstar mobile/CTV figures and publisher aliases may overlap. | Store reach with its measurement period, geography, methodology, source, deduplication scope, confidence and freshness. Keep unknown values unknown. |
| 4 | **Targeting labels and taxonomy are inconsistent.** Language fields mix lists and free text; some publisher labels need review; “Multilingual” is not a sufficiently precise filter; Way2News appears with conflicting formats. | Preserve source labels, separate candidate corrections from verified values, and use measured page/app impression language shares for targeting. Deduplicate only using stable identifiers. |
| 5 | **Commercial and audience fields lack context.** CPM has no deal type, format, date, geography or gross/net basis. TV9 household-income bands total 101%. | Treat CPM as a dated offer with scope and validity. Flag the 101% total as a rounding/data-quality warning and do not infer demographic intersections from marginal percentages. |

Additional observations include mixed domain/brand/app labels, ambiguous “Mobile OTT” taxonomy, missing reach definitions, missing state/device distributions and unclear household-income boundaries.

## 6. Publisher verification results

| Publisher | Public evidence reviewed | Assessment |
|---|---|---|
| **JioHotstar** (sample rows 1–2) | The live domain ads.txt response reviewed on 13 December 2026 included entries for Google, PubMatic, OpenX, AppNexus, Telaria and Rubicon Project, among others. | This supports domain-level seller declarations only. It does not establish authorization for a particular app/CTV SKU, a specific seller account, the supplied reach or floor, or a campaign deal. |
| **Netflix** (sample row 5) | The Netflix ads.txt response included a DIRECT declaration. Official programmatic buyer information describes programmatic video buying in some markets. | India eligibility and the sample row's reach, floor and deal path were not established. Hold pending written confirmation from Netflix or an authorized seller. |
| **NDTV** (sample rows 9–11) | The ndtv.com ads.txt response included Google, AdOmega, AdPushup, Rubicon Project, PubMatic and Amazon entries. Public app references identify the NDTV app. | ndtv.com web authorization does not automatically cover ndtv.in or the app. App-specific seller path and audience dimensions remain unverified. |

**Interpretation rule:** a public ads.txt/app-ads.txt declaration is not proof of campaign eligibility or delivery. The exact property/app, seller account, market, placement and transaction path must be validated. The source log contains the URLs and the limitations for each check.

## 7. Campaign brief assessment

**Brief:** Hindi news inventory, mobile, Uttar Pradesh, women aged 25–34, CPM below ₹100.

**Conclusion: the supplied data does not support a defensible exact match.**

The export does not contain the required state-level reach, women aged 25–34 distribution, joint audience base, mobile traffic share for web properties or confirmed, dated deal eligibility. A publisher-level language label and a low CPM are not sufficient to establish that an inventory option meets the brief.

The following can be displayed only as **potential candidates with incomplete targeting data**, ordered by the available language/mobile evidence rather than by reach:

| Candidate order | Inventory candidate | Listed CPM | Key missing evidence |
|---|---|---:|---|
| 1 | Dainik Bhaskar app | ₹60 | Bundle ID |
| 2 | NDTV app | ₹80 | Hindi share |
| 3 | ndtv.in | ₹60 | Mobile share |
| 4 | Zee News app | ₹60 | Hindi verification and bundle ID |
| 5 | bhaskar.com | ₹60 | Hindi verification and mobile share |

All five also lack the required Uttar Pradesh and women aged 25–34 audience evidence. These are not confirmed campaign matches.

Once the required data is available, the recommended ranking order is:
1. Exact targeting match.
2. Verified supply path.
3. Eligible Uttar Pradesh reach.
4. Lowest comparable floor/CPM.

If a required dimension is unavailable, the planner should be asked whether to broaden the brief. The product should not silently substitute national reach, publisher-level averages or assumed demographic intersections.

**TV9 audience limitation:** the TV9 Hindi audience split is a separate input, not a demographic breakdown for all 16 inventory rows. Its gender and age margins each total 100%, while household-income bands total 101%. Multiplying the female share by the 25–34 share would assume independence; it would not establish a measured women-25–34 segment or its Uttar Pradesh reach. I therefore did not use that calculation as a planner result.

## 8. Product recommendation

I recommend introducing an **inventory verification and sellability layer** at the SKU level. A SKU should be defined by:

**Property/app × placement × environment × format × geography**

Each relevant field should carry its source, last-checked timestamp, confidence and verification status. The planner should see clear states:

- **Verified match:** required targeting and supply evidence is present for the defined campaign context.
- **Partial match / data missing:** some attributes align, but one or more required dimensions are unavailable or unverified.
- **Held pending confirmation:** the row may be usable, but a material eligibility or supply-path question must be resolved.
- **Not eligible as listed:** the supplied inventory claim does not have adequate evidence for the product/market/path represented in the row.

For each result, expose the property/app identifier, environment and format, language share and source, eligible geographic reach, age/gender segment and audience base, CPM currency and gross/net basis, deal type and validity, seller path, and last-checked time.

This approach makes the planner experience explainable. It also prevents an incomplete or unsupported row from appearing equivalent to a verified, buyable campaign option.

## 9. Conclusion

The analysis indicates that SpendOptix's most important challenge in this sample is **inventory trust, not inventory discovery**. The 16-row export contains useful starting information, but several records lack the identifiers, audience evidence, commercial context and supply-path validation required for confident media planning.

Three rows should not be used as currently presented: Facebook and WhatsApp are rejected as listed, and Netflix is held until India eligibility and the authorized supply path are confirmed. Together, these rows represent approximately 37% of the summed listed reach before overlap; this should be interpreted as a measure of the reach attached to rows requiring a decision, not as deduplicated audience reach.

The campaign test reinforces the same issue: the dataset cannot substantiate an exact Hindi mobile / Uttar Pradesh / women 25–34 / sub-₹100 match. Presenting a ranked list as if it met the brief would create false confidence.

**My final recommendation is to make verification, provenance and missing-data visibility core parts of the inventory product.** SpendOptix should not only show planners what inventory is listed; it should show what is verified, what is eligible, what is still uncertain and what evidence is needed before a buying decision can be made.

## 10. Success measures

I would establish baselines and then track:

- **Inventory verification rate:** percentage of active inventory SKUs with required identity, targeting and seller-path evidence.
- **Activation failure rate:** percentage of planned line items that fail DV360 activation, with failure reasons categorised.
- **Targeting completeness:** percentage of SKUs with verified values for the dimensions commonly used in briefs.
- **Stale-evidence rate:** percentage of SKUs whose authorization or commercial evidence is older than the defined refresh interval.

The current sample has **0 of 16 rows fully verified** against the evidence standard proposed here. The activation-failure baseline must be measured from actual campaign operations; it cannot be derived from this sample export.

## 11. Repository contents

| Path | Purpose |
|---|---|
| `data/raw_inventory.csv` | Original 16-row inventory input, preserved as received. |
| `data/cleaned_inventory.csv` | Normalized staging dataset with source values, candidate classifications, evidence status and QA disposition separated. |
| `data/audience_split_audit.csv` | TV9 Hindi audience split and arithmetic audit. |
| `docs/submission.md` | Concise assignment response. |
| `docs/source_log.md` | Public source URLs, observations, verification notes and limitations. |
| `src/validate_inventory.py` | Offline checks for source integrity, schema, numeric values, classifications and audience totals. |
| `src/check_app_ads.py` | Optional, narrow check of Google DIRECT seller IDs in an app-ads.txt file against Google's sellers.json. |
| `tests/test_validate_inventory.py` | Unit tests for the inventory validation logic. |

## 12. Reproducing the checks

Requires Python 3.9 or later. The core validation and tests use the Python standard library; no third-party packages are required.

Run the inventory checks:

```bash
python src/validate_inventory.py
python -m unittest discover -s tests -v
```

The optional app-ads check requires internet access and a publisher domain:

```bash
python src/check_app_ads.py ndtv.com
```

**Scope of the scripts:** the offline validator checks data hygiene and arithmetic; it does not establish inventory buyability. The optional app-ads helper checks Google DIRECT account IDs only. It is not a complete seller audit and does not validate every seller, the full SupplyChain object, an active deal, reach, price or delivery.

## 13. Limitations and disclosure

- The supplied inventory and audience figures are treated as inputs, not independently measured facts.
- Summed listed reach is not deduplicated unique reach; audience overlap has not been removed.
- Public authorization files can change. Re-fetch the exact property/app and seller account before campaign activation.
- Public seller declarations do not prove live delivery, bid volume, commercial access, audience composition, reach, price or market eligibility.
- The sample does not provide enough data to calculate the requested joint demographic and geographic audience.
- AI assistance was used for analysis, drafting, research support and Python QA tooling. The conclusions and limitations are documented so that the evidence boundary remains explicit.

For the detailed publisher evidence and source URLs, see [`docs/source_log.md`](docs/source_log.md). For the concise assignment response, see [`docs/submission.md`](docs/submission.md).
