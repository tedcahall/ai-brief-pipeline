# Token Usage and Cost - 2026-12-24

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,152,442 | $1.33 | 76,154 | 7,304 | 1,068,984 | 0 | 07:11:36 | 21 |
| gemini-4-neon | 1,654,677 | $1.22 | 129,046 | 41,000 | 1,484,631 | 0 | 06:43:01 | 20 |
| gpt-6-1-terra | 1,789,975 | $0.23 | 98,151 | 8,949 | 1,682,875 | 0 | 05:45:30 | 25 |
| gpt-6-astra | 1,929,286 | $3.43 | 125,122 | 7,552 | 1,796,612 | 0 | 05:30:25 | 21 |
| beam-1-0 | 2,749,940 | $0.19 | 76,446 | 14,358 | 2,659,136 | 0 | 07:29:36 | 54 |
| gpt-6-1-sol | 2,751,747 | $0.72 | 147,037 | 16,491 | 2,588,219 | 0 | 05:36:14 | 26 |
| sonnet-5-5 | 3,119,166 | $1.21 | 70 | 29,862 | 2,934,623 | 154,611 | 06:47:41 | 32 |
| kimi-k3-1-pro | 3,355,752 | $1.18 | 153,735 | 23,581 | 3,178,436 | 0 | 06:11:31 | 29 |
| glm-5-4 | 3,455,781 | $1.15 | 153,930 | 17,499 | 3,284,352 | 0 | 06:48:49 | 33 |
| opus-5-6 | 3,795,284 | $3.44 | 46 | 27,778 | 3,493,701 | 273,759 | 07:32:53 | 21 |
| gemini-helium | 4,122,381 | $1.83 | 211,219 | 54,970 | 3,856,192 | 0 | 07:18:48 | 31 |
| deepseek-v4-pro | 4,537,620 | $0.31 | 248,162 | 28,082 | 4,261,376 | 0 | 06:01:28 | 61 |
| fable-5-1 | 4,744,652 | $10.85 | 674 | 62,504 | 4,350,018 | 331,456 | 05:30:24 | 22 |
| glm-5-3 | 4,847,148 | $1.50 | 123,792 | 24,915 | 4,698,441 | 0 | 05:53:15 | 56 |
| fable-5-2 | 4,955,023 | $6.22 | 70 | 36,541 | 4,679,715 | 238,697 | 05:44:11 | 32 |
| minimax-m3-1-flash | 4,974,025 | $0.11 | 133,083 | 31,470 | 4,809,472 | 0 | 06:16:50 | 42 |
| sonnet-5-6 | 5,114,881 | $1.63 | 66 | 30,874 | 4,875,322 | 208,619 | 07:37:50 | 32 |
| haiku-5-5 | 5,228,550 | $0.45 | 82 | 56,710 | 4,974,623 | 197,135 | 06:52:26 | 41 |
| opus-5-5 | 5,337,066 | $3.05 | 88 | 35,637 | 5,138,049 | 163,292 | 05:52:29 | 41 |
| gemini-4-hydrogen | 5,883,753 | $1.25 | 253,295 | 60,256 | 5,570,202 | 0 | 07:28:06 | 40 |
| inkling-2-small | 6,117,311 | $0.28 | 231,302 | 36,921 | 5,849,088 | 0 | 07:04:48 | 79 |
| grok-4-7 | 6,945,090 | $4.14 | 188,749 | 69,237 | 6,687,104 | 0 | 06:21:53 | 55 |
| ergo-1-0 | 7,228,533 | $0.74 | 180 | 55,108 | 6,932,273 | 240,972 | 06:54:56 | 45 |
| hy-4-1-flash | 8,093,771 | $0.02 (card-resolved) | 171,847 | 33,540 | 7,888,384 | 0 | 07:36:08 | 68 |
| gemini-4-carbon | 8,367,098 | $4.55 | 306,188 | 86,729 | 7,974,181 | 0 | 06:02:22 | 48 |
| qwen-4-max | 8,892,395 | $1.36 | 288,431 | 80,188 | 8,523,776 | 0 | 06:25:52 | 52 |
| qwen-3-8-max-0902 | 9,518,383 | $3.28 | 335,908 | 54,411 | 9,128,064 | 0 | 07:00:36 | 79 |
| deepseek-v4-1-flash-1214 | 9,561,007 | Unavailable | 148,595 | 47,932 | 9,364,480 | 0 | 06:39:40 | 77 |
| minimax-m4 | 10,376,492 | $0.81 | 217,785 | 40,511 | 10,118,196 | 0 | 07:19:31 | 74 |

Each of the 29 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 29 of the 30 scheduled cohort models produced final editions this date; gpt-6-luna failed after two attempts with no HTML produced (telemetry listed separately below); gemini-4-argon is retired / not scheduled from this date.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| minimax-m4 | $0.81 | 74/74 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| qwen-4-max | $1.36 | 52/52 |
| grok-4-7 | Not recorded | Not applicable |
| deepseek-v4-1-flash-1214 | $0.06 | 77/77 |
| ergo-1-0 | $0.74 | 45/45 |
| gemini-helium | Not recorded | Not applicable |
| glm-5-4 | $1.15 | 33/33 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| sonnet-5-6 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.74 | 29/29 |
| minimax-m3-1-flash | $0.11 | 42/42 |
| qwen-3-8-max-0902 | $3.28 | 79/79 |
| glm-5-3 | $0.38 | 56/56 |
| hy-4-1-flash | $0.02 | 68/68 |
| deepseek-v4-pro | $1.23 | 61/61 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| inkling-2-small | $0.11 | 79/79 |
| opus-5-6 | No per-token charge | Not applicable |
| beam-1-0 | $0.14 | 54/54 |

