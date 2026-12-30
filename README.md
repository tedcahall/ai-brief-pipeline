# AI Brief Pipeline

### One editorial task. Multiple models. Inspectable results.

This pipeline tests and compares AI models for [Max’s AI Brief](https://maxsaibrief.com/), the production daily AI newsletter. This repository shares the testing results: how different models turn a shared pool of news evidence into a briefing, which stories and posts they select, how their short-form writing is judged, how long their workflows take, and what their recorded token usage would cost at published API rates. [Compare each model's results.](https://tedcahall.github.io/ai-brief-pipeline/daily-results/)

The aim is to demonstrate the trade-offs of each of the non-deterministic steps in the workflow.

<!-- MODEL-LEADERBOARD:START -->
## Model Performance Leaders

**Seven-calendar-day statistics | 2026-12-24 through 2026-12-30 | Minimum 4 observed days per metric**

Judging update pending. Judging rows retain 2026-12-29. Other rows are current.

### 🏆 Leaders

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | gemini-helium | **76.9/100** | 60.8/100 | 29.6/100 | 76.9/100 | 7 |
| Selection SD | Grok 4.7 | **6.4** | 11.5 | 6.4 | 17.2 | 7 |
| Editorial Score | gpt-6-3-astra | **3.47/5** | 2.94/5 | 2.24/5 | 3.47/5 | 7 |
| Ed Score SD | Gemini 4 Hydrogen | **0.2** | 0.3 | 0.2 | 0.6 | 7 |
| Lowest Cost | hy-4-1-flash | **$0.03** | $1.95 | $0.03 | $9.22 | 7 |
| Run Time | beam-1-0 | **2m 10s** | 7m 26s | 2m 10s | 21m 01s | 7 |
| Token Usage | gpt-6-3-astra | **1,099,580** | 5,179,268 | 1,099,580 | 9,972,663 | 7 |
| Pulse Words | DeepSeek V4 Pro | **194** | 118 | 68 | 194 | 7 |
| Pulse SD | GPT-6.1 Terra | **7.7** | 19.5 | 7.7 | 53.9 | 7 |
| Story Words | hy-4-1-flash | **362** | 311 | 193 | 362 | 7 |
| Story SD | gpt-6-3-astra | **8.3** | 22.8 | 8.3 | 63.6 | 7 |

### ⚠️ Laggards

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | beam-1-0 | **29.6/100** | 60.8/100 | 29.6/100 | 76.9/100 | 7 |
| Selection SD | beam-1-0 | **17.2** | 11.5 | 6.4 | 17.2 | 7 |
| Editorial Score | beam-1-0 | **2.24/5** | 2.94/5 | 2.24/5 | 3.47/5 | 7 |
| Ed Score SD | gpt-6-3-astra | **0.6** | 0.3 | 0.2 | 0.6 | 7 |
| Highest Cost | Fable 5.1 | **$9.22** | $1.95 | $0.03 | $9.22 | 7 |
| Run Time | Gemini 4 Carbon | **21m 01s** | 7m 26s | 2m 10s | 21m 01s | 7 |
| Token Usage | deepseek-v4-1-flash-1214 | **9,972,663** | 5,179,268 | 1,099,580 | 9,972,663 | 7 |
| Pulse Words | GPT-6.1 Terra | **68** | 118 | 68 | 194 | 7 |
| Pulse SD | MiniMax M3.1 Flash | **53.9** | 19.5 | 7.7 | 53.9 | 7 |
| Story Words | beam-1-0 | **193** | 311 | 193 | 362 | 7 |
| Story SD | beam-1-0 | **63.6** | 22.8 | 8.3 | 63.6 | 7 |

Mv Avg is the window mean for ordinary rows and sample SD for SD rows. All columns use only eligible models. Word counts rank length, not quality.
<!-- MODEL-LEADERBOARD:END -->

## Explore the results

- **[Summaries](summary/)** - The cross-day view: consensus, estimated cost, elapsed time, total tokens, and effective cost per token. With daily, weekly, monthly, rolling 7 and 30 day views of the data.
- **[Pulse judging](pulse-judging/)** - Blind, multi-judge evaluation of each model’s **AI Industry Pulse** summary. Model identities are removed and labels are shuffled separately for each judge. Explore daily scores, judge notes, self-preference checks, the [cumulative leaderboard](pulse-judging/LEADERBOARD.md), and the [judging prompt](pulse-judging/PROMPT.md).
- **[Story Selection comparisons](model-comparison/)** - Where models agree, where they diverge, and which stories and posts each selects. Daily Selection scores measure selection agreement, not factual accuracy.
- **[Token costs](token-costs/)** - Recorded input, output, and cache usage, with API-equivalent estimates kept separate from provider-billed charges.
- **[API prices](api-prices/)** - The saved pricing reference for the models in the comparison, including context tiers, cache rates, source links, and observed update dates.
- **[Daily results](daily-results/)** - The generated HTML editions themselves, organized by day and model. Read the outputs behind the scores.

## Two different lenses on the output

**Selection asks: “Did the models choose the the most popular news?”** Pulse judging asks: **“How did the summaries perform against an editorial rubric?”** These are separate measures. Agreement does not prove accuracy, and a judge’s score is an evaluation - not an objective truth.

Read both alongside the actual editions, execution times, and costs. Shared starting evidence improves comparability, but does not make every session, runtime instruction, or follow-up research step identical. Daily reports document their scope and limitations.

## Follow the evidence

- [Who Max Follows](https://tedcahall.github.io/ai-brief-pipeline/docs/who-max-follows/): the X.com (Twitter) source directory.  Searchable and sort-able by original, @name, and company.

Readable reports sit at the top of each reporting directory. Supporting JSON audits live in each reporting directory’s `json/` subdirectory, including `pulse-judging/json/`. Pulse Judging’s readable daily reports live in `pulse-judging/daily/`.

- [Archive notes](docs/archive-notes.md) explain selection rules and exceptions.
- [Import manifest](docs/import-manifest.json) records the original imported source paths and SHA-256 hashes.

This repository is a reporting and results archive, not a complete runnable distribution of the production newsletter pipeline.

## License

The reports, data, and documentation in this repository are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them for any purpose, including commercial use, provided you give appropriate credit, link to the license, and indicate whether changes were made. Suggested credit: “AI Brief Pipeline by Agentilis.ai, from Max’s AI Brief.” See [LICENSE](LICENSE) for the full legal text.

The newsletter editions in `daily-results/` link to and briefly quote third-party news articles and social posts. That third-party material remains the property of its owners and is not covered by this license.
