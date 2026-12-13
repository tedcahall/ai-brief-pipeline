# Token Usage and Cost - 2026-12-13

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| beam-1-0 | 1,965,417 | $0.13 | 64,661 | 14,052 | 1,886,704 | 0 | 07:39:42 | 44 |
| gpt-6-1-terra | 2,324,300 | $0.26 | 99,260 | 10,640 | 2,214,400 | 0 | 05:44:53 | 32 |
| gpt-6-astra | 2,393,364 | $4.39 | 147,259 | 13,785 | 2,232,320 | 0 | 05:31:39 | 22 |
| gemini-4-neon | 2,638,400 | $1.55 | 192,868 | 40,818 | 2,404,714 | 0 | 07:09:59 | 23 |
| gpt-6-1-sol | 2,648,075 | $0.64 | 122,588 | 14,639 | 2,510,848 | 0 | 05:38:09 | 27 |
| kimi-k3-1-pro | 2,878,355 | $1.05 | 129,658 | 24,601 | 2,724,096 | 0 | 06:23:44 | 30 |
| gemini-4-hydrogen | 2,887,332 | $0.77 | 185,798 | 38,698 | 2,662,836 | 0 | 07:08:58 | 33 |
| deepseek-v4-1-flash-1017 | 3,466,423 | $0.04 | 78,751 | 26,904 | 3,360,768 | 0 | 06:51:55 | 52 |
| glm-5-3 | 4,487,537 | $1.36 | 75,275 | 25,126 | 4,387,136 | 0 | 06:32:21 | 66 |
| glm-5-4 | 4,693,464 | $1.50 | 170,083 | 20,021 | 4,503,360 | 0 | 07:16:21 | 40 |
| sonnet-5-5 | 5,368,100 | $1.75 | 76 | 35,842 | 5,113,356 | 218,826 | 06:55:55 | 38 |
| deepseek-v4-pro | 6,031,573 | $0.41 | 248,868 | 60,081 | 5,722,624 | 0 | 07:38:38 | 71 |
| gemini-4-argon | 6,395,717 | $3.69 | 328,230 | 58,538 | 6,008,949 | 0 | 06:11:42 | 48 |
| qwen-3-8-max-0902 | 6,563,643 | $2.51 | 297,357 | 61,230 | 6,205,056 | 0 | 07:13:33 | 62 |
| grok-4-7 | 6,844,614 | $5.54 | 243,096 | 74,542 | 6,526,976 | 0 | 06:39:25 | 50 |
| fable-5-1 | 7,337,809 | $11.83 | 898 | 61,568 | 6,924,686 | 350,657 | 05:31:38 | 29 |
| haiku-5-5 | 7,526,544 | $0.65 | 98 | 69,244 | 7,216,274 | 240,928 | 07:02:07 | 49 |
| opus-5-5 | 7,550,546 | $3.80 | 96 | 37,789 | 7,314,823 | 197,838 | 05:56:08 | 48 |
| fable-5-2 | 7,628,069 | $7.95 | 78 | 44,073 | 7,288,523 | 295,395 | 05:48:11 | 39 |
| minimax-m3-1-flash | 8,073,167 | $0.17 | 133,916 | 52,787 | 7,886,464 | 0 | 06:33:06 | 73 |
| minimax-m4 | 9,653,247 | $0.71 | 156,832 | 36,831 | 9,459,584 | 0 | 07:26:37 | 79 |
| qwen-4-max | 11,904,703 | $1.74 | 431,861 | 72,650 | 11,400,192 | 0 | 06:49:55 | 73 |
| gpt-6-luna | 11,966,785 | $0.17 | 227,900 | 62,213 | 11,676,672 | 0 | 05:49:29 | 79 |
| gemini-4-carbon | 12,506,218 | $4.78 | 385,892 | 41,264 | 12,079,062 | 0 | 06:38:08 | 58 |
| ergo-1-0 | 13,259,459 | $1.29 | 196 | 92,170 | 12,756,619 | 410,474 | 07:22:38 | 49 |