All 29 eligible coordinator rows are terminal ok with final HTML editions, and the 29 collected final runs bind one-to-one to those editions (beam-1-0 bound by session ID; its collector row carries no slug label). The remaining two collected rows are the failed gpt-6-luna attempts, disclosed separately below.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,819,253 |
| Output | 1,120,910 |
| Cache Read | 143,850,525 |
| Cache Write | 1,808,541 |
| Calls with available telemetry | 1257 |
| API estimate subtotal (28 priced final editions of 29; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $56.49 |
| Recorded OpenRouter charges | $10.12 |

## Failed attempts (gpt-6-luna; no successful retry)

gpt-6-luna failed twice with no HTML produced and has no edition this date. Both attempts are terminal with preserved per-call telemetry, and both are excluded from the final-edition tables, the API subtotal and the recorded-charge totals above.

| Attempt | Run ID | Session | Calls | API-equivalent estimate | Recorded charge |
|---|---|---|---|---|---|
| attempt 1 | cron-request.497dd6c7-f11b-432f-b5a2-138a9df43fec | 524bc401-7256-47af-83c0-ac8f0c73a8b2 | 5 | $0.01 | No per-token charge (subscription route) |
| attempt 2 | cron-request.4acbe00f-c704-4d01-aa1f-e27e97bfc2cf | 21b99051-aa2d-4e21-97c0-9e248aba77a3 | 5 | $0.00 | No per-token charge (subscription route) |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5, opus-5-6, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 29 final editions of the 2026-12-24 cohort (partial batch: 29 of 30; gpt-6-luna failed with no edition; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 28 of 29 final editions and is labeled partial. Reflection Beam 1.0 per-call token sums differ from the cron run usage aggregate this date (collector diagnostic), so its estimate is per-call based while the aggregate differs; both bases are kept separate and not mixed. No other per-call vs cron-aggregate token differences were flagged this date.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.28) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.67 Global to $0.74 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.74 is shown on its own basis. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.19), not observed billing; the recorded OpenRouter charge is $0.14. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.28) is displayed; the recorded OpenRouter charge is $0.11. Cache-write is unpublished, not zero.
Gemini 4 Carbon is priced from the verified 2026-12-24 card (canonical key gemini-4-carbon); the service tier is not determinable from usage (Standard bounds recorded), so the conservative upper estimate ($4.55) is displayed and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified 2026-12-19 snapshot (Standard $1.50 / $7.50 / $0.075; tier not determinable, upper estimate $1.83 displayed). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the 2026-12-24 card (SHA-256 0f6ee7deeb18790e...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; it matches the recorded OpenRouter charge of $0.02 this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.15 exactly matches the recorded OpenRouter charge of $1.15 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.50 against a recorded OpenRouter charge of $0.38; both are shown on their own bases and are not added together.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
No pricing staleness warnings this date: the collector used the same-day verified card (2026-12-24 snapshot, no earlier-date fallback). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-24T102929280591Z/api-pricing.json, as of 2026-12-24); pricing verification passed (31 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 29 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 29 collected final runs bind one-to-one to the coordinator-selected final editions; two additional collected rows are the failed gpt-6-luna attempts, disclosed separately above. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-24T07:52:08-05:00. Pricing source: pricing/2026-12-24T102929280591Z/api-pricing.json, as of 2026-12-24; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 31, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (28 of 29 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $56.49. Recorded OpenRouter charges for the final editions: $10.12. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-24T06:54:56-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-24T06:39:40-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-24T06:02:22-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-24T07:18:48-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-24T07:36:08-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-24T07:04:48-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-24T07:00:36-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-24T07:29:36-05:00): per-call sum differs from cron run usage
- Reflection Beam 1.0 (2026-12-24T07:29:36-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-24T102929280591Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- minimax-m4: [minimax-m4]()
- gemini-4-carbon: [gemini-4-carbon]()
- gemini-4-hydrogen: [gemini-4-hydrogen]()
- gemini-4-neon: [gemini-4-neon]()
- opus-5-5: [claude-opus-5-5]()
- fable-5-2: [claude-fable-5-2]()
- gpt-6-1-sol: [gpt-6.1-sol]()
- qwen-4-max: [qwen4-max]()
- grok-4-7: [grok-4.7]()
- deepseek-v4-1-flash-1214: [unmatched]()
- ergo-1-0: [ergo-1-0]()
- gemini-helium: [gemini-helium]()
- glm-5-4: [glm-5-4]()
- gpt-6-3-astra: [gpt-6.3-astra]()
- haiku-5-5: [claude-haiku-5-5]()
- fable-5-1: [claude-fable-5-1]()
- sonnet-5-5: [claude-sonnet-5-5]()
- sonnet-5-6: [claude-sonnet-5-6]()
- gpt-6-astra: [gpt-6-astra]()
- kimi-k3-1-pro: [kimi-k3.1-pro]()
- minimax-m3-1-flash: [MiniMax-M3.1-Flash]()
- qwen-3-8-max-0902: [qwen3.8-max-0902]()
- glm-5-3: [glm-5.3]()
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- deepseek-v4-pro: [deepseek-v4-pro]()
- gpt-6-1-terra: [gpt-6.1-terra]()
- inkling-2-small: [inkling-2-small]()
- opus-5-6: [claude-opus-5-6]()
- beam-1-0: [beam-1-0]()

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-24/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-24.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

