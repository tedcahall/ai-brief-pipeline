# Token Usage and Cost - 2026-12-02

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 830,733 | $1.71 | 154,303 | 5,070 | 671,360 | 0 | 07:11:03 | 19 |
| gpt-6-astra | 1,653,274 | $2.95 | 101,405 | 7,805 | 1,544,064 | 0 | 05:31:32 | 22 |
| gpt-6-1-terra | 1,873,249 | $0.23 | 97,095 | 8,858 | 1,767,296 | 0 | 05:42:34 | 25 |
| gemini-4-hydrogen | 1,904,053 | $0.59 | 163,008 | 28,651 | 1,712,394 | 0 | 07:00:27 | 22 |
| gemini-4-neon | 2,085,348 | $1.43 | 205,924 | 35,886 | 1,843,538 | 0 | 07:26:08 | 22 |
| glm-5-4 | 2,244,634 | $0.79 | 119,360 | 17,690 | 2,107,584 | 0 | 07:55:47 | 29 |
| gpt-6-1-sol | 2,286,911 | $0.62 | 136,378 | 13,317 | 2,137,216 | 0 | 05:36:19 | 23 |
| sonnet-5-5 | 2,984,521 | $1.13 | 54 | 23,655 | 2,807,151 | 153,661 | 06:49:38 | 27 |
| glm-5-3 | 3,014,170 | $1.02 | 127,577 | 22,465 | 2,864,128 | 0 | 06:23:19 | 40 |
| kimi-k3-1-pro | 3,134,871 | $1.11 | 138,305 | 23,542 | 2,973,024 | 0 | 06:16:35 | 32 |
| gpt-6-2-sol | 3,799,318 | $1.28 | 387,824 | 16,038 | 3,395,456 | 0 | 07:18:04 | 41 |
| fable-5-2 | 4,958,065 | $5.96 | 66 | 34,663 | 4,696,407 | 226,929 | 05:45:50 | 33 |
| deepseek-v4-pro | 5,155,159 | $0.41 | 290,636 | 57,099 | 4,807,424 | 0 | 05:57:14 | 54 |
| opus-5-5 | 5,175,531 | $2.83 | 80 | 31,655 | 4,994,655 | 149,141 | 05:52:04 | 40 |
| haiku-5-5 | 5,647,784 | $0.50 | 86 | 68,010 | 5,375,799 | 203,889 | 06:53:41 | 43 |
| qwen-3-8-max-0902 | 5,666,360 | $1.99 | 175,538 | 46,598 | 5,444,224 | 0 | 07:05:02 | 55 |
| minimax-m3-1-flash | 5,776,436 | $0.16 | 423,123 | 28,001 | 5,325,312 | 0 | 06:25:13 | 51 |
| grok-4-7 | 5,783,924 | $3.61 | 211,980 | 73,192 | 5,498,752 | 0 | 06:29:54 | 48 |
| gemini-4-argon | 5,831,093 | $3.52 | 343,725 | 53,120 | 5,434,248 | 0 | 06:08:44 | 39 |
| gemini-4-carbon | 6,106,855 | $5.54 | 787,507 | 66,738 | 5,252,610 | 0 | 06:30:27 | 36 |
| deepseek-v4-1-flash-1017 | 6,152,500 | $0.06 | 132,356 | 32,432 | 5,987,712 | 0 | 06:41:53 | 67 |
| fable-5-1 | 6,520,574 | $9.70 | 994 | 54,252 | 6,193,822 | 271,506 | 05:31:32 | 32 |
| gpt-6-luna | 8,417,070 | $0.13 | 221,438 | 62,640 | 8,132,992 | 0 | 05:47:11 | 61 |
| qwen-4-max | 9,358,134 | $1.24 | 230,191 | 61,447 | 9,066,496 | 0 | 06:57:17 | 67 |

Each of the 24 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 24 cohort models succeeded this date and every collected telemetry row binds to a final edition; there are no failed attempts to report. This is an expanded-cohort revision adding glm-5-4 to the earlier 23-model finalization.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gpt-6-1-sol | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| kimi-k3-1-pro | $1.11 | 32/32 |
| qwen-4-max | $1.24 | 67/67 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.16 | 51/51 |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $1.99 | 55/55 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| glm-5-4 | $0.79 | 29/29 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 67/67 |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.40 | 54/54 |
| haiku-5-5 | No per-token charge | Not applicable |
| glm-5-3 | $1.01 | 40/40 |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,448,953 |
| Output | 872,824 |
| Cache Read | 100,033,664 |
| Cache Write | 1,005,126 |
| Calls with available telemetry | 928 |
| API estimate subtotal (available telemetry) | $48.50 |
| Recorded OpenRouter charges | $7.74 |
| Models with unavailable estimates | None |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 24 final editions of the 2026-12-02 cohort (full batch: 24 of 24 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate for its displayed cost (its deployment tier is not determinable from usage this date). This is a conservative estimate, not a claim about deployment region. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-01T080238073594Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the same-day verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01); pricing verification passed (17 files checked) and the collector records pricing_fallback_used=True (latest fully verified card rather than a fresh same-day capture). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 24 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 24 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens.
Collector generated: 2026-12-02T08:08:39-05:00. Pricing source: pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 17, 'mismatched': [], 'verification_checks': 'passed', 'glm54_handoff_overlay': {'file': 'pricing/2026-12-02T114658368042Z/api-pricing.json', 'sha256': 'e4cb62f0002f2a01aee70c2d09bff3ee586f20b0af549b5a0cd236e9c17af4d8', 'verification': 'pinned SHA-256 from finalizer contract / pricing-handoffs/glm-5-4.json ack; no verification.json for this single-model card'}}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates): $48.50; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon and Qwen regional estimates) bring the batch upper bound to $51.73. Recorded OpenRouter charges for the final editions: $7.74. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

GLM-5.4 correction: canonical pricing resolved; saved token usage gives $0.7929. Input $1.40, output $4.40, cached input $0.26 per million tokens; zero cache-write tokens. Source: https://docs.z.ai/guides/overview/pricing . Raw historical collector evidence is preserved; corrected selected-row JSON drives summaries. This is a retrospective estimate using the currently verified rate card, not a claim that a new source check occurred on the run date.
- Gemini 4 Argon (2026-12-02T06:08:44-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-02T06:30:27-05:00): tier not determinable from usage (Standard)
- Qwen 3.8 Max 0902 (2026-12-02T07:05:02-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-02T06:57:17-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-01T080238073594Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-02/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-02.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.


Correction: selected-row JSON, displayed API costs and totals now agree. Available regional bounds use the conservative high estimate; unavailable values are not zero. Original collector evidence is retained in the audit source and the GLM correction record.
