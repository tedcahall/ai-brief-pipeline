# Token Usage and Cost - 2026-12-12

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| glm-5-4 | 2,423,386 | $0.89 | 151,285 | 20,069 | 2,252,032 | 0 | 07:02:50 | 24 |
| gemini-4-hydrogen | 2,562,935 | $0.74 | 167,010 | 41,333 | 2,354,592 | 0 | 06:51:07 | 29 |
| gpt-6-astra | 2,712,975 | $4.77 | 151,156 | 14,235 | 2,547,584 | 0 | 05:31:43 | 24 |
| gpt-6-1-terra | 2,916,430 | $0.30 | 109,718 | 10,296 | 2,796,416 | 0 | 05:46:50 | 36 |
| beam-1-0 | 3,191,035 | $0.19 | 65,711 | 13,900 | 3,111,424 | 0 | 07:14:10 | 65 |
| gemini-4-neon | 3,330,876 | $2.16 | 374,055 | 39,939 | 2,916,882 | 0 | 06:55:23 | 26 |
| gpt-6-1-sol | 3,585,570 | $0.80 | 147,066 | 16,552 | 3,421,952 | 0 | 05:38:47 | 30 |
| sonnet-5-5 | 3,627,776 | $1.19 | 64 | 23,505 | 3,450,774 | 153,433 | 06:40:48 | 32 |
| deepseek-v4-pro | 4,423,395 | $0.27 | 128,043 | 44,984 | 4,250,368 | 0 | 05:56:16 | 60 |
| glm-5-3 | 4,446,817 | $1.38 | 107,947 | 24,664 | 4,314,206 | 0 | 06:17:18 | 60 |
| fable-5-1 | 4,871,869 | $7.79 | 962 | 43,462 | 4,604,854 | 222,591 | 05:31:43 | 31 |
| gemini-4-argon | 4,997,986 | $3.29 | 330,478 | 52,477 | 4,615,031 | 0 | 06:03:15 | 38 |
| kimi-k3-1-pro | 5,296,016 | $1.63 | 148,865 | 31,137 | 5,116,014 | 0 | 06:10:24 | 47 |
| deepseek-v4-1-flash-1017 | 5,296,388 | $0.05 | 106,812 | 33,480 | 5,156,096 | 0 | 06:35:35 | 55 |
| grok-4-7 | 5,547,695 | $3.38 | 188,269 | 59,074 | 5,300,352 | 0 | 06:25:23 | 49 |
| gpt-6-luna | 5,649,573 | $0.09 | 167,048 | 28,573 | 5,453,952 | 0 | 05:51:58 | 52 |
| fable-5-2 | 5,827,125 | $6.76 | 64 | 39,376 | 5,533,109 | 254,576 | 05:43:13 | 32 |
| qwen-3-8-max-0902 | 6,075,314 | $2.30 | 292,729 | 46,393 | 5,736,192 | 0 | 06:55:21 | 52 |
| opus-5-5 | 6,538,982 | $3.16 | 100 | 33,416 | 6,352,261 | 153,205 | 05:50:35 | 50 |
| minimax-m4 | 7,695,355 | $0.59 | 141,063 | 32,276 | 7,522,016 | 0 | 07:05:31 | 66 |
| haiku-5-5 | 8,016,862 | $0.67 | 98 | 71,575 | 7,712,135 | 233,054 | 06:44:18 | 49 |
| minimax-m3-1-flash | 8,552,925 | $0.17 | 186,533 | 34,104 | 8,332,288 | 0 | 06:20:44 | 63 |
| gemini-4-carbon | 9,251,810 | $5.71 | 650,793 | 69,983 | 8,531,034 | 0 | 06:23:44 | 40 |
| ergo-1-0 | 9,694,819 | $0.89 | 208 | 70,346 | 9,371,485 | 252,780 | 07:06:56 | 52 |
| qwen-4-max | 11,094,041 | $1.57 | 403,909 | 54,868 | 10,635,264 | 0 | 06:39:33 | 65 |

