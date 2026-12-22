# What the Hugging Face models of 2026 are built on: every declared parent model, with family and origin

**Open-source AI has a capital. Alibaba built it.** Every public model created on the Hugging Face Hub from 1 January to 15 December 2026 was read: 1,084,066 models. 359,831 of them declare a parent model. This table has one row for each of the 45,073 parents they name, with the number of children, the accounts behind them, the family and the country where the base started. 37.6% of the children stand on a Qwen model, 8.1% on Gemma, 6.4% on Llama and 2.0% on Mistral.

Page: https://trbf.github.io/trbf-data/world-open-model-parents-2026/

| | |
|---|---|
| Rows | 45,073 |
| Period | January–December 2026 |
| Published | 2026-12-22 |
| Updated | 2026-12-22 |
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
| `id` | id | Parent model id on the Hugging Face Hub. |
| `children` | int | Models created in 2026 that declare this model as their first parent. Every model is counted once, here. |
| `accounts` | int | Distinct uploader accounts among those children. |
| `largest_account_children` | int | Children that come from the single account with the most of them. |
| `finetunes` | int | Children whose relation to the parent is `finetune`. |
| `adapters` | int | Children whose relation is `adapter`. |
| `quantized` | int | Children whose relation is `quantized`: re-packs of the same weights. |
| `merges` | int | Children whose relation is `merge`. |
| `relation_not_stated` | int | Children that declare the parent without a relation. |
| `children_other_parent` | int | Models that list this model as a second or later parent. They are counted under their first parent and are in no share. |
| `family` | string | Model family of the parent; empty when no family is named. |
| `family_basis` | enum | `name` when the parent's own id matches the family, `ancestor` when a model further up its declared chain does. |
| `family_ancestor` | string | The model up the chain whose id matched, when the basis is `ancestor`. |
| `origin_country` | country | Country where the lab or project behind the base started; empty when not assigned. |
| `origin_project` | string | Lab, company or account the origin comes from. |
| `origin_basis` | enum | How the origin was set: from the family, from the parent's account, or from the account of the last model up the chain. |
| `origin_in_europe` | flag | 1 when the origin is in the EU, EFTA or the United Kingdom. |
| `origin_confirmed` | flag | 1 when the company or country is stated on the page in `origin_source_url`. |
| `origin_note` | string | Basis of the label in words. |
| `origin_source_url` | url | Page the origin label rests on. |
| `source_url` | url | The parent model's page on the Hub. |

## Method

- The list is the Hub API's own: `https://huggingface.co/api/models?sort=createdAt` with the declared base models, read page by page on 15 December 2026 until 14:15 UTC. 2026 is complete to that minute: 1,084,066 public models. 359,831 declare at least one parent other than themselves; 724,235 declare none, and 804 of those name only themselves.
- A model is counted once, under the first parent it declares. 2,261 models declare more than one parent; the later ones are in `children_other_parent` and in no share.
- Family is a name match on the parent's id, lower case. Qwen: qwen, qwq, qvq. Llama: llama, without TinyLlama, llama.cpp, LlamaIndex and LlamaFactory. Gemma: gemma. Mistral: mistral, mixtral, codestral, devstral, pixtral, voxtral, ministral, magistral, mathstral. Re-uploads by other accounts keep the name of the original, so they fold onto its family. A name that carries two families goes to the first in the order Qwen, Llama, Gemma, Mistral, DeepSeek: DeepSeek-R1-Distill-Qwen is counted as Qwen. The full list of 25 families is in the summary table.
- When the parent's own id matches no family, its own declared parent is looked up in the crawl, up to six steps, and the first match counts (`family_basis` = ancestor). This moves 13,704 models to Qwen. By the parent's name alone the shares are Qwen 33.8%, Gemma 7.3%, Llama 6.1%, Mistral 1.6%.
- Three counts of the same thing. By models: Qwen 37.6%, Gemma 8.1%, Llama 6.4%, Mistral 2.0%. By uploader accounts, of the 78,428 accounts with at least one such model: 44.2% built on Qwen, 11.6% on Gemma, 7.0% on Llama, 3.3% on Mistral. Without quantised re-packs, 251,019 models: Qwen 38.0%, Gemma 7.2%, Llama 7.8%, Mistral 1.8%. The largest single account is 6.4% of the Qwen children; it is 48.0% of the FLUX children.
- Origin is the country where the lab or project behind the base started, the rule of the downloads dataset on this site. A family carries one origin. A parent outside the families takes the label of its account, or of the account of the last model up its chain. Hugging Face is labelled US as in that dataset, so SmolVLA, SmolLM and DistilBERT are US. Europe is the EU, the EFTA states and the United Kingdom.
- By origin: China 42.5%, United States 34.3%, Europe 8.2%, other countries 2.0%, not assigned 12.9%. Europe is 29,594 models: Mistral 7,198, FLUX 5,958, the Helsinki-NLP translation models 5,915, Stable Diffusion 3,841, others 6,682.
- In the picture every light is one model. A city is one family; parents outside the families are grouped by the account of the base. The ground a city covers is in proportion to its count. Where a city sits carries no data.
- An outside count for comparison: the State of Open Models report by Hugging Face of August 2026 put Qwen-based derivatives on the Hub at 151,448, without a date range.

