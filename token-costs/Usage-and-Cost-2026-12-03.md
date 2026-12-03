# Token Usage and Cost - 2026-12-03

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 711,203 | $1.54 | 139,416 | 4,875 | 566,912 | 0 | 07:25:29 | 16 |
| gpt-6-1-terra | 1,809,334 | $0.22 | 88,163 | 8,531 | 1,712,640 | 0 | 05:42:46 | 27 |
| gpt-6-astra | 2,088,011 | $3.53 | 121,911 | 7,060 | 1,959,040 | 0 | 05:31:41 | 23 |
| gemini-4-hydrogen | 2,167,790 | $0.66 | 186,559 | 30,521 | 1,950,710 | 0 | 07:04:42 | 24 |
| kimi-k3-1-pro | 2,429,964 | $1.12 | 271,381 | 15,011 | 2,143,572 | 0 | 06:09:30 | 24 |
| glm-5-3 | 2,655,715 | $0.92 | 114,964 | 23,503 | 2,517,248 | 0 | 07:54:42 | 42 |
| gpt-6-1-sol | 2,823,977 | $0.70 | 153,451 | 12,990 | 2,657,536 | 0 | 05:36:32 | 26 |
| gemini-4-neon | 2,924,748 | $3.08 | 725,062 | 38,582 | 2,161,104 | 0 | 07:37:45 | 23 |
| glm-5-4 | 3,605,308 | $1.21 (upper estimate) | 166,259 | 19,913 | 3,419,136 | 0 | 07:47:29 | 35 |
| deepseek-v4-pro | 4,374,482 | $0.23 | 113,101 | 33,797 | 4,227,584 | 0 | 05:59:07 | 61 |
| gpt-6-2-sol | 4,400,625 | $1.34 | 385,235 | 17,054 | 3,998,336 | 0 | 07:29:31 | 44 |
| deepseek-v4-1-flash-1017 | 4,456,528 | $0.05 | 109,140 | 34,812 | 4,312,576 | 0 | 06:46:04 | 49 |
| grok-4-7 | 4,620,455 | $3.51 | 210,985 | 73,598 | 4,335,872 | 0 | 07:42:10 | 36 |
| fable-5-2 | 4,963,079 | $5.74 | 68 | 35,726 | 4,716,595 | 210,690 | 05:46:33 | 34 |
| gemini-4-argon | 5,204,579 | $3.24 (upper estimate) | 303,507 | 52,676 | 4,848,396 | 0 | 06:08:25 | 39 |
| sonnet-5-5 | 5,281,024 | $1.66 | 76 | 33,653 | 5,042,842 | 204,453 | 06:52:02 | 38 |
| fable-5-1 | 5,289,506 | $9.91 | 866 | 56,627 | 4,940,394 | 291,619 | 05:31:40 | 28 |
| minimax-m3-1-flash | 5,760,690 | $0.12 | 153,685 | 26,077 | 5,580,928 | 0 | 06:14:12 | 44 |
| haiku-5-5 | 5,828,682 | $0.50 | 86 | 70,456 | 5,555,106 | 203,034 | 06:57:53 | 43 |
| opus-5-5 | 6,098,145 | $3.38 | 82 | 36,489 | 5,877,228 | 184,346 | 05:52:52 | 41 |
| qwen-3-8-max-0902 | 6,494,817 | $2.36 | 202,221 | 65,908 | 6,226,688 | 0 | 07:09:56 | 59 |
| gpt-6-luna | 8,646,886 | $0.14 | 256,227 | 58,115 | 8,332,544 | 0 | 05:47:25 | 57 |
| ergo-1-0 | 8,859,068 | Unavailable | 180 | 91,255 | 8,492,475 | 275,158 | 07:55:24 | 45 |
| qwen-4-max | 9,807,464 | $1.33 | 251,664 | 69,208 | 9,486,592 | 0 | 07:10:24 | 63 |
| gemini-4-carbon | 11,921,328 | $5.45 (upper estimate) | 381,352 | 81,571 | 11,458,405 | 0 | 06:46:04 | 50 |

