# Downloads of the 30,000 most downloaded models on Hugging Face, with origin, December 2026

**One tiny model outweighs every Mistral model, eight times over.** The 30,000 most downloaded models on the Hugging Face Hub in the 30 days to 17 December 2026, 2.93bn downloads, each with its model family and the country its project started in. The most downloaded, all-MiniLM-L6-v2, has 22.7 million parameters and 146.6M downloads; the 709 models named after or built on a Mistral model have 18.3M together.

Page: https://trbf.github.io/trbf-data/europe-open-model-downloads-2026/

| | |
|---|---|
| Rows | 30,000 |
| Period | November–December 2026 |
| Published | 2026-12-17 |
| Updated | 2026-12-19 |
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
| `id` | id | Model id on the Hugging Face Hub. |
| `uploader` | string | Account that publishes the model. |
| `created` | date | Date the repository was created. |
| `downloads_30d` | int | Downloads in the 30 days to 17 December 2026. |
| `downloads_30d_on_2026_12_15` | int | The same count in the pull of 15 December 2026; empty when the model was not in that list. |
| `downloads_all_time` | int | Downloads since the repository was created. |
| `likes` | int | Likes on the Hub. |
| `parameters` | int | Parameter count from the safetensors or GGUF metadata; empty when the Hub publishes none. |
| `relation` | string | Relation to the parent as recorded by the Hub: `quantized`, `finetune`, `adapter`, `merge`, or empty. |
| `parents` | list | Parent models the row declares. |
| `pipeline_tag` | string | Task tag. |
| `library` | string | Library tag. |
| `licence` | string | Licence tag. |
| `families` | list | Families the row belongs to by name or declared parent: `mistral`, `llama`, `qwen`, `deepseek`, `gemma`, `sentence-transformers`. |
| `uploader_class` | enum | `builder` or `derivative`; see the method. |
| `origin_project` | string | Labelled account or project the origin comes from. |
| `origin_country` | country | Country where that project started; empty when not assigned. |
| `origin_city` | string | City, where known. |
| `origin_basis` | enum | How the origin was set. |
| `origin_in_europe` | flag | 1 when the origin is in the EU, EFTA or the United Kingdom. |
| `origin_confirmed` | flag | 1 when the place is printed on the page in `origin_source_url`. |
| `origin_note` | string | Basis of the label in words. |
| `origin_source_url` | url | Page the origin label rests on. |
| `source_url` | url | The model's page on the Hub. |

## Method

- The list is the Hub API's own ranking: `https://huggingface.co/api/models?sort=downloads`, first 30,000 models, pulled on 17 December 2026 at 02:03 UTC. `downloads_30d` is the Hub's rolling 30-day count. The same list was pulled on 15 December; that figure is kept in its own column for the 29,429 models in both pulls.
- A model belongs to a family when its id or a parent it declares matches the family's names. Mistral: mistral, mixtral, codestral, devstral, pixtral, voxtral, ministral, magistral, mathstral. That counts re-uploads and fine-tunes by anyone: 709 models, 18.3M. Mistral's own account alone has 8.7M. The same rule gives Llama 31.7M, DeepSeek 49.6M, Qwen 631.5M, and Sentence Transformers with its cross-encoders 278.2M. The headline ratio uses the widest Mistral count: 8.03.
- Origin is the country where the organisation, lab or person that publishes the model was based when it started publishing. Labelled accounts carry that label on every row. An account is a derivative account when at least 80% of its downloads sit on rows whose declared parent belongs to another account, or when its model cards say its files are conversions; its rows, and the rows of accounts without a label, follow the declared parent and then the family named in the id. Rows that resolve to nothing are `not assigned`.
- Europe is the EU, the EFTA states and the United Kingdom. European-origin rows have 483.1M of 2.93bn downloads, 16.5% of all and 18.2% of the downloads with an origin. Sentence Transformers is 58.0% of the European figure; without it Europe has 6.9%.
- all-MiniLM-L6-v2 is published by Sentence Transformers, a project Nils Reimers and Iryna Gurevych started at the UKP Lab of TU Darmstadt in 2019. This checkpoint was trained in July 2021 during a Hugging Face community week, on Google hardware, from a six-layer copy of Microsoft's MiniLM. The project has been maintained by Hugging Face since October 2025. It is labelled DE because the project started there; under a rule that follows the starting weights it would go to Microsoft.
- Checks that do not depend on automated pulls: the model is first in the list by all-time downloads (4.43bn) and number 22 by likes; the best-placed model of Mistral's account is number 36 by likes. Among models with a published parameter count (75% of downloads), those under 1bn parameters have 1.20bn downloads and those at or above 1bn have 1.01bn.

## Caveats

- A download is a file request, not a user. The count includes automated pulls by pipelines, test systems and libraries that fetch a default model. An embedding model is fetched by every retrieval pipeline that uses it; large chat models are mostly used through paid APIs, and that use is not counted. Mistral's API use is not in these figures.
- By two other measures Mistral is ahead: its account's models have more likes in total, and about ten times as many new models in 2026 declare a Mistral model as parent as declare all-MiniLM-L6-v2.
- Family matching reads names and declared parents only. A fine-tune of a fine-tune that carries neither is missed, so family totals are floors. The ratio to the Mistral family is 8.03 on 17 December and 8.13 on 15 December; it can move below 8.
- Origins were checked on a primary page for the accounts where `origin_confirmed` is 1. The others carry the note not confirmed from a source. 9.7% of downloads have no origin. Country shares are floors.
- The 80% line for derivative accounts is a judgement. The Sentence Transformers account is below it at 68%, because the Hub records its top model as derived from a personal upload of the starting weights.
- The list stops at 30,000 models; the smallest has about 2,100 downloads. Models below that are not counted in any total.

## Sources

- [Hugging Face Hub API](https://huggingface.co/api/models?sort=downloads): Downloads, likes, parents, parameter counts (Public API; facts only)
- [Hugging Face, Sentence Transformers is joining Hugging Face](https://huggingface.co/blog/sentence-transformers-joins-hf): Origin and maintainers of Sentence Transformers (Public page)
- [Model card of all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2): How and from what the checkpoint was trained (Public page)
- [Reimers and Gurevych, Sentence-BERT, EMNLP 2019](https://arxiv.org/abs/1908.10084): Origin of the project (Public paper)
- [Mistral AI, Series C announcement](https://mistral.ai/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai): EUR 1.7bn round of September 2025 (Public page)
- [Orrick, Mistral Series D notice](https://www.orrick.com/en/News/2026/09/Orrick-Advises-Mistral-in-its-3B-Series-D-at-21B-Post-Money-Valuation): EUR 3bn round of September 2026; Paris headquarters (Public page)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). Downloads of the 30,000 most downloaded models on Hugging Face, with origin, December 2026. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/europe-open-model-downloads-2026/

## Changelog

- 2026-12-17 (v1.0): First release.
