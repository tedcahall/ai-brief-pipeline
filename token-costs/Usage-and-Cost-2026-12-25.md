# Token Usage and Cost - 2026-12-25

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,166,532 | $1.38 | 78,863 | 7,859 | 1,079,810 | 0 | 07:28:26 | 21 |
| gpt-6-astra | 1,269,638 | $2.56 | 110,406 | 6,092 | 1,153,140 | 0 | 05:30:32 | 16 |
| gemini-4-neon | 1,786,807 | $1.24 | 141,557 | 38,400 | 1,606,850 | 0 | 06:54:01 | 20 |
| gpt-6-1-terra | 1,852,187 | $0.26 | 123,520 | 9,406 | 1,719,261 | 0 | 05:42:36 | 21 |
| opus-5-6 | 2,356,082 | $2.81 | 32 | 24,335 | 2,093,529 | 238,186 | 07:43:57 | 15 |
| sonnet-5-5 | 2,632,229 | $1.06 | 60 | 25,492 | 2,466,591 | 140,086 | 06:56:38 | 27 |
| gpt-6-1-sol | 2,788,519 | $0.74 | 165,648 | 15,017 | 2,607,854 | 0 | 05:35:01 | 25 |
| glm-5-4 | 2,852,488 | $0.94 | 97,526 | 20,306 | 2,734,656 | 0 | 07:01:47 | 36 |
| fable-5-1 | 3,290,519 | $8.43 | 610 | 48,466 | 2,978,863 | 262,580 | 05:30:32 | 20 |
| haiku-5-5 | 3,748,124 | $0.33 | 66 | 51,970 | 3,536,204 | 159,884 | 07:01:25 | 33 |
| gemini-helium | 3,912,586 | $2.06 | 299,442 | 57,063 | 3,556,081 | 0 | 07:34:44 | 31 |
| kimi-k3-1-pro | 4,213,296 | $1.49 | 183,947 | 32,463 | 3,996,886 | 0 | 06:18:19 | 30 |
| sonnet-5-6 | 4,235,540 | $1.59 | 56 | 31,007 | 3,984,518 | 219,959 | 07:48:49 | 27 |
| fable-5-2 | 5,051,455 | $6.22 | 74 | 39,982 | 4,782,305 | 229,094 | 05:41:41 | 34 |
| beam-1-0 | 5,063,210 | $0.33 | 91,671 | 27,283 | 4,944,256 | 0 | 07:38:13 | 84 |
| deepseek-v4-pro | 5,259,003 | $0.25 | 110,742 | 33,893 | 5,114,368 | 0 | 05:58:43 | 73 |
| glm-5-3 | 5,676,117 | $1.71 | 112,931 | 25,330 | 5,537,856 | 0 | 06:09:43 | 58 |
| minimax-m3-1-flash | 5,790,357 | $0.13 | 155,154 | 34,883 | 5,600,320 | 0 | 06:22:33 | 45 |
| inkling-2-small | 6,122,698 | $0.29 | 269,324 | 32,958 | 5,820,416 | 0 | 07:19:57 | 70 |
| gemini-4-hydrogen | 6,389,603 | $1.45 | 279,418 | 76,611 | 6,033,574 | 0 | 07:42:17 | 38 |
| gemini-4-carbon | 6,806,227 | $3.61 | 288,173 | 58,074 | 6,459,980 | 0 | 06:16:20 | 39 |
| grok-4-7 | 7,030,170 | $4.37 | 203,841 | 60,633 | 6,765,696 | 0 | 06:27:26 | 55 |
| opus-5-5 | 7,536,805 | $3.90 | 106 | 42,053 | 7,295,254 | 199,392 | 05:49:47 | 50 |
| minimax-m4 | 8,814,229 | $0.73 | 214,720 | 42,053 | 8,557,456 | 0 | 07:27:51 | 68 |
| gpt-6-luna | 10,414,602 | $0.16 | 286,847 | 57,121 | 10,070,634 | 0 | 05:47:16 | 72 |
| ergo-1-0 | 11,086,731 | $1.05 | 200 | 83,310 | 10,695,443 | 307,778 | 07:08:24 | 50 |
| qwen-3-8-max-0902 | 11,184,803 | $3.94 | 400,387 | 76,576 | 10,707,840 | 0 | 07:07:24 | 79 |
| hy-4-1-flash | 11,286,419 | $0.03 (card-resolved) | 191,157 | 34,846 | 11,060,416 | 0 | 07:51:46 | 86 |
| qwen-4-max | 13,024,812 | $1.68 | 276,453 | 88,903 | 12,659,456 | 0 | 06:33:22 | 77 |
| deepseek-v4-1-flash-1214 | 16,076,393 | Unavailable | 191,021 | 67,132 | 15,818,240 | 0 | 06:42:51 | 107 |

