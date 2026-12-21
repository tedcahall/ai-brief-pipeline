# Token Usage and Cost - 2026-12-21

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gemini-4-neon | 1,961,741 | $1.38 | 155,134 | 43,241 | 1,763,366 | 0 | 07:22:48 | 23 |
| gpt-6-1-terra | 2,092,417 | $0.26 | 118,816 | 8,975 | 1,964,626 | 0 | 05:51:53 | 25 |
| gemini-4-hydrogen | 2,726,252 | $0.78 | 203,332 | 38,062 | 2,484,858 | 0 | 07:23:34 | 27 |
| gpt-6-1-sol | 3,399,081 | $0.82 | 178,327 | 14,631 | 3,206,123 | 0 | 05:43:35 | 28 |
| gpt-6-astra | 3,640,075 | $5.79 | 154,660 | 15,465 | 3,469,950 | 0 | 05:30:57 | 34 |
| gemini-helium | 3,880,636 | $1.76 | 207,144 | 52,932 | 3,620,560 | 0 | 08:17:03 | 31 |
| fable-5-2 | 3,897,238 | $5.65 | 58 | 33,299 | 3,639,544 | 224,337 | 05:44:09 | 27 |
| beam-1-0 | 3,990,393 | $0.27 | 88,889 | 20,672 | 3,880,832 | 0 | 08:12:23 | 70 |
| minimax-m3-1-flash | 4,161,905 | $0.10 | 150,949 | 26,956 | 3,984,000 | 0 | 06:25:54 | 38 |
| fable-5-1 | 4,484,241 | $8.95 | 738 | 48,580 | 4,161,470 | 273,453 | 05:30:58 | 24 |
| glm-5-4 | 4,485,101 | $1.42 | 149,638 | 19,495 | 4,315,968 | 0 | 07:32:25 | 46 |
| sonnet-5-5 | 4,778,783 | $1.48 | 86 | 29,324 | 4,568,079 | 181,294 | 07:07:51 | 40 |
| minimax-m4 | 4,803,241 | $0.43 | 124,456 | 30,245 | 4,648,540 | 0 | 08:01:12 | 53 |
| gemini-4-carbon | 5,388,474 | $4.06 | 333,141 | 86,849 | 4,968,484 | 0 | 06:25:01 | 43 |
| kimi-k3-1-pro | 5,495,782 | $1.75 | 188,953 | 31,659 | 5,275,170 | 0 | 06:17:37 | 38 |
| qwen-3-8-max-0902 | 5,717,714 | $2.19 | 190,662 | 74,828 | 5,452,224 | 0 | 07:27:33 | 70 |
| inkling-2-small | 5,717,742 | $0.28 | 270,818 | 39,692 | 5,407,232 | 0 | 07:57:39 | 75 |
| opus-5-5 | 5,798,441 | $3.14 | 98 | 34,734 | 5,597,698 | 165,911 | 05:50:45 | 46 |
| grok-4-7 | 6,408,704 | $3.98 | 199,661 | 66,579 | 6,142,464 | 0 | 06:32:34 | 51 |
| deepseek-v4-pro | 6,657,600 | $0.41 | 311,991 | 32,137 | 6,313,472 | 0 | 05:57:45 | 76 |
| glm-5-3 | 6,926,314 | $2.04 | 107,193 | 28,508 | 6,790,613 | 0 | 06:19:01 | 79 |
| haiku-5-5 | 7,546,048 | $0.63 | 100 | 71,223 | 7,232,813 | 241,912 | 07:13:50 | 50 |
| qwen-4-max | 11,177,227 | $1.67 | 405,025 | 77,034 | 10,695,168 | 0 | 06:54:51 | 82 |
| ergo-1-0 | 12,068,739 | $1.16 | 180 | 58,566 | 11,585,434 | 424,559 | 07:43:07 | 52 |
| deepseek-v4-1-flash-1214 | 13,142,883 | Unavailable | 169,614 | 63,957 | 12,909,312 | 0 | 06:49:16 | 110 |
| gpt-6-luna | 15,425,883 | $0.20 | 243,086 | 51,815 | 15,130,982 | 0 | 05:56:33 | 94 |
| gpt-6-3-astra | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | 08:09:49 | Unavailable |

