# Token Usage and Cost - 2026-12-17

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,047,848 | $1.22 | 69,980 | 6,813 | 971,055 | 0 | 07:28:45 | 21 |
| gemini-4-neon | 2,064,003 | $1.32 | 149,123 | 39,493 | 1,875,387 | 0 | 06:44:49 | 22 |
| gpt-6-1-terra | 2,251,289 | $0.29 | 128,204 | 10,365 | 2,112,720 | 0 | 05:45:48 | 26 |
| gpt-6-luna | 2,388,483 | $0.04 | 110,490 | 13,044 | 2,264,949 | 0 | 05:50:58 | 29 |
| gemini-4-hydrogen | 2,462,089 | $0.70 | 152,524 | 40,777 | 2,268,788 | 0 | 06:56:58 | 29 |
| deepseek-v4-pro | 3,138,021 | $0.20 | 108,668 | 30,825 | 2,998,528 | 0 | 05:56:11 | 46 |
| glm-5-4 | 3,268,145 | $1.05 | 110,643 | 18,622 | 3,138,880 | 0 | 06:52:16 | 39 |
| glm-5-3 | 3,331,353 | $1.11 | 111,517 | 28,003 | 3,191,833 | 0 | 05:56:47 | 48 |
| beam-1-0 | 3,370,941 | $0.21 | 83,802 | 17,091 | 3,270,048 | 0 | 07:33:04 | 61 |
| gpt-6-astra | 3,648,263 | $6.03 | 192,370 | 13,362 | 3,442,531 | 0 | 05:30:40 | 30 |
| gpt-6-1-sol | 3,689,923 | $0.87 | 182,486 | 15,763 | 3,491,674 | 0 | 05:37:45 | 31 |
| minimax-m4 | 3,811,524 | $0.37 | 94,190 | 35,898 | 3,681,436 | 0 | 07:18:03 | 46 |
| sonnet-5-5 | 3,858,446 | $1.35 | 70 | 28,811 | 3,656,704 | 172,861 | 06:45:52 | 32 |
| kimi-k3-1-pro | 4,282,208 | $1.41 | 159,446 | 27,568 | 4,095,194 | 0 | 06:04:53 | 36 |
| fable-5-2 | 4,669,275 | $5.87 | 70 | 37,017 | 4,412,944 | 219,244 | 05:43:16 | 33 |
| haiku-5-5 | 4,996,715 | $0.36 | 92 | 55,506 | 4,771,859 | 169,258 | 06:50:33 | 46 |
| opus-5-5 | 5,082,188 | $3.04 | 78 | 32,123 | 4,871,888 | 178,099 | 05:50:20 | 36 |
| fable-5-1 | 6,130,937 | $11.27 | 866 | 58,279 | 5,726,117 | 345,675 | 05:30:40 | 28 |
| qwen-3-8-max-0902 | 6,518,949 | $2.44 | 297,391 | 50,294 | 6,171,264 | 0 | 07:02:08 | 63 |
| inkling-2-small | 7,630,595 | $0.31 | 175,257 | 36,458 | 7,418,880 | 0 | 07:14:01 | 80 |
| qwen-4-max | 7,853,445 | $1.97 | 818,708 | 72,049 | 6,962,688 | 0 | 06:20:28 | 41 |
| gemini-4-carbon | 7,859,053 | $4.00 | 298,386 | 65,257 | 7,495,410 | 0 | 06:03:47 | 43 |
| grok-4-7 | 8,185,003 | $5.41 | 206,054 | 80,965 | 7,897,984 | 0 | 06:22:21 | 57 |
| minimax-m3-1-flash | 8,945,398 | $0.19 | 149,444 | 59,698 | 8,736,256 | 0 | 06:10:20 | 73 |
| deepseek-v4-1-flash-1214 | 9,707,259 | Unavailable | 136,991 | 47,324 | 9,522,944 | 0 | 06:37:12 | 90 |
| ergo-1-0 | 13,788,552 | $1.14 | 208 | 67,144 | 13,376,034 | 345,166 | 07:03:08 | 52 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date (beam-1-0 on its successful retry; its failed first attempt is reported below) and gemini-4-argon is retired / not scheduled from this date. One collector retry row (the beam-1-0 first attempt, session 2c475db9) carries a session label and is reported separately. There are no other unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-neon | Not recorded | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-4 | $1.05 | 39/39 |
| minimax-m4 | $0.37 | 46/46 |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.97 | 41/41 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $2.44 | 63/63 |
| inkling-2-small | $0.27 | 78/80 |
| glm-5-3 | $0.55 | 48/48 |
| deepseek-v4-1-flash-1214 | $0.08 | 90/90 |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.19 | 73/73 |
| gpt-6-astra | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.88 | 36/36 |
| ergo-1-0 | $1.03 | 52/52 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.52 | 46/46 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| beam-1-0 | $0.17 | 61/61 |
| haiku-5-5 | No per-token charge | Not applicable |

## Failed and skipped attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| beam-1-0 | ok | 07:26:32 | 775,551 | $0.05 | 39,287 | 3,736 | 732,528 | 0 |

beam-1-0 errored on its first attempt (session 2c475db9, 07:26 ET, "no HTML produced", terminal failed record confirmed) and was retried within the same coordinator job; the retry (session f5399339) is the bound final edition and its usage and cost are included in the tables and totals above. The failed first attempt is reported in the table below; it carries no edition, rank, score or consensus contribution.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,737,058 |
| Output | 988,549 |
| Cache Read | 127,823,995 |
| Cache Write | 1,430,303 |
| Calls with available telemetry | 1138 |
| API estimate subtotal (25 priced final editions of 26; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $52.18 |
| Recorded OpenRouter charges | $9.53 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-17 cohort (full batch: 26 of 26, beam-1-0 included via its successful retry; gemini-4-argon retired).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.08 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 25 of 26 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.44) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 345,166 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.03 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.21), not observed billing; the recorded OpenRouter charge is $0.17. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.31) is displayed; the recorded OpenRouter charge of $0.27 falls between the Cloudflare lower bound ($0.27) and the conservative maximum, consistent with an undetermined provider mix. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.05 exactly matches the recorded OpenRouter charge of $1.05 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.11 against a recorded OpenRouter charge of $0.55; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions; 1 failed-attempt row (the beam-1-0 first attempt) is reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-17T07:39:34-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 of 26 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $52.18. Recorded OpenRouter charges for the final editions: $9.53. Pricing snapshot age at report date: 6 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-17T07:03:08-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-17T06:37:12-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-17T06:03:47-05:00): tier not determinable from usage (Standard)
- Grok-4.7 (2026-12-17T06:22:21-05:00): per-call sum differs from cron run usage
- Inkling 2 Small (2026-12-17T07:14:01-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-17T07:02:08-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-17T07:26:32-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- Reflection Beam 1.0 (2026-12-17T07:33:04-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- deepseek-v4-1-flash-1214: [unmatched](None)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-17/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-17.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

