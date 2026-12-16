# AI laws passed in 2026: American states and the European Union

**The EU passed one AI law this year. American states passed 114.** 2,261 AI-related bills and resolutions from the 2025 and 2026 sessions of US state legislatures, the EU legal acts of 2024 to 2026 that name AI, and the status of national AI laws in 29 European countries. 114 state AI laws were signed in 2026, in 28 states; 43 of them put a duty on private companies about an AI system.

Page: https://trbf.github.io/trbf-data/eu-us-ai-laws-2025-26/

| | |
|---|---|
| Rows | 2,304 |
| Period | 2025–2026 |
| Published | 2026-12-16 |
| Updated | 2026-12-16 |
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
| `level` | string | `us_state`, `eu` (an act of the European Union), `eu_member_state` or `europe_other` (United Kingdom, Switzerland). |
| `country` | country | ISO country code; `EU` marks the European Union. |
| `jurisdiction` | string | US state or territory, the European Union, or the European country. |
| `measure_number` | string | Bill number as the tracker prints it, CELEX number for EU acts, or the national law number. |
| `title` | string | Title as printed by the source. |
| `summary` | string | Summary from the Transparency Coalition report or the Orrick tracker, when one of them lists the measure. |
| `measure_type` | string | `bill` or `resolution` for US rows, by number prefix; the type of act for EU rows. |
| `session` | string | Legislative session as named by Open States. |
| `introduced_date` | date | Date of introduction, from Open States. |
| `last_action` | string | Latest recorded action, as printed by the source. |
| `last_action_date` | date | Date of the latest action. For a few states this is the effective date of the law. |
| `status` | string | `enacted`, `adopted` (resolutions and non-legislative EU acts), `vetoed`, `companion_enacted` (the twin bill became law), `not_enacted`, `not_adopted`, `decree`, `draft`, `none_found`. |
| `year_enacted` | date | Year of signature or adoption. Empty when not established. |
| `effective_date` | date | Date the law takes effect, where a source gives one. |
| `ai_named_in_title` | flag | 1 if the title names artificial intelligence, AI, chatbots, deepfakes or synthetic media, digital replicas, generative or conversational systems, automated decisions, machine learning or frontier models. |
| `ai_related` | flag | 1 if the title or the tracker summary names AI in that sense, or the Orrick AI law tracker lists the law. |
| `counted_2026` | flag | 1 for the laws in the headline count: an enacted bill of 2026 that is AI-related, companions counted once; and for the EU, a regulation or directive of 2026. |
| `duplicate_of` | string | For a companion bill of an act already counted: the row it duplicates. |
| `binds` | string | For counted laws, who the law binds: `companies`, `synthetic_media_individuals`, `government`, `study_funding_education`, `touches_ai_other`. |
| `binds_basis` | string | One line on why the law is in that class. |
| `trackers` | string | Sources that list the measure. |
| `note` | string | Corrections and open points for the row. |
| `source_urls` | urls | Where the row can be checked. |

## Method

- US rows come from three public trackers. The Open States bill search was paged for 16 phrases (artificial intelligence, AI, chatbot, deepfake, synthetic media, automated decision, generative AI and others); the 2,035 state bills and resolutions introduced or acted on in 2025 and 2026 were kept. The Transparency Coalition report on 2026 state AI legislation and the Orrick US AI law tracker add laws the search did not return.
- The National Conference of State Legislatures database, the usual source for these counts, does not allow automated access and was not used. Its published tally is 280 enacted measures by early October 2026 out of 1,539 introduced, as reported by the trade press; that figure was not recounted here.
- A measure is AI-related when its title, or the tracker summary of it, names artificial intelligence, AI, chatbots, deepfakes or synthetic media, digital replicas, generative or conversational systems, automated decisions, machine learning or frontier models, or when the Orrick AI law tracker lists it. Laws on social media feeds, age verification or phones in schools are left out unless they meet that test.
- Status is read from the latest action that Open States records (signed, chaptered, act number, effective date), state by state. Bills and resolutions are told apart by number prefix; resolutions are never counted as laws. A law found only in the Transparency Coalition report takes the enactment date printed there. A law found only in the Orrick tracker is dated 2026 only when the linked text sits in a 2026 session path or 2026 upload folder and takes effect on or after 1 April 2026.
- The headline count is enacted bills of 2026 that are AI-related, with companion bills counted once: 114 laws in 28 states. 6 companion or duplicate rows are marked in `duplicate_of`. Under the title test alone the count is 83, of which 40 bind companies.
- Each counted law is placed in one class by who it binds, taking the first that applies: companies (the law places a duty, ban or liability on a private company specifically about an AI system, such as a chatbot, a frontier model, AI in insurance or health decisions, or provenance marking; in doubt the law is left out of this class): 43; people who misuse AI (crimes and civil claims on deepfakes, abuse material, impersonation and election media): 23; government (rules for public bodies, public schools and universities): 12; studies, funding, teaching and definitions: 13; privacy, pricing and other laws that touch AI (general privacy acts with rights over automated processing, pricing and antitrust laws, workplace and budget acts, and laws whose bound party is not established): 23. The class and a one-line reason are on every row.
- EU rows come from the Publications Office: every legal act dated 2024 to 2026 whose English title names artificial intelligence or AI. Regulations and directives are counted as laws; decisions, implementing acts and warnings are listed but not counted. That gives two regulations in 2024, none in 2025 and one in 2026. The 2026 figure is 2 if Council Decision (EU) 2026/1080, which concludes the Council of Europe convention on AI, is counted, and 4 with Commission implementing acts 2026/2487 and 2026/2274. The US count leaves out all agency rules, so 1 is the like-for-like figure. All regulations and directives of Parliament and Council from 2025 and 2026 with digital, data or simplification in the title were read as a second check; none other concerns AI.
- Regulation (EU) 2026/1744 was read in the Official Journal. It moves the high-risk obligations of the AI Act to 2 December 2027 (Annex III systems) and 2 August 2028 (systems in regulated products), and adds two prohibitions, on tools that generate intimate images of a person without consent and on child sexual abuse material, from 2 December 2026.
- National rows give the status of AI laws in the 27 member states, the United Kingdom and Switzerland. Germany, Poland and Ireland passed national AI laws in 2026; Denmark, Finland, Italy and Slovenia did so in 2025. All but the Italian law set up the authorities and penalties the AI Act requires.
- Also in the data for 2026: 7 AI bills vetoed and 5 AI resolutions adopted. Named laws checked at the source: Colorado SB 26-189 (signed 14 May 2026, replaces the 2024 AI Act, first duties from 1 January 2027), Texas HB 149 (signed 22 June 2025, in effect 1 January 2026), Washington HB 2225 (signed 24 March 2026, in effect 1 January 2027), California SB 53 (signed 29 September 2025).

