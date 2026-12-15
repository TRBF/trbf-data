# npm registry downloads by day, all packages, 2015 to November 2026

**npm downloads in November 2026 were 3.3 times those of November 2025. The year before: 1.4 times.** Daily download totals for the whole npm registry from npm's public downloads API, summed by month and year, with monthly totals for 60 packages fixed in advance. November 2025: 397bn. November 2026: 1,310bn. An average weekend day carried 33% of an average weekday's downloads in November 2025 and 49% in November 2026. A download is one package file served, so the count includes build servers, mirrors and bots and is not a count of people.

Page: https://trbf.github.io/trbf-data/npm-downloads-2015-26/

| | |
|---|---|
| Rows | 5,423 |
| Period | 2015–2026 |
| Published | 2026-12-15 |
| Updated | 2026-12-15 |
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
| `id` | id | Series and date, or package and month. |
| `series` | string | registry_daily: one day, all packages. package_monthly: one package, one calendar month. |
| `date` | date | The UTC day, or the first day of the month. |
| `period_end` | date | The same day for daily rows; the last day of the month for package rows. |
| `package` | string | npm package name; empty for registry rows. |
| `package_list` | string | depended_upon_top30: first 30 entries of the 2019 most depended-upon list. named: the 30 packages named in advance. |
| `downloads` | int | Package files served in the period, as returned by the API. |
| `weekday` | string | Day of the week, daily rows only. |
| `is_weekend` | flag | 1 for Saturday and Sunday, daily rows only. |
| `zero_days` | int | Days in the period for which the API returned zero. |
| `pulled_at_utc` | string | When the response was received. |
| `source_url` | url | The API request that returned the row. |

## Method

- **Source.** npm's public downloads API, `GET https://api.npmjs.org/downloads/range/{start}:{end}` with no package name, which returns one total per day for all packages. Requests covered half a calendar year each, 1 January 2015 to 30 November 2026. Package rows come from the same endpoint with a package name, 1 June 2025 to 30 November 2026, one request per package, summed by calendar month.
- **What a download is.** npm describes the count as follows: "npm's download stats are naïve by design: they are simply a count of the number of HTTP 200 responses we served that were tarball files, i.e. packages. This means the number includes: automated build servers, downloads by mirrors, robots that download every package for analysis." Days are UTC days.
- **Monthly and yearly totals.** Sums of the daily rows. November multiples compare one November with the one before: 2019 1.78, 2020 1.72, 2021 1.46, 2022 1.36, 2023 1.10, 2024 1.30, 2025 1.37, 2026 3.30. Full-year multiples: 2019 2.03, 2020 1.76, 2021 1.51, 2022 1.37, 2023 1.21, 2024 1.17, 2025 1.36. January to November 2026 against January to November 2025: 2.40.
- **Step or slope.** Downloads per day rose in each of the 11 months of 2026 over the month before, by between 4% and 22%. From 15 January to 30 November 2026 no day was more than 36% above the same weekday one week earlier. No single date carries the rise.
- **Weekend ratio.** For each month: the mean of Saturday and Sunday totals divided by the mean of Monday to Friday totals, zero days left out, public holidays left in. November values: 2019 26%, 2020 28%, 2021 25%, 2022 25%, 2023 26%, 2024 31%, 2025 33%, 2026 49%. US Thanksgiving falls on a Thursday in every November; without that Thursday and the Friday after it the ratio is 33% in 2025 and 48% in 2026. Each month of 2026 is above the same month of 2025.
- **Package list.** Fixed before the package counts were pulled: the first 30 entries of a public list of the most depended-upon npm packages (compiled in August 2019 from the dependency graph), plus 30 named packages covering frameworks, build tools, test tools and AI software kits. Counts for nine of the named packages had been seen in an earlier, smaller pull. 51 of the 60 at least doubled from November 2025 to November 2026; the median multiple is 3.2; one fell. The 60 packages together are 4.3% of all registry downloads in November 2025 and 3.9% in November 2026.
- **Developer counts for comparison.** GitHub's Octoverse reports "180 million-plus developers" in October 2025 and "more than 225 million" in October 2026, and 134% growth in monthly TypeScript contributors from September 2025 to September 2026. These figures are GitHub's and are not in the data file.

## Caveats

- A download is not a person and not an install by a person. One build on a clean machine can fetch hundreds of package files; a cached install fetches none.
- Build servers, mirrors and bots have always been in the count. The series cannot say which kind of client a download came from, or how many clients there are.
- A change in caching (a popular tool that stops reusing a cache, or disposable build machines replacing long-lived ones) raises the count with no change in the amount of software written.
- One large actor fetching many packages could produce a rise of this size. The package check shows the rise is not confined to a few packages; it does not show how many actors are behind it, because the 60 packages are about 4% of all downloads and the count carries no client information.
- The weekend ratio shows that the downloads added since 2025 are less tied to the working week than earlier traffic. It does not identify them as coding agents, cloud sandboxes, hobby projects or a machine that runs every day; each would move the ratio the same way.
- No announcement of a change in how npm counts downloads was found in npm's documentation, the archived npm blog or a web search on 15 December 2026. The absence of an announcement is not proof that nothing changed.
- The API returns zero for some days: 10 January to 26 February 2015, and 13 single days between 2020 and 2025, nine of them in April to July 2025. Totals for those months and for the year 2025 are therefore slightly low. November 2023 has one zero day; no other November has any. January to November 2026 has none.
- The list of most depended-upon packages dates from 2019 and favours older packages; the 30 named packages were chosen by hand. Neither is a random sample of the registry.
- Other published totals for npm differ from this series; this one is the registry's own public API and nothing else.

## Sources

- [npm downloads API](https://api.npmjs.org/downloads/range/2026-11-01:2026-11-30): All counts (npm open source terms)
- [npm registry documentation, package download counts](https://github.com/npm/registry/blob/main/docs/download-counts.md): Endpoint, limits, earliest date (Public documentation)
- [npm blog (archive), numeric precision matters: how npm download counts work, 22 July 2014](https://blog.npmjs.org/post/92574016600/numeric-precision-matters-how-npm-download-counts-work.html): What counts as a download (Public blog)
- [npm rank, top 1000 most depended-upon packages, 16 August 2019](https://gist.github.com/anvaka/8e8fa57c7ee1350e3491): First 30 entries of the package list (Public gist)
- [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/): Developer count, October 2025 (Public report)
- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/): Developer count and TypeScript contributor growth, October 2026 (Public report)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). npm registry downloads by day, all packages, 2015 to November 2026. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/npm-downloads-2015-26/

## Changelog

- 2026-12-15 (v1.0): First release.
