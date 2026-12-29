# Token Usage and Cost - 2026-12-29

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,194,548 | $1.45 | 88,100 | 7,573 | 1,098,875 | 0 | 07:25:09 | 23 |
| muse-glimmer-1-5 | 2,246,821 | $0.13 | 79,194 | 14,481 | 2,153,146 | 0 | 07:24:19 | 28 |
| gemini-4-neon | 2,305,220 | $1.40 | 151,285 | 41,766 | 2,112,169 | 0 | 06:53:27 | 26 |
| opus-5-6 | 2,719,749 | $2.99 | 36 | 24,480 | 2,444,359 | 250,874 | 07:14:07 | 16 |
| glm-5-3 | 2,758,994 | $0.93 | 98,197 | 25,445 | 2,635,352 | 0 | 06:09:29 | 43 |
| kimi-k3-1-pro | 3,144,605 | $1.11 | 146,586 | 22,648 | 2,975,371 | 0 | 06:04:01 | 28 |
| gpt-6-1-sol | 3,197,966 | $0.83 | 189,421 | 14,765 | 2,993,780 | 0 | 05:38:53 | 26 |
| glm-5-4 | 3,214,463 | $1.05 | 123,444 | 18,443 | 3,072,576 | 0 | 07:01:59 | 33 |
| muse-ember-1-1 | 3,261,507 | $0.02 | 131,010 | 17,561 | 3,112,936 | 0 | 07:56:04 | 35 |
| deepseek-v4-pro | 3,333,420 | $0.20 | 107,075 | 28,137 | 3,198,208 | 0 | 05:56:31 | 48 |
| beam-1-0 | 3,367,880 | $0.18 | 74,735 | 17,369 | 3,275,776 | 0 | 07:10:23 | 68 |
| gpt-6-1-terra | 3,619,183 | $0.37 | 134,762 | 12,463 | 3,471,958 | 0 | 05:46:25 | 35 |
| gpt-6-astra | 3,693,819 | $6.07 | 191,338 | 13,408 | 3,489,073 | 0 | 05:30:29 | 29 |
| sonnet-5-5 | 3,706,949 | $1.33 | 70 | 27,462 | 3,502,909 | 176,508 | 06:34:52 | 32 |
| sonnet-5-6 | 3,720,836 | $1.46 | 56 | 27,954 | 3,483,905 | 208,921 | 07:19:25 | 27 |
| gemini-helium | 3,742,915 | $2.05 | 336,672 | 51,245 | 3,354,998 | 0 | 07:31:10 | 31 |
| fable-5-2 | 4,740,111 | $5.77 | 64 | 31,157 | 4,482,256 | 226,634 | 05:42:45 | 30 |
| gemini-4-hydrogen | 5,140,810 | $1.16 | 233,064 | 59,150 | 4,848,596 | 0 | 07:36:54 | 39 |
| fable-5-1 | 5,479,637 | $9.28 | 930 | 55,755 | 5,163,116 | 259,836 | 05:30:30 | 30 |
| haiku-5-5 | 5,754,373 | $0.45 | 90 | 51,686 | 5,513,506 | 189,091 | 06:40:17 | 45 |
| opus-5-5 | 6,081,154 | $3.24 | 96 | 33,893 | 5,874,406 | 172,759 | 05:49:03 | 44 |
| gemini-4-carbon | 6,373,053 | $4.16 | 376,361 | 73,680 | 5,923,012 | 0 | 06:14:57 | 38 |
| minimax-m4 | 7,076,607 | $0.59 | 172,392 | 36,419 | 6,867,796 | 0 | 07:00:53 | 62 |
| grok-4-7 | 7,368,372 | $4.29 | 193,361 | 57,315 | 7,117,696 | 0 | 06:13:49 | 59 |
| minimax-m3-1-flash | 7,563,759 | $0.16 | 162,005 | 39,706 | 7,362,048 | 0 | 06:08:14 | 57 |
| ergo-1-0 | 8,432,312 | $0.72 | 216 | 53,897 | 8,183,313 | 194,886 | 07:06:49 | 54 |
| qwen-3-8-max-0902 | 8,707,623 | $3.10 | 362,223 | 49,464 | 8,295,936 | 0 | 06:46:44 | 65 |
| deepseek-v4-1-flash-1214 | 8,965,683 | Unavailable | 160,987 | 47,960 | 8,756,736 | 0 | 06:26:33 | 68 |
| gpt-6-luna | 9,118,400 | $0.13 | 197,690 | 41,103 | 8,879,607 | 0 | 05:52:43 | 66 |
| hy-4-1-flash | 9,190,647 | $0.04 (card-resolved) | 550,016 | 31,863 | 8,608,768 | 0 | 07:43:31 | 69 |
| inkling-2-small | 9,473,744 | $0.38 | 183,997 | 51,219 | 9,238,528 | 0 | 07:15:43 | 96 |
| qwen-4-max | 10,287,657 | $1.34 | 231,166 | 68,907 | 9,987,584 | 0 | 06:36:25 | 70 |