Each of the 25 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 25 of 28 cohort models produced final editions this date; gpt-6-2-astra, gpt-6-2-sol and inkling-2-small failed (their 6 attempt runs are reported separately below). Four collector rows (deepseek-v4-pro, glm-5-3, gemini-4-hydrogen, beam-1-0) carry no slug label and were bound by terminal-record session ID. There are no unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-argon | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| kimi-k3-1-pro | $1.63 | 47/47 |
| minimax-m4 | $0.59 | 66/66 |
| qwen-4-max | $1.57 | 65/65 |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.30 | 52/52 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 55/55 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.17 | 63/63 |
| beam-1-0 | $0.16 | 65/65 |
| ergo-1-0 | $0.81 | 52/52 |
| glm-5-4 | $0.89 | 24/24 |
| sonnet-5-5 | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.12 | 60/60 |
| glm-5-3 | $0.69 | 60/60 |

## Failed attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | error | 06:52:35 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-astra | error | 07:17:08 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-sol | error | 06:53:52 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| gpt-6-2-sol | error | 07:18:46 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| inkling-2-small | error | 07:16:48 | 1,778,193 | $0.09 | 85,434 | 9,815 | 1,682,944 | 0 |
| inkling-2-small | error | 07:25:26 | 1,880,795 | $0.09 | 95,536 | 8,619 | 1,776,640 | 0 |

gpt-6-2-astra and gpt-6-2-sol each failed twice with an OpenAI 400 model_not_in_accessible_catalog error (the gpt-6.2 models are not supported on the Codex ChatGPT-account route); their four attempt rows carry no per-call telemetry. inkling-2-small failed twice (upstream idle timeout, then an OpenClaw turn stop after 3 consecutive identical tool failures); both attempts carry usage and are priced on the verified card tiers with conservative maxima disclosed. These rows carry no edition, rank, score or consensus contribution. Attempt costs use the same pricing bases as the final editions; conservative upper estimates are shown where the serving tier is not determinable.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,019,986 |
| Output | 950,017 |
| Cache Read | 131,388,313 |
| Cache Write | 1,269,639 |
| Calls with available telemetry | 1127 |
| API estimate subtotal (25 final editions; tier-indeterminate models at disclosed upper bounds) | $50.73 |
| Recorded OpenRouter charges | $8.96 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 25 final editions of the 2026-12-12 cohort (partial batch: 25 of 28 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.30) matches the recorded OpenRouter charge. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 252,780 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.81 Global to $0.89 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.81 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.19), not observed billing; the recorded OpenRouter charge is $0.16. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) failed twice this date and produced no edition; its attempt usage is listed separately in the failed-attempts table. Its pricing basis (verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens) applies to those attempt rows; the serving provider is not determinable, so conservative maximum estimates are shown there. Cache-write is unpublished, not zero.
GPT-6.2 Astra and GPT-6.2 Sol failed before any generation and produced no telemetry; their pricing basis (verified snapshot, canonical keys gpt-6.2-astra and gpt-6.2-sol, Standard short at or below 272,000 prompt tokens and Standard long above per request, 30m/12h cache-write distinctions preserved) applies to future successful runs, not to these empty attempt rows.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5.4): the API-equivalent estimate of $0.89 exactly matches the recorded OpenRouter charge of $0.89 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded).

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 25 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 25 collected final runs bind one-to-one to the coordinator-selected final editions; 6 additional failed-attempt rows are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam, Inkling, Argon, Carbon and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-12T07:31:05-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $50.73. Recorded OpenRouter charges for the final editions: $8.96. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-12T07:06:56-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- GPT-6.2 Astra (2026-12-12T06:52:35-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Astra (2026-12-12T07:17:08-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Sol (2026-12-12T06:53:52-05:00): no per-call telemetry or native session binding available
- GPT-6.2 Sol (2026-12-12T07:18:46-05:00): no per-call telemetry or native session binding available
- Gemini 4 Argon (2026-12-12T06:03:15-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-12T06:23:44-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-12T07:16:48-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Inkling 2 Small (2026-12-12T07:25:26-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-12T06:55:21-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-12T07:14:10-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-12/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-12.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