## Caveats

- Two in three models of 2026 declare no parent. Most of them carry no task tag either. They are not in any share, and nothing here says what they were built on.
- The parent is declared by the uploader in the model card. It can be missing, wrong or copied. Tools differ: some training tools write the parent automatically, others never do, and that shifts shares between families.
- A name match can err both ways. A model named after a family without sharing its weights is counted in; a fine-tune that drops the family name and whose chain is not in the crawl is counted out. The crawl has no models created before 15 July 2024 or between 1 January and 11 February 2025, so chains stop there.
- The Hub does not publish where an uploader is. Nothing here says who builds on what in Europe or anywhere else.
- A model is a repository, not a user and not a product. One account can publish thousands: the largest account behind the Qwen children published 8,631 of them.
- Origins are stated on a source page only where `origin_confirmed` is 1. The others carry the note not confirmed from a source. 12.9% of the models have no origin, so every country share is a floor.
- The Llama family follows Meta, a US company, although most authors of the first LLaMA paper are French researchers. Gemma follows Google, although DeepMind started in London. Stable Diffusion is labelled GB after Stability AI; the research behind it came from LMU Munich. Under any of these readings it stays European or American as labelled, except Llama and Gemma, which a rule that follows the team would have to split.

## Sources

- [Hugging Face Hub API](https://huggingface.co/api/models?sort=createdAt): Models, creation dates, declared parents and relations (Public API; facts only)
- [The Next Web, on the State of Open Models report by Hugging Face](https://thenextweb.com/news/alibaba-qwen-downloads-hugging-face-open-models): Outside count of Qwen derivatives; Qwen as Alibaba's family (Public page)
- [Google, Gemma: introducing new state-of-the-art open models](https://blog.google/technology/developers/gemma-open-models/): Gemma is developed by Google DeepMind and other Google teams (Public page)
- [Meta AI, LLaMA: open and efficient foundation language models](https://ai.meta.com/research/publications/llama-open-and-efficient-foundation-language-models/): Llama as Meta's family; authors of the first paper (Public page)
- [Orrick, Mistral Series D notice](https://www.orrick.com/en/News/2026/09/Orrick-Advises-Mistral-in-its-3B-Series-D-at-21B-Post-Money-Valuation): Mistral's Paris headquarters (Public page)
- [Black Forest Labs, imprint](https://bfl.ai/legal/imprint): FLUX: company based in Freiburg im Breisgau (Public page)
- [Stability AI, Stable Diffusion launch announcement](https://stability.ai/blog/stable-diffusion-announcement): Stable Diffusion: Stability AI with the CompVis group at LMU Munich (Public page)
- [Hugging Face, SmolVLA announcement](https://huggingface.co/blog/smolvla): SmolVLA is a Hugging Face model (Public page)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). What the Hugging Face models of 2026 are built on: every declared parent model, with family and origin. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/world-open-model-parents-2026/

## Changelog

- 2026-12-22 (v1.0): First release.
