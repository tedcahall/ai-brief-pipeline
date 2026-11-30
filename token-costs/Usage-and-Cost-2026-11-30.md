# Token Usage and Cost - 2026-11-30

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 781,303 | $1.70 | 157,283 | 4,756 | 619,264 | 0 | 06:59:38 | 17 |
| gpt-6-astra | 1,240,143 | $2.27 | 83,707 | 5,716 | 1,150,720 | 0 | 05:31:28 | 19 |
| gpt-6-1-terra | 2,181,241 | $0.23 | 78,924 | 10,029 | 2,092,288 | 0 | 05:42:29 | 33 |
| gemini-4-hydrogen | 2,368,851 | $0.66 | 176,936 | 30,802 | 2,161,113 | 0 | 06:37:59 | 27 |
| gemini-4-neon | 2,451,186 | $1.51 | 209,175 | 36,818 | 2,205,193 | 0 | 07:11:37 | 22 |
| sonnet-5-5 | 2,685,388 | $1.11 | 48 | 22,336 | 2,503,046 | 159,958 | 06:28:31 | 24 |
| deepseek-v4-1-flash-1017 | 3,077,245 | $0.04 | 99,300 | 24,089 | 2,953,856 | 0 | 06:24:26 | 41 |
| kimi-k3-1-pro | 3,080,496 | $1.09 | 132,199 | 24,009 | 2,924,288 | 0 | 05:57:03 | 37 |
| gpt-6-1-sol | 3,852,285 | $0.87 | 168,847 | 16,110 | 3,667,328 | 0 | 05:35:02 | 32 |
| glm-5-3 | 4,758,148 | $1.49 | 128,380 | 25,473 | 4,604,295 | 0 | 06:13:51 | 56 |
| gpt-6-luna | 4,765,272 | $0.08 | 179,655 | 28,689 | 4,556,928 | 0 | 05:47:40 | 39 |
| gpt-6-2-sol | 4,856,459 | $1.44 | 415,294 | 16,845 | 4,424,320 | 0 | 07:03:07 | 50 |
| haiku-5-5 | 5,097,159 | $0.42 | 80 | 54,832 | 4,849,307 | 192,940 | 06:32:12 | 40 |
| grok-4-7 | 5,107,034 | $3.18 | 190,018 | 61,336 | 4,855,680 | 0 | 06:14:10 | 43 |
| opus-5-5 | 5,135,085 | $2.70 | 84 | 30,039 | 4,966,474 | 138,488 | 05:48:02 | 42 |
| gemini-4-carbon | 5,279,818 | $1.67 (upper estimate) | 281,572 | 60,859 | 4,937,387 | 0 | 06:20:53 | 32 |
| fable-5-2 | 5,324,241 | $6.27 | 64 | 36,404 | 5,050,252 | 237,521 | 05:41:46 | 32 |
| gemini-4-argon | 5,488,319 | $1.60 (upper estimate) | 308,285 | 47,224 | 5,132,810 | 0 | 05:58:23 | 40 |
| fable-5-1 | 5,986,108 | $10.74 | 834 | 48,780 | 5,591,666 | 344,828 | 05:31:28 | 27 |
| qwen-4-max | 6,074,278 | $0.87 | 178,670 | 47,288 | 5,848,320 | 0 | 06:49:22 | 52 |
| minimax-m3-1-flash | 6,520,733 | $0.15 | 200,898 | 50,395 | 6,269,440 | 0 | 06:05:33 | 64 |
| qwen-3-8-max-0902 | 8,632,929 | $2.94 | 227,296 | 67,457 | 8,338,176 | 0 | 06:42:07 | 65 |

Each of the 22 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: deepseek-v4-pro failed both dispatch attempts (provider returned incomplete or malformed tool calls) and produced no final edition; its two failed-attempt telemetry rows are listed separately below and are not included in final-edition totals.

## Failed attempts (deepseek-v4-pro)
| Attempt run ID | Status | Total tokens | API Cost* | Recorded charge | Calls |
|---|---|---|---|---|---|
| cron-request.5154344c-8666-4ba0-8524-a3670df013f1 | failed | 358,124 | $0.05 | $0.11 | 11 |
| cron-request.c523d4cc-9d22-46a0-be33-c4e1bf5382f2 | failed | 5,588,634 | $0.28 | $0.85 | 65 |

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-neon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| kimi-k3-1-pro | $1.09 | 37/37 |
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| qwen-4-max | $0.87 | 52/52 |
| fable-5-1 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| glm-5-3 | $0.74 | 56/56 |
| sonnet-5-5 | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.15 | 64/64 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.03 | 41/41 |
| gpt-6-2-astra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.94 | 65/65 |
| gpt-6-luna | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,217,549 |
| Output | 750,286 |
| Cache Read | 89,702,151 |
| Cache Write | 1,073,735 |
| Calls with available telemetry | 834 |
| API estimate subtotal (available telemetry) | $39.77 |
| Recorded OpenRouter charges | $5.83 |
| Models with unavailable estimates | gemini-4-argon, gemini-4-carbon |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 22 final editions of the 2026-11-30 cohort (partial batch: 22 of 23 cohort models; deepseek-v4-pro failed both attempts and has no final edition). Failed-attempt usage for deepseek-v4-pro is reported separately and excluded from these totals.
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate for its displayed cost (its deployment tier is not determinable from usage this date). This is a conservative estimate, not a claim about deployment region. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-11-28T080209145863Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
*Pricing uses the collector-selected snapshot (pricing/2026-11-28T080209145863Z/api-pricing.json, as of 2026-11-28); pricing verification passed (17 files checked) and the collector records pricing_fallback_used=True (latest fully verified card rather than a fresh same-day capture). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 22 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 22 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Argon uses introductory rates; Carbon introductory Standard rates apply through November 30, 2026 (scheduled December increases are not current rates); Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens.
Collector generated: 2026-11-30T07:38:05-05:00. Pricing source: pricing/2026-11-28T080209145863Z/api-pricing.json, as of 2026-11-28; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 17, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates): $39.77; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon and Qwen regional estimates) bring the batch upper bound to $46.86. Recorded OpenRouter charges for the final editions: $5.83. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Gemini 4 Argon (2026-11-30T05:58:23-05:00): tier not determinable from usage (Introductory Standard)
- Gemini 4 Carbon (2026-11-30T06:20:53-05:00): tier not determinable from usage (Introductory Standard)
- Qwen 3.8 Max 0902 (2026-11-30T06:42:07-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-11-30T06:49:22-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-11-28T080209145863Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-11-30/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-11-30.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

