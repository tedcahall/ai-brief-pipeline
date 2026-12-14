# Token Usage and Cost - 2026-12-14

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gemini-4-neon | 1,710,811 | $1.31 | 157,536 | 40,930 | 1,512,345 | 0 | 06:57:33 | 20 |
| gpt-6-1-terra | 2,254,058 | $0.25 | 99,972 | 9,190 | 2,144,896 | 0 | 05:45:45 | 31 |
| beam-1-0 | 2,611,568 | $0.16 | 66,012 | 15,396 | 2,530,160 | 0 | 08:01:43 | 57 |
| gpt-6-astra | 2,654,573 | $4.60 | 146,108 | 12,849 | 2,495,616 | 0 | 05:31:38 | 25 |
| gemini-4-hydrogen | 2,952,907 | $0.79 | 192,835 | 39,516 | 2,720,556 | 0 | 07:15:21 | 27 |
| glm-5-4 | 2,975,879 | $1.03 | 149,343 | 21,160 | 2,805,376 | 0 | 07:03:51 | 35 |
| gpt-6-1-sol | 3,023,877 | $0.72 | 139,111 | 15,902 | 2,868,864 | 0 | 05:38:09 | 28 |
| gpt-6-luna | 3,510,068 | $0.06 | 149,347 | 22,353 | 3,338,368 | 0 | 05:50:20 | 36 |
| kimi-k3-1-pro | 3,762,113 | $1.30 | 167,240 | 24,696 | 3,570,177 | 0 | 06:14:21 | 31 |
| sonnet-5-5 | 4,594,127 | $1.51 | 74 | 31,835 | 4,372,609 | 189,609 | 07:03:13 | 37 |
| fable-5-2 | 4,912,825 | $5.87 | 66 | 37,540 | 4,660,358 | 214,861 | 05:42:07 | 33 |
| glm-5-3 | 5,256,431 | $1.63 | 123,868 | 28,509 | 5,104,054 | 0 | 06:15:28 | 62 |
| fable-5-1 | 5,682,789 | $9.61 | 866 | 46,312 | 5,338,073 | 297,538 | 05:31:38 | 28 |
| gemini-4-argon | 5,757,571 | $3.82 | 421,583 | 54,054 | 5,281,934 | 0 | 05:58:51 | 42 |
| grok-4-7 | 6,014,655 | $4.15 | 246,883 | 75,356 | 5,692,416 | 0 | 06:35:45 | 43 |
| opus-5-5 | 6,161,596 | $3.16 | 94 | 37,690 | 5,972,626 | 151,186 | 05:49:10 | 47 |
| haiku-5-5 | 6,311,647 | $0.53 | 90 | 64,533 | 6,031,212 | 215,812 | 07:08:59 | 45 |
| gemini-4-carbon | 6,447,274 | $4.56 | 504,275 | 68,347 | 5,874,652 | 0 | 06:22:40 | 31 |
| inkling-2-small | 6,784,415 | $0.28 | 159,544 | 36,967 | 6,587,904 | 0 | 07:31:34 | 80 |
| ergo-1-0 | 7,113,901 | $0.72 | 184 | 59,129 | 6,837,468 | 217,120 | 07:12:33 | 46 |
| qwen-3-8-max-0902 | 8,614,593 | $3.39 | 458,068 | 76,013 | 8,080,512 | 0 | 07:20:41 | 64 |
| qwen-4-max | 8,719,552 | $1.58 | 413,683 | 94,413 | 8,211,456 | 0 | 06:36:22 | 54 |
| minimax-m4 | 9,074,823 | $0.68 | 142,906 | 38,653 | 8,893,264 | 0 | 07:45:31 | 80 |
| deepseek-v4-pro | 9,839,805 | $0.51 | 267,051 | 61,330 | 9,511,424 | 0 | 05:55:29 | 102 |
| deepseek-v4-1-flash-1017 | 12,265,610 | $0.09 | 161,707 | 57,311 | 12,046,592 | 0 | 06:50:15 | 90 |
| minimax-m3-1-flash | 19,882,249 | $0.42 | 226,386 | 152,375 | 19,503,488 | 0 | 06:19:08 | 90 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date. Two collector rows (minimax-m3-1-flash, beam-1-0) carry no slug label and were bound by terminal-record session ID. There are no unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| fable-5-2 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.81 | 31/31 |
| fable-5-1 | No per-token charge | Not applicable |
| glm-5-3 | $0.81 | 62/62 |
| grok-4-7 | Not recorded | Not applicable |
| qwen-4-max | $1.58 | 54/54 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| ergo-1-0 | $0.65 | 46/46 |
| glm-5-4 | $1.03 | 35/35 |
| deepseek-v4-1-flash-1017 | $0.09 | 90/90 |
| minimax-m4 | $0.68 | 80/80 |
| qwen-3-8-max-0902 | $3.39 | 64/64 |
| gemini-4-argon | Not recorded | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| inkling-2-small | $0.24 | 80/80 |
| deepseek-v4-pro | $1.76 | 102/102 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| beam-1-0 | $0.14 | 57/57 |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.42 | 90/90 |