Each of the 25 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 25 of 28 cohort models produced final editions this date; gpt-6-2-astra, gpt-6-2-sol and inkling-2-small failed (their 6 attempt runs plus deepseek-v4-pro first no-HTML attempt are reported separately below). Two collector rows (deepseek-v4-pro, beam-1-0) carry no slug label and were bound by terminal-record session ID. There are no unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| qwen-3-8-max-0902 | $2.51 | 62/62 |
| minimax-m4 | $0.71 | 77/79 |
| qwen-4-max | $1.74 | 73/73 |
| deepseek-v4-1-flash-1017 | $0.03 | 52/52 |
| ergo-1-0 | $1.17 | 49/49 |
| glm-5-3 | $0.65 | 66/66 |
| kimi-k3-1-pro | $1.05 | 30/30 |
| opus-5-5 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| deepseek-v4-pro | $0.18 | 71/71 |
| haiku-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $1.50 | 40/40 |
| gpt-6-astra | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| beam-1-0 | $0.12 | 44/44 |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.17 | 73/73 |
| gemini-4-carbon | Not recorded | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |

## Failed attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| deepseek-v4-pro | ok | 06:02:48 | 6,799,159 | $0.47 | 280,402 | 69,861 | 6,448,896 | 0 |
| gpt-6-2-astra | error | 07:07:22 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-astra | error | 07:42:08 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-sol | error | 07:08:45 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-sol | error | 07:43:31 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| inkling-2-small | error | 07:30:41 | 2,752,335 | $0.18 | 107,419 | 68,020 | 2,576,896 | 0 |
| inkling-2-small | error | 07:44:45 | 2,543,696 | $0.12 | 119,853 | 16,419 | 2,407,424 | 0 |

gpt-6-2-astra and gpt-6-2-sol each failed twice with an OpenAI 400 model_not_in_accessible_catalog error (the gpt-6.2 models were retired from the accessible catalog this date); their four attempt rows carry no per-call telemetry. inkling-2-small failed twice (upstream idle timeout, then an OpenClaw turn stop after 3 consecutive identical tool failures); both attempts carry usage and are priced on the verified card tiers with conservative maxima disclosed. deepseek-v4-pro first attempt (session c5340fea) ended its turn without producing HTML and was retried; its usage is reported here as a failed attempt and its successful retry is the bound final edition. These rows carry no edition, rank, score or consensus contribution. Attempt costs use the same pricing bases as the final editions; conservative upper estimates are shown where the serving tier is not determinable.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,721,595 |
| Output | 1,090,106 |
| Cache Read | 152,467,042 |
| Cache Write | 1,714,118 |
| Calls with available telemetry | 1214 |
| API estimate subtotal (25 final editions; tier-indeterminate models at disclosed upper bounds) | $58.68 |
| Recorded OpenRouter charges | $9.83 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 25 final editions of the 2026-12-13 cohort (partial batch: 25 of 28 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.51) matches the recorded OpenRouter charge. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 410,474 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($1.17 Global to $1.29 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.17 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.13), not observed billing; the recorded OpenRouter charge is $0.12. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) failed twice this date and produced no edition; its attempt usage is listed separately in the failed-attempts table. Its pricing basis (verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens) applies to those attempt rows; the serving provider is not determinable, so conservative maximum estimates are shown there. Cache-write is unpublished, not zero.
GPT-6.2 Astra and GPT-6.2 Sol failed before any generation and produced no telemetry; their pricing basis (verified snapshot, canonical keys gpt-6.2-astra and gpt-6.2-sol, Standard short at or below 272,000 prompt tokens and Standard long above per request, 30m/12h cache-write distinctions preserved) applies to future successful runs, not to these empty attempt rows.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5.4): the API-equivalent estimate of $1.50 exactly matches the recorded OpenRouter charge of $1.50 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded).

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 25 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 25 collected final runs bind one-to-one to the coordinator-selected final editions; 7 additional failed-attempt rows are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam, Inkling, Argon, Carbon and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-13T07:59:27-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $58.68. Recorded OpenRouter charges for the final editions: $9.83. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-13T07:22:38-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GPT-6.2 Astra (2026-12-13T07:07:22-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Astra (2026-12-13T07:42:08-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Sol (2026-12-13T07:08:45-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Sol (2026-12-13T07:43:31-05:00): no per-call telemetry or native session binding available
- Gemini 4 Argon (2026-12-13T06:11:42-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-13T06:38:08-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-13T07:30:41-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Inkling 2 Small (2026-12-13T07:44:45-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-13T07:13:33-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-13T07:39:42-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-13/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-13.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

