# Token Usage and Cost - 2026-12-22

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-1-terra | 1,364,226 | $0.20 | 98,267 | 7,912 | 1,258,047 | 0 | 05:48:39 | 19 |
| gpt-6-3-astra | 1,839,943 | $1.70 | 83,281 | 8,327 | 1,748,335 | 0 | 07:24:26 | 33 |
| gpt-6-luna | 1,880,005 | $0.03 | 106,370 | 11,573 | 1,762,062 | 0 | 05:52:45 | 25 |
| glm-5-4 | 1,915,835 | $0.68 | 102,588 | 16,255 | 1,796,992 | 0 | 06:57:48 | 27 |
| gemini-4-hydrogen | 2,255,041 | $0.66 | 145,760 | 38,066 | 2,071,215 | 0 | 06:59:48 | 27 |
| gemini-4-neon | 2,300,959 | $1.55 | 157,221 | 50,744 | 2,092,994 | 0 | 06:48:26 | 23 |
| beam-1-0 | 2,482,113 | $0.18 | 69,309 | 15,492 | 2,397,312 | 0 | 07:37:41 | 52 |
| fable-5-1 | 2,677,306 | $6.73 | 578 | 42,629 | 2,434,709 | 199,390 | 05:30:47 | 19 |
| gpt-6-1-sol | 2,866,171 | $0.72 | 134,145 | 17,826 | 2,714,200 | 0 | 05:39:35 | 28 |
| minimax-m3-1-flash | 3,377,618 | $0.08 | 98,606 | 21,412 | 3,257,600 | 0 | 06:14:32 | 39 |
| gemini-helium | 3,424,504 | $1.67 | 186,465 | 54,459 | 3,183,580 | 0 | 07:32:30 | 31 |
| sonnet-5-5 | 3,745,184 | $1.23 | 76 | 22,901 | 3,561,723 | 160,484 | 06:47:50 | 35 |
| glm-5-3 | 3,941,598 | $1.25 | 95,250 | 27,029 | 3,819,319 | 0 | 05:58:07 | 51 |
| gpt-6-astra | 4,004,442 | $6.68 | 205,996 | 16,851 | 3,781,595 | 0 | 05:30:48 | 30 |
| deepseek-v4-pro | 4,437,142 | $0.30 | 236,084 | 26,978 | 4,174,080 | 0 | 05:56:10 | 58 |
| kimi-k3-1-pro | 4,696,888 | $1.46 | 150,313 | 25,695 | 4,520,880 | 0 | 06:07:06 | 42 |
| fable-5-2 | 4,911,912 | $6.02 | 70 | 36,160 | 4,648,110 | 227,572 | 05:40:16 | 33 |
| haiku-5-5 | 5,303,378 | $0.41 | 92 | 57,980 | 5,071,839 | 173,467 | 06:52:46 | 46 |
| ergo-1-0 | 5,527,849 | $0.61 | 160 | 50,132 | 5,281,395 | 196,162 | 07:02:53 | 40 |
| grok-4-7 | 5,654,277 | $3.56 | 194,337 | 80,484 | 5,379,456 | 0 | 06:18:18 | 46 |
| inkling-2-small | 5,740,029 | $0.25 | 146,517 | 35,240 | 5,558,272 | 0 | 07:10:32 | 72 |
| gemini-4-carbon | 7,883,590 | $4.19 | 302,081 | 74,222 | 7,507,287 | 0 | 06:03:19 | 45 |
| opus-5-5 | 8,379,983 | $3.87 | 114 | 36,410 | 8,155,105 | 188,354 | 05:47:37 | 54 |
| deepseek-v4-1-flash-1214 | 9,101,408 | Unavailable | 138,067 | 57,229 | 8,906,112 | 0 | 06:34:40 | 70 |
| minimax-m4 | 9,782,435 | $0.77 | 163,267 | 50,712 | 9,568,456 | 0 | 07:23:32 | 70 |
| qwen-3-8-max-0902 | 10,472,487 | $3.67 | 370,806 | 69,681 | 10,032,000 | 0 | 07:05:51 | 80 |
| qwen-4-max | 11,458,570 | $1.62 | 383,274 | 66,784 | 11,008,512 | 0 | 06:24:29 | 67 |