## Failed attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| inkling-2-small | error | 07:20:13 | 2,456,911 | $0.11 | 103,043 | 12,492 | 2,341,376 | 0 |
| beam-1-0 | ok | 07:55:04 | 964,032 | $0.07 | 42,527 | 5,809 | 915,696 | 0 |

inkling-2-small failed once (upstream idle timeout, then an OpenClaw turn stop after 3 consecutive identical tool failures) before its successful retry, which is the bound final edition; beam-1-0 first attempt ended without producing HTML and was retried. Both attempt rows carry usage and are priced on the verified card tiers with conservative maxima disclosed. These rows carry no edition, rank, score or consensus contribution. Attempt costs use the same pricing bases as the final editions; conservative upper estimates are shown where the serving tier is not determinable.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 4,394,832 |
| Output | 1,222,359 |
| Cache Read | 151,986,400 |
| Cache Write | 1,286,126 |
| Calls with available telemetry | 1264 |
| API estimate subtotal (26 final editions; tier-indeterminate models at disclosed upper bounds) | $52.75 |
| Recorded OpenRouter charges | $11.61 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-14 cohort (full batch: all 26 cohort models).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.39) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with 217,120 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.65 Global to $0.72 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.65 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its four serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.16), not observed billing; the recorded OpenRouter charge is $0.14. Cache-write is unpublished, not zero; zero cache-write tokens were recorded. Its first no-HTML attempt (session 93e99394) is reported separately in the failed-attempts table.
Inkling 2 Small (inkling-2-small) succeeded on its second attempt this date; its first failed attempt (session bc64d22f, upstream idle timeout then a turn stop) is listed separately in the failed-attempts table. Its pricing basis (verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens) applies to both rows; the serving provider is not determinable, so conservative maximum estimates are shown. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Explicit caching is unsupported; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
Gemini 4 Argon and Gemini 4 Carbon use the current Standard rates effective December 1, 2026 from the verified snapshot (introductory rates ended November 30, 2026). Both resolve to a single Standard value this date. Argon is deprecated from December 15, 2026 with automatic routing to Carbon at Carbon rates; this run pre-dates that change.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5.4): the API-equivalent estimate of $1.03 exactly matches the recorded OpenRouter charge of $1.03 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded).

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions; 2 failed-attempt rows (the inkling-2-small and beam-1-0 first attempts) are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen and Neon Standard rates include thinking; Haiku tiers are resolved per request including cache tokens. Ergo, Beam, Inkling, Argon, Carbon and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier. Argon and Carbon resolved to single Standard values this date.
Collector generated: 2026-12-14T08:06:56-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $52.75. Recorded OpenRouter charges for the final editions: $11.61. Pricing snapshot age at report date: 3 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-14T07:12:33-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- Gemini 4 Argon (2026-12-14T05:58:51-05:00): tier not determinable from usage (Standard)
- Gemini 4 Carbon (2026-12-14T06:22:40-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-14T07:20:13-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Inkling 2 Small (2026-12-14T07:31:34-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-14T07:20:41-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-14T07:55:04-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- Reflection Beam 1.0 (2026-12-14T08:01:43-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- deepseek-v4-1-flash-1017: [deepseek-v4-1-flash-1017](https://api-docs.deepseek.com/quick_start/pricing/)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-argon: [gemini-4-argon](https://aistudio.google.com/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-14/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-14.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

