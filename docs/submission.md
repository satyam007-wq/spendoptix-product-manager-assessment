# SpendOptix | Junior Product Manager take-home
**Prepared: 11 December 2026 · Scope: 16-row sample export + supplied TV9 Hindi audience split**

## 1. Data issues and top-five planner risks

| Rank | Issue | Why it matters / action |
|---|---|---|
| 1 | **Inventory identity and supply path are missing.** App titles have no store URL, bundle/package ID or app-ads.txt domain; CTV has no app/store ID, inventory owner or `inventorypartnerdomain`. | A planner cannot know exactly what is bought or whether the seller is authorized. Require canonical property/app IDs, placement IDs, seller account IDs, ads.txt/app-ads.txt and sellers.json/SChain validation before “verified” status. |
| 2 | **Reach is not decision-grade.** No period, geography, methodology, deduplication, source or freshness; JioHotstar appears as 330M mobile OTT and 130.4M CTV; Facebook is 315M. | Reach may overlap across devices/properties or be a platform estimate. Store unique reach, impressions, period, geo, panel/model, dedupe scope and confidence; show “unknown” where absent. |
| 3 | **Taxonomy and identity collisions.** Way2News appears twice with conflicting App vs “App, OTT”, Display vs Video and language sets. NDTV appears as ndtv.com, ndtv.in and app; Bhaskar appears as domain vs app. | Dedupe only on stable IDs, not text similarity. Keep separate inventory SKUs where environment/format legitimately differs; map them to a parent publisher. |
| 4 | **Targeting claims are too coarse or suspect.** WhatsApp Web Display, Facebook web as a proxy for Facebook app, bhaskar.com Marathi, Zee News Punjabi, and “Multilingual” are not adequately evidenced. | Require page/app-level language share, placement, country and format eligibility. Treat unsubstantiated claims as “needs evidence”, not filterable facts. |
| 5 | **Price and audience metadata lack context.** CPM has no currency basis beyond INR, deal type, date, geography, format or gross/net definition. TV9 income bands sum to **101%**; age and gender sum to 100%. | Show floor as a dated, geo- and format-specific offer; validate rounding or source error in income split. Do not infer a segment's absolute reach from percentages without a common eligible base. |

**Other visible issues:** `site_or_app` mixes domains, brands and app titles; `platform` and `environment` mix channel and device taxonomy; “Mobile OTT” is not a stable environment; language values mix lists and free text; `reach_m` is undefined; sample audience split is for TV9 Hindi (18M) but TV9 is absent from the 16 rows. Income labels have unclear household measurement period and boundaries. TV9 income percentages (4+12+27+33+25) total 101%, likely rounding but must be flagged and source-checked.

**Cleaning approach:** I preserved every source reach and floor in `*_source` columns, normalized platform/environment/media type and language lists, grouped obvious brand aliases, and added a QA disposition plus explicit validation note. I did not “correct” unsupported numbers or collapse records without stable IDs. The CSV is a review-ready staging file, not an activation-approved inventory list.

## 2. Three-row public verification

- **JioHotstar (rows 1–2):** `jiohotstar.com/ads.txt` is live and lists Google, PubMatic, OpenX, AppNexus, Magnite/Telaria/Tremorhub and other sellers, including DIRECT and RESELLER declarations. This is evidence of declared programmatic relationships at domain level, not proof that every seller serves both mobile OTT and CTV. CTV needs app-ads.txt, app identity and any shared-inventory `inventorypartnerdomain`; reach and floors remain unverified.
- **Netflix (row 5):** `netflix.com/ads.txt` lists `netflix.com, 1, DIRECT` and ownerdomain. Netflix's official programmatic pages confirm DSP access, demographic/geographic/device/language targeting and pre-/mid-roll video formats. However, these sources do not validate the sample's India availability, 30M CTV reach or ₹650 floor. Require India-specific deal eligibility and seller path confirmation.
- **NDTV (rows 9–11):** `ndtv.com/ads.txt` lists Google, AdOmega, AdPushup, Rubicon, PubMatic, Amazon Publisher Services and other ad systems. This supports a programmatic web supply declaration for ndtv.com. It does not establish that ndtv.in or the NDTV app shares the same seller authorization; app-ads.txt and exact app identity are required.

**Verification principle:** ads.txt/app-ads.txt lists authorized sellers; sellers.json identifies seller entities; OpenRTB `schain` exposes the transaction path. None alone proves that the supplied reach, floor or current delivery volume is accurate. Full URLs and limitations are in `source_log.md`.

## 3. Planner experience: “Hindi news, mobile, Uttar Pradesh, women 25–34, floor under ₹100”

**Results order:** (1) exact matches first, (2) strongest evidence/verified supply path, (3) highest eligible unique reach, then (4) lowest floor. Each result card should show publisher + exact property/app, mobile environment, Hindi share, UP eligible reach, women 25–34 share and base, INR CPM floor, format, deal type, freshness and verification status. A result that lacks any required targeting dimension should not silently match; place it in a clearly labelled “partial match / data missing” section.

**Minimum data model:** canonical publisher and property/app IDs; store URL/bundle ID; placement and format; device/environment; content category; language distribution by impression; geo distribution down to state; gender and age distributions with sample/base, methodology and date; unique reach/impressions by period and geo with cross-device dedupe; floor CPM with currency, gross/net, deal type, format, geo and validity dates; ads.txt/app-ads.txt seller account, sellers.json entity, `schain`, last-checked timestamp and validation result. Support confidence/provenance on every field.

**PM decision:** never manufacture a match from publisher-level averages. If state × gender × age × language is unavailable, show the missing dimension and ask the planner whether to broaden targeting. This makes “why this inventory matched” auditable and prevents wasted spend.

---
**AI/tool disclosure:** I used AI assistance for structuring the analysis, drafting and generating a lightweight CSV QA script. Public publisher transparency files, official Netflix Ads documentation and IAB/industry guidance were checked as listed in `source_log.md`. Figures supplied in the prompt were treated as unverified inputs, not independently confirmed facts.
