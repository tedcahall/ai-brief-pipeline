# Token Usage and Cost - 2026-12-20

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,342,900 | $1.49 | 79,620 | 8,818 | 1,254,462 | 0 | 07:00:34 | 25 |
| gemini-4-neon | 1,465,812 | $1.18 | 152,705 | 35,359 | 1,277,748 | 0 | 06:29:12 | 16 |
| gemini-helium | 2,900,389 | $1.47 | 181,913 | 45,581 | 2,672,895 | 0 | 07:05:35 | 26 |
| haiku-5-5 | 3,102,697 | $0.10 | 94 | 50,066 | 2,840,380 | 212,157 | 06:38:55 | 47 |
| gpt-6-astra | 3,108,777 | $5.55 | 199,092 | 13,251 | 2,896,434 | 0 | 05:30:40 | 25 |
| beam-1-0 | 3,169,464 | $0.22 | 79,241 | 19,887 | 3,070,336 | 0 | 07:12:34 | 54 |
| gpt-6-1-terra | 3,214,657 | $0.33 | 125,715 | 10,916 | 3,078,026 | 0 | 05:44:11 | 35 |
| gpt-6-1-sol | 3,365,743 | $0.80 | 165,354 | 15,297 | 3,185,092 | 0 | 05:36:57 | 28 |
| fable-5-1 | 3,396,365 | $8.68 | 546 | 44,124 | 3,066,444 | 285,251 | 05:30:40 | 18 |
| minimax-m3-1-flash | 3,465,753 | $0.09 | 150,650 | 28,255 | 3,286,848 | 0 | 06:04:54 | 27 |
| gemini-4-hydrogen | 3,523,414 | $0.84 | 183,923 | 41,898 | 3,297,593 | 0 | 06:44:31 | 34 |
| gpt-6-luna | 3,872,709 | $0.06 | 113,742 | 22,493 | 3,736,474 | 0 | 05:48:42 | 44 |
| glm-5-3 | 4,092,614 | $1.29 | 96,162 | 26,884 | 3,969,568 | 0 | 05:57:02 | 52 |
| fable-5-2 | 4,832,000 | $6.08 | 62 | 38,298 | 4,566,231 | 227,409 | 05:39:38 | 30 |
| gemini-4-carbon | 5,128,858 | $3.71 | 338,220 | 70,434 | 4,720,204 | 0 | 06:01:48 | 33 |
| kimi-k3-1-pro | 5,143,196 | $1.72 | 202,626 | 33,321 | 4,907,249 | 0 | 05:58:38 | 34 |
| opus-5-5 | 5,329,176 | $3.04 | 90 | 34,777 | 5,129,281 | 165,028 | 05:46:20 | 42 |
| sonnet-5-5 | 5,408,166 | $1.60 | 92 | 32,612 | 5,185,445 | 190,017 | 06:34:24 | 43 |
| glm-5-4 | 5,513,327 | $1.70 | 154,978 | 22,157 | 5,336,192 | 0 | 06:35:14 | 49 |
| qwen-4-max | 6,127,233 | $1.05 | 291,769 | 52,424 | 5,783,040 | 0 | 06:17:05 | 49 |
| deepseek-v4-pro | 6,149,340 | $0.31 | 188,038 | 27,734 | 5,933,568 | 0 | 05:52:28 | 64 |
| minimax-m4 | 6,213,626 | $0.54 | 125,653 | 43,497 | 6,044,476 | 0 | 07:03:46 | 59 |
| grok-4-7 | 6,938,296 | $4.08 | 190,845 | 59,579 | 6,687,872 | 0 | 06:08:20 | 54 |
| inkling-2-small | 7,033,448 | $0.33 | 329,125 | 32,963 | 6,671,360 | 0 | 06:50:41 | 72 |
| ergo-1-0 | 9,913,200 | $0.92 | 212 | 75,666 | 9,579,971 | 257,351 | 06:40:17 | 53 |
| qwen-3-8-max-0902 | 10,191,961 | $3.48 | 348,825 | 56,128 | 9,787,008 | 0 | 06:49:31 | 63 |
| deepseek-v4-1-flash-1214 | 10,632,715 | Unavailable | 344,666 | 64,561 | 10,223,488 | 0 | 06:21:32 | 72 |

Each of the 27 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 27 cohort models produced final editions this date and gemini-4-argon is retired / not scheduled from this date. No failed or skipped attempts exist this date.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| glm-5-3 | $0.96 | 52/52 |
| deepseek-v4-1-flash-1214 | $0.11 | 72/72 |
| fable-5-1 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| minimax-m4 | $0.54 | 59/59 |
| gemini-helium | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.09 | 27/27 |
| qwen-4-max | $1.05 | 49/49 |
| deepseek-v4-pro | $1.35 | 64/64 |
| kimi-k3-1-pro | $0.86 | 34/34 |
| ergo-1-0 | $0.92 | 53/53 |
| glm-5-4 | $1.70 | 49/49 |
| qwen-3-8-max-0902 | $3.48 | 63/63 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| inkling-2-small | $0.27 | 69/72 |
| beam-1-0 | $0.19 | 54/54 |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |

No failed, skipped or retried attempts exist this date: all 27 coordinator rows are terminal ok with final HTML editions, and the 27 collected runs bind one-to-one to those final editions.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,043,958 |
| Output | 1,006,980 |
| Cache Read | 128,187,685 |
| Cache Write | 1,337,213 |
| Calls with available telemetry | 1148 |
| API estimate subtotal (26 priced final editions of 27; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $50.67 |
| Recorded OpenRouter charges | $11.52 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 27 final editions of the 2026-12-20 cohort (full batch: 27 of 27; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.11 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 26 of 27 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.48) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 257,351 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.92 matches the US upper bound this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.22), not observed billing; the recorded OpenRouter charge is $0.19. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.33) is displayed; the recorded OpenRouter charge of $0.27 matches the Cloudflare lower bound ($0.27) this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.Gemini Helium (gemini-helium) resolves through the verified 2026-12-19 snapshot (canonical key gemini-helium; Google direct Standard $1.50 uncached input / $7.50 output including thinking / $0.075 implicit cache read per million tokens). The service tier is not determinable from usage (Standard / Batch / Flex / Priority bounds recorded), so the conservative upper estimate is displayed and the lower bound is retained in the audit. Explicit caching is unsupported; the empty cache-write map is not a zero price.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.70 exactly matches the recorded OpenRouter charge of $1.70 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.29 against a recorded OpenRouter charge of $0.96; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
The collector flags the recorded OpenRouter charge for inkling-2-small as incomplete this date (openrouter_runs_incomplete); the recorded value is shown as collected and is not treated as a complete billed amount. Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Coordinator pricing warnings this date: qwen-4-max and gemini-4-neon rate-card verification is older than 30 days. Rates are preserved as recorded from the collector-selected snapshot and the warnings are disclosed; pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-19T080445984369Z/api-pricing.json, as of 2026-12-19); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 27 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 27 collected final runs bind one-to-one to the coordinator-selected final editions; no failed or skipped attempt rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-20T07:18:07-05:00. Pricing source: pricing/2026-12-19T080445984369Z/api-pricing.json, as of 2026-12-19; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 of 27 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $50.67. Recorded OpenRouter charges for the final editions: $11.52. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-20T06:40:17-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-20T06:21:32-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-20T06:01:48-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-20T07:05:35-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Inkling 2 Small (2026-12-20T06:50:41-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-20T06:49:31-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-20T07:12:34-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-19T080445984369Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- deepseek-v4-1-flash-1214: [unmatched](None)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-20/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-20.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

