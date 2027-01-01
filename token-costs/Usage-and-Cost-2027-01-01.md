# Token Usage and Cost - 2027-01-01

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 983,784 | $1.19 | 68,883 | 6,903 | 907,998 | 0 | 07:07:59 | 20 |
| gemini-4-neon | 1,913,804 | $1.36 | 137,844 | 45,724 | 1,730,236 | 0 | 06:35:41 | 22 |
| muse-glimmer-1-5 | 2,168,000 | $0.12 | 75,664 | 15,594 | 2,076,742 | 0 | 07:39:08 | 31 |
| muse-ember-1-1 | 2,244,760 | $0.02 | 109,087 | 15,293 | 2,120,380 | 0 | 07:34:44 | 28 |
| beam-1-0 | 2,669,472 | $0.15 | 71,653 | 14,331 | 2,583,488 | 0 | 07:24:43 | 55 |
| gpt-6-1-sol | 2,931,559 | $0.79 | 180,891 | 15,922 | 2,734,746 | 0 | 05:37:33 | 24 |
| haiku-5-5 | 2,977,535 | $0.09 | 94 | 49,538 | 2,739,679 | 188,224 | 06:52:33 | 47 |
| gemini-helium | 3,024,575 | $1.69 | 176,283 | 61,894 | 2,786,398 | 0 | 07:12:40 | 27 |
| kimi-k3-1-pro | 3,261,476 | $1.12 | 154,601 | 18,875 | 3,088,000 | 0 | 06:06:30 | 29 |
| glm-5-4 | 3,285,224 | $1.10 | 124,070 | 24,130 | 3,137,024 | 0 | 06:42:43 | 35 |
| sonnet-5-5 | 3,323,632 | $1.24 | 68 | 28,364 | 3,135,537 | 159,663 | 06:47:47 | 32 |
| glm-5-3 | 3,473,467 | $1.13 | 101,707 | 26,867 | 3,344,893 | 0 | 05:53:31 | 50 |
| fable-5-2 | 3,572,883 | $5.07 | 56 | 31,481 | 3,344,935 | 196,411 | 05:42:07 | 27 |
| fable-5-1 | 3,664,175 | $9.14 | 610 | 53,738 | 3,329,295 | 280,532 | 05:30:25 | 20 |
| gpt-6-astra | 3,717,639 | $6.00 | 180,175 | 13,393 | 3,524,071 | 0 | 05:30:25 | 30 |
| opus-5-6 | 3,822,913 | $3.73 | 40 | 29,764 | 3,488,304 | 304,805 | 07:29:04 | 18 |
| sonnet-5-6 | 3,966,472 | $1.45 | 54 | 24,880 | 3,735,896 | 205,642 | 07:34:44 | 26 |
| opus-5-5 | 4,599,963 | $2.68 | 78 | 29,215 | 4,419,596 | 151,074 | 05:48:28 | 36 |
| gemini-4-carbon | 4,890,525 | $3.67 | 264,377 | 85,229 | 4,540,919 | 0 | 06:00:32 | 30 |
| gpt-6-1-terra | 4,938,381 | $0.47 | 158,253 | 14,517 | 4,765,611 | 0 | 05:45:36 | 42 |
| gemini-4-hydrogen | 5,032,891 | $1.27 | 232,380 | 75,006 | 4,725,505 | 0 | 07:18:37 | 37 |
| hy-4-1-flash | 6,040,360 | $0.02 (card-resolved) | 151,821 | 28,635 | 5,859,904 | 0 | 07:26:11 | 61 |
| gpt-6-luna | 6,822,678 | $0.11 | 174,021 | 52,050 | 6,596,607 | 0 | 07:37:55 | 51 |
| deepseek-v4-pro | 7,029,090 | $0.44 | 326,941 | 40,261 | 6,661,888 | 0 | 05:54:56 | 88 |
| grok-4-7 | 7,177,394 | $6.06 | 217,554 | 74,464 | 6,885,376 | 0 | 06:24:23 | 49 |
| qwen-3-8-max-0902 | 7,681,585 | $2.80 | 318,091 | 55,974 | 7,307,520 | 0 | 06:59:39 | 61 |
| deepseek-v4-1-flash-1214 | 7,762,563 | Unavailable | 121,422 | 45,365 | 7,595,776 | 0 | 06:40:43 | 72 |
| inkling-2-small | 9,071,454 | $0.36 | 184,995 | 38,331 | 8,848,128 | 0 | 07:01:34 | 78 |
| minimax-m3-1-flash | 11,712,820 | $0.27 | 257,048 | 108,636 | 11,347,136 | 0 | 06:10:04 | 72 |
| minimax-m4 | 11,978,325 | $0.86 | 194,330 | 38,859 | 11,745,136 | 0 | 07:14:52 | 97 |
| ergo-1-0 | 13,235,146 | $1.13 | 248 | 99,194 | 12,860,521 | 275,183 | 06:48:01 | 62 |
| qwen-4-max | 14,209,646 | $1.75 | 324,051 | 71,835 | 13,813,760 | 0 | 06:19:24 | 66 |

