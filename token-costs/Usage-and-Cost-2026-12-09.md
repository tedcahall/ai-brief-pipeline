# Token Usage and Cost - 2026-12-09

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 880,009 | $1.83 | 169,339 | 4,878 | 705,792 | 0 | 07:23:25 | 19 |
| gpt-6-astra | 1,089,516 | $2.18 | 86,070 | 6,454 | 996,992 | 0 | 05:32:10 | 17 |
| gemini-4-hydrogen | 1,670,860 | $0.56 | 149,565 | 29,250 | 1,492,045 | 0 | 06:53:11 | 22 |
| gemini-4-neon | 2,069,633 | $1.32 | 166,834 | 35,971 | 1,866,828 | 0 | 07:35:45 | 22 |
| gpt-6-1-sol | 2,467,863 | $0.67 | 136,722 | 16,901 | 2,314,240 | 0 | 07:40:58 | 24 |
| gpt-6-1-terra | 2,695,247 | $0.28 | 103,379 | 9,340 | 2,582,528 | 0 | 05:45:41 | 35 |
| beam-1-0 | 2,922,519 | $0.18 | 70,019 | 17,748 | 2,834,752 | 0 | 08:01:00 | 60 |
| gpt-6-2-sol | 3,349,013 | $1.15 | 339,435 | 17,194 | 2,992,384 | 0 | 07:27:04 | 40 |
| sonnet-5-5 | 4,120,574 | $1.36 | 72 | 28,261 | 3,919,853 | 172,388 | 06:42:47 | 36 |
| glm-5-4 | 4,151,932 | $1.35 (handoff-card estimate) | 164,698 | 20,514 | 3,966,720 | 0 | 07:42:06 | 39 |
| gemini-4-argon | 4,553,890 | $2.86 | 264,688 | 47,615 | 4,241,587 | 0 | 06:07:16 | 38 |
| kimi-k3-1-pro | 5,016,634 | $1.55 | 137,179 | 30,228 | 4,849,227 | 0 | 06:08:28 | 48 |
| fable-5-1 | 5,194,070 | $9.62 | 834 | 59,561 | 4,862,815 | 270,860 | 07:49:09 | 27 |
| fable-5-2 | 5,194,608 | $6.11 | 68 | 38,391 | 4,931,905 | 224,244 | 05:45:44 | 34 |
| glm-5-3 | 5,340,972 | $1.73 | 178,145 | 33,481 | 5,129,346 | 0 | 06:24:50 | 57 |
| grok-4-7 | 5,499,983 | $3.41 | 213,253 | 61,642 | 5,225,088 | 0 | 06:24:59 | 47 |
| minimax-m4 | 5,896,140 | $0.50 | 113,299 | 40,717 | 5,742,124 | 0 | 07:26:54 | 62 |
| opus-5-5 | 5,992,885 | $3.22 | 84 | 33,727 | 5,785,874 | 173,200 | 05:52:41 | 42 |
| deepseek-v4-1-flash-1017 | 6,032,685 | $0.05 | 105,611 | 31,778 | 5,895,296 | 0 | 06:36:32 | 66 |
| deepseek-v4-pro | 6,171,688 | $0.31 | 165,582 | 35,418 | 5,970,688 | 0 | 05:58:44 | 70 |
| haiku-5-5 | 6,366,026 | $0.56 | 88 | 65,774 | 6,096,054 | 204,110 | 06:46:49 | 44 |
| minimax-m3-1-flash | 6,968,698 | $0.15 | 194,853 | 30,805 | 6,743,040 | 0 | 06:20:25 | 56 |
| qwen-3-8-max-0902 | 7,998,748 | $2.72 | 216,054 | 59,686 | 7,723,008 | 0 | 06:56:19 | 65 |
| inkling-2-small | 8,592,996 | $0.37 | 265,644 | 43,448 | 8,283,904 | 0 | 07:56:25 | 83 |
| gemini-4-carbon | 8,992,423 | $4.95 | 401,941 | 82,230 | 8,508,252 | 0 | 06:35:46 | 43 |
| gpt-6-luna | 9,355,786 | $0.14 | 227,424 | 44,074 | 9,084,288 | 0 | 05:50:56 | 62 |
| qwen-4-max | 11,753,119 | $1.44 | 255,987 | 61,868 | 11,435,264 | 0 | 07:08:07 | 69 |
| ergo-1-0 | 12,572,190 | $1.04 | 248 | 74,381 | 12,210,920 | 286,641 | 07:47:30 | 62 |

