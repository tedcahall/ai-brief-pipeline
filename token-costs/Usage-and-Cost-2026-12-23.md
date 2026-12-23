# Token Usage and Cost - 2026-12-23

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,208,325 | $1.37 | 78,247 | 7,280 | 1,122,798 | 0 | 07:08:42 | 22 |
| gpt-6-1-terra | 1,397,555 | $0.20 | 97,580 | 8,211 | 1,291,764 | 0 | 05:48:25 | 20 |
| gemini-4-hydrogen | 1,880,799 | $0.61 | 151,500 | 34,482 | 1,694,817 | 0 | 06:59:56 | 21 |
| gemini-4-neon | 2,107,906 | $1.39 | 157,648 | 42,211 | 1,908,047 | 0 | 06:43:15 | 21 |
| kimi-k3-1-pro | 2,231,147 | $0.83 | 118,928 | 17,713 | 2,094,506 | 0 | 06:07:33 | 25 |
| glm-5-4 | 2,502,857 | $0.85 | 120,166 | 15,651 | 2,367,040 | 0 | 06:51:33 | 29 |
| fable-5-1 | 2,750,459 | $6.91 | 578 | 36,729 | 2,490,848 | 222,304 | 05:30:33 | 19 |
| beam-1-0 | 2,787,472 | $0.19 | 68,635 | 15,989 | 2,702,848 | 0 | 07:34:39 | 59 |
| gpt-6-1-sol | 2,841,962 | $0.71 | 142,482 | 15,944 | 2,683,536 | 0 | 05:39:31 | 27 |
| gpt-6-luna | 3,072,846 | $0.05 | 100,236 | 22,497 | 2,950,113 | 0 | 07:23:01 | 36 |
| ergo-1-0 | 3,442,894 | $0.45 | 120 | 33,354 | 3,242,118 | 167,302 | 06:57:40 | 30 |
| haiku-5-5 | 3,709,237 | $0.30 | 72 | 46,935 | 3,508,072 | 154,158 | 06:54:34 | 36 |
| opus-5-5 | 4,073,198 | $2.51 | 74 | 29,817 | 3,901,048 | 142,259 | 05:46:10 | 34 |
| gemini-helium | 4,078,241 | $1.85 | 212,383 | 56,189 | 3,809,669 | 0 | 07:15:20 | 31 |
| sonnet-5-5 | 4,441,907 | $1.36 | 80 | 28,814 | 4,251,007 | 162,006 | 06:49:17 | 39 |
| gpt-6-astra | 4,461,497 | $7.06 | 203,520 | 15,669 | 4,242,308 | 0 | 05:30:34 | 32 |
| fable-5-2 | 4,600,443 | $5.58 | 68 | 31,681 | 4,353,703 | 214,991 | 05:39:31 | 32 |
| grok-4-7 | 4,607,387 | $2.83 | 161,962 | 51,313 | 4,394,112 | 0 | 06:19:13 | 48 |
| gemini-4-carbon | 4,772,493 | $3.49 | 291,637 | 71,942 | 4,408,914 | 0 | 06:05:48 | 28 |
| glm-5-3 | 5,269,801 | $1.63 | 129,735 | 26,623 | 5,113,443 | 0 | 05:56:52 | 59 |
| inkling-2-small | 6,092,587 | $0.25 | 138,791 | 34,052 | 5,919,744 | 0 | 07:02:42 | 77 |
| minimax-m3-1-flash | 6,582,913 | $0.16 | 272,740 | 49,437 | 6,260,736 | 0 | 06:12:13 | 66 |
| deepseek-v4-pro | 6,830,924 | $0.44 | 355,986 | 31,162 | 6,443,776 | 0 | 05:53:27 | 76 |
| qwen-3-8-max-0902 | 7,603,172 | $2.73 | 313,848 | 49,388 | 7,239,936 | 0 | 07:04:49 | 60 |
| minimax-m4 | 8,177,610 | $0.64 | 127,106 | 43,756 | 8,006,748 | 0 | 07:19:50 | 76 |
| deepseek-v4-1-flash-1214 | 10,263,253 | Unavailable | 154,870 | 52,191 | 10,056,192 | 0 | 06:33:43 | 82 |
| qwen-4-max | 12,265,218 | $1.59 | 285,503 | 77,507 | 11,902,208 | 0 | 06:25:12 | 64 |