Each of the 25 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 25 cohort models succeeded this date. Two first attempts (glm-5-3 at 06:28 ET and grok-4-7 at 06:18 ET) were interrupted by a gateway restart before any session started; they produced no editions and no telemetry and are listed as failed attempts in the audit. deepseek-v4-pro binds by session although its run.json omits the run-level session key (the collector labels its telemetry row extra for that reason only); the coordinator terminal record and session ID match exactly.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-neon | Not recorded | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| glm-5-4 | $1.21 | 35/35 |
| gemini-4-carbon | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $1.25 | 24/24 |
| qwen-3-8-max-0902 | $2.36 | 59/59 |
| grok-4-7 | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| glm-5-3 | $0.91 | 42/42 |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.99 | 61/61 |
| ergo-1-0 | $0.87 | 45/45 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.33 | 63/63 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1017 | $0.03 | 49/49 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.12 | 44/44 |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,335,641 |
| Output | 998,008 |
| Cache Read | 116,520,459 |
| Cache Write | 1,369,300 |
| Calls with available telemetry | 971 |
| API estimate subtotal (available telemetry) | $42.04 |
| Recorded OpenRouter charges | $9.07 |
| Models with unavailable estimates | gemini-4-argon, glm-5-4, gemini-4-carbon, ergo-1-0 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 25 final editions of the 2026-12-03 cohort (full batch: 25 of 25 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate for its displayed cost (its deployment tier is not determinable from usage this date). This is a conservative estimate, not a claim about deployment region. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock handoff card (pricing/2026-12-03T002840343558Z, SHA-256 pinned and verified at collection): Bedrock Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens. The serving tier is not determinable from usage, and the run recorded 275,158 cache-write tokens for which no cache-write price is published on the card (empty map is unavailable, not zero), so the API-equivalent estimate is unavailable rather than understated; both tier bounds remain in the collector audit and the recorded OpenRouter charge is $0.87. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
qwen-4-max is priced from the collector-selected snapshot pricing/2026-12-01T080238073594Z/api-pricing.json (canonical key qwen4-max) per million tokens. Cache-write TTL is unspecified by the source and is not claimed as a verified 5m/1h schedule. Qwen 3.8 regional upper-estimate rules are not applied to Qwen4-Max.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the same verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the same verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4 is priced from the Ted-approved OpenRouter Z.AI handoff card (pricing/2026-12-02T114658368042Z/api-pricing.json, SHA-256 pinned and verified at collection): $1.40 input / $4.40 output / $0.26 implicit cache read per million tokens, no published context price tiers and no separate cache-write rate (the empty map is unverified, not zero). Its cost is displayed as the collector range (low = high, single tier); the recorded OpenRouter charge for this run matches the estimate exactly.
Pricing for this date uses the fully verified 2026-12-01 base card overlaid with two pinned single-model handoff cards (glm-5-4 and ergo-1-0); the 2026-12-03T002538442197Z card is a partial two-model capture and was not used as the base. The overlay verification basis is recorded in pricing_verification.handoff_overlays in the raw collection.
Gemini 4 Argon and Gemini 4 Carbon introductory rates ended November 30, 2026; this date uses the December 1 current Standard rates from the verified snapshot. Argon and Carbon tier selection is not determinable from usage this date and uses the upper Standard estimate where the collector reports a range.

*Pricing uses the collector-selected snapshot (pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01); pricing verification passed (17 files checked) and the collector records pricing_fallback_used=True (latest fully verified card rather than a fresh same-day capture). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 25 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 25 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo tier selection (Bedrock Global vs US) is not determinable from usage; both bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-03T08:10:45-05:00. Pricing source: pricing/2026-12-01T080238073594Z/api-pricing.json, as of 2026-12-01; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 17, 'mismatched': [], 'verification_checks': 'passed', 'handoff_overlays': [{'file': 'pricing/2026-12-02T114658368042Z/api-pricing.json', 'sha256': 'e4cb62f0002f2a01aee70c2d09bff3ee586f20b0af549b5a0cd236e9c17af4d8', 'verification': 'pinned SHA-256 from finalizer contract / pricing-handoffs/glm-5-4.json ack; no verification.json for this single-model card'}, {'file': 'pricing/2026-12-03T002840343558Z/api-pricing.json', 'sha256': '3160fe1c34a1c11a136c723c50139600b51f73167c2a1666a570ce8c40b11016', 'verification': 'pinned SHA-256 from finalizer contract / pricing-handoffs/ergo-1-0.json ack; no verification.json for this single-model card'}]}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (models with single-tier estimates): $42.04; upper-bound additions from tier-indeterminate models (Gemini 4 Argon, Gemini 4 Carbon and Qwen regional estimates) bring the batch upper bound to $55.62. Recorded OpenRouter charges for the final editions: $9.07. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-03T07:55:24-05:00): cache write tokens but no cache-write price on rate card
- GLM-5.3 (2026-12-03T06:28:13-05:00): run has no session (failed before start)
- GLM-5.4 (2026-12-03T07:47:29-05:00): tier not determinable from usage (OpenRouter / Z.AI)
- GPT-6 Luna (2026-12-03T05:47:25-05:00): per-call sum differs from cron run usage
- Gemini 4 Argon (2026-12-03T06:08:25-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-03T06:46:04-05:00): tier not determinable from usage (Standard)
- Grok-4.7 (2026-12-03T06:18:46-05:00): run has no session (failed before start)
- Qwen 3.8 Max 0902 (2026-12-03T07:09:56-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-03T07:10:24-05:00): tier not determinable from usage (OpenRouter / Alibaba)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-01T080238073594Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](None)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- ergo-1-0: [ergo-1-0](None)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-03/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-03.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

