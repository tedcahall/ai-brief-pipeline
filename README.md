# AI Brief Pipeline

### One editorial task. Multiple models. Inspectable results.

This pipeline tests and compares AI models for [Max’s AI Brief](https://maxsaibrief.com/), the production daily AI newsletter. This repository shares the testing results: how different models turn a shared pool of news evidence into a briefing, which stories and posts they select, how their short-form writing is judged, how long their workflows take, and what their recorded token usage would cost at published API rates. [Compare each model's results.](https://tedcahall.github.io/ai-brief-pipeline/daily-results/)

The aim is to demonstrate the trade-offs of each of the non-deterministic steps in the workflow.

<!-- MODEL-LEADERBOARD:START -->
## Model Performance Leaders

**Seven-calendar-day statistics | 2026-12-19 through 2026-12-25 | Minimum 4 observed days per metric**

Judging update pending. Judging rows retain 2026-12-24. Other rows are current.

### 🏆 Leaders

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | Gemini 4 Neon | **78.0/100** | 64.7/100 | 41.7/100 | 78.0/100 | 7 |
| Selection SD | deepseek-v4-1-flash-1214 | **6.5** | 13.0 | 6.5 | 22.7 | 7 |
| Editorial Score | gpt-6-3-astra | **3.83/5** | 3.04/5 | 2.44/5 | 3.83/5 | 7 |
| Ed Score SD | GPT-6.1 Sol | **0.2** | 0.3 | 0.2 | 0.5 | 7 |
| Lowest Cost | GPT-6 Luna | **$0.10** | $1.90 | $0.10 | $8.36 | 6 |
| Run Time | beam-1-0 | **2m 59s** | 8m 22s | 2m 59s | 18m 48s | 7 |
| Token Usage | gpt-6-3-astra | **1,274,566** | 5,155,301 | 1,274,566 | 11,445,034 | 6 |
| Pulse Words | DeepSeek V4 Pro | **157** | 115 | 71 | 157 | 7 |
| Pulse SD | gpt-6-3-astra | **6.8** | 20.2 | 6.8 | 42.4 | 7 |
| Story Words | Fable 5.1 | **360** | 311 | 209 | 360 | 7 |
| Story SD | Grok 4.7 | **7.1** | 26.1 | 7.1 | 78.9 | 7 |

### ⚠️ Laggards

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | beam-1-0 | **41.7/100** | 64.7/100 | 41.7/100 | 78.0/100 | 7 |
| Selection SD | Haiku 5.5 | **22.7** | 13.0 | 6.5 | 22.7 | 7 |
| Editorial Score | GPT-6.1 Terra | **2.44/5** | 3.04/5 | 2.44/5 | 3.83/5 | 7 |
| Ed Score SD | Grok 4.7 | **0.5** | 0.3 | 0.2 | 0.5 | 7 |
| Highest Cost | Fable 5.1 | **$8.36** | $1.90 | $0.10 | $8.36 | 7 |
| Run Time | Gemini 4 Carbon | **18m 48s** | 8m 22s | 2m 59s | 18m 48s | 7 |
| Token Usage | Qwen4 Max | **11,445,034** | 5,155,301 | 1,274,566 | 11,445,034 | 7 |
| Pulse Words | GPT-6.1 Terra | **71** | 115 | 71 | 157 | 7 |
| Pulse SD | beam-1-0 | **42.4** | 20.2 | 6.8 | 42.4 | 7 |
| Story Words | beam-1-0 | **209** | 311 | 209 | 360 | 7 |
| Story SD | GLM-5.3 | **78.9** | 26.1 | 7.1 | 78.9 | 7 |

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