Each of the 32 final HTML editions binds one-to-one to its coordinator terminal-record session. Full cohort: all 32 scheduled cohort models produced final editions this date with no failed or retried attempts; gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| minimax-m4 | $0.86 | 97/97 |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.27 | 72/72 |
| qwen-4-max | $1.75 | 66/66 |
| sonnet-5-6 | No per-token charge | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.80 | 61/61 |
| fable-5-2 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| kimi-k3-1-pro | $0.56 | 29/29 |
| sonnet-5-5 | No per-token charge | Not applicable |
| hy-4-1-flash | $0.02 | 61/61 |
| deepseek-v4-1-flash-1214 | $0.05 | 72/72 |
| gpt-6-astra | No per-token charge | Not applicable |
| muse-glimmer-1-5 | $0.12 | 31/31 |
| opus-5-6 | No per-token charge | Not applicable |
| inkling-2-small | $0.36 | 78/78 |
| glm-5-3 | $0.28 | 50/50 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| ergo-1-0 | $1.13 | 62/62 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| glm-5-4 | $0.93 | 35/35 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.20 | 88/88 |
| muse-ember-1-1 | $0.02 | 28/28 |
| haiku-5-5 | No per-token charge | Not applicable |
| beam-1-0 | $0.14 | 55/55 |

All 32 cohort rows are terminal with final HTML. The 32 selected final runs bind one-to-one to those editions by terminal-record session ID. The collector also recorded one earlier same-day attempt of the same coordinator job (the gpt-6-luna attempt 1 at 05:52 ET, which failed after 30 seconds with no HTML produced) whose session differs from the coordinator-selected terminal attempt 2; it is excluded from the tables and totals with its tokens retained only in the raw collection.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,307,390 |
| Output | 1,334,262 |
| Cache Read | 165,781,005 |
| Cache Write | 1,761,534 |
| Calls with available telemetry | 1423 |
| API estimate subtotal (31 priced final editions of 32; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $57.26 |
| Recorded OpenRouter charges | $10.49 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, haiku-5-5, opus-5-6, sonnet-5-5, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 32 final editions of the 2027-01-01 cohort (full cohort, 32 of 32; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Per-call vs cron-aggregate usage mismatches were flagged this date for the bound final runs of beam-1-0, minimax-m4 (per-call sum differs from cron run usage); the per-call counters from the transcripts are used for the estimates and the mismatches are disclosed rather than silently reconciled.

Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.05 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 31 of 32 final editions and is labeled partial. One per-call vs cron-aggregate token mismatch was flagged this date (gpt-6-luna, disclosed above; claude-code rows use the session-log basis).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.80) is conservative and equals the recorded OpenRouter charge of $2.80 this date.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens (275,183 this date) priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($1.03 Global to $1.13 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $1.13 equals the US upper bound this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave, DigitalOcean and Together on the saved card). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.15), not observed billing; the recorded OpenRouter charge of $0.14 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare, Fireworks and Together ($0.15/$0.50/$0.03 Cloudflare; $0.30/$1.00/$0.03 Fireworks and Together per million tokens). The serving provider is not determinable, so the conservative maximum estimate ($0.36) is displayed; the recorded OpenRouter charge is $0.36 and equals the conservative maximum bound this date (all 78/78 calls carried a recorded charge). Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Gemini 4 Carbon is priced from the verified card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($3.67) is a single-tier value this date (the collector carries it as an equal-bounds range) and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard / Batch / Flex / Priority tiers; tier not determinable, upper estimate $1.69 displayed, lower bound $0.47). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 86a0fa4115632146...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.02 is shown on its own basis and matches to the cent. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.10 appears against a recorded OpenRouter charge of $0.93 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.13 against a recorded OpenRouter charge of $0.28.
DeepSeek V4 Pro resolved through its verified card identity this date (off-peak tier selected from call times in UTC) to an estimate of $0.44 against a recorded OpenRouter charge of $1.20; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date. Kimi K3.1 Pro resolved to a single-tier estimate of $1.12 shown against its recorded charge of $0.56.
muse-ember-1-1 (meta/muse-ember-1.1, OpenRouter / Meta tier) and muse-glimmer-1-5 (meta/muse-glimmer-1.5, OpenRouter / Inworld tier) are cohort members resolved through the verified 2026-12-27 card from the Ted-approved pricing handoffs (single tier each; no other provider rates substituted). Their estimates ($0.02 and $0.12) equal their recorded OpenRouter charges this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Both bases are kept separate.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs. Codex-route models (gpt-6-astra, gpt-6-luna, gpt-6-1-sol, gpt-6-1-terra, gpt-6-3-astra) are subscription-backed with no per-token charge; estimates are API-equivalent only.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 5 day(s), earlier-date fallback used: True; no card newer than 2026-12-27 exists as of this report date). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27); pricing verification passed (33 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 32 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 32 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2027-01-01T08:03:35-05:00. Pricing source: pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 33, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (31 of 32 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $57.26. Recorded OpenRouter charges for the final editions: $10.49. Pricing snapshot age at report date: 5 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2027-01-01T06:48:01-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2027-01-01T06:40:43-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2027-01-01T06:00:32-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2027-01-01T07:12:40-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2027-01-01T07:26:11-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2027-01-01T07:01:34-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- MiniMax M4 (2027-01-01T07:14:52-05:00): per-call sum differs from cron run usage
- Qwen 3.8 Max 0902 (2027-01-01T06:59:39-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2027-01-01T07:24:43-05:00): per-call sum differs from cron run usage
- Reflection Beam 1.0 (2027-01-01T07:24:43-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T125848837513Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- sonnet-5-6: [claude-sonnet-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- deepseek-v4-1-flash-1214: [unmatched]()
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- muse-glimmer-1-5: [muse-glimmer-1-5](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)
- opus-5-6: [claude-opus-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- muse-ember-1-1: [muse-ember-1-1](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2027-01-01/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2027-01-01.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

