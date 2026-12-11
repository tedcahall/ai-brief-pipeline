# Token Usage and Cost - 2026-12-11

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-2-astra | 910,115 | $1.91 | 176,668 | 5,127 | 728,320 | 0 | 06:46:31 | 19 |
| gpt-6-1-terra | 1,732,716 | $0.21 | 80,923 | 8,401 | 1,643,392 | 0 | 05:43:16 | 29 |
| gpt-6-astra | 2,036,660 | $3.36 | 107,818 | 7,178 | 1,921,664 | 0 | 05:31:41 | 25 |
| gemini-4-hydrogen | 2,296,929 | $0.66 | 172,053 | 32,014 | 2,092,862 | 0 | 06:30:18 | 25 |
| gemini-4-neon | 2,624,190 | $1.41 | 170,574 | 35,798 | 2,417,818 | 0 | 06:56:48 | 29 |
| gpt-6-2-sol | 2,859,099 | $1.02 | 310,885 | 14,454 | 2,533,760 | 0 | 06:49:59 | 32 |
| sonnet-5-5 | 3,003,941 | $1.12 | 58 | 20,344 | 2,823,940 | 159,599 | 06:22:37 | 29 |
| gpt-6-1-sol | 3,415,694 | $0.79 | 155,404 | 15,874 | 3,244,416 | 0 | 05:35:52 | 29 |
| fable-5-1 | 3,748,004 | $7.98 | 674 | 41,587 | 3,454,145 | 251,598 | 05:31:41 | 22 |
| beam-1-0 | 3,885,895 | $0.23 | 78,699 | 19,372 | 3,787,824 | 0 | 07:10:00 | 73 |
| glm-5-3 | 3,942,608 | $1.32 | 174,447 | 24,054 | 3,744,107 | 0 | 06:16:45 | 46 |
| haiku-5-5 | 4,343,527 | $0.37 | 68 | 42,385 | 4,123,338 | 177,736 | 06:26:05 | 34 |
| minimax-m3-1-flash | 4,378,507 | $0.10 | 166,843 | 19,408 | 4,192,256 | 0 | 06:02:11 | 39 |
| kimi-k3-1-pro | 4,390,761 | $1.42 | 158,943 | 25,962 | 4,205,856 | 0 | 05:56:53 | 36 |
| grok-4-7 | 4,587,734 | $2.96 | 198,238 | 67,576 | 4,321,920 | 0 | 06:05:40 | 39 |
| glm-5-4 | 4,619,421 | $1.47 | 163,551 | 19,902 | 4,435,968 | 0 | 07:04:08 | 39 |
| gemini-4-argon | 4,819,062 | $3.13 | 317,944 | 48,446 | 4,452,672 | 0 | 05:59:15 | 39 |
| gpt-6-luna | 5,139,037 | $0.08 | 148,721 | 30,956 | 4,959,360 | 0 | 05:47:19 | 55 |
| minimax-m4 | 5,261,500 | $0.45 | 116,145 | 33,335 | 5,112,020 | 0 | 07:01:32 | 56 |
| qwen-4-max | 5,410,186 | $1.13 | 410,832 | 45,754 | 4,953,600 | 0 | 06:29:15 | 49 |
| fable-5-2 | 5,646,591 | $6.51 | 66 | 34,386 | 5,358,403 | 253,736 | 05:43:07 | 33 |
| gemini-4-carbon | 5,747,106 | $2.96 | 298,016 | 34,409 | 5,414,681 | 0 | 06:20:46 | 35 |
| opus-5-5 | 6,264,436 | $3.25 | 82 | 30,954 | 6,055,743 | 177,657 | 05:49:20 | 41 |
| deepseek-v4-1-flash-1017 | 6,795,944 | $0.06 | 102,324 | 35,572 | 6,658,048 | 0 | 06:15:48 | 79 |
| qwen-3-8-max-0902 | 10,974,182 | $4.04 | 409,766 | 101,568 | 10,462,848 | 0 | 06:34:31 | 81 |
| ergo-1-0 | 15,577,976 | $1.15 | 252 | 63,246 | 15,192,822 | 321,656 | 07:10:26 | 63 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 26 of 28 cohort models produced final editions this date; deepseek-v4-pro and inkling-2-small failed (their 4 attempt runs are reported separately below). The beam-1-0 collector row carries no slug label and was bound by terminal-record session ID. There are no unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| qwen-3-8-max-0902 | $4.04 | 81/81 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| deepseek-v4-1-flash-1017 | $0.04 | 79/79 |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.89 | 36/36 |
| minimax-m4 | $0.45 | 55/56 |
| qwen-4-max | $1.13 | 49/49 |
| gpt-6-luna | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gemini-4-argon | Not recorded | Not applicable |
| glm-5-4 | $1.47 | 39/39 |
| gpt-6-2-astra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.10 | 39/39 |
| ergo-1-0 | $1.05 | 63/63 |
| gpt-6-2-sol | No per-token charge | Not applicable |
| beam-1-0 | $0.21 | 73/73 |
| glm-5-3 | $0.99 | 46/46 |

