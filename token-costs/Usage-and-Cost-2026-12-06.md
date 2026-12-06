# Token Usage and Cost - 2026-12-06

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 1,040,748 | $1.95 | 174,334 | 5,358 | 861,056 | 0 | 07:04:30 | 21 |
| gpt-6-astra | 1,281,425 | $2.48 | 96,703 | 6,738 | 1,177,984 | 0 | 05:31:34 | 18 |
| kimi-k3-1-pro | 2,193,514 | $0.86 | 113,934 | 22,152 | 2,057,428 | 0 | 06:17:05 | 28 |
| gemini-4-hydrogen | 2,208,435 | $0.67 | 165,527 | 35,735 | 2,007,173 | 0 | 07:27:00 | 26 |
| gemini-4-neon | 2,293,450 | $1.74 | 234,429 | 49,027 | 2,009,994 | 0 | 07:23:21 | 20 |
| gpt-6-1-sol | 2,309,527 | $0.62 | 132,427 | 14,284 | 2,162,816 | 0 | 05:35:47 | 23 |
| gpt-6-1-terra | 2,603,194 | $0.30 | 132,535 | 9,731 | 2,460,928 | 0 | 05:42:05 | 35 |
| gpt-6-2-sol | 3,698,348 | $1.19 | 352,325 | 15,719 | 3,330,304 | 0 | 07:15:50 | 40 |
| glm-5-4 | 3,780,805 | $0.61 (handoff-card estimate) | 150,802 | 20,403 | 3,609,600 | 0 | 07:32:17 | 37 |
| sonnet-5-5 | 4,586,075 | $1.50 | 74 | 33,926 | 4,371,251 | 180,824 | 07:10:47 | 37 |
| gemini-4-argon | 4,914,274 | $2.95 | 279,896 | 45,762 | 4,588,616 | 0 | 06:04:18 | 45 |
| deepseek-v4-pro | 4,916,235 | $0.32 | 181,339 | 48,304 | 4,686,592 | 0 | 05:59:30 | 58 |
| glm-5-3 | 5,234,384 | $1.62 | 133,761 | 26,435 | 5,074,188 | 0 | 06:21:50 | 62 |
| qwen-3-8-max-0902 | 5,640,308 | $2.13 | 197,852 | 65,048 | 5,377,408 | 0 | 07:31:46 | 49 |
| grok-4-7 | 5,942,349 | $4.21 | 340,111 | 73,790 | 5,528,448 | 0 | 06:53:59 | 45 |
| minimax-m4 | 6,032,144 | $0.49 | 117,934 | 32,678 | 5,881,532 | 0 | 08:01:23 | 64 |
| fable-5-2 | 6,412,270 | $7.09 | 74 | 42,051 | 6,108,576 | 261,569 | 05:45:21 | 37 |
| fable-5-1 | 6,462,889 | $9.87 | 962 | 49,128 | 6,119,205 | 293,594 | 05:31:34 | 31 |
| haiku-5-5 | 6,696,327 | $0.58 | 90 | 62,838 | 6,398,716 | 234,683 | 07:20:33 | 45 |
| deepseek-v4-1-flash-1017 | 6,861,647 | $0.06 | 127,787 | 34,980 | 6,698,880 | 0 | 07:43:53 | 60 |
| ergo-1-0 | 7,140,978 | $0.81 | 156 | 66,567 | 6,807,616 | 266,639 | 07:37:01 | 39 |
| gpt-6-luna | 7,483,780 | $0.12 | 212,096 | 46,852 | 7,224,832 | 0 | 05:47:21 | 54 |
| opus-5-5 | 8,131,676 | $3.76 | 114 | 35,942 | 7,913,273 | 182,347 | 05:52:43 | 57 |
| gemini-4-carbon | 8,531,007 | $3.78 | 327,820 | 41,903 | 8,161,284 | 0 | 06:29:24 | 48 |
| qwen-4-max | 10,209,664 | $1.64 | 311,340 | 117,844 | 9,780,480 | 0 | 06:43:37 | 54 |
| minimax-m3-1-flash | 37,131,282 | $0.77 | 585,734 | 221,452 | 36,324,096 | 0 | 06:21:49 | 156 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date; one earlier dispatched attempt for deepseek-v4-1-flash-1017 failed before completion and is recorded separately, never as a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| kimi-k3-1-pro | $1.08 | 28/28 |
| gemini-4-neon | Not recorded | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| qwen-4-max | $1.64 | 54/54 |
| fable-5-1 | No per-token charge | Not applicable |
| ergo-1-0 | $0.74 | 39/39 |
| gpt-6-2-sol | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 60/60 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.77 | 156/156 |
| opus-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $1.24 | 37/37 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| minimax-m4 | $0.49 | 63/64 |
| fable-5-2 | No per-token charge | Not applicable |
| glm-5-3 | $0.82 | 62/62 |
| haiku-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.13 | 49/49 |
| deepseek-v4-pro | $0.17 | 54/58 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,370,156 |
| Output | 1,224,647 |
| Cache Read | 156,722,276 |
| Cache Write | 1,419,656 |
| Calls with available telemetry | 1189 |
| API estimate subtotal (available telemetry) | $52.76 |
| Recorded OpenRouter charges | $9.12 |
| Models with collector-unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-06 cohort (full batch: 26 of 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 and Qwen4 Max use the higher tier estimate for displayed cost (deployment tier not determinable from usage this date); conservative estimates, not claims about deployment region. Amazon Ergo 1.0 likewise displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-05T081431842141Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4: the collector reports no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4, so this finalizer computed the estimate directly from the Ted-approved pinned handoff card (pricing/2026-12-02T114658368042Z, key glm-5-4: $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, and this run recorded zero cache-write tokens): 150,802 x 1.40 + 20,403 x 4.40 + 3,609,600 x 0.26 per million tokens = $1.2394, matching the recorded OpenRouter charge exactly (27 of 28 calls carry a recorded charge; the aggregate matches). The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache writes priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. This run recorded 266,639 cache-write tokens. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.7374 Global to $0.8111 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.7374 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05); pricing verification passed (21 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-06T08:14:46-05:00. Pricing source: pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 21, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates plus the disclosed GLM-5.4 handoff-card estimate): $52.76; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon, Qwen 3.8 Max and Qwen4 Max regional/tier estimates) are already included at their upper bound where the collector reports a range, except Ergo whose displayed value is the upper bound. Recorded OpenRouter charges for the final editions: $9.12. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-06T07:37:01-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-06T07:32:17-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- Gemini 4 Argon (2026-12-06T06:04:18-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-06T06:29:24-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-06T07:31:46-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-06T06:43:37-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-05T081431842141Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- glm-5-4: [None](None)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-06/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-06.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

