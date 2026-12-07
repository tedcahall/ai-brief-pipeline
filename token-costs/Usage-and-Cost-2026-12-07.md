# Token Usage and Cost - 2026-12-07

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 762,501 | $1.62 | 145,301 | 5,232 | 611,968 | 0 | 07:07:31 | 17 |
| gpt-6-astra | 1,563,770 | $2.85 | 100,004 | 7,894 | 1,455,872 | 0 | 07:48:07 | 21 |
| gemini-4-hydrogen | 2,056,823 | $0.67 | 178,371 | 34,575 | 1,843,877 | 0 | 07:12:57 | 21 |
| gpt-6-1-terra | 2,670,809 | $0.32 | 146,066 | 10,183 | 2,514,560 | 0 | 05:41:49 | 34 |
| gemini-4-neon | 2,911,634 | $1.68 | 219,172 | 41,833 | 2,650,629 | 0 | 07:19:54 | 26 |
| gpt-6-1-sol | 3,255,443 | $0.78 | 158,632 | 15,723 | 3,081,088 | 0 | 05:34:23 | 28 |
| glm-5-4 | 3,850,265 | $1.27 (handoff-card estimate) | 141,021 | 26,492 | 3,682,752 | 0 | 07:29:52 | 41 |
| gpt-6-2-sol | 3,921,215 | $1.27 | 365,717 | 18,730 | 3,536,768 | 0 | 07:11:15 | 41 |
| haiku-5-5 | 4,363,430 | $0.38 | 72 | 48,919 | 4,140,459 | 173,980 | 07:07:33 | 36 |
| deepseek-v4-1-flash-1017 | 4,788,215 | $0.05 | 134,446 | 29,257 | 4,624,512 | 0 | 06:55:56 | 53 |
| fable-5-2 | 4,868,026 | $6.45 | 62 | 43,536 | 4,587,710 | 236,718 | 05:50:09 | 31 |
| deepseek-v4-pro | 5,010,356 | $0.25 | 130,514 | 28,130 | 4,851,712 | 0 | 06:05:17 | 65 |
| kimi-k3-1-pro | 5,087,192 | $1.69 | 210,756 | 29,908 | 4,846,528 | 0 | 06:13:47 | 38 |
| glm-5-3 | 5,996,379 | $1.98 | 258,912 | 31,075 | 5,706,392 | 0 | 06:25:55 | 60 |
| opus-5-5 | 6,678,018 | $3.52 | 92 | 38,920 | 6,457,397 | 181,609 | 05:58:18 | 46 |
| grok-4-7 | 6,724,151 | $5.42 | 293,935 | 94,728 | 6,335,488 | 0 | 06:41:08 | 47 |
| gemini-4-argon | 6,983,792 | $3.61 | 345,803 | 45,527 | 6,592,462 | 0 | 06:09:26 | 45 |
| minimax-m4 | 7,462,587 | $0.58 | 119,231 | 38,668 | 7,304,688 | 0 | 07:52:06 | 76 |
| ergo-1-0 | 7,806,790 | $0.87 | 168 | 74,470 | 7,454,873 | 277,279 | 07:40:38 | 42 |
| sonnet-5-5 | 7,995,289 | $2.06 | 102 | 37,937 | 7,731,192 | 226,058 | 07:01:08 | 51 |
| gpt-6-luna | 8,954,300 | $0.15 | 307,900 | 57,600 | 8,588,800 | 0 | 05:47:17 | 82 |
| gemini-4-carbon | 9,160,191 | $4.73 | 375,526 | 74,275 | 8,710,390 | 0 | 06:31:12 | 40 |
| fable-5-1 | 9,357,026 | $11.92 | 1,058 | 63,722 | 8,967,935 | 324,311 | 05:31:38 | 34 |
| qwen-4-max | 9,458,838 | $1.28 | 247,689 | 63,757 | 9,147,392 | 0 | 06:52:36 | 59 |
| qwen-3-8-max-0902 | 13,699,122 | $4.41 | 311,754 | 76,008 | 13,311,360 | 0 | 07:17:07 | 76 |
| minimax-m3-1-flash | 20,674,821 | $0.47 | 552,794 | 150,187 | 19,971,840 | 0 | 06:25:03 | 102 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date; one earlier dispatched attempt for gpt-6-astra failed with no HTML produced (coordinator-recorded failed attempt, session 7eda1379) and is recorded separately, never as a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| grok-4-7 | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-4 | $1.27 | 41/41 |
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| qwen-4-max | $1.28 | 59/59 |
| glm-5-3 | $2.31 | 60/60 |
| opus-5-5 | No per-token charge | Not applicable |
| ergo-1-0 | $0.79 | 42/42 |
| minimax-m3-1-flash | $0.47 | 102/102 |
| minimax-m4 | $0.58 | 75/76 |
| gpt-6-2-sol | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $4.41 | 76/76 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $1.69 | 38/38 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 53/53 |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.09 | 65/65 |
| gpt-6-2-astra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,745,098 |
| Output | 1,187,286 |
| Cache Read | 158,708,644 |
| Cache Write | 1,419,955 |
| Calls with available telemetry | 1212 |
| API estimate subtotal (available telemetry) | $60.28 |
| Recorded OpenRouter charges | $13.94 |
| Models with collector-unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-07 cohort (full batch: 26 of 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 and Qwen4 Max use the higher tier estimate for displayed cost (deployment tier not determinable from usage this date); conservative estimates, not claims about deployment region. Amazon Ergo 1.0 likewise displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-05T081431842141Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4: the collector reports no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4, so this finalizer computed the estimate directly from the Ted-approved pinned handoff card (pricing/2026-12-02T114658368042Z, key glm-5-4: $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, and this run recorded zero cache-write tokens): 141,021 x 1.40 + 26,492 x 4.40 + 3,682,752 x 0.26 per million tokens = $1.2715, matching the recorded OpenRouter charge exactly. The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache writes priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. This run recorded 277,279 cache-write tokens. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.7938 Global to $0.8732 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.7938 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05); pricing verification passed (21 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-07T08:10:28-05:00. Pricing source: pricing/2026-12-05T081431842141Z/api-pricing.json, as of 2026-12-05; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 21, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates plus the disclosed GLM-5.4 handoff-card estimate): $60.28; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon, Qwen 3.8 Max and Qwen4 Max regional/tier estimates) are already included at their upper bound where the collector reports a range, except Ergo whose displayed value is the upper bound. Recorded OpenRouter charges for the final editions: $13.94. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-07T07:40:38-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-07T07:29:52-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- GPT-6 Luna (2026-12-07T05:47:17-05:00): per-call sum differs from cron run usage
- Gemini 4 Argon (2026-12-07T06:09:26-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-07T06:31:12-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-07T07:17:07-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-07T06:52:36-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-05T081431842141Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [None](None)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-07/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-07.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

