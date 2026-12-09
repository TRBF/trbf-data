# European funding rounds 2024–26, by investor origin

**The bigger the round, the more American the money.** 7,169 European equity funding rounds announced from January 2024 to December 2026. 5,018 have at least one investor placed by headquarters country.

Page: https://trbf.github.io/trbf-data/europe-funding-2024-26/

| | |
|---|---|
| Rows | 7,169 |
| Period | 2024–2026 |
| Published | 2026-12-08 |
| Updated | 2026-12-09 |
| Version | 1.1 |

## Files

- `data.csv`: all rows
- `data.json`: same rows, typed
- `summary.csv`: the table above
- `image.png`: image from the post
- `dataset.json`: metadata and column definitions

## Columns

| Column | Type | Description |
|---|---|---|
| `id` | id | Round identifier, stable across versions. |
| `company` | string | Company that raised the round. |
| `city` | string | Headquarters city as reported. |
| `country` | country | Headquarters country. |
| `date` | date | Announcement date; the publication date of the earliest source when the article gives none. |
| `stage` | string | Stage as reported, lower case. Empty when the source names none. |
| `amount_usd` | usd | Round size in US dollars, converted at the rate of the announcement month. |
| `investors` | list | All investors named in the sources. |
| `lead_investors` | list | Investors the sources name as lead or co-lead. |
| `investor_countries` | countries | Headquarters countries of the placed investors. `EU` marks an EU institution such as the EIC Fund. |
| `n_investors_placed` | int | Number of investors placed by country. Rounds with 0 are outside the shares. |
| `has_us_investor` | flag | 1 if a placed investor is headquartered in the US. Empty when no investor is placed. |
| `has_non_european_investor` | flag | 1 if a placed investor is headquartered outside the EU, UK and EFTA. Empty when no investor is placed. |
| `lead_placed` | flag | 1 if a lead investor is placed by country. |
| `lead_us` | flag | 1 if a placed lead investor is headquartered in the US. Empty when no lead is placed. |
| `quality_flags` | string | Known problems with the row, separated by ` | `. |
| `source_names` | list | Outlets or datasets the row comes from. |
| `source_urls` | urls | Links to the source articles or dataset entries. |

## Method

- 8,622 funding announcements were collected from FinSMEs, EU-Startups, Tech.eu, Silicon Canals, ArcticStartup, UKTN and two open datasets. Each row links its sources.
- Debt, grants, crowdfunding, acquisitions, duplicates and companies outside the EU, UK and EFTA were removed, leaving 7,169 equity rounds.
- Investors are placed by headquarters country. A US fund investing from a London office counts as US.
- The shares use the 5,018 rounds with at least one placed investor. US-led uses only rounds where the lead investor is placed.

## Caveats

- About half of investor mentions are placed. Unplaced investors and angels are left out, so the US shares are floors and the European-only share is a ceiling.
- Rounds were extracted from articles by script. Roughly one row in five has an imperfect field; see the `quality_flags` column.
- Germany and France are under-covered because their main funding trackers do not allow automated access.
- Bigger rounds list more investors (about 4 under $5M, 7 above $100M), so part of the rise in the US-investor share is mechanical. The US-led share does not have that problem.

## Sources

- [FinSMEs](https://www.finsmes.com/): Funding announcements (Facts and links only)
- [EU-Startups](https://www.eu-startups.com/): Funding announcements (Facts and links only)
- [Tech.eu](https://tech.eu/): Funding announcements and weekly recaps (Facts and links only)
- [Silicon Canals](https://siliconcanals.com/): Funding announcements (Facts and links only)
- [ArcticStartup](https://arcticstartup.com/): Nordic and Baltic announcements (Facts and links only)
- [UKTN](https://www.uktech.news/): UK announcements (Facts and links only)
- [Just Raised (Hugging Face: LoLwtf/startup_funding_rounds)](https://huggingface.co/datasets/LoLwtf/startup_funding_rounds): Additional rounds, snapshot 2026-11-20 (CC BY 4.0)
- [Fliar Radar (Hugging Face: fliarbi/global-startup-funding)](https://huggingface.co/datasets/fliarbi/global-startup-funding): Additional rounds, 25% sample released 2026-10-17 (CC BY-NC 4.0)
- [Wikidata, investor websites](https://www.wikidata.org/): Investor headquarters (CC0 / public pages)

## Use and cite

Free to use with a link to this page. Rows taken from the Fliar Radar dataset carry its non-commercial licence (see `source_names`); each row otherwise states facts from the linked articles.

> Tudor-Florin Râpă-Bălan (2026). European funding rounds 2024–26, by investor origin. Version 1.1. trbf-data. https://trbf.github.io/trbf-data/europe-funding-2024-26/

## Changelog

- 2026-12-09 (v1.1): Standard format: `rounds.csv` became `data.csv`, `chart.png` became `image.png`; added `id`; countries as ISO codes; `hq_city`, `hq_country`, `round_date`, `amount_clean_usd`, `n_known`, `has_us`, `has_non_eu`, `lead_known` renamed; US flags are now empty instead of 0 when no investor is placed. No row or number changed.
- 2026-12-08 (v1.0): First release with the post.
