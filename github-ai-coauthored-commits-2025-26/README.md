# Public GitHub commits that name an AI tool as co-author, January 2025 to November 2026

**One in six public commits names Claude as co-author. A year ago: one in 126.** Counts from GitHub's commit search in sampled ten-minute windows. In November 2026, 330,108 of 2,076,715 commits in 23 windows (15.9%) carried the line Co-Authored-By: Claude; in November 2025 it was 6,057 of 764,316 in 24 windows (0.79%). The count covers commits that carry the signature, so it is a floor for AI-assisted commits and says nothing about tools that do not sign.

Page: https://trbf.github.io/trbf-data/github-ai-coauthored-commits-2025-26/

| | |
|---|---|
| Rows | 566 |
| Period | 2025–2026 |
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
| `id` | id | Window start, window length in seconds and query label. |
| `window_start_utc` | string | Start of the committer-date window, UTC. |
| `window_seconds` | int | Length of the window in seconds: 600 for the ten-minute windows, 1 for one-second slices, 10 for tallies pooled over ten slices. |
| `sample_set` | string | november_2026_headline and november_2025_headline (the 24-window samples), monthly_series, other_signatures, one_second_slice, or pilot (windows queried before the fixed list was written; used in no headline figure). |
| `query_label` | string | What was counted: all_commits, claude_coauthor_trailer, another signature, or a tally over the commits returned as items. |
| `query_text` | string | The search query as sent, or for tallies the rule applied to the returned commits. |
| `count` | int | total_count from the API, or the tally. |
| `incomplete` | flag | 1 if the API marked the answer incomplete, in which case the count is a lower bound and is used in no share. |
| `pulled_at_utc` | string | When the answer was received, UTC. |
| `source_url` | url | The API request that returns this count. |

## Method

- **Source.** GitHub REST API, `GET /search/commits`, field `total_count`. Numerator query: `"Co-Authored-By: Claude" committer-date:<start>..<end>`. Denominator: the same `committer-date` range with no search term. Each row of the data is one such query in one window.
- **Why ten-minute windows.** Queries over a day or a month come back with `incomplete_results: true` and totals that change between runs, so no daily or monthly total is given anywhere. Ten-minute windows return complete answers. A window is used only when both its counts are complete; an incomplete answer was asked again once and otherwise kept in the data as a lower bound, flagged, and left out of every share.
- **November samples.** A fixed list of 24 windows per November was written before querying: window i falls on weekday i mod 7, in the (i mod 4 + 1)-th week of that weekday, at hour 5i mod 24 and minute 10 times (i mod 6), so every hour of the day is sampled once and weekends take six windows. November 2026: 23 usable windows, 330,108 of 2,076,715, pooled share 15.90%, window range 12.4% to 19.9%, interval 15.2% to 16.5% (ratio estimate over windows, two standard errors). November 2025: 24 windows, 6,057 of 764,316, pooled 0.79%, range 0.49% to 1.41%, interval 0.71% to 0.87%. Weekend windows alone give 15.7% in 2026 and weekday windows 16.0%.
- **Monthly series.** Three windows a month from January 2025 to November 2026: second Wednesday 14:00, third Monday 08:20, first Saturday 20:40 (UTC). Three windows are a thin sample; single windows can be swamped by bulk pushes (one September 2026 window holds twice the usual number of commits). Months with fewer than three usable windows: 2026-07, 2026-11.
- **What the index covers.** GitHub's documentation states that commit search looks only at the default branch of each repository; forks are not shown in search results by default and can only be included in repository and code searches, so commit search leaves forks out. No query here used a visibility qualifier, so the counts are what an ordinary signed-in account sees, which is public repositories apart from a negligible number of its own. None of the 1,617 commits returned as items came from a repository marked as a fork.
- **What matches.** In ten one-second slices of the window of 11 November 2026 14:00 UTC the numerator query returned 295 commits. All 295 have a line that starts with Co-authored-by: Claude and carries an anthropic.com address. A random draw of 40 gave 40 true trailers, all in the last paragraph of the message. The 295 commits sit in 273 repositories, the largest holding 5 of them, and come from 199 author identities. The most frequent identity, with 78 commits across 69 repositories, is the account named Claude itself, which is the author on commits made by hosted sessions.
- **Bots in the denominator.** The no-term query counts bot commits. In seven one-second slices of two November 2026 windows, 91 of 1,177 commits (7.7%) had a bot account as author, mostly the GitHub Actions bot; 6.1% in the Wednesday window and 11.1% in the Saturday window. Read from the commit messages in those slices, the Claude line is on 14.2% of all commits and 15.2% with bot-authored commits removed. In three slices of November 2025: 15 of 145 bot-authored.
- **Other signatures.** In the two November 2026 monthly windows where every query came back complete (197,543 commits): Claude line 31,424; the address cursoragent@cursor.com 619; the line Co-authored-by: Copilot 428; the line Co-authored-by: Codex 133; any Co-authored-by line 36,489. These count signatures, not use.
- **Default signatures, from each tool's own documentation (read 15 December 2026).** Claude Code: adds `Co-Authored-By: <model name> <noreply@anthropic.com>` to commits by default; it can be switched off (settings reference, `attribution.commit`). Cursor: the documentation describes a Made with Cursor attribution on agent commits, on by default, which users and admins can switch off; staff posts on the Cursor forum say hosted agents commit as Cursor Agent with the person as co-author. The exact text of the Cursor trailer was not confirmed from a source. GitHub Copilot in VS Code: the setting `git.addAICoAuthor` defaults to off. Copilot coding agent: commits are authored by Copilot with the person as co-author (GitHub changelog, 20 March 2026), so it shows as an author account and not as a trailer. Codex: the official configuration reference lists no commit attribution setting. Other tools were not checked.
- **Rebuild.** `plan.py` writes the window list, `gh_run.py` sends the queries at one request per 13.5 seconds, `build_data.py` and `stats.py` produce this table and every number on the page.

