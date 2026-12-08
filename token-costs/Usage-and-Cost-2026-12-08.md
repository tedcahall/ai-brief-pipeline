# Token Usage and Cost - 2026-12-08

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 578,877 | $1.34 | 120,950 | 4,679 | 453,248 | 0 | 06:44:33 | 14 |
| gpt-6-astra | 1,451,093 | $2.84 | 112,314 | 7,707 | 1,331,072 | 0 | 05:31:36 | 19 |
| gemini-4-hydrogen | 1,771,736 | $0.59 | 154,918 | 31,187 | 1,585,631 | 0 | 06:34:37 | 21 |
| gpt-6-1-terra | 1,956,207 | $0.24 | 107,041 | 8,526 | 1,840,640 | 0 | 05:43:12 | 29 |
| gemini-4-neon | 1,957,053 | $2.12 | 446,306 | 37,344 | 1,473,403 | 0 | 06:54:52 | 21 |
| gpt-6-1-sol | 2,502,777 | $0.64 | 136,837 | 13,428 | 2,352,512 | 0 | 05:36:23 | 24 |
| glm-5-4 | 2,517,094 | $1.27 (handoff-card estimate) | 140,374 | 15,824 | 2,360,896 | 0 | 07:09:27 | 27 |
| sonnet-5-5 | 2,689,892 | $1.03 | 52 | 18,732 | 2,522,442 | 148,666 | 06:25:07 | 26 |
| deepseek-v4-1-flash-1017 | 2,745,214 | $0.03 | 85,789 | 21,217 | 2,638,208 | 0 | 06:21:33 | 39 |
| gpt-6-2-sol | 3,755,550 | $1.28 | 394,025 | 15,733 | 3,345,792 | 0 | 06:47:29 | 40 |
| minimax-m3-1-flash | 3,844,882 | $0.09 | 131,689 | 19,241 | 3,693,952 | 0 | 06:09:01 | 38 |
| gemini-4-argon | 4,328,090 | $2.82 | 281,362 | 44,484 | 4,002,244 | 0 | 05:51:08 | 36 |
| gpt-6-luna | 4,405,144 | $0.08 | 201,241 | 28,927 | 4,174,976 | 0 | 07:17:22 | 38 |
| kimi-k3-1-pro | 4,410,998 | $1.37 | 149,799 | 22,095 | 4,239,104 | 0 | 06:03:15 | 40 |
| deepseek-v4-pro | 4,499,299 | $0.23 | 124,099 | 26,016 | 4,349,184 | 0 | 05:56:28 | 57 |
| fable-5-2 | 4,680,951 | $5.62 | 64 | 33,725 | 4,435,467 | 211,695 | 05:44:17 | 32 |
| haiku-5-5 | 4,978,061 | $0.40 | 84 | 53,530 | 4,742,420 | 182,027 | 06:28:39 | 42 |
| opus-5-5 | 5,339,961 | $2.96 | 82 | 33,695 | 5,148,825 | 157,359 | 05:50:46 | 41 |
| grok-4-7 | 5,354,159 | $3.43 | 261,780 | 65,051 | 5,027,328 | 0 | 06:11:23 | 44 |
| qwen-3-8-max-0902 | 7,233,477 | $2.54 | 228,264 | 56,989 | 6,948,224 | 0 | 06:38:41 | 52 |
| glm-5-3 | 7,666,921 | $2.46 | 316,764 | 25,293 | 7,324,864 | 0 | 06:05:22 | 70 |
| minimax-m4 | 8,341,349 | $0.73 | 264,518 | 37,171 | 8,039,660 | 0 | 07:06:28 | 78 |
| qwen-4-max | 8,628,662 | $1.25 | 266,031 | 65,927 | 8,296,704 | 0 | 06:31:22 | 49 |
| fable-5-1 | 9,646,314 | $11.40 | 1,378 | 52,030 | 9,269,335 | 323,571 | 05:31:36 | 44 |
| gemini-4-carbon | 10,770,151 | $6.71 | 778,727 | 80,661 | 9,910,763 | 0 | 06:13:24 | 41 |
| ergo-1-0 | 11,962,955 | $1.12 | 208 | 83,363 | 11,542,255 | 337,129 | 07:15:18 | 52 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date; one earlier dispatched attempt for gpt-6-luna failed with no HTML produced (coordinator-recorded failed attempt, session f3b5a966) and is recorded separately, never as a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| fable-5-1 | No per-token charge | Not applicable |
| glm-5-4 | $0.88 | 27/27 |
| kimi-k3-1-pro | $1.89 | 40/40 |
| minimax-m4 | $0.73 | 78/78 |
| sonnet-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.25 | 49/49 |
| deepseek-v4-pro | $0.66 | 57/57 |
| fable-5-2 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.54 | 52/52 |
| gemini-4-argon | Not recorded | Not applicable |
| ergo-1-0 | $1.02 | 52/52 |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| glm-5-3 | $1.16 | 70/70 |
| deepseek-v4-1-flash-1017 | $0.03 | 39/39 |
| gpt-6-2-sol | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.09 | 38/38 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,704,696 |
| Output | 902,575 |
| Cache Read | 121,049,149 |
| Cache Write | 1,360,447 |
| Calls with available telemetry | 1014 |
| API estimate subtotal (available telemetry) | $54.19 |
| Recorded OpenRouter charges | $10.24 |
| Models with collector-unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-08 cohort (full batch: 26 of 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 and Qwen4 Max use the higher tier estimate for displayed cost (deployment tier not determinable from usage this date); conservative estimates, not claims about deployment region. Amazon Ergo 1.0 likewise displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-05T081431842141Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4: the collector reports no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4, so this finalizer computed the estimate directly from the Ted-approved pinned handoff card (pricing/2026-12-02T114658368042Z, key glm-5-4: $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, and this run recorded zero cache-write tokens): 140,374 x 1.40 + 15,824 x 4.40 + 2,360,896 x 0.26 per million tokens = $0.8800, matching the recorded OpenRouter charge of $0.88. The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache writes priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. This run recorded 337,129 cache-write tokens. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($1.018 Global to $1.1198 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.018 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05); pricing verification passed (21 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-08T07:31:35-05:00. Pricing source: pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 21, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates plus the disclosed GLM-5.4 handoff-card estimate): $54.19; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon, Qwen 3.8 Max and Qwen4 Max regional/tier estimates) are already included at their upper bound where the collector reports a range, except Ergo whose displayed value is the upper bound. Recorded OpenRouter charges for the final editions: $10.24. Pricing snapshot age at report date: 3 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-08T07:15:18-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-08T07:09:27-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- Gemini 4 Argon (2026-12-08T05:51:08-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-08T06:13:24-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-08T06:38:41-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-08T06:31:22-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-05T081431842141Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [None](None)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-08/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-08.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

