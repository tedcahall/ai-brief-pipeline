# Token Usage and Cost - 2026-12-15

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-1-terra | 1,166,059 | $0.18 | 90,803 | 7,295 | 1,067,961 | 0 | 05:45:16 | 17 |
| gpt-6-3-astra | 1,235,656 | $1.38 | 78,732 | 7,379 | 1,149,545 | 0 | 07:00:21 | 23 |
| gemini-4-neon | 1,372,193 | $1.14 | 133,359 | 37,141 | 1,201,693 | 0 | 06:32:15 | 16 |
| gpt-6-luna | 2,158,920 | $0.04 | 104,482 | 17,611 | 2,036,827 | 0 | 07:04:17 | 29 |
| beam-1-0 | 2,672,427 | $0.17 | 64,712 | 15,283 | 2,592,432 | 0 | 07:09:24 | 60 |
| gpt-6-1-sol | 2,741,591 | $0.70 | 157,626 | 12,776 | 2,571,189 | 0 | 05:37:54 | 26 |
| gpt-6-astra | 2,831,842 | $4.86 | 159,724 | 12,059 | 2,660,059 | 0 | 05:30:46 | 25 |
| kimi-k3-1-pro | 2,945,664 | $1.01 | 136,582 | 17,992 | 2,791,090 | 0 | 06:03:14 | 28 |
| gemini-4-hydrogen | 3,040,097 | $1.00 | 313,494 | 44,373 | 2,682,230 | 0 | 06:37:05 | 29 |
| sonnet-5-5 | 3,040,705 | $1.18 | 62 | 25,004 | 2,854,465 | 161,174 | 06:25:32 | 29 |
| fable-5-2 | 3,299,641 | $4.69 | 58 | 28,890 | 3,088,633 | 182,060 | 05:40:23 | 27 |
| fable-5-1 | 3,301,287 | $7.89 | 578 | 41,019 | 3,005,438 | 254,252 | 05:30:49 | 19 |
| glm-5-4 | 4,151,795 | $1.33 | 135,612 | 22,263 | 3,993,920 | 0 | 06:37:48 | 43 |
| minimax-m3-1-flash | 4,289,085 | $0.10 | 122,482 | 25,803 | 4,140,800 | 0 | 06:09:33 | 41 |
| minimax-m4 | 4,436,467 | $0.40 | 104,890 | 31,685 | 4,299,892 | 0 | 06:59:00 | 53 |
| opus-5-5 | 4,631,636 | $2.59 | 84 | 28,817 | 4,462,444 | 140,291 | 05:46:06 | 39 |
| glm-5-3 | 4,636,918 | $1.43 | 111,200 | 22,734 | 4,502,984 | 0 | 05:52:32 | 58 |
| deepseek-v4-pro | 5,311,931 | $0.33 | 232,736 | 33,179 | 5,046,016 | 0 | 05:51:17 | 64 |
| gemini-4-carbon | 5,906,126 | $4.09 | 545,991 | 42,058 | 5,318,077 | 0 | 06:01:10 | 35 |
| haiku-5-5 | 6,235,315 | $0.49 | 96 | 62,829 | 5,986,244 | 186,146 | 06:30:47 | 48 |
| qwen-3-8-max-0902 | 7,930,877 | $2.84 | 311,623 | 54,070 | 7,565,184 | 0 | 06:42:09 | 74 |
| inkling-2-small | 8,020,928 | $0.32 | 163,837 | 37,315 | 7,819,776 | 0 | 06:53:12 | 84 |
| deepseek-v4-1-flash-1214 | 9,193,560 | Unavailable | 163,237 | 42,291 | 8,988,032 | 0 | 06:14:14 | 70 |
| ergo-1-0 | 9,646,282 | $0.86 | 192 | 56,189 | 9,321,602 | 268,299 | 06:44:26 | 48 |
| qwen-4-max | 14,533,791 | $1.94 | 465,714 | 64,365 | 14,003,712 | 0 | 06:14:58 | 72 |

Each of the 25 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 25 of 26 cohort models produced final editions this date; grok-4-7 failed before dispatch (see below) and gemini-4-argon is retired / not scheduled from this date. One collector retry row (gpt-6-luna first attempt) carries a session label and is reported separately; two collector rows with no session are the grok-4-7 scheduler skips. There are no other unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-neon | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.10 | 41/41 |
| fable-5-2 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.05 | 70/70 |
| fable-5-1 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.84 | 74/74 |
| qwen-4-max | $1.94 | 72/72 |
| ergo-1-0 | $0.78 | 48/48 |
| sonnet-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $1.33 | 43/43 |
| haiku-5-5 | No per-token charge | Not applicable |
| minimax-m4 | $0.40 | 51/53 |
| gpt-6-astra | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| inkling-2-small | $0.28 | 83/84 |
| glm-5-3 | $0.71 | 58/58 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.01 | 64/64 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.51 | 28/28 |
| beam-1-0 | $0.14 | 60/60 |
| gpt-6-luna | No per-token charge | Not applicable |

## Failed and skipped attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| gpt-6-luna | ok | 05:48:44 | 761,415 | $0.02 | 69,839 | 6,378 | 685,198 | 0 |
| grok-4-7 | skipped (pre-dispatch) | 06:13:17 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| grok-4-7 | skipped (pre-dispatch) | 07:10:54 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |

gpt-6-luna produced no HTML on its first attempt and was retried; the retry (session e0f8b70d) is the bound final edition. The failed first attempt carries usage (69,839 uncached input / 6,378 output tokens) and is priced like the final edition on the same subscription-backed basis (no per-token charge; API-equivalent estimate $0.02). grok-4-7 was never dispatched: the scheduler twice skipped the queued manual run with "trigger condition not met" (the two no-session rows above), so no worker session, tokens or cost exist for it; usage is unavailable, not zero. These rows carry no edition, rank, score or consensus contribution.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,597,906 |
| Output | 790,420 |
| Cache Read | 113,150,245 |
| Cache Write | 1,192,222 |
| Calls with available telemetry | 1057 |
| API estimate subtotal (24 priced final editions; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $40.95 |
| Recorded OpenRouter charges | $10.08 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 25 final editions of the 2026-12-15 cohort (partial batch: 25 of 26; grok-4-7 pre-dispatch skip, gemini-4-argon retired).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.05 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 24 of 25 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.84) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 268,299 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.78 Global to $0.86 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.78 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.17), not observed billing; the recorded OpenRouter charge is $0.14. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.32) is displayed; the recorded OpenRouter charge of $0.28 matches the Cloudflare lower bound. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.33 exactly matches the recorded OpenRouter charge of $1.33 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.43 against a recorded OpenRouter charge of $0.71; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 25 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 25 collected final runs bind one-to-one to the coordinator-selected final editions; 1 failed-attempt row (the gpt-6-luna first attempt) and 2 no-session scheduler-skip rows (grok-4-7) are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-15T07:13:32-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (24 of 25 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $40.95. Recorded OpenRouter charges for the final editions: $10.08. Pricing snapshot age at report date: 4 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-15T06:44:26-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-15T06:14:14-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-15T06:01:10-05:00): tier not determinable from usage (Standard)
- Grok-4.7 (2026-12-15T06:13:17-05:00): run has no session (failed before start)
- Grok-4.7 (2026-12-15T07:10:54-05:00): run has no session (failed before start)
- Inkling 2 Small (2026-12-15T06:53:12-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-15T06:42:09-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-15T07:09:24-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- deepseek-v4-1-flash-1214: [unmatched](None)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-15/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-15.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

