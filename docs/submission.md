# SpendOptix | Junior Product Manager take-home

**Prepared: 13 December 2026 · Scope: 16-row sample export + supplied TV9 Hindi audience split**

**Headline: 3 of 16 rows should not go into a plan as listed (Facebook and WhatsApp rejected, Netflix held). They carry 390M of 1,060M summed listed reach (37%, before overlap).** I would ship a sellability gate (verified, unverified, held, rejected; only verified rows enter a final plan) before better search. Success measures: share of rows verified (0 of 16 today) and planned lines failing DV360 activation (measure the baseline first); guardrail: share of planner searches still returning a usable result.

## 1. Data-quality issues, ranked by planner risk

| Rank | Issue | Why it matters / action |
|---|---|---|
| 1 | **Buyability and market eligibility are unclear.** Facebook and WhatsApp rows describe web inventory without a named product/deal path; Netflix India eligibility is not established. | Reject the first two rows as listed and hold Netflix pending seller confirmation. Do not turn an unsupported row into a universal claim about the publisher. |
| 2 | **Property identity and supply path are incomplete.** Several apps have no store URL/package ID; seller account, app-ads.txt and SupplyChain evidence are missing. | Require stable property/app and placement IDs plus exact seller-account validation before a verified status. |
| 3 | **Reach is not decision-grade.** No period, geography, methodology, source or deduplication; JioHotstar has separate mobile/CTV figures and publisher aliases may overlap. | Store unique reach and impressions with period, geo, panel/model, dedupe scope, confidence and freshness. Keep unknown values unknown. |
| 4 | **Targeting labels and taxonomy are unreliable.** Language values mix lists and free text; ndtv.in is labelled English although it is NDTV’s Hindi site; bhaskar.com and Zee News labels need checking; “Multilingual” is not a usable filter; Way2News appears twice with conflicting formats. | Preserve source labels, separate candidate corrections from verified values, and measure language share by page/app impression. Deduplicate only on stable IDs. |
| 5 | **Commercial and audience fields lack context.** CPM has no deal type, format, date, geo or gross/net basis. TV9 income bands total 101%; the TV9 audience split is not one of the 16 inventory rows. | Make CPM a dated offer with scope and validity. Treat the 101% total as a rounding/data-quality warning; do not infer demographic intersections from marginal percentages. |

**Cleaning approach:** `data/raw_inventory.csv` preserves the supplied 16 rows. The staging file retains source platform, environment, format, reach, CPM and language fields, then adds normalized taxonomy, publisher/property identity, candidate category, evidence status and a QA disposition. No reach or CPM is silently corrected. A candidate language correction is not treated as a verified targeting attribute.

Other issues include mixed domain/brand/app labels, ambiguous “Mobile OTT” taxonomy, missing reach definitions, missing state/device distributions and unclear household-income boundaries.

## 2. Three-row public verification

| Publisher | Evidence | Verdict / limitation | What the row gets wrong |
|---|---|---|---|
| **JioHotstar** (rows 1–2) | Live domain ads.txt lists Google, PubMatic, OpenX, AppNexus, Telaria and Rubicon Project entries, among others. | Domain-level declaration only; not proof for a particular app/CTV SKU, seller account, reach or floor. | No app/store ID; reach and floor have no basis. |
| **Netflix** (row 5) | ads.txt lists `netflix.com, DIRECT`; official programmatic buyer pages support programmatic video in some markets. | India eligibility and the sample's reach/floor/deal path are not established. Hold pending authorized-seller confirmation. | Presented as available; India eligibility unshown. |
| **NDTV** (rows 9–11) | ndtv.com ads.txt lists Google, AdOmega, AdPushup, Rubicon, PubMatic and Amazon; Android app `com.july.ndtv` (NDTV Convergence). | Web authorization does not automatically cover ndtv.in or the app. App supply path and audience dimensions remain unverified. | ndtv.in labelled English; app row has no ID. |

**Verification principle:** ads.txt/app-ads.txt lists authorized sellers; sellers.json identifies seller entities; OpenRTB `schain` exposes the transaction path. None alone proves reach, CPM, current delivery or India deal eligibility. See `docs/source_log.md` for URLs and limitations.

## 3. Planner response: Hindi news, mobile, Uttar Pradesh, women 25–34, CPM below ₹100

**There is no defensible exact match in the supplied data.** The export has no state-level reach, women 25–34 distribution, joint audience base, mobile traffic share for web properties, or dated deal eligibility. A low floor and a publisher-level language label are not enough to claim a match.

Show these as "Potential candidates: targeting data incomplete", ordered by language and mobile evidence (a Hindi-labelled app first, then a confirmed Hindi site, then labels needing correction), not reach. All lack UP and women 25–34 data.

| Order | Candidate | Floor | Also missing |
|---|---|---|---|
| 1 | Dainik Bhaskar app | ₹60 | Bundle ID |
| 2 | NDTV app | ₹80 | Hindi share |
| 3 | ndtv.in | ₹60 | Mobile share |
| 4 | Zee News app | ₹60 | Hindi verification, bundle ID |
| 5 | bhaskar.com | ₹60 | Hindi verification, mobile share |

For each result, show exact property/app ID, environment and format, language share and source, UP eligible reach, women 25–34 share and base, CPM currency/gross-net/deal type/validity, seller path and last-checked time. Missing fields should be visible and should prevent an exact-match badge.

**Ranking once data exists:** exact targeting match → verified supply path → eligible UP reach → lowest comparable floor. If a required dimension is unavailable, ask the planner whether to broaden the brief; never silently substitute national reach or publisher-level averages.

**TV9 audience note:** the separate TV9 Hindi audience split is not part of the 16-row inventory export. Gender and age margins each total 100%; household-income bands total 101%. Multiplying the female share by the 25–34 share would assume independence and would not establish a measured women-25–34 segment or its UP reach, so I have not used that calculation as a planner result.

## 4. Product recommendation

Treat inventory as a SKU defined by property/app × placement × environment × format × geo. Attach provenance, confidence and freshness to every targeting and commercial field. Add explicit states for **verified match**, **partial match / data missing**, **not eligible as listed**, and **held pending confirmation**. This makes the planner explainable and reduces the risk of recommending inventory that cannot be bought or targeted as promised.

**AI/tool disclosure:** AI assistance was used for data analysis, public-source checks, drafting and the Python scripts and tests. Supplied reach/CPM figures remain unverified; public sources and their limitations are listed in the source log.