Each of the 28 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 28 cohort models produced final editions this date. Three earlier dispatched attempts failed and are recorded separately, never as final editions: gpt-6-1-sol and fable-5-1 first attempts were interrupted by a gateway restart (no session bound), and beam-1-0 first failed with no HTML produced (session f48990bc). Two additional pre-batch runs in the collection (beam session cde8175c, inkling session 10e6b4f3) were provider-pricing preparation runs that produced this morning's Beam and Inkling rate-card snapshots; they are not coordinator attempts and are excluded from all edition tables.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| qwen-4-max | $1.44 | 69/69 |
| fable-5-2 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $2.72 | 65/65 |
| glm-5-3 | $0.87 | 57/57 |
| ergo-1-0 | $0.95 | 62/62 |
| inkling-2-small | $0.37 | 83/83 |
| kimi-k3-1-pro | $1.93 | 48/48 |
| sonnet-5-5 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-4 | $1.35 | 39/39 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-2-sol | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.90 | 70/70 |
| gpt-6-luna | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.15 | 56/56 |
| minimax-m4 | $0.50 | 61/62 |
| deepseek-v4-1-flash-1017 | $0.04 | 66/66 |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-2-astra | No per-token charge | Not applicable |
| beam-1-0 | $0.16 | 60/60 |

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,127,115 |
| Output | 1,061,335 |
| Cache Read | 146,390,814 |
| Cache Write | 1,331,443 |
| Calls with available telemetry | 1289 |
| API estimate subtotal (all 28 models; tier-indeterminate models at disclosed upper bounds) | $51.63 |
| Recorded OpenRouter charges | $11.39 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 28 final editions of the 2026-12-09 cohort (full batch: 28 of 28 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate matches the recorded OpenRouter charge. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule). Amazon Ergo 1.0 displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4: the collector reports an ambiguous pricing identity because the card carries both a stale glm-5.4 key and the pinned glm-5-4 OpenRouter entry, so this finalizer computed the estimate directly from the Ted-approved pinned handoff basis ($1.40 input / $4.40 output / $0.26 implicit cache read per million tokens; no separate cache-write rate, zero cache-write tokens recorded): 164,698 x 1.40 + 20,514 x 4.40 + 3,966,720 x 0.26 per million tokens = $1.3522, exactly matching the recorded OpenRouter charge of $1.3522. The method and inputs are disclosed here and in the audit.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 286,641 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.948 Global to $1.0428 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.948 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-09 card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.1816), not observed billing; the recorded OpenRouter charge is $0.1627. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) is priced from the verified 2026-12-09 card (key inkling-2-small) across its serving-provider tiers (Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.3717), matching the recorded OpenRouter charge. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.

*Pricing uses the collector-selected snapshot (pricing/2026-12-09T133500000000Z/api-pricing.json, as of 2026-12-09); pricing verification passed (22 files checked) and the collector records pricing_fallback_used=False. The snapshot is a legacy-format hash-verified wrapper containing bytes identical to the 2026-12-09T073131846871Z card (SHA-256 56854a1d...f5a411d, chain-verified over the 2026-12-05 baseline with all prior entries preserved). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 28 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 28 collected final runs bind one-to-one to the coordinator-selected final editions. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam and Inkling tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-09T08:10:55-05:00. Pricing source: pricing/2026-12-09T133500000000Z/api-pricing.json, as of 2026-12-09; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 22, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (all 28 final editions; single-tier estimates, the disclosed GLM-5.4 handoff-card estimate, and tier-indeterminate models at their disclosed upper bounds): $51.63. Recorded OpenRouter charges for the final editions: $11.39. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-09T07:47:30-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- Fable 5.1 subscription (2026-12-09T05:32:10-05:00): run has no session (failed before start)
- GLM-5.4 (2026-12-09T07:42:06-05:00): no unique route-independent pricing identity for openrouter_eich/z-ai/glm-5.4
- GPT-6.1 Sol (2026-12-09T05:35:51-05:00): run has no session (failed before start)
- Gemini 4 Argon (2026-12-09T06:07:16-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-09T06:35:46-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-09T02:31:34-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Inkling 2 Small (2026-12-09T07:56:25-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-09T06:56:19-05:00): tier not determinable from usage (Singapore / International / Global)
- Qwen4 Max (2026-12-09T07:08:07-05:00): tier not determinable from usage (OpenRouter / Alibaba)
- Reflection Beam 1.0 (2026-12-09T02:24:47-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- Reflection Beam 1.0 (2026-12-09T07:38:59-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- Reflection Beam 1.0 (2026-12-09T08:01:00-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-09T133500000000Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4 (handoff)](None)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-09/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-09.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