## Caveats

- The count of 114 is a floor. The Open States search matches titles and abstracts, so laws with plain titles are found only if one of the two other trackers lists them. NCSL, counting every enacted measure that touches AI, reports 280.
- Status is inferred from the wording of the latest action. The Transparency Coalition report and the Open States search share 69 bills. The inference marks 65 as enacted; the other 4 are New York bills that the report lists as passed by the legislature and not yet signed. Pennsylvania SB 806 had passed the legislature in October 2026; its signature is not confirmed from a source and it is not counted.
- A count of laws does not measure burden. The AI Act is one law of 113 articles that applies in 27 countries; most state laws cover one use or one sector.
- The class a law is placed in rests on its title and tracker summary, not on a reading of the full text. Laws that touch AI without a duty on a company about an AI system, and four whose bound party is not established, are classed `touches_ai_other`.
- The comparison is between levels that make the rules: the EU for its 27 members, the states for the US. The federal level of the US is not in the count; Congress has passed no general AI statute and no pre-emption of state AI laws was found. Member-state laws are listed separately and not added to the EU figure.
- National status in Europe is as listed on 17 June 2026, updated for Germany, Poland and Ireland. Laws passed elsewhere in the second half of 2026 may be missing. The 2025 rows rest on Open States alone and are not a full count of 2025.
- Not checked: the full text of each state law, effective dates beyond those the trackers print, and whether courts have paused any of the counted laws.

## Sources

- [Open States (Plural Policy), public bill search](https://open.pluralpolicy.com/search/): State bills and resolutions, titles, latest actions (Public website; facts and links only)
- [Transparency Coalition, 2026 State AI Legislation Report](https://www.transparencycoalition.ai/news/2026-tcai-state-ai-legislation-report-2026-full-year): Enacted state laws of 2026 with summaries and dates (Public report; facts and short summaries)
- [Orrick, US AI Law Tracker](https://ai-law-center.orrick.com/us-ai-law-tracker-see-all-states/): State AI laws with scope, effective date and requirements (Public tracker; facts and short summaries)
- [Publications Office of the European Union, CELLAR](https://publications.europa.eu/webapi/rdf/sparql): EU legal acts 2024 to 2026 and the text of Regulation (EU) 2026/1744 (Reuse allowed with attribution)
- [EU Artificial Intelligence Act, national implementation plans](https://artificialintelligenceact.eu/national-implementation-plans/): Status of national AI laws in the member states (Public page)
- [President of Ireland, signature of the Regulation of Artificial Intelligence Bill 2026](https://president.ie/media-library/news-releases/president-connolly-signs-the-regulation-of-artificial-intelligence-bill-2026): Irish national AI law (Public record)
- [Colorado General Assembly, SB26-189](https://leg.colorado.gov/bills/sb26-189): Check of a named law (Public record)
- [Texas Legislature Online, HB 149](https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149): Check of a named law (Public record)
- [Washington State Legislature, HB 2225](https://app.leg.wa.gov/billsummary?BillNumber=2225&Year=2025&Initiative=false): Check of a named law (Public record)
- [AI News, state legislatures and AI regulation, 22 October 2026](https://www.artificialintelligence-news.com/news/state-legislatures-de-facto-ai-regulators-congress-stalls/): The NCSL tally of 280 enacted and 1,539 introduced (Press article)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). AI laws passed in 2026: American states and the European Union. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/eu-us-ai-laws-2025-26/

## Changelog

- 2026-12-16 (v1.0): First release.
