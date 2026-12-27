# Token Usage and Cost - 2026-12-27

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 947,470 | $1.13 | 65,504 | 6,381 | 875,585 | 0 | 07:01:47 | 20 |
| gpt-6-1-terra | 1,705,460 | $0.23 | 101,274 | 8,941 | 1,595,245 | 0 | 05:46:17 | 22 |
| gemini-4-neon | 1,825,696 | $1.30 | 133,258 | 43,328 | 1,649,110 | 0 | 06:36:32 | 22 |
| gpt-6-astra | 2,368,208 | $4.32 | 147,789 | 12,654 | 2,207,765 | 0 | 05:30:32 | 23 |
| beam-1-0 | 2,414,587 | $0.14 | 82,746 | 12,481 | 2,319,360 | 0 | 07:17:37 | 45 |
| sonnet-5-6 | 3,006,521 | $1.25 | 52 | 24,971 | 2,802,361 | 179,137 | 07:24:59 | 24 |
| opus-5-6 | 3,049,584 | $3.52 | 34 | 26,196 | 2,716,315 | 307,039 | 07:20:12 | 16 |
| haiku-5-5 | 3,135,694 | $0.12 | 90 | 66,585 | 2,791,672 | 277,347 | 06:47:13 | 45 |
| glm-5-4 | 3,205,503 | $1.08 | 139,780 | 21,243 | 3,044,480 | 0 | 06:44:10 | 31 |
| gpt-6-1-sol | 3,494,722 | $0.81 | 154,493 | 16,585 | 3,323,644 | 0 | 05:38:15 | 30 |
| glm-5-3 | 3,592,183 | $1.17 | 112,168 | 26,978 | 3,453,037 | 0 | 05:52:02 | 50 |
| gemini-helium | 3,648,137 | $2.04 | 221,938 | 72,911 | 3,353,288 | 0 | 07:06:00 | 27 |
| fable-5-1 | 3,755,076 | $8.73 | 610 | 45,361 | 3,429,198 | 279,907 | 05:30:35 | 20 |
| fable-5-2 | 4,345,373 | $6.23 | 58 | 33,935 | 4,057,478 | 253,902 | 05:40:58 | 27 |
| deepseek-v4-pro | 4,940,956 | $0.26 | 142,737 | 31,243 | 4,766,976 | 0 | 05:55:35 | 53 |
| kimi-k3-1-pro | 5,621,427 | $1.86 | 271,047 | 25,232 | 5,325,148 | 0 | 06:04:24 | 41 |
| sonnet-5-5 | 5,640,773 | $1.80 | 84 | 34,157 | 5,376,290 | 230,242 | 06:41:19 | 40 |
| grok-4-7 | 5,666,054 | $3.47 | 189,153 | 64,165 | 5,412,736 | 0 | 06:16:50 | 50 |
| hy-4-1-flash | 5,668,096 | $0.02 (card-resolved) | 168,372 | 31,372 | 5,468,352 | 0 | 07:18:42 | 52 |
| ergo-1-0 | 5,780,829 | $0.72 | 128 | 57,705 | 5,467,358 | 255,638 | 06:49:26 | 32 |
| minimax-m4 | 5,995,143 | $0.54 | 177,664 | 34,823 | 5,782,656 | 0 | 07:12:19 | 53 |
| gemini-4-hydrogen | 6,071,441 | $1.30 | 268,311 | 62,759 | 5,740,371 | 0 | 07:12:19 | 41 |
| opus-5-5 | 6,532,243 | $3.65 | 98 | 36,291 | 6,288,072 | 207,782 | 05:47:23 | 46 |
| gemini-4-carbon | 6,848,432 | $3.86 | 290,390 | 70,199 | 6,487,843 | 0 | 05:58:28 | 38 |
| qwen-4-max | 6,988,883 | $1.32 | 355,764 | 80,543 | 6,552,576 | 0 | 06:19:01 | 50 |
| inkling-2-small | 7,356,132 | $0.35 | 321,297 | 39,891 | 6,994,944 | 0 | 06:56:19 | 75 |
| minimax-m3-1-flash | 9,101,285 | $0.22 | 383,871 | 45,926 | 8,671,488 | 0 | 06:10:14 | 66 |
| qwen-3-8-max-0902 | 9,772,663 | $3.47 | 353,978 | 70,973 | 9,347,712 | 0 | 06:56:20 | 68 |
| deepseek-v4-1-flash-1214 | 11,580,219 | Unavailable | 153,151 | 54,652 | 11,372,416 | 0 | 06:32:33 | 94 |
| gpt-6-luna (failed attempts, no edition) | 389,962 | $0.01 (both attempts) | 51,560 | 1,303 | 337,099 | 0 | — | 11 |

Each of the 29 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 29 of the 30 scheduled cohort models produced final editions this date; gpt-6-luna failed after two attempts with no HTML (its available per-attempt usage is shown separately above and excluded from final-edition totals); gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| kimi-k3-1-pro | $1.86 | 41/41 |
| gemini-4-carbon | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| deepseek-v4-pro | $1.12 | 53/53 |
| fable-5-2 | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| inkling-2-small | $0.14 | 75/75 |
| minimax-m4 | $0.54 | 53/53 |
| opus-5-6 | No per-token charge | Not applicable |
| qwen-4-max | $1.32 | 50/50 |
| sonnet-5-6 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| ergo-1-0 | $0.66 | 32/32 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| glm-5-3 | $0.59 | 50/50 |
| deepseek-v4-1-flash-1214 | $0.06 | 94/94 |
| haiku-5-5 | No per-token charge | Not applicable |
| hy-4-1-flash | $0.02 | 52/52 |
| minimax-m3-1-flash | $0.22 | 66/66 |
| qwen-3-8-max-0902 | $3.47 | 68/68 |
| glm-5-4 | $0.92 | 31/31 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| beam-1-0 | $0.13 | 45/45 |