Each of the 27 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 27 cohort models produced final editions this date and gemini-4-argon is retired / not scheduled from this date. One earlier gpt-6-luna attempt failed with no HTML produced and was retried successfully; its telemetry is listed separately below and is not part of the final-edition tables or totals.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| ergo-1-0 | $0.41 | 30/30 |
| opus-5-5 | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| qwen-4-max | $1.59 | 64/64 |
| glm-5-3 | $0.41 | 59/59 |
| kimi-k3-1-pro | $0.42 | 25/25 |
| minimax-m3-1-flash | $0.16 | 66/66 |
| qwen-3-8-max-0902 | $2.73 | 60/60 |
| deepseek-v4-1-flash-1214 | $0.06 | 82/82 |
| gemini-4-carbon | Not recorded | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| minimax-m4 | $0.64 | 74/76 |
| gemini-helium | Not recorded | Not applicable |
| glm-5-4 | $0.85 | 29/29 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| deepseek-v4-pro | $1.30 | 76/76 |
| sonnet-5-5 | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| inkling-2-small | $0.08 | 77/77 |
| beam-1-0 | $0.14 | 59/59 |

All 27 coordinator rows are terminal ok with final HTML editions, and the 27 collected final runs bind one-to-one to those editions. The 28th collected row is the superseded failed gpt-6-luna attempt, disclosed separately below.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,684,495 |
| Output | 946,537 |
| Cache Read | 118,360,051 |
| Cache Write | 1,063,020 |
| Calls with available telemetry | 1149 |
| API estimate subtotal (26 priced final editions of 27; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $45.99 |
| Recorded OpenRouter charges | $8.79 |

## Superseded failed attempt (gpt-6-luna)

The coordinator recorded one failed gpt-6-luna attempt (run cron-request.010d72f8-6071-44bc-92e2-42094d880a80, session 178a1d56-3464-4e34-8c48-4a765f88ed0e, 2026-12-23T10:52:56Z to 10:56:31Z, error: no HTML produced); a successful retry under run cron-request.ebd39005-32c4-481b-869f-fb07f2fd7d2f produced the final edition. The collector preserved the failed attempt per-call telemetry: 14 calls, 85,218 uncached input / 6,278 output / 721,111 cache read / 0 cache write tokens, API-equivalent estimate $0.02; no recorded OpenRouter charge (subscription route). This attempt is excluded from the final-edition tables, the API subtotal and the recorded-charge totals above.

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 27 final editions of the 2026-12-23 cohort (full batch: 27 of 27; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 26 of 27 final editions and is labeled partial. No per-call vs cron-aggregate token differences were flagged this date (22 runs compare exact; the five Claude Code collected runs and the superseded luna attempt have no cron aggregate comparison). gpt-6-3-astra telemetry resolved normally this date (no gap).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.73) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 167,302 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.41 matches the Global lower bound this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage. The per-call collection matches the cron run usage aggregate exactly this date.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.19), not observed billing; the recorded OpenRouter charge is $0.14, which matches the lower tier bound this date, with the serving provider still not determinable. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.25) is displayed; the recorded OpenRouter charge of $0.08 matches the Cloudflare lower bound this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date (post-December-1 Standard rates on the 2026-12-21 card). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.Gemini Helium (gemini-helium) resolves through the verified 2026-12-19 snapshot (canonical key gemini-helium; Google direct Standard $1.50 uncached input / $7.50 output including thinking / $0.075 implicit cache read per million tokens). The service tier is not determinable from usage (Standard / Batch / Flex / Priority bounds recorded), so the conservative upper estimate is displayed and the lower bound is retained in the audit. Explicit caching is unsupported; the empty cache-write map is not a zero price.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $0.85 exactly matches the recorded OpenRouter charge of $0.85 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.63 against a recorded OpenRouter charge of $0.41; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis. Its per-call token sum matches the cron run usage aggregate exactly this date.
No coordinator pricing staleness warnings were issued this date: the collector used a 2-day-old verified card (2026-12-21 snapshot, earlier-date fallback applied because no newer card was available at collection time). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 27 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 27 collected final runs bind one-to-one to the coordinator-selected final editions; one additional collected row is the superseded failed gpt-6-luna attempt, disclosed separately above. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-23T07:43:45-05:00. Pricing source: pricing/2026-12-21T080419866918Z/api-pricing.json, as of 2026-12-21; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 of 27 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $45.99. Recorded OpenRouter charges for the final editions: $8.79. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-23T06:57:40-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-23T06:33:43-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-23T06:05:48-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-23T07:15:20-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Inkling 2 Small (2026-12-23T07:02:42-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-23T07:04:49-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-23T07:34:39-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-21T080419866918Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- deepseek-v4-1-flash-1214: [unmatched](None)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-23/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-23.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

