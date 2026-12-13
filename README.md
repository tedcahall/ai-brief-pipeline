# AI Brief Pipeline

### One editorial task. Multiple models. Inspectable results.

This pipeline tests and compares AI models for [Max’s AI Brief](https://maxsaibrief.com/), the production daily AI newsletter. This repository shares the testing results: how different models turn a shared pool of news evidence into a briefing, which stories and posts they select, how their short-form writing is judged, how long their workflows take, and what their recorded token usage would cost at published API rates. [Compare each model's results.](https://tedcahall.github.io/ai-brief-pipeline/daily-results/)

The aim is to demonstrate the trade-offs of each of the non-deterministic steps in the workflow.

<!-- MODEL-LEADERBOARD:START -->
## Model Performance Leaders

**Seven-calendar-day statistics | 2026-12-07 through 2026-12-13 | Minimum 4 observed days per metric**

Judging update pending. Judging rows retain 2026-12-12. Other rows are current.

### 🏆 Leaders

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | Qwen4 Max | **74.7/100** | 62.9/100 | 41.0/100 | 74.7/100 | 7 |
| Selection SD | ergo-1-0 | **9.1** | 14.7 | 9.1 | 22.4 | 7 |
| Editorial Score | GPT-6.2 Astra | **3.67/5** | 2.98/5 | 2.36/5 | 3.67/5 | 6 |
| Ed Score SD | GLM-5.3 | **0.1** | 0.3 | 0.1 | 0.6 | 7 |
| Lowest Cost | DeepSeek V4.1 Flash | **$0.05** | $2.03 | $0.05 | $10.03 | 7 |
| Run Time | GPT-6.2 Astra | **2m 41s** | 8m 45s | 2m 41s | 23m 09s | 5 |
| Token Usage | GPT-6.2 Astra | **806,183** | 5,408,234 | 806,183 | 11,932,749 | 5 |
| Pulse Words | DeepSeek V4 Pro | **232** | 121 | 68 | 232 | 6 |
| Pulse SD | GPT-6.2 Astra | **6.4** | 20.6 | 6.4 | 38.7 | 5 |
| Story Words | DeepSeek V4 Pro | **371** | 315 | 233 | 371 | 6 |
| Story SD | Fable 5.1 | **6.6** | 24.5 | 6.6 | 78.8 | 7 |

### ⚠️ Laggards

| Category | Model | Mv Avg | All Avg | All Low | All High | Runs |
|---|---|---:|---:|---:|---:|---:|
| Ed Selection | GPT-6.2 Astra | **41.0/100** | 62.9/100 | 41.0/100 | 74.7/100 | 5 |
| Selection SD | Sonnet 5.5 | **22.4** | 14.7 | 9.1 | 22.4 | 7 |
| Editorial Score | Gemini 4 Argon | **2.36/5** | 2.98/5 | 2.36/5 | 3.67/5 | 7 |
| Ed Score SD | beam-1-0 | **0.6** | 0.3 | 0.1 | 0.6 | 4 |
| Highest Cost | Fable 5.1 | **$10.03** | $2.03 | $0.05 | $10.03 | 7 |
| Run Time | Gemini 4 Carbon | **23m 09s** | 8m 45s | 2m 41s | 23m 09s | 7 |
| Token Usage | ergo-1-0 | **11,932,749** | 5,408,234 | 806,183 | 11,932,749 | 7 |
| Pulse Words | GPT-6.1 Terra | **68** | 121 | 68 | 232 | 7 |
| Pulse SD | beam-1-0 | **38.7** | 20.6 | 6.4 | 38.7 | 5 |
| Story Words | beam-1-0 | **233** | 315 | 233 | 371 | 5 |
| Story SD | beam-1-0 | **78.8** | 24.5 | 6.6 | 78.8 | 5 |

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