Each of the 27 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 27 cohort models produced final editions this date and gemini-4-argon is retired / not scheduled from this date. No failed or skipped attempts exist this date.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| deepseek-v4-1-flash-1214 | $0.06 | 70/70 |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-3 | $0.93 | 51/51 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.73 | 42/42 |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.05 | 58/58 |
| ergo-1-0 | $0.55 | 40/40 |
| fable-5-1 | No per-token charge | Not applicable |
| glm-5-4 | $0.68 | 27/27 |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| inkling-2-small | $0.08 | 69/72 |
| qwen-3-8-max-0902 | $3.67 | 80/80 |
| qwen-4-max | $1.62 | 67/67 |
| beam-1-0 | $0.13 | 52/52 |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| minimax-m4 | $0.77 | 69/70 |
| opus-5-5 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.08 | 39/39 |
| gpt-6-3-astra | No per-token charge | Not applicable |

No failed, skipped or retried attempts exist this date: all 27 coordinator rows are terminal ok with final HTML editions, and the 27 collected runs bind one-to-one to those final editions.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,569,094 |
| Output | 1,019,183 |
| Cache Read | 125,691,187 |
| Cache Write | 1,145,429 |
| Calls with available telemetry | 1162 |
| API estimate subtotal (26 priced final editions of 27; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $50.08 |
| Recorded OpenRouter charges | $10.34 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 27 final editions of the 2026-12-22 cohort (full batch: 27 of 27; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 26 of 27 final editions and is labeled partial. The collector flags that the per-call token sum differs from the cron run usage aggregate for ergo-1-0, grok-4-7 and minimax-m4 this date; the per-call collection is used and each discrepancy is disclosed. gpt-6-3-astra telemetry resolved normally this date (no gap).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.67) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 196,162 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.55 matches the Global lower bound this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage. The collector also flags that the per-call sum differs from the cron run usage aggregate for Ergo this date; the per-call collection is used.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.18), not observed billing; the recorded OpenRouter charge is $0.13, which matches the lower tier bound this date, with the serving provider still not determinable. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.25) is displayed; the recorded OpenRouter charge of $0.08 matches the Cloudflare lower bound this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.Gemini Helium (gemini-helium) resolves through the verified 2026-12-19 snapshot (canonical key gemini-helium; Google direct Standard $1.50 uncached input / $7.50 output including thinking / $0.075 implicit cache read per million tokens). The service tier is not determinable from usage (Standard / Batch / Flex / Priority bounds recorded), so the conservative upper estimate is displayed and the lower bound is retained in the audit. Explicit caching is unsupported; the empty cache-write map is not a zero price.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $0.68 exactly matches the recorded OpenRouter charge of $0.68 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.25 against a recorded OpenRouter charge of $0.93; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis, and the collector flags that its per-call token sum differs from the cron run usage aggregate this date (per-call collection used). The collector also flags a per-call vs cron-aggregate difference for minimax-m4; the per-call collection is used and both are disclosed.
Coordinator pricing warnings this date: qwen-4-max and gemini-4-neon rate-card verification is older than 30 days. Rates are preserved as recorded from the collector-selected snapshot and the warnings are disclosed; pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 27 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 27 collected final runs bind one-to-one to the coordinator-selected final editions; no failed or skipped attempt rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-22T07:46:30-05:00. Pricing source: pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 of 27 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $50.08. Recorded OpenRouter charges for the final editions: $10.34. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-22T07:02:53-05:00): per-call sum differs from cron run usage
- Amazon Ergo 1.0 (2026-12-22T07:02:53-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-22T06:34:40-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-22T06:03:19-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-22T07:32:30-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Grok-4.7 (2026-12-22T06:18:18-05:00): per-call sum differs from cron run usage
- Inkling 2 Small (2026-12-22T07:10:32-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- MiniMax M4 (2026-12-22T07:23:32-05:00): per-call sum differs from cron run usage
- Qwen 3.8 Max 0902 (2026-12-22T07:05:51-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-22T07:37:41-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-21T080419866918Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- deepseek-v4-1-flash-1214: [unmatched](None)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-22/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-22.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

