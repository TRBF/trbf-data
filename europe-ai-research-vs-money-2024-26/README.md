# Europe's AI research vs AI venture money, by city, 2024–26

**20% of Europe's top AI research. 4% of the AI money.** 2,684 equity rounds raised by European AI companies from January 2024 to December 2026, 2,418 of them placed in a city ($75bn), set against the cities that lead Europe's 1,000 most cited AI papers of 2026.

Page: https://trbf.github.io/trbf-data/europe-ai-research-vs-money-2024-26/

| | |
|---|---|
| Rows | 2,684 |
| Period | 2024–2026 |
| Published | 2026-12-11 |
| Updated | 2026-12-11 |
| Version | 1.0 |

## Files

- `data.csv`: all rows
- `data.json`: same rows, typed
- `summary.csv`: the table above
- `image.png`: image from the post
- `carousel.pdf`: all seven slides of the post
- `cities.csv`: papers and money for all 356 cities
- `dataset.json`: metadata and column definitions

## Columns

| Column | Type | Description |
|---|---|---|
| `id` | id | Round identifier. `R` ids match the funding-rounds dataset; `S` and `M` ids are rounds added here. |
| `company` | string | Company that raised the round. |
| `city` | string | Headquarters city, after corrections. Empty when unknown. |
| `metro` | string | Metro area the city is counted in (Saclay counts as Paris). Empty rows are outside the city shares. |
| `country` | country | Headquarters country. |
| `date` | date | Announcement date. Year or month only where the source gives no day. |
| `stage` | string | Stage as reported, lower case. Empty when the source names none. |
| `amount_usd` | usd | Round size in US dollars, after corrections. |
| `described_as_ai` | flag | 1 if the sources for this round describe the company as AI; 0 if only another round of the same company does. |
| `is_spinout` | flag | 1 if the company was identified as a university or research-lab spinout. Empty means not identified, not 'no'. |
| `spinout_institution` | string | Institution the company spun out of, where identified. |
| `origin` | enum | Where the row comes from. |
| `source_urls` | urls | Links to the source articles, reports or company pages. |

## Method

- Papers: [Europe's 1,000 most cited AI papers of 2026](https://trbf.github.io/trbf-data/europe-ai-papers-2026/), grouped by the city of the first author's institution. The top 50 were checked by hand; for Zurich, Oxford, Cambridge and Lausanne the author block of 175 more was read, and 13 list another affiliation first, so 20% is 18.7% on the strictest reading.
- Money: the 7,169 equity rounds of [European funding rounds 2024–26](https://trbf.github.io/trbf-data/europe-funding-2024-26/). A company counts as AI if the article on any of its rounds describes it as AI: 2,700 rounds.
- The largest 160 were checked row by row: 31 were removed (duplicates, debt, rumours, US companies), amounts and cities were corrected, and 15 rounds were added (13 university spinout rounds from separate spinout research, 2 found on the recheck). The `origin` column marks the added rows.
- That leaves 2,684 rounds, $77bn. 2,418 have a known headquarters city ($75bn); shares of money use those. Money is counted where the company is headquartered, not where it was founded.
- Counting spinouts of the four cities' universities that are headquartered elsewhere back at the home university raises 4% to 6.7%.

## Caveats

- German and Swiss coverage is thinner than UK coverage, so money in German and Swiss cities is a floor. Saarbrücken shows two rounds, both MONA AI, $6.5M in total; more may exist.
- Rounds outside the largest 160 are as extracted from articles by script. Roughly one row in five has an imperfect field.
- Without rounds of $1bn or more, London and Paris hold 39% of the money, not 52%.
- The AI label follows how the sources describe the company. Neko Health (Stockholm, $960M) is the most debatable case; the post's Stockholm slide leaves it out, every total here includes it.
- 266 rounds have no known city and are outside the city shares.

## Sources

- [FinSMEs](https://www.finsmes.com/): Funding announcements (Facts and links only)
- [EU-Startups](https://www.eu-startups.com/): Funding announcements (Facts and links only)
- [Tech.eu](https://tech.eu/): Funding announcements and weekly recaps (Facts and links only)
- [Silicon Canals](https://siliconcanals.com/): Funding announcements (Facts and links only)
- [ArcticStartup](https://arcticstartup.com/): Nordic and Baltic announcements (Facts and links only)
- [UKTN](https://www.uktech.news/): UK announcements (Facts and links only)
- [Just Raised (Hugging Face: LoLwtf/startup_funding_rounds)](https://huggingface.co/datasets/LoLwtf/startup_funding_rounds): Additional rounds, snapshot 2026-11-20 (CC BY 4.0)
- [Fliar Radar (Hugging Face: fliarbi/global-startup-funding)](https://huggingface.co/datasets/fliarbi/global-startup-funding): Additional rounds, 25% sample released 2026-10-17 (CC BY-NC 4.0)
- [Swiss Venture Capital Report (SECA / startupticker.ch)](https://www.seca.ch/): Swiss spinout rounds added here (Facts and links only)
- [OpenAlex](https://openalex.org/): Paper citations and institutions (CC0)

## Use and cite

Free to use with a link to this page. Rows taken from the Fliar Radar dataset carry its non-commercial licence; each row otherwise states facts from the linked articles.

> Tudor-Florin Râpă-Bălan (2026). Europe's AI research vs AI venture money, by city, 2024–26. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-ai-research-vs-money-2024-26/

## Changelog

- 2026-12-11 (v1.0): First release with the post.