All 30 cohort rows are terminal (29 ok with final HTML; gpt-6-luna failed terminal). The 29 collected final runs bind one-to-one to those editions (deepseek-v4-pro and beam-1-0 bound by session ID; their collector rows carry no slug label this date). gpt-6-luna contributes two failed-attempt rows bound by session ID. No unbound collector rows exist this date; every row binds to a coordinator attempt.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,235,839 |
| Output | 1,158,481 |
| Cache Read | 136,673,476 |
| Cache Write | 1,990,994 |
| Calls with available telemetry | 1201 |
| API estimate subtotal (28 priced final editions of 29; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $54.89 |
| gpt-6-luna failed attempts estimate (no edition; separate basis, not added to the final-edition subtotal) | $0.01 |
| Recorded OpenRouter charges | $11.03 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5, opus-5-6, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 29 final editions of the 2026-12-27 cohort (partial batch, 29 of 30; gpt-6-luna failed with no edition; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 28 of 29 final editions and is labeled partial. Per-call token sums differ from the cron run usage aggregates for Gemini 4 Carbon and Reflection Beam 1.0 this date (collector diagnostics); the per-call basis is used for their estimates and both bases are kept separate, not mixed. No other per-call vs cron-aggregate token differences were flagged this date.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.47) is conservative and the recorded OpenRouter charge is $3.47. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.66 Global to $0.72 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.66 is shown on its own basis. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave $0.26 input / $1 output / $0.04 cache read; DigitalOcean $0.40 / $1.20 / $0.04 per million tokens; the Together tier was retired in the 2026-12-27 verification). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.14), not observed billing; the recorded OpenRouter charge is $0.13 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.35) is displayed; the recorded OpenRouter charge is $0.14. Cache-write is unpublished, not zero.
Gemini 4 Carbon is priced from the verified 2026-12-27 card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($3.86) is a single-tier value this date and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard $1.50 / $7.50 / $0.075; tier not determinable, upper estimate $2.04 displayed). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 1957bc72395631aa...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.02 is shown on its own basis. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.08 appears against a recorded OpenRouter charge of $0.92 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.17 against a recorded OpenRouter charge of $0.59.
DeepSeek V4 Pro resolved through its verified card identity this date to an estimate of $0.26 against a recorded OpenRouter charge of $1.12; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate shown against its recorded charge.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 0 day(s), earlier-date fallback not used). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T080956559118Z/api-pricing.json, as of 2026-12-27); pricing verification passed (30 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 29 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last. gpt-6-luna's two failed attempts are shown on a separate row and separate cost basis; three pre-dispatch error rows with no session are excluded as unbound.
The 29 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-27T07:33:15-05:00. Pricing source: pricing/2026-12-27T080956559118Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 30, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (28 of 29 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $54.89. Recorded OpenRouter charges for the final editions: $11.03. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-27T06:49:26-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-27T06:32:33-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-27T05:58:28-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-27T05:58:28-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-27T07:06:00-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-27T07:18:42-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-27T06:56:19-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-27T06:56:20-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-27T07:17:37-05:00): per-call sum differs from cron run usage
- Reflection Beam 1.0 (2026-12-27T07:17:37-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T080956559118Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- kimi-k3-1-pro: [kimi-k3.1-pro]()
- gemini-4-carbon: [gemini-4-carbon]()
- fable-5-1: [claude-fable-5-1]()
- gemini-helium: [gemini-helium]()
- deepseek-v4-pro: [deepseek-v4-pro]()
- fable-5-2: [claude-fable-5-2]()
- grok-4-7: [grok-4.7]()
- inkling-2-small: [inkling-2-small]()
- minimax-m4: [minimax-m4]()
- opus-5-6: [claude-opus-5-6]()
- qwen-4-max: [qwen4-max]()
- sonnet-5-6: [claude-sonnet-5-6]()
- opus-5-5: [claude-opus-5-5]()
- ergo-1-0: [ergo-1-0]()
- gemini-4-hydrogen: [gemini-4-hydrogen]()
- gemini-4-neon: [gemini-4-neon]()
- sonnet-5-5: [claude-sonnet-5-5]()
- glm-5-3: [glm-5.3]()
- deepseek-v4-1-flash-1214: [unmatched]()
- haiku-5-5: [claude-haiku-5-5]()
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash]()
- qwen-3-8-max-0902: [qwen3.8-max-0902]()
- glm-5-4: [glm-5-4]()
- gpt-6-1-sol: [gpt-6.1-sol]()
- gpt-6-astra: [gpt-6-astra]()
- gpt-6-3-astra: [gpt-6.3-astra]()
- gpt-6-1-terra: [gpt-6.1-terra]()
- beam-1-0: [beam-1-0]()

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-27/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-27.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

