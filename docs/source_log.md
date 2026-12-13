# Source log and verification notes

Research snapshot: 11 December 2026; live ads.txt rechecked 13 December 2026. Public files can change. Re-fetch the exact property/app and seller account before campaign activation.

## Verification 1 — JioHotstar (sample rows 1–2; web-domain evidence only)

- A live fetch of `https://www.jiohotstar.com/ads.txt` on 13 December 2026 returned HTTP 200 and contained Google, PubMatic, OpenX, AppNexus, `telaria.com` and `rubiconproject.com` entries, among others. I did not find a literal `magnite.com` or `tremorhub.com` seller-domain line in that live response. Do not label those literal entries as Magnite without separate seller-entity confirmation.
- Supports: a publisher-facing domain declares programmatic seller relationships.
- Does not prove: a specific seller account is active; that the declarations cover a particular mobile app or CTV app; that the supplied reach or floor is correct; or that a specific DV360 deal is available. Obtain app/store identity, app-ads.txt, inventorypartnerdomain where relevant, sellers.json and bid-request SupplyChain evidence.

## Verification 2 — Netflix (sample row 5; market eligibility unresolved)

- `https://www.netflix.com/ads.txt` was reported as HTTP 200 in the original research pass, with `netflix.com, 1, DIRECT` and owner-domain information.
- Netflix's programmatic buyer information: `https://advertising.netflix.com/en-us/article/targeting-for-our-programmatic-buyers` and ad formats: `https://advertising.netflix.com/en-gb/article/ad-formats-for-our-programmatic-buyers`. These describe programmatic video buying and targeting, but are market-agnostic.
- Netflix Help Center explains that an ad-supported plan may be unavailable in a region: `https://help.netflix.com/en/node/127865`. This page does not, by itself, establish India-specific commercial eligibility for the inventory row.
- Secondary trade reporting cited in the proposed patch suggested no India ad-tier launch; that is not sufficient evidence for a categorical product-status assertion. Therefore this dataset marks India eligibility **unconfirmed** and holds the row pending written confirmation from Netflix or its authorized seller.
- Does not prove: India eligibility, the 30M CTV reach, Hindi/English share, ₹650 floor, deal type or a DV360 deal path.

## Verification 3 — NDTV (sample rows 9–11; web and app evidence kept separate)

- `https://www.ndtv.com/ads.txt` was reported as HTTP 200 in the original research pass and declared Google, AdOmega, AdPushup, Rubicon Project, PubMatic, Amazon Publisher Services and other ad systems.
- NDTV's official apps page, `https://www.ndtv.com/apps`, links to its Hindi destination and describes NDTV News content in English, Hindi, Marathi and more. This supports the existence of Hindi content, not a particular impression share.
- Android app listing: `https://play.google.com/store/apps/details?id=com.july.ndtv&hl=en`; iOS listing: `https://apps.apple.com/in/app/ndtv/id377869410`.
- What remains unverified: ndtv.in and the NDTV app do not inherit ndtv.com's ads.txt declarations automatically; app-ads.txt and exact seller-account/SChain checks are still required. App language mix, UP reach, women 25–34 reach and floor also remain unverified.

## Language-label review

- The raw export says bhaskar.com = Marathi, Zee News app = Punjabi and ndtv.in = English.
- NDTV's official app/site navigation identifies ndtv.in as its Hindi destination, so the cleaned file records Hindi as a publisher/property-level correction while explicitly leaving impression share unverified.
- Hindi is a plausible candidate for bhaskar.com and Zee News, but the supplied evidence does not establish page/app-level language distribution. Their source labels are preserved and the Hindi candidate is marked unverified. Do not use those candidate labels as targeting facts.

## Meta / WhatsApp inventory interpretation

- Meta's Audience Network documentation describes monetization of third-party mobile apps through Meta advertising: `https://www.facebook.com/business/help/2122368217844346` and `https://www.facebook.com/audiencenetwork/resources/glossary`.
- This does not establish that the supplied facebook.com web row is Facebook in-app inventory or that it is available through DV360. The row is rejected **as listed**, pending exact product, placement and seller/deal evidence.
- The whatsapp.com web-display row likewise contains no named ad product, placement or authorized seller path. It is rejected **as listed**, not as a universal statement about all WhatsApp advertising products.

## Standards reference

- IAB Tech Lab sellers.json: `https://iabtechlab.com/sellers-json/`. sellers.json identifies seller entities and works with ads.txt/app-ads.txt and the OpenRTB SupplyChain object.
- The Trade Desk inventory best practices: `https://open.thetradedesk.com/seller/docsApp/GuidesSeller/ssp/doc/InventoryBestPractices`. Describes ads.txt for web, app-ads.txt for apps/CTV, sellers.json and inventorypartnerdomain for shared CTV supply.

## Verification method and caveat

A public ads.txt/app-ads.txt record is an authorization declaration, not proof of live delivery, bid volume, current commercial access, audience composition, reach, price or campaign eligibility. Full activation QA must validate the exact seller account against the current sellers.json and inspect the OpenRTB `schain` on sampled bid requests. The optional script in this repository checks Google DIRECT IDs only; it is not a complete supply-path audit.