Each of the 32 final HTML editions binds one-to-one to its coordinator terminal-record session. Full cohort: all 32 scheduled cohort models produced final editions this date with no failed or retried attempts; gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| qwen-4-max | $1.34 | 70/70 |
| gemini-helium | Not recorded | Not applicable |
| glm-5-4 | $0.89 | 33/33 |
| minimax-m4 | $0.59 | 61/62 |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $3.10 | 65/65 |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.16 | 57/57 |
| opus-5-6 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| hy-4-1-flash | $0.04 | 69/69 |
| grok-4-7 | Not recorded | Not applicable |
| muse-ember-1-1 | $0.02 | 35/35 |
| muse-glimmer-1-5 | $0.13 | 28/28 |
| sonnet-5-6 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| beam-1-0 | $0.17 | 68/68 |
| glm-5-3 | $0.23 | 43/43 |
| gpt-6-luna | No per-token charge | Not applicable |
| inkling-2-small | $0.11 | 95/96 |
| ergo-1-0 | $0.65 | 54/54 |
| kimi-k3-1-pro | $0.70 | 28/28 |
| gpt-6-3-astra | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.06 | 68/68 |
| deepseek-v4-pro | $0.43 | 48/48 |

All 32 cohort rows are terminal with final HTML. The 32 collected final runs bind one-to-one to those editions by terminal-record session ID. No failed-attempt rows and no unbound collector rows exist this date; every row binds to a coordinator attempt.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,676,639 |
| Output | 1,148,374 |
| Cache Read | 161,478,295 |
| Cache Write | 1,679,509 |
| Calls with available telemetry | 1420 |
| API estimate subtotal (31 priced final editions of 32; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $56.38 |
| Recorded OpenRouter charges | $8.60 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, haiku-5-5, opus-5-6, sonnet-5-5, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 32 final editions of the 2026-12-29 cohort (full cohort, 32 of 32; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.06 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 31 of 32 final editions and is labeled partial. No per-call vs cron-aggregate token mismatches were flagged this date (cron_usage_check exact for all non-claude-code rows; claude-code rows use the session-log basis).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.10) is conservative and equals the recorded OpenRouter charge of $3.10 this date.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens (194,886 this date) priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.65 Global to $0.72 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.65 equals the Global-bound low this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave, DigitalOcean and Together). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.18), not observed billing; the recorded OpenRouter charge of $0.17 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare, Fireworks and Together ($0.15/$0.50/$0.03 Cloudflare; $0.30/$1.00/$0.03 Fireworks and Together per million tokens). The serving provider is not determinable, so the conservative maximum estimate ($0.38) is displayed; the recorded OpenRouter charge is $0.11 and equals the Cloudflare-bound low this date (95 of 96 calls carried a recorded charge). Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Gemini 4 Carbon is priced from the verified card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($4.16) is a single-tier value this date (the collector carries it as an equal-bounds range) and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard / Batch / Flex / Priority tiers; tier not determinable, upper estimate $2.05 displayed, lower bound $0.57). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 86a0fa4115632146...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.04) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.04 is shown on its own basis and matches to the cent. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.05 appears against a recorded OpenRouter charge of $0.89 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $0.93 against a recorded OpenRouter charge of $0.23.
DeepSeek V4 Pro resolved through its verified card identity this date (off-peak tier selected from call times in UTC) to an estimate of $0.20 against a recorded OpenRouter charge of $0.43; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate of $1.11 shown against its recorded charge of $0.70.
muse-ember-1-1 (meta/muse-ember-1.1, OpenRouter / Meta tier) and muse-glimmer-1-5 (meta/muse-glimmer-1.5, OpenRouter / Inworld tier) are cohort members resolved through the verified 2026-12-27 card from the Ted-approved pricing handoffs (single tier each; no other provider rates substituted). Their estimates ($0.02 and $0.13) equal their recorded OpenRouter charges this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Both bases are kept separate.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs. Codex-route models (gpt-6-astra, gpt-6-luna, gpt-6-1-sol, gpt-6-1-terra, gpt-6-3-astra) are subscription-backed with no per-token charge; estimates are API-equivalent only.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 2 day(s), earlier-date fallback used: True; no 2026-12-29 card exists yet). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27); pricing verification passed (33 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 32 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 32 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-29T08:02:03-05:00. Pricing source: pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 33, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (31 of 32 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $56.38. Recorded OpenRouter charges for the final editions: $8.60. Pricing snapshot age at report date: 2 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-29T07:06:49-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-29T06:26:33-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-29T06:14:57-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-29T07:31:10-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-29T07:43:31-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-29T07:15:43-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-29T06:46:44-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-29T07:10:23-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T125848837513Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- opus-5-6: [claude-opus-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- muse-ember-1-1: [muse-ember-1-1](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1/endpoints)
- muse-glimmer-1-5: [muse-glimmer-1-5](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)
- sonnet-5-6: [claude-sonnet-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-1-flash-1214: [unmatched]()
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-29/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-29.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

