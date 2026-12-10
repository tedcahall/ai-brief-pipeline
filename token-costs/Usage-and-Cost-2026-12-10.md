# Token Usage and Cost - 2026-12-10

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 899,414 | $2.23 | 219,061 | 5,281 | 675,072 | 0 | 06:52:09 | 19 |
| gpt-6-astra | 1,790,254 | $3.27 | 116,863 | 8,751 | 1,664,640 | 0 | 05:31:45 | 21 |
| beam-1-0 | 2,016,022 | $0.13 | 57,392 | 16,438 | 1,942,192 | 0 | 07:35:05 | 49 |
| gpt-6-1-terra | 2,249,921 | $0.24 | 93,051 | 8,518 | 2,148,352 | 0 | 05:43:52 | 31 |
| glm-5-4 | 2,380,361 | $1.35 (handoff-card estimate) | 124,651 | 18,014 | 2,237,696 | 0 | 07:12:45 | 30 |
| gemini-4-neon | 2,431,387 | $1.58 | 180,933 | 46,919 | 2,203,535 | 0 | 07:04:45 | 25 |
| sonnet-5-5 | 2,784,057 | $1.08 | 52 | 22,202 | 2,611,871 | 149,932 | 06:42:00 | 26 |
| gpt-6-1-sol | 3,315,273 | $0.79 | 156,065 | 15,912 | 3,143,296 | 0 | 05:36:30 | 28 |
| gpt-6-2-sol | 3,817,271 | $1.24 | 350,898 | 19,333 | 3,447,040 | 0 | 06:55:41 | 40 |
| glm-5-3 | 3,895,538 | $1.24 | 115,668 | 24,087 | 3,755,783 | 0 | 06:20:24 | 49 |
| kimi-k3-1-pro | 4,088,167 | $1.35 | 157,994 | 25,176 | 3,904,997 | 0 | 06:02:52 | 35 |
| gemini-4-argon | 4,228,150 | $2.86 | 268,387 | 50,160 | 3,909,603 | 0 | 06:06:11 | 36 |
| gemini-4-hydrogen | 4,398,562 | $0.99 | 260,576 | 39,378 | 4,098,608 | 0 | 06:52:27 | 29 |
| inkling-2-small | 4,432,371 | $0.20 | 124,519 | 30,092 | 4,277,760 | 0 | 07:27:06 | 63 |
| fable-5-1 | 5,506,878 | $9.65 | 866 | 49,914 | 5,163,206 | 292,892 | 05:31:45 | 28 |
| fable-5-2 | 5,642,594 | $6.22 | 66 | 35,100 | 5,373,392 | 234,036 | 05:44:21 | 33 |
| grok-4-7 | 5,673,133 | $3.71 | 258,484 | 68,729 | 5,345,920 | 0 | 06:21:10 | 45 |
| gpt-6-luna | 5,705,222 | $0.09 | 171,450 | 30,668 | 5,503,104 | 0 | 05:48:01 | 51 |
| deepseek-v4-pro | 6,274,283 | $0.30 | 155,941 | 33,734 | 6,084,608 | 0 | 05:56:26 | 72 |
| haiku-5-5 | 6,639,672 | $0.53 | 98 | 64,788 | 6,373,790 | 200,996 | 06:45:32 | 49 |
| opus-5-5 | 6,967,271 | $3.49 | 90 | 33,778 | 6,749,796 | 183,607 | 05:50:39 | 45 |
| gemini-4-carbon | 7,224,026 | $4.10 | 508,241 | 36,719 | 6,679,066 | 0 | 06:26:44 | 40 |
| qwen-3-8-max-0902 | 7,239,951 | $2.54 | 227,329 | 57,358 | 6,955,264 | 0 | 06:57:36 | 57 |
| deepseek-v4-1-flash-1017 | 7,448,943 | $0.06 | 129,006 | 35,969 | 7,283,968 | 0 | 06:33:59 | 64 |
| minimax-m3-1-flash | 8,002,635 | $0.18 | 230,110 | 54,189 | 7,718,336 | 0 | 06:11:27 | 69 |
| minimax-m4 | 9,636,608 | $0.72 | 175,042 | 34,338 | 9,427,228 | 0 | 07:22:55 | 71 |
| qwen-4-max | 10,129,994 | $1.39 | 279,159 | 68,819 | 9,782,016 | 0 | 06:38:24 | 59 |
| ergo-1-0 | 12,655,054 | $1.08 | 244 | 89,035 | 12,286,990 | 278,785 | 07:17:58 | 61 |

