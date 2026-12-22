# trbf-data

The data behind my posts. A source on every row, the method written out, one format everywhere.

Site: https://trbf.github.io/trbf-data/

| Dataset | Rows | Updated | Page | Data |
|---|---|---|---|---|
| What the Hugging Face models of 2026 are built on: every declared parent model, with family and origin | 45,073 | 2026-12-22 | [page](https://trbf.github.io/trbf-data/world-open-model-parents-2026/) | [csv](world-open-model-parents-2026/data.csv) · [json](world-open-model-parents-2026/data.json) · [metadata](world-open-model-parents-2026/dataset.json) |
| Who funds each European country's big rounds: home or foreign investors, 2024–26 | 7,169 | 2026-12-20 | [page](https://trbf.github.io/trbf-data/europe-domestic-investors-2024-26/) | [csv](europe-domestic-investors-2024-26/data.csv) · [json](europe-domestic-investors-2024-26/data.json) · [metadata](europe-domestic-investors-2024-26/dataset.json) |
| Downloads of the 30,000 most downloaded models on Hugging Face, with origin, December 2026 | 30,000 | 2026-12-19 | [page](https://trbf.github.io/trbf-data/europe-open-model-downloads-2026/) | [csv](europe-open-model-downloads-2026/data.csv) · [json](europe-open-model-downloads-2026/data.json) · [metadata](europe-open-model-downloads-2026/dataset.json) |
| AI laws passed in 2026: American states and the European Union | 2,304 | 2026-12-16 | [page](https://trbf.github.io/trbf-data/eu-us-ai-laws-2025-26/) | [csv](eu-us-ai-laws-2025-26/data.csv) · [json](eu-us-ai-laws-2025-26/data.json) · [metadata](eu-us-ai-laws-2025-26/dataset.json) |
| Public GitHub commits that name an AI tool as co-author, January 2025 to November 2026 | 566 | 2026-12-15 | [page](https://trbf.github.io/trbf-data/github-ai-coauthored-commits-2025-26/) | [csv](github-ai-coauthored-commits-2025-26/data.csv) · [json](github-ai-coauthored-commits-2025-26/data.json) · [metadata](github-ai-coauthored-commits-2025-26/dataset.json) |
| npm registry downloads by day, all packages, 2015 to November 2026 | 5,423 | 2026-12-15 | [page](https://trbf.github.io/trbf-data/npm-downloads-2015-26/) | [csv](npm-downloads-2015-26/data.csv) · [json](npm-downloads-2015-26/data.json) · [metadata](npm-downloads-2015-26/dataset.json) |
| European defence and dual-use funding rounds 2024–26, by lead investor origin | 9,656 | 2026-12-14 | [page](https://trbf.github.io/trbf-data/europe-defence-rounds-2024-26/) | [csv](europe-defence-rounds-2024-26/data.csv) · [json](europe-defence-rounds-2024-26/data.json) · [metadata](europe-defence-rounds-2024-26/dataset.json) |
| European research spinouts and who bought them, 2024–26 | 1,006 | 2026-12-14 | [page](https://trbf.github.io/trbf-data/europe-spinout-outcomes-2024-26/) | [csv](europe-spinout-outcomes-2024-26/data.csv) · [json](europe-spinout-outcomes-2024-26/data.json) · [metadata](europe-spinout-outcomes-2024-26/dataset.json) |
| Europe's AI and deep-tech funding rounds 2024–26, and each country's top raiser | 2,997 | 2026-12-13 | [page](https://trbf.github.io/trbf-data/europe-ai-deeptech-champions-2024-26/) | [csv](europe-ai-deeptech-champions-2024-26/data.csv) · [json](europe-ai-deeptech-champions-2024-26/data.json) · [metadata](europe-ai-deeptech-champions-2024-26/dataset.json) |
| Europe's AI research vs AI venture money, by city, 2024–26 | 2,684 | 2026-12-11 | [page](https://trbf.github.io/trbf-data/europe-ai-research-vs-money-2024-26/) | [csv](europe-ai-research-vs-money-2024-26/data.csv) · [json](europe-ai-research-vs-money-2024-26/data.json) · [metadata](europe-ai-research-vs-money-2024-26/dataset.json) |
| European funding rounds 2024–26, by investor origin | 7,169 | 2026-12-09 | [page](https://trbf.github.io/trbf-data/europe-funding-2024-26/) | [csv](europe-funding-2024-26/data.csv) · [json](europe-funding-2024-26/data.json) · [metadata](europe-funding-2024-26/dataset.json) |
| Europe's 1,000 most cited AI papers of 2026 | 1,000 | 2026-12-09 | [page](https://trbf.github.io/trbf-data/europe-ai-papers-2026/) | [csv](europe-ai-papers-2026/data.csv) · [json](europe-ai-papers-2026/data.json) · [metadata](europe-ai-papers-2026/dataset.json) |

## Format

Every dataset is one folder with the same files, and `build.py` refuses to build if one of them breaks the rules.

| File | What it is |
|---|---|
| `data.csv` | All rows. UTF-8, comma-separated, one header row. |
| `data.json` | The same rows as a JSON array, numbers as numbers. Generated. |
| `dataset.json` | Title, method, caveats, sources, changelog and a definition for every column. Written by hand. |
| `summary.csv` | The aggregate table shown on the page, when there is one. |
| `image.png` | The image from the post. |
| `index.html`, `README.md` | The page and its plain-text twin. Generated. |

Rules for `data.csv`:

- Column names are `snake_case`. The first column is `id`, unique and stable across versions.
- Dates are ISO 8601 (`2026-11-17`). Countries are ISO 3166-1 alpha-2 (`GB`); `EU` marks an EU institution.
- Money is whole US dollars in a column ending `_usd`. Counts are integers.
- Yes/no columns are `1`/`0`; empty means unknown, never "no".
- Lists inside a cell are joined by `; `.
- Every row carries at least one source URL.
- A change to rows or columns gets a new version and a changelog line. Folder names are `region-topic-period` and never change once published.

To add a dataset: create the folder, add `data.csv`, `image.png` and `dataset.json` (copy one from an existing folder), run `python3 build.py`.

Tudor-Florin Râpă-Bălan
