# Who funds each European country's big rounds: home or foreign investors, 2024–26

**Swiss money starts Swiss startups. Someone else scales them.** 7,169 European funding rounds announced from January 2024 to December 2026, each flagged for whether an investor from the startup's own country is in it. 5,018 have at least one investor placed by headquarters country. The 27 Swiss rows of $100M and up were checked by hand: 21 stand as rounds of $100M and up, and a Swiss investor is named in 4.

Page: https://trbf.github.io/trbf-data/europe-domestic-investors-2024-26/

| | |
|---|---|
| Rows | 7,169 |
| Period | 2024–2026 |
| Published | 2026-12-20 |
| Updated | 2026-12-20 |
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
| `id` | id | Round identifier, same as in the source dataset. |
| `company` | string | Company that raised the round. |
| `city` | string | Headquarters city as reported. |
| `country` | country | Headquarters country of the company. |
| `date` | date | Announcement date. |
| `stage` | string | Stage as reported, lower case. |
| `amount_usd` | usd | Round size in US dollars, converted at the rate of the announcement month. |
| `size_band` | string | under_5m, 5m_20m, 20m_100m or 100m_plus. |
| `investors` | list | Investors named in the sources, after removing cut-off text. |
| `investor_countries` | countries | Headquarters countries of the placed investors. EU marks an EU institution. |
| `n_investors_placed` | int | Number of investors placed by country. Rounds with 0 are outside the shares. |
| `has_domestic_investor` | flag | 1 if a placed investor is headquartered in the company's country. Empty when no investor is placed. |
| `has_other_european_investor` | flag | 1 if a placed investor is headquartered in another EU, UK or EFTA country, or is an EU institution. |
| `has_us_investor` | flag | 1 if a placed investor is headquartered in the US. |
| `has_non_european_investor` | flag | 1 if a placed investor is headquartered outside the EU, UK and EFTA. |
| `hand_checked` | flag | 1 for the 27 Swiss rows of $100M and up checked by hand. |
| `hand_status` | string | counted or excluded, for hand-checked rows. |
| `hand_has_domestic_investor` | flag | Hand check: 1 if a Swiss investor is named in the round. Empty when no investor is named or the row is excluded. |
| `hand_note` | string | What the source says about the investors or why the row was set aside. |
| `source_names` | list | Sources of the round. |
| `source_urls` | urls | Source URLs; hand-checked rows add the page used for the check. |

## Method

- Rounds come from the dataset European funding rounds 2024–26, by investor origin (7,169 funding rounds from FinSMEs, EU-Startups, Tech.eu, Silicon Canals, ArcticStartup, UKTN and two open datasets). Each row links its sources.
- Investors are placed by headquarters country. A round has a home investor when at least one placed investor is headquartered in the startup's country. A US fund investing from a Zurich office counts as US.
- Shares use the 5,018 rounds with at least one placed investor, split into four size bands: under $5M, $5–20M, $20–100M, $100M and up.
- All 27 Swiss rows of $100M and up were checked by hand against the company release or a news report. Six were set aside: an asset-backed fleet loan (Carvolution), a contribution in kind to a listed hotel company (Ultima Capital), an undisclosed infrastructure investment (Youdera), a cumulative funding total (ANYbotics), a $30M Series A reported with collaboration payments (SixPeaks Bio) and an amount not confirmed from a source (Distalmotion, February 2025). Of the 21 left, 4 name a Swiss investor: Alentis Therapeutics (BB Pureos), Climeworks (BigPoint Holding, Partners Group), Granite Bio (Novartis Venture Fund) and Acutronic Group (Pictet Alternative Advisors). Two of the 21 (both CeQur) name no investor, so the count is 4 of 19 among rounds that name one. The hand check is in the hand_* columns; the automatic flags are unchanged so every country is counted on the same rule.
- Sector check: rounds were tagged as health by whole words in the company name (therapeutics, bio, pharma, medical, health and similar) or a life-science specialist among the investors. On the automatic count, of $100M+ placed rounds outside Switzerland, health rounds have a home investor in 23 of 37 and other rounds in 130 of 250. In Switzerland: 2 of 11 health rounds and 0 of 7 others. The tag is approximate.
- Syndicate-size check: placed investors per $100M+ round average 4.5 in Switzerland and 4.5 in the rest of Europe, so the Swiss gap is not a matter of fewer investors per round.
- Investor lists were cleaned for this release: text cut off mid-phrase was removed or trimmed in 344 rows. Nine rows listed the company as its own investor; that entry was taken out of the placement, and three rows lost their home-investor flag as a result (Vertical Aerospace, Eneida, CeLLife Technologies). This moves the rest of Europe at $100M and up from 154 to 153 of 287. Where a cut-off name of a real investor was removed, the placement count can exceed the names listed.

## Caveats

- About half of investor mentions are placed. Unplaced investors are left out, so the home-investor shares are floors. The hand check shows how much this matters for Switzerland: 2 of 18 automatic, 4 of 21 by hand. Other countries were not hand-checked and would also rise.
- The Swiss Venture Capital Report lists show Swiss participation in 5 of 12 rounds of CHF 100m and up for 2022-25, a different period, threshold and investor list. This press-based count is likely to understate Swiss participation.
- The automatic Swiss count includes four rows the hand check set aside; without them it is 2 of 14.
- The rest of Europe was not cleaned by hand and still contains some loan and bank-credit rows.
- The rest of Europe still contains at least four rounds listed twice under two names (Flo, MMI, Oxford Quantum Circuits, Isomorphic Labs). Without them the share at $100M and up is 152 of 283, 54%.
- The count comes from press reports and is not an official total of Swiss rounds. With 21 rounds, one round moves the share by about 5 points.
- Acutronic Group is growth equity in an established manufacturer, reported by two secondary sources; no company release was found. Without it the hand count is 3 of 20.
- Small countries have fewer home funds, so a lower home share in big rounds is partly mechanical. On the automatic count Sweden has a home investor in 10 of 16 rounds of $100M and up, the Netherlands 9 of 19 and Spain 8 of 15.
- Existing investors are often said to take part without being named. Distalmotion, Kandou AI and CeQur are examples. A Swiss investor among them would not be counted.
- A home investor in the round is not the same as a home lead or home ownership.
- Germany and France are under-covered because their main funding trackers do not allow automated access.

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
- [Company releases and law-firm deal notes](https://trbf.github.io/trbf-data/europe-domestic-investors-2024-26/): Hand check of Swiss rounds of $100M and up, one URL per row (Facts and links only)

## Use and cite

Free to use with a link to this page. Rows taken from the Fliar Radar dataset carry its non-commercial licence (see `source_names`); each row otherwise states facts from the linked articles.

> Tudor-Florin Râpă-Bălan (2026). Who funds each European country's big rounds: home or foreign investors, 2024–26. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-domestic-investors-2024-26/

## Changelog

- 2026-12-20 (v1.0): First release with the post.