Each of the 28 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 28 cohort models produced final editions this date. All 28 collected runs bind one-to-one to the coordinator-selected final editions; there were no failed, retried or unbound attempts in todays collection.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-4 | $0.84 | 30/30 |
| gemini-4-argon | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| minimax-m4 | $0.72 | 69/71 |
| qwen-3-8-max-0902 | $2.54 | 57/57 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| inkling-2-small | $0.16 | 62/63 |
| kimi-k3-1-pro | $0.67 | 35/35 |
| qwen-4-max | $1.39 | 59/59 |
| minimax-m3-1-flash | $0.18 | 69/69 |
| deepseek-v4-1-flash-1017 | $0.04 | 64/64 |
| glm-5-3 | $1.24 | 49/49 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| ergo-1-0 | $0.98 | 61/61 |
| gpt-6-luna | No per-token charge | Not applicable |
| beam-1-0 | $0.11 | 48/49 |
| gpt-6-astra | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.91 | 72/72 |
| gpt-6-2-astra | No per-token charge | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,362,236 |
| Output | 1,023,399 |
| Cache Read | 140,747,129 |
| Cache Write | 1,340,248 |
| Calls with available telemetry | 1225 |
| API estimate subtotal (all 28 models; tier-indeterminate models at disclosed upper bounds) | $52.12 |
| Recorded OpenRouter charges | $9.79 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 28 final editions of the 2026-12-10 cohort (full batch: 28 of 28 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate matches the recorded OpenRouter charge. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule). Amazon Ergo 1.0 displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4: the collector reports an ambiguous pricing identity because the card carries both a stale glm-5.4 key and the pinned glm-5-4 OpenRouter entry, so this finalizer computed the estimate directly from the Ted-approved pinned handoff basis ($1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, zero cache-write tokens recorded): 124,651 x 1.40 + 18,014 x 4.40 + 2,237,696 x 0.26 per million tokens = $0.8356, exactly matching the recorded OpenRouter charge of $0.8356. The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 278,785 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.9844 Global to $1.0829 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.9844 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-09 card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.1323), not observed billing; the recorded OpenRouter charge is $0.1113. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) is priced from the verified 2026-12-09 card (key inkling-2-small) across its serving-provider tiers (Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.1958); the recorded OpenRouter charge is $0.1621. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.

*Pricing uses the collector-selected snapshot (pricing/2026-12-09T133500000000Z/api-pricing.json, as of 2026-12-09); pricing verification passed (22 files checked) and the collector records pricing_fallback_used=True. The snapshot is a legacy-format hash-verified wrapper containing bytes identical to the 2026-12-09T073131846871Z card (SHA-256 56854a1d...f5a411d, chain-verified over the 2026-12-05 baseline with all prior entries preserved). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 28 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 28 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam and Inkling tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-10T07:42:20-05:00. Pricing source: pricing/2026-12-09T133500000000Z/api-pricing.json, as of 2026-12-09; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 22, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (all 28 final editions; single-tier estimates, the disclosed GLM-5.4 handoff-card estimate, and tier-indeterminate models at their disclosed upper bounds): $52.12. Recorded OpenRouter charges for the final editions: $9.79. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-10T07:17:58-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GLM-5.4 (2026-12-10T07:12:45-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4@openrouter_eich:manual
- Gemini 4 Argon (2026-12-10T06:06:11-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-10T06:26:44-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-10T07:27:06-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-10T06:57:36-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-10T06:38:24-05:00): tier not determinable from usage (OpenRouter / Alibaba)
- Reflection Beam 1.0 (2026-12-10T07:35:05-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-09T133500000000Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4 (handoff)](None)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-10/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-10.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

