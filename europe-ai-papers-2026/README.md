# Europe's 1,000 most cited AI papers of 2026

**The three peaks of Europe's AI research.** Every arXiv computer-science paper first posted in 2026 with a European first-author institution, ranked by OpenAlex citation count on 6 December 2026. One row per paper, one source link per row.

Page: https://trbf.github.io/trbf-data/europe-ai-papers-2026/

| | |
|---|---|
| Rows | 1,000 |
| Period | 2026 |
| Published | 2026-12-06 |
| Updated | 2026-12-09 |
| Version | 1.1 |

## Files

- `data.csv`: all rows
- `data.json`: same rows, typed
- `image.png`: image from the post
- `image-detailed.png`: detailed map with the top-ten leaderboard
- `dataset.json`: metadata and column definitions

## Columns

| Column | Type | Description |
|---|---|---|
| `id` | id | arXiv identifier, prefixed `arxiv:`. |
| `rank` | int | Rank by citations among European-led papers, 1 to 1,000. |
| `title` | string | Paper title. |
| `lead_org` | string | Institution the paper is placed at. |
| `city` | string | City of that institution. |
| `country` | country | Country of that institution. |
| `cites` | int | OpenAlex `cited_by_count` on 2026-12-06. |
| `date` | date | Publication date as recorded by OpenAlex. |
| `source_url` | url | The paper on arXiv. |
| `attribution` | enum | How the institution was set: `openalex` is automatic; `verified`, `manual`, `dict` and `fix` were checked or set by hand. |
| `confidence` | enum | Confidence of the hand check, where one was made. |

## Method

- **Universe.** Papers first posted to arXiv in 2026 (arXiv id starting 26) and classified by OpenAlex in the Computer Science field. Not only cs.AI and cs.LG: the top topics in the 1,000 are LLMs (111), software engineering (57), image synthesis (53), adversarial robustness (53), AI ethics (50), multimodal ML (47), RL and robotics (40).
- **Ranking.** OpenAlex `cited_by_count` as of 2026-12-06. Ties broken by earlier posting. The cut-off at rank 1,000 is 7 citations.
- **Placement.** The first author's first-printed affiliation as resolved by OpenAlex, or the lab headquarters for team-bylined reports. Dual affiliations go to whichever is printed first. Paris includes Palaiseau, Le Chesnay-Rocquencourt and Champs-sur-Marne; the same 25 km merge applied to every city does not change the top-four order.
- **Checking.** The 50 most cited were checked against the arXiv page by hand (`attribution` is verified, manual, dict or fix), which moved papers from Sakana and Alibaba out of Europe and brought team-bylined reports with no listed institution in (Gemma 4, Ministral 3, TabPFN-3).

## Caveats

- Below the top 50, attribution is OpenAlex's. Spot checks put it wrong for roughly one paper in four at the individual level, in both directions.
- Earlier papers have had longer to collect citations: January contributes 152 of the 1,000, April 145, May 128, September 126.
- OpenAlex matched no institution for several European startups, so their papers are counted nowhere: Kyutai, PleIAs, Owkin, Raidium, Arkhn, Lexsi in Paris (9 papers above the cut-off), the UK AI Security Institute and others in London (8), two in Munich, one in Zurich. With those added: London 104, Zurich 77, Munich 69, Paris 66.
- Seven papers with ETH Zurich printed first were resolved to a co-author's employer abroad; with those, Zurich is 84.

## Sources

- [OpenAlex](https://openalex.org/): Citation counts, institutions, topics (CC0)
- [arXiv](https://arxiv.org/): Papers and printed affiliations (Metadata CC0)
- [Natural Earth](https://www.naturalearthdata.com/): Land and borders on the map (Public domain)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). Europe's 1,000 most cited AI papers of 2026. Version 1.1. trbf-data. https://trbf.github.io/trbf-data/europe-ai-papers-2026/

## Changelog

- 2026-12-09 (v1.1): Standard format: `papers.csv` became `data.csv`, `map.png` became `image.png`, `map-detailed.png` became `image-detailed.png`; added `id`. No row or number changed.
- 2026-12-07 (v1.0): First release: table, CSV, JSON and maps.