Each of the 30 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 30 scheduled cohort models produced final editions this date; gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| hy-4-1-flash | $0.03 | 86/86 |
| minimax-m3-1-flash | $0.13 | 45/45 |
| minimax-m4 | $0.73 | 67/68 |
| deepseek-v4-1-flash-1214 | $0.12 | 107/107 |
| opus-5-6 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| kimi-k3-1-pro | $0.93 | 30/30 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| inkling-2-small | $0.11 | 69/70 |
| opus-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $0.80 | 36/36 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| qwen-4-max | $1.68 | 77/77 |
| fable-5-1 | No per-token charge | Not applicable |
| glm-5-3 | $0.66 | 58/58 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| sonnet-5-6 | No per-token charge | Not applicable |
| beam-1-0 | $0.25 | 84/84 |
| gpt-6-astra | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $3.94 | 79/79 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.74 | 72/73 |
| ergo-1-0 | $1.05 | 50/50 |
| haiku-5-5 | No per-token charge | Not applicable |

All 30 eligible coordinator rows are terminal ok with final HTML editions, and the 30 collected final runs bind one-to-one to those editions (deepseek-v4-pro bound by session ID; its collector row carries no slug label). No failed attempts exist this date.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,273,952 |
| Output | 1,249,517 |
| Cache Read | 171,437,753 |
| Cache Write | 1,756,959 |
| Calls with available telemetry | 1407 |
| API estimate subtotal (29 priced final editions of 30; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $54.71 |
| Recorded OpenRouter charges | $11.16 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5, opus-5-6, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 30 final editions of the 2026-12-25 cohort (full batch, 30 of 30; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.12 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 29 of 30 final editions and is labeled partial. GPT-6 Luna per-call token sums differ from the cron run usage aggregate this date (collector diagnostic), so its estimate is per-call based while the aggregate differs; both bases are kept separate and not mixed. No other per-call vs cron-aggregate token differences were flagged this date.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.94) is conservative and the recorded OpenRouter charge is $3.94. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.96 Global to $1.05 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.05 is shown on its own basis. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.33), not observed billing; the recorded OpenRouter charge is $0.25. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.29) is displayed; the recorded OpenRouter charge is $0.11. Cache-write is unpublished, not zero.
Gemini 4 Carbon is priced from the verified 2026-12-25 card (canonical key gemini-4-carbon); the service tier is not determinable from usage (Standard bounds recorded), so the conservative upper estimate ($3.61) is displayed and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard $1.50 / $7.50 / $0.075; tier not determinable, upper estimate $2.06 displayed). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the same-day 2026-12-25 card (SHA-256 3df9bb6d298ab52a...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.03) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.03 is shown on its own basis. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $0.94 appears against a recorded OpenRouter charge of $0.80 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.71 against a recorded OpenRouter charge of $0.66.
DeepSeek V4 Pro resolved through its verified card identity this date to an estimate of $0.25 against a recorded OpenRouter charge of $0.74; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate shown against its recorded charge.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
No pricing staleness warnings this date: the collector used the same-day verified card (2026-12-25 snapshot, no earlier-date fallback). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-25T080940233119Z/api-pricing.json, as of 2026-12-25); pricing verification passed (30 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 30 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 30 collected final runs bind one-to-one to the coordinator-selected final editions; no extra or unbound collected rows exist this date (full batch, no failed attempts). Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-25T08:11:37-05:00. Pricing source: pricing/2026-12-25T080940233119Z/api-pricing.json, as of 2026-12-25; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 30, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (29 of 30 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $54.71. Recorded OpenRouter charges for the final editions: $11.16. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-25T07:08:24-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-25T06:42:51-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- GPT-6 Luna (2026-12-25T05:47:16-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-25T06:16:20-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-25T07:34:44-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-25T07:51:46-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-25T07:19:57-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-25T07:07:24-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-25T07:38:13-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-25T080940233119Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash]()
- minimax-m4: [minimax-m4]()
- deepseek-v4-1-flash-1214: [unmatched]()
- opus-5-6: [claude-opus-5-6]()
- gemini-4-neon: [gemini-4-neon]()
- grok-4-7: [grok-4.7]()
- kimi-k3-1-pro: [kimi-k3.1-pro]()
- gpt-6-1-sol: [gpt-6.1-sol]()
- fable-5-2: [claude-fable-5-2]()
- gemini-4-hydrogen: [gemini-4-hydrogen]()
- inkling-2-small: [inkling-2-small]()
- opus-5-5: [claude-opus-5-5]()
- glm-5-4: [glm-5-4]()
- gemini-4-carbon: [gemini-4-carbon]()
- gemini-helium: [gemini-helium]()
- qwen-4-max: [qwen4-max]()
- fable-5-1: [claude-fable-5-1]()
- glm-5-3: [glm-5.3]()
- gpt-6-3-astra: [gpt-6.3-astra]()
- sonnet-5-5: [claude-sonnet-5-5]()
- sonnet-5-6: [claude-sonnet-5-6]()
- beam-1-0: [beam-1-0]()
- gpt-6-astra: [gpt-6-astra]()
- qwen-3-8-max-0902: [qwen3.8-max-0902]()
- gpt-6-1-terra: [gpt-6.1-terra]()
- gpt-6-luna: [gpt-6-luna]()
- deepseek-v4-pro: [deepseek-v4-pro]()
- ergo-1-0: [ergo-1-0]()
- haiku-5-5: [claude-haiku-5-5]()

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-25/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-25.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

