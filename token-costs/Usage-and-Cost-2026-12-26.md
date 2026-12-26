# Token Usage and Cost - 2026-12-26

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,097,078 | $1.25 | 72,667 | 6,494 | 1,017,917 | 0 | 06:46:47 | 21 |
| gpt-6-astra | 1,280,179 | $2.63 | 112,507 | 6,872 | 1,160,800 | 0 | 05:30:25 | 16 |
| gemini-4-neon | 1,620,903 | $1.28 | 134,643 | 43,941 | 1,442,319 | 0 | 07:21:56 | 19 |
| beam-1-0 | 2,511,308 | $0.17 | 59,828 | 13,016 | 2,438,464 | 0 | 07:07:45 | 59 |
| gpt-6-1-terra | 2,533,527 | $0.32 | 147,037 | 10,520 | 2,375,970 | 0 | 05:42:36 | 25 |
| haiku-5-5 | 2,613,353 | $0.09 | 80 | 51,142 | 2,380,952 | 181,179 | 06:42:11 | 40 |
| gpt-6-1-sol | 2,834,841 | $0.79 | 179,795 | 16,615 | 2,638,431 | 0 | 05:34:37 | 24 |
| glm-5-3 | 3,219,550 | $1.04 | 98,477 | 22,137 | 3,098,936 | 0 | 05:49:54 | 47 |
| fable-5-2 | 3,602,299 | $5.53 | 56 | 36,317 | 3,353,053 | 212,873 | 05:41:52 | 26 |
| sonnet-5-6 | 3,821,227 | $1.50 | 54 | 27,824 | 3,576,618 | 216,731 | 07:17:04 | 26 |
| fable-5-1 | 3,928,759 | $8.84 | 770 | 53,524 | 3,611,767 | 262,698 | 05:30:25 | 25 |
| glm-5-4 | 4,167,506 | $1.32 | 117,616 | 24,290 | 4,025,600 | 0 | 06:31:13 | 43 |
| gemini-helium | 4,507,681 | $2.46 | 345,694 | 72,389 | 4,089,598 | 0 | 06:50:50 | 35 |
| deepseek-v4-pro | 4,749,386 | $0.29 | 207,505 | 28,601 | 4,513,280 | 0 | 05:56:33 | 64 |
| kimi-k3-1-pro | 5,000,132 | $1.75 | 207,913 | 38,566 | 4,753,653 | 0 | 06:07:48 | 34 |
| opus-5-5 | 5,092,589 | $2.77 | 90 | 30,794 | 4,914,901 | 146,804 | 05:49:17 | 42 |
| opus-5-6 | 5,259,364 | $4.07 | 54 | 34,445 | 4,924,834 | 300,031 | 07:10:15 | 25 |
| sonnet-5-5 | 5,477,384 | $1.65 | 94 | 35,094 | 5,249,170 | 193,026 | 06:37:00 | 44 |
| minimax-m3-1-flash | 6,265,050 | $0.13 | 147,009 | 26,137 | 6,091,904 | 0 | 06:13:36 | 51 |
| minimax-m4 | 6,288,426 | $0.55 | 163,168 | 38,730 | 6,086,528 | 0 | 06:59:26 | 62 |
| deepseek-v4-1-flash-1214 | 6,480,348 | Unavailable | 111,744 | 48,220 | 6,320,384 | 0 | 06:31:13 | 62 |
| inkling-2-small | 6,755,900 | $0.29 | 164,607 | 39,229 | 6,552,064 | 0 | 06:43:15 | 68 |
| qwen-3-8-max-0902 | 7,261,907 | $2.68 | 313,636 | 54,703 | 6,893,568 | 0 | 06:47:52 | 50 |
| ergo-1-0 | 7,420,082 | $0.81 | 156 | 67,790 | 7,096,854 | 255,282 | 06:36:28 | 39 |
| gemini-4-carbon | 7,422,861 | $5.04 | 498,543 | 84,048 | 6,840,270 | 0 | 05:55:58 | 48 |
| gemini-4-hydrogen | 7,553,645 | $1.62 | 312,676 | 81,988 | 7,158,981 | 0 | 06:58:03 | 41 |
| grok-4-7 | 8,032,548 | $5.05 | 205,890 | 71,138 | 7,755,520 | 0 | 07:29:07 | 63 |
| hy-4-1-flash | 8,333,431 | $0.03 (card-resolved) | 272,958 | 31,865 | 8,028,608 | 0 | 07:06:28 | 75 |
| qwen-4-max | 10,050,950 | $1.46 | 275,988 | 87,410 | 9,687,552 | 0 | 07:18:10 | 59 |
| gpt-6-luna (failed attempts, no edition) | 313,737 | $0.01 (both attempts) | 51,055 | 946 | 261,736 | 0 | — | 9 |

Each of the 29 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 29 of the 30 scheduled cohort models produced final editions this date; gpt-6-luna failed after two attempts with no HTML (its available per-attempt usage is shown separately above and excluded from final-edition totals); gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| gemini-helium | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-3 | $0.26 | 47/47 |
| kimi-k3-1-pro | $1.10 | 34/34 |
| qwen-4-max | $1.46 | 59/59 |
| gemini-4-neon | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| hy-4-1-flash | $0.03 | 75/75 |
| sonnet-5-6 | No per-token charge | Not applicable |
| glm-5-4 | $1.12 | 43/43 |
| fable-5-1 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.68 | 50/50 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.04 | 62/62 |
| ergo-1-0 | $0.81 | 39/39 |
| deepseek-v4-pro | $0.64 | 64/64 |
| opus-5-6 | No per-token charge | Not applicable |
| inkling-2-small | $0.29 | 68/68 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| minimax-m4 | $0.55 | 61/62 |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.13 | 51/51 |
| beam-1-0 | $0.13 | 59/59 |

