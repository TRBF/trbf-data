# European defence and dual-use funding rounds 2024–26, by lead investor origin

**13 big defence rounds in Europe this year. Europeans led 2.** 9,656 European equity funding rounds announced from January 2024 to December 2026, each tagged defence, dual-use or neither. The 20 defence and dual-use rounds of $100M or more are checked by hand against the sources, with the lead investor placed by headquarters country.

Page: https://trbf.github.io/trbf-data/europe-defence-rounds-2024-26/

| | |
|---|---|
| Rows | 9,656 |
| Period | 2024–2026 |
| Published | 2026-12-14 |
| Updated | 2026-12-14 |
| Version | 1.0 |

## Files

- `data.csv`: all rows
- `data.json`: same rows, typed
- `summary.csv`: the table above
- `image.png`: image from the post
- `dataset.json`: metadata and column definitions

## Columns

| Column | Type | Description |
|---|---|---|
| `id` | id | Round identifier. R… comes from the European funding rounds dataset, TE-… from the Tech.eu Funding Explorer, NEW_… was added by hand. |
| `company` | string | Company that raised the round. |
| `city` | string | Headquarters city as reported. |
| `country` | country | Headquarters country. |
| `date` | date | Announcement date. |
| `stage` | string | Stage as reported, lower case. |
| `amount_usd` | usd | Round size in US dollars at the rate of the announcement month. For hand-checked rounds, the equity part only. |
| `defence_tag` | enum | defence, dual_use or not. See the method for the rule. |
| `tag_basis` | string | Which step of the tagging rule decided: verified, company_list, keyword, techeu_sector, name. Empty for 'not' by default. |
| `tag_evidence` | string | The quote or label the tag rests on. |
| `tag_evidence_url` | string | Where the evidence was read. |
| `defence_customer_later` | flag | 1 if the company named a defence customer or programme only after this round. The round stays tagged 'not': tags describe the company at the time of the round. |
| `web_verified` | flag | 1 if the round went through the hand review. The verification note says what was confirmed and what was not. |
| `lead_investors` | list | Investors the sources name as lead or co-lead. |
| `lead_investor_countries` | string | Headquarters country of each lead, same order. Hand-checked rounds only. |
| `lead_origin` | string | US, Europe, mixed (US and European co-leads), other or unknown (no lead named). Hand-checked rounds only. |
| `lead_press_only` | list | Investors that press reports call lead when no company, investor or law-firm source does. Not used for lead_origin. |
| `lead_us_auto` | flag | 1 if an automatically placed lead investor is headquartered in the US (from the European funding rounds dataset). Empty when no lead is placed. |
| `investors` | list | All investors named in the sources. |
| `investor_countries` | countries | Headquarters countries of the automatically placed investors. |
| `in_funding_dataset` | flag | 1 if the round is in the European funding rounds dataset. |
| `in_techeu` | flag | 1 if the round is in the Tech.eu Funding Explorer. |
| `techeu_sectors` | list | Sector labels Tech.eu gives the company. |
| `verification_note` | string | What the sources say about the round and what is not confirmed. |
| `quality_flags` | string | Known problems with the row, separated by ` | `. |
| `source_names` | list | Outlets or datasets the row comes from. |
| `source_urls` | urls | Links to the source articles or dataset entries. |

## Method

- Two sources were merged: the 7,169 rounds of the [European funding rounds dataset](https://trbf.github.io/trbf-data/europe-funding-2024-26/) and the 8,320 equity rounds with a disclosed amount in the Tech.eu Funding Explorer. 5,622 rounds are in both; 2,696 were added from Tech.eu.
- Removed: 89 rounds that Tech.eu files as debt or grants, 100 duplicates and non-startup rows (fund closes, listed companies, programmes), and 28 rows removed in the hand review (duplicates, debt, US-headquartered companies, undisclosed amounts, financings that are not start-up rounds).
- Tagging rule, first match wins: (1) round reviewed by hand, (2) company whose other round was reviewed by hand, (3) the article description contains a defence term (defence, military, weapon, missile, munition, warfare, battlefield, combat, counter-UAS, armed forces, NATO, national security, tactical) and no exclusion term, (4) Tech.eu sector 'Defence', (5) 'defence' in the company name. Everything else is 'not'.
- Defence = sells mainly to armed forces or describes itself as a defence company. Dual-use = the company or the coverage of the round names a defence or national-security customer, contract or programme next to civil ones, at the time of the round. A defence-fund shareholder alone does not count.
- Every defence or dual-use round of $100M or more was checked against the company, an investor or a news report: amount, date, equity or not, headquarters, and who led. Smaller rounds down to $50M went through the same review; where a second source could not be read, the verification note says so. Lead origin is the headquarters country of the named lead or co-leads.
- The share of big-round money divides defence and dual-use rounds of $100M+ by all European equity rounds of $100M+ in the dataset.

## Caveats

- Small rounds are tagged by keyword and by Tech.eu's sector label only, so the count of small defence rounds is a floor. The $100M+ list is complete as far as two independent searches could establish.
- The denominator is not checked by hand row by row. With only the rows Tech.eu also lists, the 2026 share is 11.5% instead of 10.5%.
- One round moves the totals: without Helsing's $1.8bn the 2026 share is 8.0%.
- Large rounds are US-led across European tech, not only in defence: 65% of other $100M+ rounds with a placed lead had a US lead or co-lead in 2026.
- Counting only rounds led by US investors alone, the US share of 2026 defence money is 29%.
- Rounds with an undisclosed amount are left out (for example Tekever, May 2025). US-headquartered companies with European roots are left out (Auterion, Apex, Saildrone).

## Sources

- [European funding rounds 2024–26 (trbf-data)](https://trbf.github.io/trbf-data/europe-funding-2024-26/): Base rounds, article descriptions, automatic investor placement (Own dataset)
- [Tech.eu Funding Explorer API](https://funding.tech.eu/): Second source of rounds, sector labels, debt and grant classification (Public read API; facts and links only)
- [Company and investor press releases](https://helsing.ai/newsroom): Hand check of amount, date and lead investor for defence rounds (Facts and links only)
- [FinSMEs, Tech.eu, Silicon Canals, EU-Startups, TechCrunch, Tech Funding News](https://tech.eu/): Funding announcements and second confirmation (Facts and links only)

## Use and cite

Free to use with a link to this page. Rows taken from the Fliar Radar dataset carry its non-commercial licence (see `source_names`); each row otherwise states facts from the linked articles.

> Tudor-Florin Râpă-Bălan (2026). European defence and dual-use funding rounds 2024–26, by lead investor origin. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-defence-rounds-2024-26/

## Changelog

- 2026-12-14 (v1.0): First release.
