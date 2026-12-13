# European research spinouts and who bought them, 2024–26

**Europe's spinout buyers are drug makers. Its tech spinouts leave Europe.** 1,006 companies that came out of European universities and public research institutes and had an event between January 2024 and December 2026: 169 sold, 5 listed, 832 raised a round and stayed independent. 20 research spinouts were sold for $100M or more at a disclosed or reported price.

Page: https://trbf.github.io/trbf-data/europe-spinout-outcomes-2024-26/

| | |
|---|---|
| Rows | 1,006 |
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
| `id` | id | Row identifier, stable across versions. |
| `company` | string | Company name. |
| `institution` | string | University or public research institute the company came out of, as stated by the source. Several joined by `; `. |
| `institution_short` | string | First-named institution, normalised. |
| `institution_country` | country | Country of that institution. |
| `founded_year` | int | Founding year where a source gives it. |
| `spinout_basis` | enum | Why the row counts as a research spinout: `tto_list` or `institution_list` (the institution's own spin-off list or news), `company_statement`, `press`, `funding_article` (stated in a funding announcement, extracted by script), `student_founded`, `disputed`, `unchecked` (origin not page-checked), `not_spinout` (checked, no research origin found). |
| `research_spinout` | flag | 1 if counted as a research spinout. 0 for rows that were checked and left out (not_spinout, student_founded, disputed). |
| `sector` | string | biotech, medtech, software_ai, semis_hardware, quantum, energy_climate, space or other. Filled for researched deals only. biotech and medtech are life science; the rest is tech. |
| `outcome` | enum | `sold` (acquisition, majority stake, merger, take-private or asset sale announced 2024–26), `listed` (IPO or SPAC listing), `independent` (raised an equity round 2024–26, no sale found). |
| `deal_type` | string | acquisition, majority_stake, merger, take_private, asset_sale or ipo. |
| `deal_status` | string | completed, announced or terminated, as of the source. Empty when not checked. |
| `announced_date` | date | Deal announcement date; year only for rows carried over from the earlier exits table. Two rows announced in 2023 are kept for reference and flagged in `chart_exclusion`. |
| `acquirer` | string | Direct buyer. |
| `acquirer_country` | country | Headquarters country of the direct buyer; private-equity firms by firm headquarters. |
| `buyer_region` | string | US, Europe (EU, UK, EFTA) or Other, from `acquirer_country`. |
| `acquirer_parent` | string | Parent of the buyer where it differs. |
| `acquirer_parent_country` | country | Headquarters country of the parent. |
| `value_headline_usd` | usd | Headline deal value including milestones, in US dollars at announcement. Empty when undisclosed. |
| `value_upfront_usd` | usd | Upfront part where stated. |
| `value_kind` | string | What the headline value is: upfront_plus_milestones, price, equity_value, valuation (majority stake at a stated valuation), reported (a press figure, not disclosed by the parties) or distressed. |
| `value_note` | string | Original wording and currency; says `reported` when the figure comes from the press, not the parties. |
| `distressed` | flag | 1 if sold out of insolvency, restructuring or wind-down. Filled for sold rows. |
| `listed_at_sale` | flag | 1 if the company was stock-market listed when sold. Filled for large deals only; empty means not recorded. |
| `in_headline` | flag | 1 for the deals on the chart; the rules are in the method. |
| `chart_exclusion` | string | For a sale of $100M or more that is not on the chart: the rule that excluded it. |
| `hq_country` | country | Company headquarters country in the funding data. |
| `hq_city` | string | Company headquarters city in the funding data. |
| `n_rounds` | int | Equity rounds found for 2024–26. |
| `raised_usd` | usd | Sum of those rounds. |
| `largest_round_usd` | usd | Largest of those rounds. |
| `last_round_date` | date | Date of the latest round found. |
| `lead_investors` | list | Lead investors of the largest round. |
| `has_us_investor` | flag | 1 if any placed investor in the 2024–26 rounds is US-headquartered; empty when no investor could be placed. |
| `lead_us` | flag | 1 if a lead investor is US-headquartered; empty when the lead is not placed. |
| `confidence` | string | `verified` (deal page opened and quote seen), `snippet` (seen in a search-result excerpt, page not opened), `list` (institution list match), `extracted` (script-extracted from a funding article). |
| `notes` | string | Remarks on origin, status and buyer. |
| `source_urls` | urls | Sources for the row. |

## Method

- The starting point is 12,243 companies taken from 111 named sources (spin-off lists of universities and research institutes, transfer-office portfolios, national reports), plus a table of 7,169 European equity rounds for 2024–26.
- **Sold or listed:** exits from an earlier check of those lists, plus research passes on 13 December 2026 through press releases, university news and trade press that re-checked every deal of $100M or more. Each of those rows records the page that states the deal and the page that states the research origin.
- **Independent:** a spinout from the lists that raised at least one equity round in 2024–26 (matched by name and country) and has no sale on record, plus companies whose funding announcement names the institution they came from.
- **The chart** uses the rows with `in_headline` = 1. Rules, in order: sold (acquisition, majority stake, merger, take-private) with the deal announced in 2024–26; a research spinout by the institution's list, the company's statement or established press; a price disclosed by the parties or a figure reported by a named outlet, $100M or more including milestones; not a stock-market listed company 20 or more years old at the sale. Every large deal that fails a rule keeps its row, with the reason in `chart_exclusion`.
- Buyers are placed by headquarters country; where a group pays through an affiliate (Roche through Foundation Medicine), the group counts. Sector: biotech and medtech count as life science (drugs, diagnostics and medical devices), everything else as tech.

## Caveats

- The 20 are a floor. Not every candidate could be checked; the unchecked ones on record have American buyers, except Silex Microsystems, a KTH spinout whose Chinese owner reportedly sold a stake to Swedish investors in 2025, for which no source could be opened. Eight of the 20 are announced deals whose closing was not sourced.
- Three chart values are press figures, not disclosed prices (`value_kind` = reported): Textkernel, Exscientia and mimic robotics. mimic is drawn at EUR 300M on a Handelsblatt report of 'hundreds of millions, possibly exceeding 300 million euros'. It is the only tech spinout with a European buyer; without press figures there is none.
- Most life-science spinouts left Europe too: 8 of 14, Tubulis the largest. The chart's claim is about who the European buyers are, not about where drug spinouts go.
- Deals with no reported price are not drawn. 58 spinouts in the table went to European buyers at a small or unknown price, among them Prior Labs (SAP), Septentrio (Hexagon), Fernride (Quantum Systems), Sevensense (ABB) and Emmi AI (Mistral). Pharma discloses prices more often than tech does, which favours the pattern.
- Values are of different kinds (`value_kind`): upfront plus milestones that may never be paid, a valuation for a majority stake (Nexthink), an equity value, a distressed sale (Mynaric).
- Left out on contested origin: Verona Pharma (Merck, about $10bn), Darktrace (Thoma Bravo, $5.3bn), Merus (Genmab, $8bn). Left out on age: MorphoSys, u-blox, Mithra, CureVac. Outside the window: Olink, Orchard. With the four old listed companies the chart would have 24 deals, 14 leaving Europe.
- 144 independent rows rest on a script reading a funding article (`spinout_basis` = funding_article); roughly one in five of those has an imperfect field. Swiss spinouts are over-represented among small sales.

## Sources

- [Spin-off lists and portfolios of universities, institutes and transfer offices (111 named sources)](https://entrepreneurship.ethz.ch/startup-stories/explore-startup-portraits-and-success-stories/uebersicht-eth-spin-offs.html): Which companies are research spinouts; ETH Zurich shown as the example, each row links its own list (Facts and links only)
- [Max Planck Innovation spin-off list](https://www.max-planck-innovation.com/spin-off/innovative-spin-offs.html): Origin of MorphoSys and Cardior (Facts and links only)
- [Royal Academy of Engineering, Spotlight on Spinouts 2026](https://raeng.org.uk/media/yfpdjrqu/01_spotlight_report_final_2026.pdf): UK spinout exits and origins (Facts and links only)
- [Swiss Venture Capital Report 2025 and 2026](https://www.seca.ch/media/dfom01dp/vcreport_2026_web.pdf): Swiss exits and rounds (Facts and links only)
- [Company, buyer and university press releases](https://www.gilead.com/news): Deal terms; each row links the release used (Facts and links only)
- [startupticker.ch, Tech.eu, Fierce Biotech, pharmaphorum and other trade press](https://www.startupticker.ch/): Deal announcements and reported values (Facts and links only)
- [European funding rounds 2024–26 (own dataset)](https://trbf.github.io/trbf-data/europe-funding-2024-26/): Rounds raised by spinouts that stayed independent (See that page)

## Use and cite

Free to use with a link to this page. Each row states facts from the linked pages.

> Tudor-Florin Râpă-Bălan (2026). European research spinouts and who bought them, 2024–26. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-spinout-outcomes-2024-26/

## Changelog

- 2026-12-14 (v1.0): First release with the post.