All 30 cohort rows are terminal (29 ok with final HTML; gpt-6-luna failed terminal). The 29 collected final runs bind one-to-one to those editions (deepseek-v4-pro and haiku-5-5 bound by session ID; their collector rows carry no slug label). gpt-6-luna contributes two failed-attempt rows bound by session ID. Three collector rows with status error, no session and no usage (failed before start, pre-dispatch scheduler errors) are not coordinator attempts this date and are excluded as unbound; no tokens or costs are attributed to them.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,151,255 |
| Output | 1,183,839 |
| Cache Read | 138,078,496 |
| Cache Write | 1,768,624 |
| Calls with available telemetry | 1233 |
| API estimate subtotal (28 priced final editions of 29; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $55.41 |
| gpt-6-luna failed attempts estimate (no edition; separate basis, not added to the final-edition subtotal) | $0.01 |
| Recorded OpenRouter charges | $9.22 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5, opus-5-6, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 29 final editions of the 2026-12-26 cohort (partial batch, 29 of 30; gpt-6-luna failed with no edition; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.04 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 28 of 29 final editions and is labeled partial. Amazon Ergo 1.0 per-call token sums differ from the cron run usage aggregate this date (collector diagnostic); the per-call basis is used for its estimate and both bases are kept separate, not mixed. No other per-call vs cron-aggregate token differences were flagged this date.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.68) is conservative and the recorded OpenRouter charge is $2.68. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.74 Global to $0.81 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.81 is shown on its own basis. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.17), not observed billing; the recorded OpenRouter charge is $0.13. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.29) is displayed; the recorded OpenRouter charge is $0.29. Cache-write is unpublished, not zero.
Gemini 4 Carbon is priced from the verified 2026-12-25 card (canonical key gemini-4-carbon); the service tier is not determinable from usage (Standard bounds recorded), so the conservative upper estimate ($5.04) is displayed and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard $1.50 / $7.50 / $0.075; tier not determinable, upper estimate $2.46 displayed). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-25 card (SHA-256 3df9bb6d298ab52a...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.03) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.03 is shown on its own basis. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.32 appears against a recorded OpenRouter charge of $1.12 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.04 against a recorded OpenRouter charge of $0.26.
DeepSeek V4 Pro resolved through its verified card identity this date to an estimate of $0.29 against a recorded OpenRouter charge of $0.64; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate shown against its recorded charge.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-25 card with earlier-date fallback enabled (1 day(s) old at report date); no 2026-12-26 snapshot exists. The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier. Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-25T080940233119Z/api-pricing.json, as of 2026-12-25); pricing verification passed (30 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 29 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last. gpt-6-luna's two failed attempts are shown on a separate row and separate cost basis; three pre-dispatch error rows with no session are excluded as unbound.
The 29 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-26T07:46:35-05:00. Pricing source: pricing/2026-12-25T080940233119Z/api-pricing.json, as of 2026-12-25; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 30, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (28 of 29 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $55.41. Recorded OpenRouter charges for the final editions: $9.22. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-26T06:36:28-05:00): per-call sum differs from cron run usage
- Amazon Ergo 1.0 (2026-12-26T06:36:28-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-26T06:31:13-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-26T05:55:58-05:00): tier not determinable from usage (Standard)
- Gemini 4 Neon (2026-12-26T06:20:05-05:00): run has no session (failed before start)
- Gemini Helium (2026-12-26T06:50:50-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Grok-4.7 (2026-12-26T06:20:38-05:00): run has no session (failed before start)
- Hy4.1 Flash (2026-12-26T07:06:28-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-26T06:43:15-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-26T06:47:52-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-26T06:18:59-05:00): run has no session (failed before start)
- Reflection Beam 1.0 (2026-12-26T07:07:45-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-25T080940233119Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-helium: [gemini-helium]()
- gemini-4-hydrogen: [gemini-4-hydrogen]()
- fable-5-2: [claude-fable-5-2]()
- gemini-4-carbon: [gemini-4-carbon]()
- glm-5-3: [glm-5.3]()
- kimi-k3-1-pro: [kimi-k3.1-pro]()
- qwen-4-max: [qwen4-max]()
- gemini-4-neon: [gemini-4-neon]()
- grok-4-7: [grok-4.7]()
- opus-5-5: [claude-opus-5-5]()
- sonnet-5-5: [claude-sonnet-5-5]()
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- sonnet-5-6: [claude-sonnet-5-6]()
- glm-5-4: [glm-5-4]()
- fable-5-1: [claude-fable-5-1]()
- gpt-6-1-sol: [gpt-6.1-sol]()
- qwen-3-8-max-0902: [qwen3.8-max-0902]()
- gpt-6-1-terra: [gpt-6.1-terra]()
- deepseek-v4-1-flash-1214: [unmatched]()
- ergo-1-0: [ergo-1-0]()
- deepseek-v4-pro: [deepseek-v4-pro]()
- opus-5-6: [claude-opus-5-6]()
- inkling-2-small: [inkling-2-small]()
- gpt-6-3-astra: [gpt-6.3-astra]()
- minimax-m4: [minimax-m4]()
- haiku-5-5: [claude-haiku-5-5]()
- gpt-6-astra: [gpt-6-astra]()
- minimax-m3-1-flash: [MiniMax-M3.1-Flash]()
- beam-1-0: [beam-1-0]()

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-26/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-26.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

