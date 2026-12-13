# 30-minute interview walkthrough

## Suggested agenda

| Time | Section | What to demonstrate |
|---|---|---|
| 0–3 min | Problem framing | Explain that the assignment is about inventory trust, not merely cleaning a spreadsheet. |
| 3–9 min | Data audit | Walk through the five risks and explain severity in terms of planner and campaign impact. |
| 9–15 min | Verification | Show the three publisher checks and clearly separate domain authorization from app supply, reach and deal eligibility. |
| 15–23 min | Planner experience | Demonstrate why the brief has no exact match, what candidate inventory can be shown, and which fields block eligibility. |
| 23–27 min | QA tooling | Run the offline validator; explain the optional Google DIRECT app-ads check and its limits. |
| 27–30 min | Trade-offs and questions | Explain assumptions, what you would validate next with the supply team, and how you would measure success. |

## Opening (about 45 seconds)

“I approached this assignment as an inventory-trust problem with a planner experience on top. I first preserved the original export and identified the data issues most likely to create a bad buying decision. I then checked three publishers using public transparency files and official product information, while separating what those sources prove from what they do not prove. Finally, I designed the planner response around the actual brief. The key finding is that the dataset can produce investigation candidates, but it cannot support a verified exact match for Uttar Pradesh women aged 25–34.”

## Core narrative

1. **Start with the buyer risk.** A row can have a low CPM and high reach yet still be unusable because its identity, seller path, market eligibility or targeting evidence is missing.
2. **Show the audit trail.** Open raw_inventory.csv, then cleaned_inventory.csv. Explain why source values remain beside normalized/candidate values.
3. **Explain the nuanced dispositions.** Facebook and WhatsApp are rejected as listed, not universally declared unbuyable. Netflix is held because India eligibility is not established. Candidate language corrections remain unverified where evidence is insufficient.
4. **Show the planner decision.** The brief requires Hindi news, mobile, Uttar Pradesh, women 25–34 and CPM below ₹100. The export lacks key dimensions, so the correct UX is a partial-match/candidate state with visible missing data—not a false exact match.
5. **Close with the next product increment.** Add stable inventory IDs, state × age × gender × language distributions with a common base, unique reach methodology, dated CPM/deal details and seller-path status.

## Likely interviewer questions

**Why didn't you simply correct the language labels?**  
Because a publisher's primary brand language does not prove the language distribution of a particular page, app or placement. I preserved the source value and recorded candidate corrections separately until impression-level evidence is available.

**Why not use the 18M TV9 audience and calculate women aged 25–34?**  
The supplied gender and age values are marginal distributions. Multiplying them assumes independence and does not provide a measured intersection, a common base or Uttar Pradesh-specific reach. Also, TV9 is not one of the 16 inventory rows.

**Why reject Facebook and WhatsApp but only hold Netflix?**  
The supplied Facebook and WhatsApp rows do not identify a defensible web placement or seller/deal path, so they fail as listed. Netflix has public evidence of programmatic advertising in some markets, but this sample does not establish India eligibility. The statuses reflect evidence strength, not assumptions about every product a publisher may offer.

**What would you ask the supply team next?**  
For each candidate SKU: exact property/app and placement IDs; app-ads.txt/ads.txt seller account; sellers.json entity and bid-request schain; India/DV360 deal eligibility; language and state-level impression shares; women 25–34 distribution with base and methodology; unique reach period; and a dated, format-specific CPM.

## Demo checklist

- [ ] Open README and explain repository structure.
- [ ] Compare raw and cleaned CSV; point out source-value preservation.
- [ ] Open source_log.md and show one “what it proves / what it does not prove” example.
- [ ] Run `python src/validate_inventory.py`.
- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Show the planner's missing-data decision and the interview Q&A.
