# Token Usage and Cost - 2026-12-05

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 1,056,142 | $2.02 | 179,737 | 5,877 | 870,528 | 0 | 06:56:03 | 22 |
| gemini-4-hydrogen | 1,906,261 | $0.60 | 151,164 | 32,086 | 1,723,011 | 0 | 06:59:08 | 25 |
| gpt-6-astra | 1,930,528 | $3.29 | 110,497 | 7,423 | 1,812,608 | 0 | 05:31:35 | 24 |
| gpt-6-1-sol | 2,280,856 | $0.61 | 133,000 | 13,200 | 2,134,656 | 0 | 05:36:55 | 23 |
| glm-5-4 | 2,335,114 | $0.61 (handoff-card estimate) | 138,282 | 18,336 | 2,178,496 | 0 | 07:17:11 | 28 |
| gemini-4-neon | 2,673,373 | $1.68 | 222,107 | 43,601 | 2,407,665 | 0 | 07:08:42 | 25 |
| gpt-6-1-terra | 3,094,610 | $0.32 | 117,034 | 10,024 | 2,967,552 | 0 | 05:43:44 | 35 |
| deepseek-v4-pro | 4,022,056 | $0.33 | 239,658 | 43,774 | 3,738,624 | 0 | 06:02:03 | 50 |
| sonnet-5-5 | 4,174,887 | $1.44 | 68 | 30,386 | 3,958,701 | 185,732 | 06:46:57 | 34 |
| kimi-k3-1-pro | 4,226,446 | $1.38 | 143,665 | 27,681 | 4,055,100 | 0 | 06:14:28 | 41 |
| gpt-6-luna | 5,038,224 | $0.08 | 141,505 | 24,783 | 4,871,936 | 0 | 05:48:56 | 52 |
| grok-4-7 | 5,224,835 | $3.89 | 271,501 | 74,870 | 4,878,464 | 0 | 06:26:24 | 41 |
| ergo-1-0 | 5,724,614 | $0.73 | 148 | 70,294 | 5,420,909 | 233,263 | 07:21:47 | 37 |
| gemini-4-argon | 5,810,263 | $3.32 | 311,640 | 49,220 | 5,449,403 | 0 | 05:59:48 | 41 |
| gpt-6-2-sol | 5,921,495 | $1.64 | 458,302 | 17,433 | 5,445,760 | 0 | 07:00:08 | 54 |
| deepseek-v4-1-flash-1017 | 6,024,501 | $0.06 | 145,563 | 35,738 | 5,843,200 | 0 | 06:41:33 | 62 |
| opus-5-5 | 6,123,766 | $3.35 | 84 | 36,784 | 5,908,489 | 178,409 | 05:55:00 | 42 |
| fable-5-1 | 6,126,150 | $11.27 | 802 | 58,231 | 5,721,353 | 345,764 | 05:31:34 | 26 |
| haiku-5-5 | 6,466,853 | $0.54 | 100 | 69,359 | 6,202,476 | 194,918 | 06:52:05 | 50 |
| glm-5-3 | 6,837,781 | $2.10 | 145,837 | 37,480 | 6,654,464 | 0 | 06:15:42 | 61 |
| qwen-3-8-max-0902 | 7,039,705 | $2.49 | 204,934 | 64,851 | 6,769,920 | 0 | 07:03:12 | 61 |
| gemini-4-carbon | 7,737,239 | $4.96 | 546,679 | 67,305 | 7,123,255 | 0 | 06:22:09 | 34 |
| fable-5-2 | 7,826,738 | $7.86 | 84 | 46,287 | 7,498,592 | 281,775 | 05:46:30 | 42 |
| minimax-m3-1-flash | 8,697,961 | $0.17 | 195,946 | 29,311 | 8,472,704 | 0 | 06:22:09 | 56 |
| minimax-m4 | 9,756,603 | $0.70 | 152,765 | 32,686 | 9,571,152 | 0 | 07:32:56 | 81 |
| qwen-4-max | 11,167,948 | $1.51 | 276,963 | 81,129 | 10,809,856 | 0 | 06:39:19 | 64 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models succeeded this date on their first dispatched attempts; there are no failed, interrupted or unbound attempts, and every collected row is a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| opus-5-5 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| qwen-4-max | $1.51 | 64/64 |
| sonnet-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $0.84 | 27/28 |
| gemini-4-argon | Not recorded | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.49 | 61/61 |
| grok-4-7 | Not recorded | Not applicable |
| minimax-m4 | $0.70 | 81/81 |
| deepseek-v4-1-flash-1017 | $0.04 | 62/62 |
| glm-5-3 | $1.01 | 61/61 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $1.38 | 41/41 |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.20 | 50/50 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| ergo-1-0 | $0.67 | 37/37 |
| minimax-m3-1-flash | $0.17 | 56/56 |
| gpt-6-2-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,288,065 |
| Output | 1,028,149 |
| Cache Read | 132,488,874 |
| Cache Write | 1,419,861 |
| Calls with available telemetry | 1111 |
| API estimate subtotal (available telemetry) | $57.16 |
| Recorded OpenRouter charges | $9.01 |
| Models with collector-unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-05 cohort (full batch: 26 of 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 and Qwen4 Max use the higher tier estimate for displayed cost (deployment tier not determinable from usage this date); conservative estimates, not claims about deployment region. Amazon Ergo 1.0 likewise displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-05T081431842141Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4: the collector reports no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4, so this finalizer computed the estimate directly from the Ted-approved pinned handoff card (pricing/2026-12-02T114658368042Z, key glm-5-4: $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, and this run recorded zero cache-write tokens): 138,282 x 1.40 + 18,336 x 4.40 + 2,178,496 x 0.26 per million tokens = $0.8407, matching the recorded OpenRouter charge exactly (27 of 28 calls carry a recorded charge; the aggregate matches). The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache writes priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.6652 Global to $0.7318 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.6652 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05); pricing verification passed (21 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-05T07:44:59-05:00. Pricing source: pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 21, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates plus the disclosed GLM-5.4 handoff-card estimate): $57.16; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon, Qwen 3.8 Max and Qwen4 Max regional/tier estimates) are already included at their upper bound where the collector reports a range, except Ergo whose displayed value is the upper bound. Recorded OpenRouter charges for the final editions: $9.01. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-05T07:21:47-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-05T07:17:11-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- Gemini 4 Argon (2026-12-05T05:59:48-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-05T06:22:09-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-05T07:03:12-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-05T06:39:19-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-05T081431842141Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [None](None)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-05/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-05.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