## Caveats

- A signature is not authorship. The line says a tool took part in the commit; it does not say how much of the change a person wrote.
- The share is a floor for AI-assisted commits. Tools that add no line by default, people who switch the line off, squash merges that drop trailers and private repositories are all invisible to this count.
- The comparison between tools is a comparison of signatures. Claude Code signs by default and several other tools do not, so the counts cannot rank tools by use.
- Counts were pulled on 15 December 2026 and describe repositories that existed and were public on that day. Repositories deleted or made private since a window are missing from it, which lowers older totals.
- The committer date is the timestamp written into the commit, not the time it reached GitHub, and it can be wrong or set by a script.
- The same commit can appear in several repositories that are not marked as forks, and each copy is counted once per repository. In the all-commit slices of November 2026 the 1,177 returned commits are 1,014 distinct commits; among the 295 matching commits, 290 are distinct.
- About a quarter of the matching commits in the sample (78 of 295) were authored by the account named Claude, a user account that is the git identity of hosted Claude Code sessions. It wrote 46 of the 1,177 commits read in full. With bot-authored commits and that account both removed, the Claude line is on 123 of 1,040 commits (11.8%). So the share is a floor for the signature, and part of it is commits no person typed.
- The monthly series rests on three windows a month. The image bars for months other than the two Novembers can move by a few points with a different choice of windows.
- The rise in all commits per window may include changes in what GitHub indexes; that part was not checked against a second source.

## Sources

- [GitHub REST API, search commits](https://docs.github.com/en/rest/search/search): All counts (GitHub terms of service)
- [GitHub documentation, searching commits](https://docs.github.com/en/search-github/searching-on-github/searching-commits): What the commit index covers (CC BY 4.0)
- [Claude Code settings reference](https://code.claude.com/docs/en/settings-reference): Default commit trailer (Public documentation)
- [VS Code AI settings reference](https://code.visualstudio.com/docs/copilot/reference/copilot-settings): Default of git.addAICoAuthor (Public documentation)
- [GitHub changelog, 20 March 2026](https://github.blog/changelog/2026-03-20-trace-any-copilot-coding-agent-commit-to-its-session-logs): Copilot coding agent commit authorship (Public page)
- [Cursor documentation, Git](https://cursor.com/llms.txt): Agent attribution default (Public documentation)
- [Codex configuration reference](https://developers.openai.com/codex/config-reference): Absence of a commit attribution setting (Public documentation)

## Use and cite

Free to use with a link to this page.

> Tudor-Florin Râpă-Bălan (2026). Public GitHub commits that name an AI tool as co-author, January 2025 to November 2026. Version 1.0. trbf-data. https://trbf.github.io/trbf-data/github-ai-coauthored-commits-2025-26/

## Changelog

- 2026-12-15 (v1.0): First release.
