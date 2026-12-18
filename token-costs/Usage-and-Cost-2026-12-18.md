# Token Usage and Cost - 2026-12-18

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,210,434 | $1.35 | 75,390 | 7,312 | 1,127,732 | 0 | 07:15:01 | 23 |
| gemini-4-neon | 1,745,707 | $1.19 | 136,022 | 36,321 | 1,573,364 | 0 | 06:49:02 | 20 |
| gpt-6-1-terra | 1,794,143 | $0.23 | 96,318 | 9,151 | 1,688,674 | 0 | 05:45:36 | 24 |
| gpt-6-astra | 2,092,039 | $4.10 | 149,162 | 13,493 | 1,929,384 | 0 | 05:30:56 | 22 |
| glm-5-4 | 2,126,546 | $0.76 | 113,258 | 17,960 | 1,995,328 | 0 | 06:56:01 | 29 |
| sonnet-5-5 | 2,570,487 | $1.07 | 58 | 24,376 | 2,400,137 | 145,916 | 06:49:33 | 27 |
| fable-5-1 | 3,008,840 | $8.09 | 578 | 53,953 | 2,718,871 | 235,438 | 05:30:54 | 19 |
| kimi-k3-1-pro | 3,163,817 | $1.12 | 137,820 | 24,744 | 3,001,253 | 0 | 06:05:56 | 31 |
| gemini-4-hydrogen | 3,361,219 | $0.79 | 208,584 | 31,825 | 3,120,810 | 0 | 06:59:09 | 27 |
| fable-5-2 | 3,559,928 | $5.05 | 58 | 28,401 | 3,328,402 | 203,067 | 05:43:15 | 27 |
| beam-1-0 | 4,070,115 | $0.25 | 97,077 | 20,462 | 3,952,576 | 0 | 07:35:26 | 62 |
| gpt-6-1-sol | 4,113,336 | $0.95 | 209,124 | 13,883 | 3,890,329 | 0 | 05:38:07 | 29 |
| deepseek-v4-pro | 4,298,012 | $0.33 | 299,362 | 25,018 | 3,973,632 | 0 | 05:55:33 | 57 |
| haiku-5-5 | 4,485,943 | $0.38 | 76 | 49,546 | 4,254,918 | 181,403 | 06:53:44 | 38 |
| glm-5-3 | 4,572,490 | $1.41 | 112,015 | 23,419 | 4,437,056 | 0 | 06:06:46 | 46 |
| opus-5-5 | 4,947,778 | $2.91 | 82 | 33,570 | 4,753,806 | 160,320 | 05:49:11 | 38 |
| grok-4-7 | 5,462,532 | $3.40 | 187,028 | 70,384 | 5,205,120 | 0 | 06:20:26 | 42 |
| inkling-2-small | 6,721,187 | $0.28 | 150,205 | 34,278 | 6,536,704 | 0 | 07:09:34 | 72 |
| deepseek-v4-1-flash-1214 | 6,777,014 | Unavailable | 162,230 | 49,408 | 6,565,376 | 0 | 06:32:52 | 56 |
| gemini-4-carbon | 7,055,477 | $4.25 | 311,978 | 83,613 | 6,659,886 | 0 | 06:13:47 | 37 |
| qwen-4-max | 7,336,284 | $1.19 | 304,764 | 59,616 | 6,971,904 | 0 | 06:32:17 | 60 |
| minimax-m4 | 7,879,864 | $0.62 | 129,514 | 40,954 | 7,709,396 | 0 | 07:23:27 | 71 |
| qwen-3-8-max-0902 | 8,167,529 | $2.98 | 327,593 | 63,552 | 7,776,384 | 0 | 07:04:30 | 79 |
| ergo-1-0 | 8,556,791 | $0.82 | 180 | 55,775 | 8,238,367 | 262,469 | 07:01:29 | 45 |
| gpt-6-luna | 8,769,694 | $0.13 | 240,078 | 44,369 | 8,485,247 | 0 | 05:50:23 | 55 |
| minimax-m3-1-flash | 9,875,268 | $0.21 | 214,478 | 62,134 | 9,598,656 | 0 | 06:10:36 | 78 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date (all 26 on their first and only dispatch this date) and gemini-4-argon is retired / not scheduled from this date. There are no failed, skipped or unbound collection rows this date.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| fable-5-2 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| inkling-2-small | $0.24 | 72/72 |
| minimax-m3-1-flash | $0.21 | 78/78 |
| deepseek-v4-1-flash-1214 | $0.05 | 56/56 |
| qwen-4-max | $1.19 | 60/60 |
| glm-5-4 | $0.76 | 29/29 |
| haiku-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| minimax-m4 | $0.62 | 70/71 |
| deepseek-v4-pro | $0.98 | 57/57 |
| ergo-1-0 | $0.74 | 45/45 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.70 | 31/31 |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $2.98 | 79/79 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| beam-1-0 | $0.20 | 62/62 |
| gpt-6-luna | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| glm-5-3 | $0.68 | 46/46 |

## Failed and skipped attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|

beam-1-0 errored on its first attempt (session 2c475db9, 07:26 ET, "no HTML produced", terminal failed record confirmed) and was retried within the same coordinator job; the retry (session f5399339) is the bound final edition and its usage and cost are included in the tables and totals above. The failed first attempt is reported in the table below; it carries no edition, rank, score or consensus contribution.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,663,032 |
| Output | 977,517 |
| Cache Read | 121,893,312 |
| Cache Write | 1,188,613 |
| Calls with available telemetry | 1114 |
| API estimate subtotal (25 priced final editions of 26; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $43.83 |
| Recorded OpenRouter charges | $9.34 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-18 cohort (full batch: 26 of 26; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.05 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 25 of 26 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.98) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 262,469 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.74 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04 (input rate updated on the Dec 18 verified card from $0.30); DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.25), not observed billing; the recorded OpenRouter charge is $0.20. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.28) is displayed; the recorded OpenRouter charge of $0.24 matches the Cloudflare lower bound ($0.24) this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $0.76 exactly matches the recorded OpenRouter charge of $0.76 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.41 against a recorded OpenRouter charge of $0.68; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.

*Pricing uses the collector-selected snapshot (pricing/2026-12-18T081000971115Z/api-pricing.json, as of 2026-12-18); pricing verification passed (25 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions; no failed or skipped attempt rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-18T07:41:42-05:00. Pricing source: pricing/2026-12-18T081000971115Z/api-pricing.json, as of 2026-12-18; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 25, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 of 26 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $43.83. Recorded OpenRouter charges for the final editions: $9.34. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-18T07:01:29-05:00): per-call sum differs from cron run usage
- Amazon Ergo 1.0 (2026-12-18T07:01:29-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-18T06:32:52-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-18T06:13:47-05:00): tier not determinable from usage (Standard)
- Inkling 2 Small (2026-12-18T07:09:34-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-18T07:04:30-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-18T07:35:26-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-18T081000971115Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- deepseek-v4-1-flash-1214: [unmatched](None)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-18/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-18.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

