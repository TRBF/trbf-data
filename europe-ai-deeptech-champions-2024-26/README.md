# Europe's AI and deep-tech funding rounds 2024–26, and each country's top raiser

**30 countries, 30 champions. Mistral outraised 26 of them combined.** 2,997 equity rounds raised by 2,539 European AI and deep-tech companies from January 2024 to 12 December 2026, with the company that raised the most in each of 30 countries flagged. The 211 rounds of the leading companies were checked against announcements and press.

Page: https://trbf.github.io/trbf-data/europe-ai-deeptech-champions-2024-26/

| | |
|---|---|
| Rows | 2,997 |
| Period | 2024–2026 |
| Published | 2026-12-13 |
| Updated | 2026-12-13 |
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
| `id` | id | Round identifier, stable across versions. R… ids match europe-funding-2024-26; V… ids are rounds added by the web check. |
| `company` | string | Company that raised the round. |
| `city` | string | Headquarters city as reported. |
| `country` | country | Headquarters country under the headquarters rule. |
| `date` | date | Announcement date. |
| `stage` | string | Stage as reported, lower case. Empty when the source names none. |
| `amount_usd` | usd | Amount of the round in US dollars. |
| `category` | string | ai, or the deep-tech field (robotics, space, quantum, chips, fusion, defence) for checked rows; `deeptech` for script-classified hardware companies. |
| `instrument` | string | equity, convertible, or mixed (equity announced together with debt, grant or secondary shares). |
| `counted` | flag | 1 if the row counts towards company totals under the counting rule; 0 for unconverted convertibles, "up to" amounts and rounds that may sit inside another row. |
| `upper_bound` | flag | 1 if the amount is a ceiling (undisclosed split or unclosed part), 0 if not; empty for unchecked rows. |
| `verified` | flag | 1 if the round was checked against its announcement on 2026-12-13, 0 if extracted by script. |
| `is_champion` | flag | 1 if the company is the top-raising company of its country in this table. |
| `note` | string | Quality flags of the script, or a remark on what the amount includes. |
| `source_urls` | urls | Announcement or coverage the row rests on. |

## Method

- Base: the 7,169 European equity rounds of the europe-funding-2024-26 dataset. A company is kept if a source describes it as an AI company or its description matches a frontier-hardware keyword (robotics, autonomy, drones, space, quantum, chips, photonics, fusion, nuclear, defence). Duplicates and out-of-scope companies found by a manual scan of all rounds of $100M and more were removed.
- For each of 32 countries (EU, UK, Switzerland, Norway, Iceland, Liechtenstein) the leading companies were checked on the web on 13 December 2026: every round, its amount, date, instrument and where the company says it is headquartered. Those 211 rows (`verified` = 1) replace the script-extracted rows of the same companies.
- Counted: priced primary equity that has closed, in rounds announced 1 January 2024 to 12 December 2026. Not counted: debt, grants, secondary sales, convertible notes and SAFEs that have not converted, undrawn or "up to" amounts, and unclosed parts of rounds. A round that mixes equity with something else and discloses no split is counted in full and flagged `upper_bound` = 1. Rows with `counted` = 0 stay in the table but not in any total.
- Headquarters: where the company itself says it is headquartered. Where it names none, the country it was founded in, unless the company or a named press report says the headquarters has moved.
- The champion of a country is the company with the largest sum of counted rows. Subsidiaries controlled and funded by a parent are left out (Isomorphic Labs, Alphabet), as are listed companies, state or foundation vehicles, and software that uses AI but is not sold as an AI product, including security software.

## Caveats

- Only the leading companies of each country are checked. The other 2,786 rows are extracted from articles by script; roughly one in five has an imperfect field. Do not use an unchecked row without opening its source.
- Three champion totals are upper bounds: Tekever (Portugal; its US$580M Series D is a first close that covers the majority of the round, so the total lies between $364M and $654M), XOCEAN (Ireland; instrument not named), Sunrise Robotics (Slovenia; equity mixed with debt). EnduroSat's $309M is a floor: two earlier 2025 rounds may sit inside a later announcement and are not counted.
- Four national calls cannot be settled from public sources: Spain (Multiverse Computing has $242M closed; PLD Space has $209M closed and a further EUR 108M reported as secured, and leads if that has closed; where ranges overlap the champion is the company with the higher closed total), Switzerland (Kandou AI $225M, Gravis Robotics $223M), Czechia (EquiLibre's 2026 round is undisclosed), Sweden (Legora, $1.4bn, was founded in Stockholm; TechCrunch reported on 10 March 2026 that it is now headquartered in New York, so it is not counted and Lovable leads).
- The headquarters rule decides some contested cases: Tekever is Portuguese (names no headquarters, founded in Lisbon), Omilia is Cypriot (its site labels Larnaca the corporate headquarters), Wonderful is Dutch (founded in Israel; tech.eu reports it now headquartered in Amsterdam, Globes says Tel Aviv). ElevenLabs, 1X, Starship, Daytona, Skeleton and Auterion are not counted for Poland, Norway, Estonia, Croatia or Switzerland.
- If every company the check marked as borderline were admitted, 12 champions would change (among them Isomorphic Labs for the UK and Legora for Sweden). Mistral would still exceed the 26 smallest combined and the top three would hold about 70% in both cases.
- Funding is heavy-tailed and large economies have more companies: the UK, Germany and France hold 74% of all money in this table, and the list of runner-ups has the same shape (top three: 70%). The concentration is mostly country size. Which fields the champions are in, and the position of small countries such as Bulgaria and Finland, are not.
- Germany and France are under-covered in the script-extracted rows. Amounts not in dollars were converted at the rate of the announcement month (Mistral's Series D at the ECB rate of the day).

## Sources

- [europe-funding-2024-26 (own dataset)](https://trbf.github.io/trbf-data/europe-funding-2024-26/): Base table of rounds (Own data)
- [Company press releases and newsrooms](https://mistral.ai/news): Amounts, dates and headquarters wording of the leading companies (Facts and links only)
- [Tech.eu and its funding explorer](https://funding.tech.eu/): Cross-check of rounds per country (Facts and links only)
- [TechCrunch, The Next Web, Sifted, EU-Startups, FinSMEs, ArcticStartup, The Recursive, Silicon Canals](https://techcrunch.com/): Funding announcements (Facts and links only)
- [World Bank, GDP in current US dollars, 2024 (NY.GDP.MKTP.CD)](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD): Size check in the method notes (CC BY 4.0)

## Use and cite

Free to use with a link to this page. Rows taken from the Fliar Radar dataset carry its non-commercial licence (see `source_names`); each row otherwise states facts from the linked articles.

> Tudor-Florin Râpă-Bălan (2026). Europe's AI and deep-tech funding rounds 2024–26, and each country's top raiser. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-ai-deeptech-champions-2024-26/

## Changelog

- 2026-12-13 (v1.0): First release with the post.
