# Token Usage and Cost - 2026-11-29

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 680,647 | $1.50 | 137,018 | 4,749 | 538,880 | 0 | 07:00:46 | 16 |
| gpt-6-astra | 1,648,171 | $2.94 | 106,719 | 6,860 | 1,534,592 | 0 | 05:31:38 | 21 |
| gemini-4-hydrogen | 2,160,277 | $0.63 | 173,203 | 30,321 | 1,956,753 | 0 | 07:10:12 | 23 |
| gemini-4-neon | 2,743,385 | $1.68 | 217,765 | 43,565 | 2,482,055 | 0 | 07:12:45 | 26 |
| kimi-k3-1-pro | 3,314,718 | $1.19 | 141,063 | 27,553 | 3,146,102 | 0 | 06:19:27 | 32 |
| gpt-6-1-sol | 3,382,274 | $0.77 | 145,321 | 15,705 | 3,221,248 | 0 | 05:36:23 | 30 |
| gpt-6-1-terra | 3,853,587 | $0.37 | 129,985 | 10,834 | 3,712,768 | 0 | 05:43:48 | 41 |
| glm-5-3 | 3,922,217 | $1.41 | 249,853 | 25,644 | 3,646,720 | 0 | 06:20:46 | 41 |
| fable-5-1 | 4,240,397 | $9.89 | 738 | 56,766 | 3,879,219 | 303,674 | 05:31:37 | 24 |
| deepseek-v4-1-flash-1017 | 4,662,298 | $0.06 | 149,135 | 37,771 | 4,475,392 | 0 | 06:50:36 | 51 |
| sonnet-5-5 | 4,844,643 | $1.54 | 74 | 29,634 | 4,618,933 | 196,002 | 06:57:59 | 37 |
| gpt-6-2-sol | 5,263,978 | $1.58 | 458,926 | 18,236 | 4,786,816 | 0 | 07:04:15 | 51 |
| fable-5-2 | 5,304,591 | $6.55 | 66 | 40,259 | 5,018,002 | 246,264 | 05:45:54 | 33 |
| gpt-6-luna | 5,331,091 | $0.09 | 192,487 | 46,252 | 5,092,352 | 0 | 05:48:58 | 44 |
| gemini-4-argon | 5,656,248 | $1.67 (upper estimate) | 306,053 | 52,884 | 5,297,311 | 0 | 06:05:48 | 44 |
| deepseek-v4-pro | 5,741,669 | $0.35 | 164,214 | 58,607 | 5,518,848 | 0 | 06:02:28 | 64 |
| grok-4-7 | 6,021,840 | $3.95 | 286,382 | 71,458 | 5,664,000 | 0 | 06:35:16 | 49 |
| haiku-5-5 | 6,302,191 | $0.51 | 94 | 61,410 | 6,034,740 | 205,947 | 07:03:14 | 47 |
| qwen-3-8-max-0902 | 6,752,474 | $2.41 | 207,682 | 62,744 | 6,482,048 | 0 | 07:15:24 | 57 |
| opus-5-5 | 7,147,004 | $3.62 | 94 | 37,498 | 6,923,357 | 186,055 | 05:53:19 | 47 |
| qwen-4-max | 8,593,420 | $1.20 | 240,899 | 61,705 | 8,290,816 | 0 | 06:47:02 | 62 |
| minimax-m3-1-flash | 9,870,874 | $0.20 | 178,612 | 54,758 | 9,637,504 | 0 | 06:25:28 | 74 |
| gemini-4-carbon | 11,468,023 | $3.72 (upper estimate) | 956,287 | 76,274 | 10,435,462 | 0 | 06:26:07 | 51 |

No failed or retried attempts exist this date; every one of the 23 coordinator runs produced a terminal HTML edition and each collected run binds one-to-one to its terminal-record session.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| fable-5-2 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $1.48 | 32/32 |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.20 | 62/62 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| glm-5-3 | $0.66 | 41/41 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 51/51 |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $2.41 | 57/57 |
| deepseek-v4-pro | $0.15 | 64/64 |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.20 | 74/74 |
| gpt-6-2-astra | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,442,670 |
| Output | 931,487 |
| Cache Read | 112,393,918 |
| Cache Write | 1,137,942 |
| Calls with available telemetry | 965 |
| API estimate subtotal (available telemetry) | $42.46 |
| Recorded OpenRouter charges | $6.15 |
| Models with unavailable estimates | gemini-4-carbon, gemini-4-argon |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover all 23 final editions of the 2026-11-29 cohort; every cohort model produced a terminal edition this date (full batch).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate for its displayed cost (its deployment tier is not determinable from usage this date). This is a conservative estimate, not a claim about deployment region. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-11-28T080209145863Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
*Pricing uses the collector-selected snapshot (pricing/2026-11-28T080209145863Z/api-pricing.json, as of 2026-11-28); pricing verification passed (17 files checked) and the collector records pricing_fallback_used=True (latest fully verified card rather than a fresh same-day capture). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 23 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 23 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Argon uses introductory rates; Carbon introductory Standard rates apply through November 30, 2026 (scheduled December increases are not current rates); Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens.
Collector generated: 2026-11-29T07:50:29-05:00. Pricing source: pricing/2026-11-28T080209145863Z/api-pricing.json, as of 2026-11-28; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 17, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates): $42.46; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon and Qwen regional estimates) bring the batch upper bound to $51.45. Recorded OpenRouter charges for the final editions: $6.15. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Gemini 4 Argon (2026-11-29T06:05:48-05:00): tier not determinable from usage (Introductory Standard)
- Gemini 4 Carbon (2026-11-29T06:26:07-05:00): tier not determinable from usage (Introductory Standard)
- Qwen 3.8 Max 0902 (2026-11-29T07:15:24-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-11-29T06:47:02-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-11-28T080209145863Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-11-29/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-11-29.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