Each of the 27 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 27 cohort models produced final editions this date and gemini-4-argon is retired / not scheduled from this date. No failed or skipped attempts exist this date.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-helium | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.07 | 100/110 |
| qwen-4-max | $1.67 | 72/82 |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| glm-5-3 | $1.53 | 79/79 |
| kimi-k3-1-pro | $0.87 | 38/38 |
| qwen-3-8-max-0902 | $2.19 | 56/70 |
| gemini-4-neon | Not recorded | Not applicable |
| glm-5-4 | $1.42 | 45/46 |
| minimax-m4 | $0.43 | 49/53 |
| opus-5-5 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| ergo-1-0 | $1.16 | 45/52 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.43 | 67/76 |
| inkling-2-small | $0.28 | 70/75 |
| minimax-m3-1-flash | $0.10 | 37/38 |
| gpt-6-astra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| beam-1-0 | $0.20 | 70/70 |
| gpt-6-1-terra | No per-token charge | Not applicable |

No failed, skipped or retried attempts exist this date: all 27 coordinator rows are terminal ok with final HTML editions, and the 27 collected runs bind one-to-one to those final editions.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,952,749 |
| Output | 1,099,458 |
| Cache Read | 149,208,982 |
| Cache Write | 1,511,466 |
| Calls with available telemetry | 1332 |
| API estimate subtotal (25 priced final editions of 27; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 and gpt-6-3-astra cost unavailable and excluded; totals partial) | $50.60 |
| Recorded OpenRouter charges | $11.36 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 27 final editions of the 2026-12-21 cohort (full batch: 27 of 27; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.07 is shown separately and its tokens remain in the totals. gpt-6-3-astra has no usable per-call telemetry this date (codex thread id not uniquely found; usage counters unavailable), so its API-equivalent cost is unavailable and its token row shows Unavailable rather than an estimate. The API estimate subtotal therefore covers 25 of 27 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.19) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 424,559 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.16 matches the US upper bound this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.27), not observed billing; the recorded OpenRouter charge is $0.20. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.28) is displayed; the recorded OpenRouter charge of $0.28 matches the upper bound this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.Gemini Helium (gemini-helium) resolves through the verified 2026-12-19 snapshot (canonical key gemini-helium; Google direct Standard $1.50 uncached input / $7.50 output including thinking / $0.075 implicit cache read per million tokens). The service tier is not determinable from usage (Standard / Batch / Flex / Priority bounds recorded), so the conservative upper estimate is displayed and the lower bound is retained in the audit. Explicit caching is unsupported; the empty cache-write map is not a zero price.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.42 exactly matches the recorded OpenRouter charge of $1.42 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). The collector flags that the per-call sum differs from the cron run usage aggregate for GLM-5.4 this date; the per-call collection is used and the discrepancy is disclosed. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $2.04 against a recorded OpenRouter charge of $1.53; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
The collector flags the recorded OpenRouter charge for inkling-2-small as incomplete this date (openrouter_runs_incomplete); the recorded value is shown as collected and is not treated as a complete billed amount. Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Coordinator pricing warnings this date: qwen-4-max and gemini-4-neon rate-card verification is older than 30 days. Rates are preserved as recorded from the collector-selected snapshot and the warnings are disclosed; pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 27 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 27 collected final runs bind one-to-one to the coordinator-selected final editions; no failed or skipped attempt rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-21T08:28:37-05:00. Pricing source: pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 of 27 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $50.60. Recorded OpenRouter charges for the final editions: $11.36. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-21T07:43:07-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-21T06:49:16-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- GLM-5.4 (2026-12-21T07:32:25-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-21T06:25:01-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-21T08:17:03-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Inkling 2 Small (2026-12-21T07:57:39-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-21T07:27:33-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-21T08:12:23-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- gpt-6-3-astra (2026-12-21T08:09:49-05:00): codex thread id not uniquely found (2)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-21T080419866918Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-1-flash-1214: [unmatched](None)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-3-astra: [unmatched](None)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-21/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-21.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