## Failed attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| deepseek-v4-pro | error | 05:55:01 | 73,058 | $0.02 | 28,174 | 2,388 | 42,496 | 0 |
| deepseek-v4-pro | ok | 07:14:10 | 3,151,803 | $0.26 | 163,307 | 46,032 | 2,942,464 | 0 |
| inkling-2-small | error | 07:20:40 | 1,323,886 | $0.07 | 78,650 | 9,268 | 1,235,968 | 0 |
| inkling-2-small | error | 07:31:25 | 1,657,235 | $0.08 | 89,881 | 10,874 | 1,556,480 | 0 |

deepseek-v4-pro attempt 1 failed with a provider incomplete/malformed tool call; attempt 2 finished without producing HTML. inkling-2-small failed with an upstream idle timeout (504) and then an OpenClaw turn stop after 3 consecutive identical tool failures. These rows carry no edition, rank, score or consensus contribution. Attempt costs use the same pricing bases as the final editions; conservative upper estimates are shown where the serving tier is not determinable.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,919,994 |
| Output | 858,062 |
| Cache Read | 118,291,783 |
| Cache Write | 1,341,982 |
| Calls with available telemetry | 1076 |
| API estimate subtotal (26 final editions; tier-indeterminate models at disclosed upper bounds) | $49.11 |
| Recorded OpenRouter charges | $10.37 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-11 cohort (partial batch: 26 of 28 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate matches the recorded OpenRouter charge. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule). Amazon Ergo 1.0 displays the upper of its two Bedrock regional bounds. xAI per-call billed charges are not recorded. Cache-write pricing/TTL gaps and unverifiable tier selections remain in the collector audit.
GPT-6.2 Astra and GPT-6.2 Sol are priced from the verified snapshot (canonical keys gpt-6.2-astra and gpt-6.2-sol), with Standard short tiers at or below 272,000 prompt tokens per request and Standard long above; 30m/12h cache-write distinctions are preserved and neither predecessor pricing is substituted.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.4699 exactly matches the recorded OpenRouter charge of $1.4699 (163,551 input x 1.40 + 19,902 output x 4.40 + 4,435,968 cache read x 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 278,785 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.9844 Global to $1.0829 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.9844 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-09 card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.2329), not observed billing; the recorded OpenRouter charge is $0.2062. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) failed twice this date and produced no edition; its attempt usage is listed separately in the failed-attempts table. Its pricing basis (verified 2026-12-09 card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens) applies to those attempt rows; the serving provider is not determinable, so conservative maximum estimates are shown there. Cache-write is unpublished, not zero.

*Pricing uses the collector-selected snapshot (pricing/2026-12-10T223504100602Z/api-pricing.json, as of 2026-12-10); pricing verification passed (24 files checked) and the collector records pricing_fallback_used=True. The snapshot is a legacy-format hash-verified wrapper containing bytes identical to the 2026-12-09T073131846871Z card (SHA-256 56854a1d...f5a411d, chain-verified over the 2026-12-05 baseline with all prior entries preserved). Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions; 4 additional failed-attempt rows are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam and Inkling tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-11T07:36:53-05:00. Pricing source: pricing/2026-12-10T223504100602Z/api-pricing.json, as of 2026-12-10; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 24, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $49.11. Recorded OpenRouter charges for the final editions: $10.37. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-11T07:10:26-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- Gemini 4 Argon (2026-12-11T05:59:15-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-11T06:20:46-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-11T07:20:40-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Inkling 2 Small (2026-12-11T07:31:25-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-11T06:34:31-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-11T07:10:00-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-10T223504100602Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-2-astra: [gpt-6.2-astra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-2-sol: [gpt-6.2-sol](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-11/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-11.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

