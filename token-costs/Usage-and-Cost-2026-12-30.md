# Token Usage and Cost - 2026-12-30

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,086,207 | $1.27 | 73,918 | 7,029 | 1,005,260 | 0 | 06:56:32 | 21 |
| gpt-6-astra | 1,344,171 | $2.72 | 114,889 | 6,918 | 1,222,364 | 0 | 05:30:25 | 16 |
| muse-ember-1-1 | 1,764,825 | $0.02 | 95,812 | 15,669 | 1,653,344 | 0 | 07:22:41 | 25 |
| muse-glimmer-1-5 | 1,893,970 | $0.11 | 71,630 | 12,440 | 1,809,900 | 0 | 07:17:38 | 29 |
| gemini-4-neon | 1,941,026 | $1.32 | 145,318 | 41,677 | 1,754,031 | 0 | 06:36:56 | 20 |
| glm-5-3 | 2,672,213 | $0.87 | 83,269 | 19,600 | 2,569,344 | 0 | 05:48:15 | 38 |
| beam-1-0 | 2,837,300 | $0.15 | 61,836 | 15,208 | 2,760,256 | 0 | 07:06:28 | 66 |
| opus-5-6 | 2,841,937 | $3.12 | 34 | 25,310 | 2,553,185 | 263,408 | 07:08:20 | 16 |
| sonnet-5-6 | 3,016,861 | $1.23 | 50 | 26,171 | 2,820,305 | 170,335 | 07:13:17 | 24 |
| gpt-6-1-terra | 3,021,979 | $0.32 | 119,232 | 12,178 | 2,890,569 | 0 | 05:42:18 | 33 |
| haiku-5-5 | 3,033,034 | $0.09 | 88 | 50,236 | 2,794,740 | 187,970 | 07:26:12 | 44 |
| gemini-helium | 3,275,159 | $2.02 | 337,171 | 53,537 | 2,884,451 | 0 | 07:00:35 | 28 |
| gpt-6-1-sol | 3,427,898 | $0.86 | 179,988 | 17,674 | 3,230,236 | 0 | 05:34:00 | 27 |
| glm-5-4 | 3,587,149 | $1.13 | 99,646 | 20,239 | 3,467,264 | 0 | 06:42:31 | 46 |
| deepseek-v4-pro | 3,947,932 | $0.21 | 113,801 | 26,899 | 3,807,232 | 0 | 05:53:52 | 57 |
| sonnet-5-5 | 4,158,866 | $1.39 | 78 | 29,675 | 3,954,850 | 174,263 | 06:30:28 | 36 |
| fable-5-1 | 4,179,362 | $8.67 | 706 | 48,430 | 3,866,726 | 263,500 | 05:30:25 | 23 |
| fable-5-2 | 4,522,904 | $5.81 | 68 | 37,387 | 4,269,172 | 216,277 | 05:39:55 | 32 |
| gemini-4-hydrogen | 4,741,928 | $1.17 | 252,410 | 61,293 | 4,428,225 | 0 | 07:05:38 | 35 |
| kimi-k3-1-pro | 5,614,415 | $1.72 | 196,943 | 24,421 | 5,393,051 | 0 | 05:58:57 | 37 |
| opus-5-5 | 5,862,901 | $3.28 | 94 | 40,472 | 5,655,517 | 166,818 | 05:46:35 | 44 |
| minimax-m4 | 6,207,124 | $0.55 | 178,773 | 36,227 | 5,992,124 | 0 | 06:57:30 | 57 |
| minimax-m3-1-flash | 6,297,484 | $0.14 | 152,762 | 46,546 | 6,098,176 | 0 | 06:03:00 | 57 |
| gemini-4-carbon | 6,462,475 | $4.25 | 282,065 | 95,213 | 6,085,197 | 0 | 05:52:48 | 39 |
| inkling-2-small | 6,610,691 | $0.31 | 287,024 | 34,259 | 6,289,408 | 0 | 06:54:14 | 67 |
| ergo-1-0 | 6,738,333 | $0.77 | 144 | 57,663 | 6,412,793 | 267,733 | 06:47:31 | 36 |
| grok-4-7 | 6,941,984 | $4.16 | 195,720 | 72,472 | 6,673,792 | 0 | 06:06:25 | 56 |
| qwen-3-8-max-0902 | 7,750,559 | $2.73 | 224,160 | 69,375 | 7,457,024 | 0 | 06:38:23 | 59 |
| gpt-6-luna | 7,871,803 | $0.13 | 267,047 | 48,842 | 7,555,914 | 0 | 07:19:32 | 60 |
| hy-4-1-flash | 8,227,439 | $0.02 (card-resolved) | 169,850 | 31,733 | 8,025,856 | 0 | 07:12:43 | 76 |
| deepseek-v4-1-flash-1214 | 9,527,056 | Unavailable | 142,290 | 48,574 | 9,336,192 | 0 | 06:21:54 | 75 |
| qwen-4-max | 14,344,568 | $1.77 | 291,264 | 83,640 | 13,969,664 | 0 | 06:18:36 | 85 |

