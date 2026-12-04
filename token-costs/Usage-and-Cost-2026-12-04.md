# Token Usage and Cost - 2026-12-04

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 922,617 | $1.86 | 167,186 | 5,479 | 749,952 | 0 | 06:48:33 | 21 |
| gemini-4-hydrogen | 1,344,807 | $0.53 | 143,446 | 29,797 | 1,171,564 | 0 | 06:49:36 | 17 |
| gpt-6-astra | 1,456,622 | $2.79 | 106,363 | 7,667 | 1,342,592 | 0 | 05:31:43 | 20 |
| glm-5-4 | 1,638,457 | $0.61 (handoff-card estimate) | 105,754 | 15,327 | 1,517,376 | 0 | 07:09:27 | 23 |
| gpt-6-luna | 2,110,526 | $0.04 | 109,471 | 17,951 | 1,983,104 | 0 | 05:50:14 | 31 |
| gpt-6-1-terra | 2,774,498 | $0.29 | 102,929 | 10,193 | 2,661,376 | 0 | 05:44:01 | 37 |
| gpt-6-1-sol | 2,829,772 | $0.69 | 133,648 | 15,292 | 2,680,832 | 0 | 05:36:30 | 27 |
| haiku-5-5 | 2,943,529 | $0.25 | 58 | 37,866 | 2,756,465 | 149,140 | 06:44:33 | 29 |
| gemini-4-neon | 3,052,171 | $1.75 | 218,274 | 45,356 | 2,788,541 | 0 | 07:00:30 | 27 |
| glm-5-3 | 3,504,282 | $1.15 | 118,019 | 24,698 | 3,361,565 | 0 | 06:09:47 | 48 |
| sonnet-5-5 | 3,553,387 | $1.18 | 64 | 22,090 | 3,374,952 | 156,281 | 06:40:29 | 32 |
| fable-5-1 | 3,721,860 | $7.29 | 802 | 42,913 | 3,464,691 | 213,454 | 05:31:44 | 26 |
| opus-5-5 | 3,801,535 | $2.37 | 64 | 28,546 | 3,638,706 | 134,219 | 05:49:33 | 32 |
| gpt-6-2-sol | 4,057,059 | $1.31 | 393,076 | 15,599 | 3,648,384 | 0 | 06:52:35 | 50 |
| qwen-3-8-max-0902 | 4,420,705 | $1.69 | 166,826 | 51,255 | 4,202,624 | 0 | 06:53:04 | 46 |
| deepseek-v4-pro | 4,464,933 | $0.24 | 120,262 | 32,095 | 4,312,576 | 0 | 05:54:45 | 57 |
| minimax-m3-1-flash | 4,500,701 | $0.10 | 130,205 | 23,104 | 4,347,392 | 0 | 06:16:29 | 40 |
| kimi-k3-1-pro | 4,576,841 | $1.82 | 328,572 | 32,445 | 4,215,824 | 0 | 06:03:52 | 38 |
| fable-5-2 | 4,813,294 | $5.51 | 66 | 33,915 | 4,576,684 | 202,629 | 05:43:25 | 33 |
| deepseek-v4-1-flash-1017 | 4,836,214 | $0.05 | 101,656 | 29,406 | 4,705,152 | 0 | 06:34:13 | 59 |
| gemini-4-argon | 5,298,331 | $2.69 | 248,152 | 34,724 | 5,015,455 | 0 | 05:57:44 | 40 |
| minimax-m4 | 5,899,107 | $0.49 | 115,214 | 34,621 | 5,749,272 | 0 | 07:16:01 | 62 |
| grok-4-7 | 6,833,832 | $5.53 | 242,571 | 78,877 | 6,512,384 | 0 | 06:19:24 | 51 |
| ergo-1-0 | 6,998,177 | $0.67 | 200 | 48,523 | 6,743,813 | 205,641 | 07:13:33 | 50 |
| qwen-4-max | 7,410,872 | $1.07 | 255,317 | 46,947 | 7,108,608 | 0 | 06:38:19 | 45 |
| gemini-4-carbon | 8,196,287 | $4.36 | 359,413 | 68,494 | 7,768,380 | 0 | 06:16:44 | 38 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models succeeded this date on their first dispatched attempts; there are no failed, interrupted or unbound attempts, and every collected row is a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| minimax-m4 | $0.49 | 62/62 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| ergo-1-0 | $0.61 | 50/50 |
| gpt-6-astra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.10 | 40/40 |
| fable-5-2 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $2.01 | 38/38 |
| deepseek-v4-1-flash-1017 | $0.03 | 59/59 |
| gpt-6-2-sol | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.07 | 45/45 |
| sonnet-5-5 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| glm-5-3 | $0.57 | 48/48 |
| glm-5-4 | $0.61 | 23/23 |
| grok-4-7 | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $1.69 | 46/46 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| deepseek-v4-pro | $0.68 | 57/57 |
| gpt-6-2-astra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,667,608 |
| Output | 833,180 |
| Cache Read | 100,398,264 |
| Cache Write | 1,061,364 |
| Calls with available telemetry | 979 |
| API estimate subtotal (available telemetry) | $46.32 |
| Recorded OpenRouter charges | $7.87 |
| Models with collector-unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-04 cohort (full batch: 26 of 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 and Qwen4 Max use the higher tier estimate for displayed cost (deployment tier not determinable from usage this date); conservative estimates, not claims about deployment region. Amazon Ergo 1.0 likewise displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-04T003652729671Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4: the collector reports no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4, so this finalizer computed the estimate directly from the Ted-approved pinned handoff card (pricing/2026-12-02T114658368042Z, key glm-5-4: $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, and this run recorded zero cache-write tokens): 105,754 x 1.40 + 15,327 x 4.40 + 1,517,376 x 0.26 per million tokens = $0.61, matching the recorded OpenRouter charge exactly. The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache writes priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.6051 Global to $0.6656 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.6051 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-04T003652729671Z/api-pricing.json, as of 2026-12-04); pricing verification passed (21 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-04T07:29:31-05:00. Pricing source: pricing/2026-12-04T003652729671Z/api-pricing.json, as of 2026-12-04; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 21, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates plus the disclosed GLM-5.4 handoff-card estimate): $46.32; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon, Qwen 3.8 Max and Qwen4 Max regional/tier estimates) are already included at their upper bound where the collector reports a range, except Ergo whose displayed value is the upper bound. Recorded OpenRouter charges for the final editions: $7.87. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-04T07:13:33-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-04T07:09:27-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- Gemini 4 Argon (2026-12-04T05:57:44-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-04T06:16:44-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-04T06:53:04-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-04T06:38:19-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-04T003652729671Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- glm-5-4: [None](None)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-04/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-04.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

