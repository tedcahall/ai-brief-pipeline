# Token Usage and Cost - 2026-12-01

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 799,589 | $1.66 | 148,617 | 5,340 | 645,632 | 0 | 06:55:19 | 17 |
| gpt-6-astra | 1,048,133 | $2.19 | 93,133 | 6,136 | 948,864 | 0 | 05:31:29 | 16 |
| gpt-6-1-terra | 1,625,375 | $0.20 | 85,226 | 8,117 | 1,532,032 | 0 | 05:42:31 | 25 |
| gemini-4-neon | 2,127,969 | $1.78 | 314,920 | 37,702 | 1,775,347 | 0 | 07:07:59 | 21 |
| gemini-4-hydrogen | 2,136,985 | $0.61 | 158,288 | 29,532 | 1,949,165 | 0 | 06:49:59 | 25 |
| sonnet-5-5 | 2,272,722 | $0.94 | 48 | 20,011 | 2,120,146 | 132,517 | 06:41:23 | 24 |
| glm-5-3 | 3,164,361 | $1.13 | 189,533 | 20,886 | 2,953,942 | 0 | 06:07:24 | 47 |
| gpt-6-1-sol | 3,199,137 | $0.74 | 145,922 | 14,239 | 3,038,976 | 0 | 05:35:40 | 28 |
| gpt-6-luna | 3,389,436 | $0.06 | 152,941 | 18,319 | 3,218,176 | 0 | 05:47:17 | 33 |
| fable-5-1 | 3,622,550 | $6.85 | 738 | 37,120 | 3,377,628 | 207,064 | 05:31:29 | 24 |
| gemini-4-argon | 3,927,080 | $2.85 (upper estimate) | 263,355 | 53,957 | 3,609,768 | 0 | 05:54:19 | 32 |
| gpt-6-2-sol | 3,978,652 | $1.49 | 489,628 | 16,256 | 3,472,768 | 0 | 06:59:26 | 46 |
| haiku-5-5 | 4,176,884 | $0.39 | 66 | 52,240 | 3,933,272 | 191,306 | 06:44:52 | 33 |
| opus-5-5 | 4,367,727 | $2.55 | 70 | 29,084 | 4,197,576 | 140,997 | 05:50:05 | 35 |
| deepseek-v4-pro | 4,786,727 | $0.26 | 124,079 | 37,752 | 4,624,896 | 0 | 05:55:25 | 56 |
| kimi-k3-1-pro | 4,910,246 | $1.56 | 184,863 | 25,274 | 4,700,109 | 0 | 06:07:54 | 39 |
| grok-4-7 | 5,009,278 | $3.25 | 211,429 | 77,209 | 4,720,640 | 0 | 06:21:05 | 45 |
| deepseek-v4-1-flash-1017 | 5,121,148 | $0.07 | 220,566 | 33,382 | 4,867,200 | 0 | 06:34:24 | 55 |
| qwen-3-8-max-0902 | 5,211,840 | $1.95 | 184,886 | 56,586 | 4,970,368 | 0 | 06:54:45 | 49 |
| fable-5-2 | 5,873,172 | $6.79 | 66 | 40,898 | 5,580,012 | 252,196 | 05:40:14 | 33 |
| qwen-4-max | 7,768,437 | $1.07 | 220,615 | 51,630 | 7,496,192 | 0 | 06:44:22 | 53 |
| minimax-m3-1-flash | 7,778,963 | $0.15 | 145,581 | 29,926 | 7,603,456 | 0 | 06:16:27 | 64 |
| gemini-4-carbon | 7,894,533 | $4.19 (upper estimate) | 334,195 | 67,841 | 7,492,497 | 0 | 06:13:07 | 40 |

Each of the 23 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 23 cohort models succeeded this date and every collected telemetry row binds to a final edition; there are no failed attempts to report.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| kimi-k3-1-pro | $1.56 | 39/39 |
| qwen-3-8-max-0902 | $1.95 | 49/49 |
| sonnet-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.07 | 53/53 |
| deepseek-v4-1-flash-1017 | $0.05 | 55/55 |
| glm-5-3 | $0.56 | 47/47 |
| haiku-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.76 | 56/56 |
| grok-4-7 | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.15 | 64/64 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,668,765 |
| Output | 769,437 |
| Cache Read | 88,828,662 |
| Cache Write | 924,080 |
| Calls with available telemetry | 840 |
| API estimate subtotal (available telemetry) | $35.66 |
| Recorded OpenRouter charges | $6.11 |
| Models with unavailable estimates | gemini-4-argon, gemini-4-carbon |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 23 final editions of the 2026-12-01 cohort (full batch: 23 of 23 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate for its displayed cost (its deployment tier is not determinable from usage this date). This is a conservative estimate, not a claim about deployment region. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-01T080238073594Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the same-day verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01); pricing verification passed (17 files checked) and the collector records pricing_fallback_used=False (latest fully verified card rather than a fresh same-day capture). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 23 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 23 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens.
Collector generated: 2026-12-01T07:28:23-05:00. Pricing source: pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 17, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates): $35.66; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon and Qwen regional estimates) bring the batch upper bound to $45.73. Recorded OpenRouter charges for the final editions: $6.11. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Gemini 4 Argon (2026-12-01T05:54:19-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-01T06:13:07-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-01T06:54:45-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-01T06:44:22-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-01T080238073594Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-01/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-01.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