Each of the 32 final HTML editions binds one-to-one to its coordinator terminal-record session. Full cohort: all 32 scheduled cohort models produced final editions this date with no failed or retried attempts; gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| gemini-helium | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| sonnet-5-6 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $2.15 | 37/37 |
| muse-ember-1-1 | $0.02 | 25/25 |
| qwen-4-max | $1.77 | 85/85 |
| sonnet-5-5 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| minimax-m4 | $0.55 | 55/57 |
| ergo-1-0 | $0.70 | 36/36 |
| gpt-6-luna | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| hy-4-1-flash | $0.02 | 76/76 |
| muse-glimmer-1-5 | $0.11 | 29/29 |
| glm-5-4 | $0.96 | 46/46 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.73 | 59/59 |
| fable-5-2 | No per-token charge | Not applicable |
| glm-5-3 | $0.42 | 38/38 |
| opus-5-6 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.60 | 57/57 |
| minimax-m3-1-flash | $0.14 | 57/57 |
| beam-1-0 | $0.14 | 66/66 |
| deepseek-v4-1-flash-1214 | $0.06 | 75/75 |
| haiku-5-5 | No per-token charge | Not applicable |
| inkling-2-small | $0.31 | 67/67 |

All 32 cohort rows are terminal with final HTML. The 32 selected final runs bind one-to-one to those editions by terminal-record session ID. The collector also recorded two earlier same-day attempts of the same coordinator jobs (a gpt-6-luna preflight-blocked attempt at 05:47 ET and an earlier claude-haiku-5-5 attempt at 06:34 ET) whose sessions differ from the coordinator-selected terminal attempts; both are excluded from the tables and totals with their tokens retained only in the raw collection.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,138,080 |
| Output | 1,217,007 |
| Cache Read | 148,686,162 |
| Cache Write | 1,710,304 |
| Calls with available telemetry | 1364 |
| API estimate subtotal (31 priced final editions of 32; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $52.32 |
| Recorded OpenRouter charges | $10.67 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, haiku-5-5, opus-5-6, sonnet-5-5, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 32 final editions of the 2026-12-30 cohort (full cohort, 32 of 32; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
gpt-6-luna: the collector flagged a per-call vs cron-aggregate usage mismatch for the bound final run (cron_usage_check MISMATCH); the per-call counters from the transcript are used for the estimate and the mismatch is disclosed rather than silently reconciled.

Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 31 of 32 final editions and is labeled partial. One per-call vs cron-aggregate token mismatch was flagged this date (gpt-6-luna, disclosed above; claude-code rows use the session-log basis).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.73) is conservative and equals the recorded OpenRouter charge of $2.73 this date.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens (267,733 this date) priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.70 Global to $0.77 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.70 equals the Global-bound low this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave, DigitalOcean and Together). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.15), not observed billing; the recorded OpenRouter charge of $0.14 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare, Fireworks and Together ($0.15/$0.50/$0.03 Cloudflare; $0.30/$1.00/$0.03 Fireworks and Together per million tokens). The serving provider is not determinable, so the conservative maximum estimate ($0.31) is displayed; the recorded OpenRouter charge is $0.31 and equals the conservative maximum bound this date (all 67 calls carried a recorded charge). Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Gemini 4 Carbon is priced from the verified card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($4.25) is a single-tier value this date (the collector carries it as an equal-bounds range) and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard / Batch / Flex / Priority tiers; tier not determinable, upper estimate $2.02 displayed, lower bound $0.56). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 86a0fa4115632146...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.02 is shown on its own basis and matches to the cent. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.13 appears against a recorded OpenRouter charge of $0.96 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $0.87 against a recorded OpenRouter charge of $0.42.
DeepSeek V4 Pro resolved through its verified card identity this date (off-peak tier selected from call times in UTC) to an estimate of $0.21 against a recorded OpenRouter charge of $0.60; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate of $1.72 shown against its recorded charge of $2.15.
muse-ember-1-1 (meta/muse-ember-1.1, OpenRouter / Meta tier) and muse-glimmer-1-5 (meta/muse-glimmer-1.5, OpenRouter / Inworld tier) are cohort members resolved through the verified 2026-12-27 card from the Ted-approved pricing handoffs (single tier each; no other provider rates substituted). Their estimates ($0.02 and $0.11) equal their recorded OpenRouter charges this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Both bases are kept separate.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs. Codex-route models (gpt-6-astra, gpt-6-luna, gpt-6-1-sol, gpt-6-1-terra, gpt-6-3-astra) are subscription-backed with no per-token charge; estimates are API-equivalent only.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 3 day(s), earlier-date fallback used: True; no 2026-12-30 card exists yet). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27); pricing verification passed (33 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 32 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 32 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-30T07:41:59-05:00. Pricing source: pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 33, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (31 of 32 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $52.32. Recorded OpenRouter charges for the final editions: $10.67. Pricing snapshot age at report date: 3 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-30T06:47:31-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-30T06:21:54-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- GPT-6 Luna (2026-12-30T07:19:32-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-30T05:52:48-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-30T07:00:35-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-30T07:12:43-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-30T06:54:14-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-30T06:38:23-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-30T07:06:28-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T125848837513Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- sonnet-5-6: [claude-sonnet-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- muse-ember-1-1: [muse-ember-1-1](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1/endpoints)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- muse-glimmer-1-5: [muse-glimmer-1-5](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- opus-5-6: [claude-opus-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- deepseek-v4-1-flash-1214: [unmatched]()
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-30/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-30.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

