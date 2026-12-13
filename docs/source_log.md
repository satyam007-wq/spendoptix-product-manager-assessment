# Source log and verification notes

Research snapshot: 11 December 2026. Public files can change; re-fetch before campaign activation.

## Verification 1 — JioHotstar (sample rows 1–2; CTV/video)
- `https://www.jiohotstar.com/ads.txt` returned HTTP 200 and a long ads.txt file. It includes Google, PubMatic, OpenX, AppNexus, Magnite/Telaria/Tremorhub and other entries, with both DIRECT and RESELLER relationships. The same content was also returned at `https://www.hotstar.com/ads.txt`.
- What this supports: the domain publishes an ads.txt authorization list and declares multiple programmatic selling relationships.
- What it does **not** prove: that each listed seller currently serves JioHotstar, that a given account ID is active, or that the list authorizes a specific CTV app/inventory package. For CTV/app supply, require the app's store identity, app-ads.txt, inventorypartnerdomain (if shared inventory), bid-request app bundle/store URL and sellers.json/SChain checks. The 330M and 130.4M reach figures and ₹218/₹260 floors remain unverified.

## Verification 2 — Netflix (sample row 5; CTV/video)
- `https://www.netflix.com/ads.txt` returned HTTP 200 with `netflix.com, 1, DIRECT` and `OWNERDOMAIN=netflix.com` (file states last modified 2024-05-28).
- Netflix official programmatic buyer pages:
  - `https://advertising.netflix.com/en-us/article/targeting-for-our-programmatic-buyers` says Netflix has partnered with DSPs and describes demographic/geographic, content, audience, device, language and dayparting targeting.
  - `https://advertising.netflix.com/en-gb/article/ad-formats-for-our-programmatic-buyers` says standard video ads are available programmatically as pre-roll and mid-roll, 10–75 seconds.
- What this supports: Netflix documents programmatic video access and publishes an ads.txt file. The ads.txt entry itself identifies Netflix as a direct seller but does not name a DSP/SSP account list.
- What it does **not** prove: India market eligibility, CTV-only reach of 30M, Hindi/English audience split, the ₹650 floor, or availability via the specific DV360 deal in this sample. The official page is global/market-agnostic; require market-specific deal confirmation and seller/supply-path details.

## Verification 3 — NDTV (sample rows 9–11; web + app)
- `https://www.ndtv.com/ads.txt` returned HTTP 200 and declares Google, AdOmega, AdPushup, Rubicon Project, PubMatic, Amazon Publisher Services and other ad systems, with DIRECT and RESELLER records.
- What this supports: NDTV.com publishes a substantial ads.txt authorization file, consistent with programmatic monetization of the web property.
- What it does **not** prove: that all listed partners are active, that each is authorized for every NDTV property, or that NDTV app inventory uses the same file. The sample's ndtv.com, ndtv.in and NDTV app rows need separate property/app IDs, app-ads.txt, geo, language and reach de-duplication evidence.

## Standards reference
- IAB Tech Lab, sellers.json: `https://iabtechlab.com/sellers-json/`. Explains that sellers.json identifies direct sellers/intermediaries and works with ads.txt/app-ads.txt and the OpenRTB SupplyChain object.
- The Trade Desk inventory best practices: `https://open.thetradedesk.com/seller/docsApp/GuidesSeller/ssp/doc/InventoryBestPractices`. Explains ads.txt for web publishers, app-ads.txt for mobile/CTV apps and shared streaming inventory, sellers.json for exchanges/intermediaries, and inventorypartnerdomain for shared CTV supply.

## Verification method and caveat
For each selected row, I checked the publisher-facing transparency file and/or official ad-sales documentation. A public ads.txt record is an authorization declaration, not proof of live delivery, bid volume, current commercial access, or the accuracy of the supplied reach/CPM. Final activation QA must validate the exact seller account against the SSP's current sellers.json and inspect the OpenRTB `schain` on sampled bid requests.
