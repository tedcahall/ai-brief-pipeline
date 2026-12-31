# Token Usage and Cost - 2026-12-31

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,638,498 | $1.63 | 84,827 | 8,282 | 1,545,389 | 0 | 06:52:04 | 29 |
| gpt-6-1-terra | 1,918,520 | $0.25 | 104,588 | 11,412 | 1,802,520 | 0 | 05:45:09 | 24 |
| muse-ember-1-1 | 2,430,435 | $0.02 | 106,563 | 18,348 | 2,305,524 | 0 | 07:16:07 | 34 |
| gemini-4-neon | 2,433,507 | $1.62 | 158,983 | 54,091 | 2,220,433 | 0 | 06:30:26 | 24 |
| kimi-k3-1-pro | 2,626,810 | $0.92 | 118,609 | 18,605 | 2,489,596 | 0 | 06:00:34 | 30 |
| muse-glimmer-1-5 | 2,683,327 | $0.15 | 92,593 | 15,354 | 2,575,380 | 0 | 07:07:40 | 33 |
| beam-1-0 | 3,325,517 | $0.19 | 77,077 | 21,368 | 3,227,072 | 0 | 06:57:25 | 64 |
| gpt-6-1-sol | 3,341,557 | $0.85 | 179,802 | 17,517 | 3,144,238 | 0 | 05:37:19 | 28 |
| gpt-6-astra | 3,345,948 | $5.81 | 199,872 | 13,659 | 3,132,417 | 0 | 05:30:25 | 26 |
| haiku-5-5 | 3,360,584 | $0.11 | 100 | 58,630 | 3,062,687 | 239,167 | 06:29:17 | 50 |
| gemini-helium | 3,610,709 | $2.10 | 275,471 | 67,841 | 3,267,397 | 0 | 06:56:01 | 30 |
| fable-5-2 | 3,630,729 | $5.19 | 62 | 32,608 | 3,397,899 | 200,160 | 05:41:39 | 29 |
| glm-5-4 | 3,669,136 | $1.18 | 122,715 | 21,045 | 3,525,376 | 0 | 06:37:15 | 38 |
| opus-5-6 | 3,743,674 | $3.36 | 46 | 28,290 | 3,452,313 | 263,025 | 06:59:12 | 21 |
| sonnet-5-5 | 3,795,471 | $1.28 | 76 | 28,584 | 3,609,065 | 157,746 | 06:24:46 | 36 |
| glm-5-3 | 3,943,945 | $1.28 | 106,940 | 32,935 | 3,804,070 | 0 | 05:50:32 | 55 |
| fable-5-1 | 3,995,788 | $8.68 | 738 | 51,452 | 3,684,759 | 258,839 | 05:30:24 | 24 |
| sonnet-5-6 | 4,012,110 | $1.52 | 54 | 29,056 | 3,769,254 | 213,746 | 07:03:41 | 26 |
| opus-5-5 | 4,638,520 | $2.72 | 80 | 28,748 | 4,452,891 | 156,801 | 05:47:47 | 37 |
| deepseek-v4-pro | 4,700,686 | $0.25 | 129,351 | 31,687 | 4,539,648 | 0 | 05:53:21 | 66 |
| gemini-4-hydrogen | 5,606,716 | $1.27 | 261,566 | 63,830 | 5,281,320 | 0 | 07:02:08 | 34 |
| gpt-6-luna | 5,614,709 | $0.10 | 261,229 | 44,763 | 5,308,717 | 0 | 07:08:55 | 46 |
| grok-4-7 | 5,781,259 | $3.53 | 185,648 | 66,011 | 5,529,600 | 0 | 06:07:24 | 48 |
| gemini-4-carbon | 6,555,282 | $4.30 | 337,134 | 86,112 | 6,132,036 | 0 | 05:57:43 | 40 |
| hy-4-1-flash | 6,812,916 | $0.02 (card-resolved) | 146,562 | 31,026 | 6,635,328 | 0 | 07:08:18 | 70 |
| deepseek-v4-1-flash-1214 | 6,820,730 | Unavailable | 147,596 | 50,926 | 6,622,208 | 0 | 06:18:32 | 52 |
| minimax-m3-1-flash | 7,001,116 | $0.14 | 167,769 | 29,507 | 6,803,840 | 0 | 06:03:26 | 51 |
| qwen-3-8-max-0902 | 8,326,696 | $3.01 | 310,806 | 66,322 | 7,949,568 | 0 | 06:35:37 | 65 |
| inkling-2-small | 8,494,225 | $0.34 | 160,031 | 41,330 | 8,292,864 | 0 | 06:47:35 | 89 |
| qwen-4-max | 9,447,876 | $1.35 | 284,482 | 68,226 | 9,095,168 | 0 | 06:17:28 | 49 |
| ergo-1-0 | 9,528,115 | $0.99 | 168 | 75,074 | 9,134,166 | 318,707 | 06:41:27 | 42 |
| minimax-m4 | 10,134,585 | $0.82 | 210,233 | 49,360 | 9,874,992 | 0 | 06:50:12 | 73 |

Each of the 32 final HTML editions binds one-to-one to its coordinator terminal-record session. Full cohort: all 32 scheduled cohort models produced final editions this date with no failed or retried attempts; gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| gemini-helium | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| kimi-k3-1-pro | $0.58 | 30/30 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-neon | Not recorded | Not applicable |
| glm-5-4 | $1.00 | 38/38 |
| minimax-m3-1-flash | $0.14 | 51/51 |
| minimax-m4 | $0.82 | 73/73 |
| muse-glimmer-1-5 | $0.15 | 33/33 |
| grok-4-7 | Not recorded | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| opus-5-6 | No per-token charge | Not applicable |
| ergo-1-0 | $0.90 | 42/42 |
| hy-4-1-flash | $0.02 | 70/70 |
| qwen-4-max | $1.35 | 49/49 |
| sonnet-5-5 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.05 | 52/52 |
| qwen-3-8-max-0902 | $3.01 | 65/65 |
| sonnet-5-6 | No per-token charge | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| glm-5-3 | $0.32 | 55/55 |
| muse-ember-1-1 | $0.02 | 34/34 |
| inkling-2-small | $0.34 | 89/89 |
| gpt-6-luna | No per-token charge | Not applicable |
| beam-1-0 | $0.17 | 64/64 |
| deepseek-v4-pro | $0.70 | 66/66 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |

All 32 cohort rows are terminal with final HTML. The 32 selected final runs bind one-to-one to those editions by terminal-record session ID. The collector also recorded one earlier same-day attempt of the same coordinator job (a gpt-6-luna attempt at 05:49 ET) whose session differs from the coordinator-selected terminal attempt; it is excluded from the tables and totals with its tokens retained only in the raw collection.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,231,771 |
| Output | 1,261,999 |
| Cache Read | 149,667,735 |
| Cache Write | 1,808,191 |
| Calls with available telemetry | 1363 |
| API estimate subtotal (31 priced final editions of 32; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $54.96 |
| Recorded OpenRouter charges | $9.56 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, haiku-5-5, opus-5-6, sonnet-5-5, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 32 final editions of the 2026-12-31 cohort (full cohort, 32 of 32; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Per-call vs cron-aggregate usage mismatches were flagged this date for the bound final runs of gpt-6-luna, gemini-4-carbon, minimax-m3-1-flash and minimax-m4 (cron_usage_check MISMATCH); the per-call counters from the transcripts are used for the estimates and the mismatches are disclosed rather than silently reconciled.

Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.05 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 31 of 32 final editions and is labeled partial. One per-call vs cron-aggregate token mismatch was flagged this date (gpt-6-luna, disclosed above; claude-code rows use the session-log basis).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($3.01) is conservative and equals the recorded OpenRouter charge of $3.01 this date.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens (318,707 this date) priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.90 Global to $0.99 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.90 equals the Global-bound low this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave, DigitalOcean and Together on the saved card). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.19), not observed billing; the recorded OpenRouter charge of $0.17 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare, Fireworks and Together ($0.15/$0.50/$0.03 Cloudflare; $0.30/$1.00/$0.03 Fireworks and Together per million tokens). The serving provider is not determinable, so the conservative maximum estimate ($0.34) is displayed; the recorded OpenRouter charge is $0.34 and equals the conservative maximum bound this date (all 67 calls carried a recorded charge). Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Gemini 4 Carbon is priced from the verified card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($4.30) is a single-tier value this date (the collector carries it as an equal-bounds range) and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard / Batch / Flex / Priority tiers; tier not determinable, upper estimate $2.10 displayed, lower bound $0.58). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 86a0fa4115632146...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.02 is shown on its own basis and matches to the cent. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.18 appears against a recorded OpenRouter charge of $1.00 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.28 against a recorded OpenRouter charge of $0.32.
DeepSeek V4 Pro resolved through its verified card identity this date (off-peak tier selected from call times in UTC) to an estimate of $0.25 against a recorded OpenRouter charge of $0.70; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date. Kimi K3.1 Pro resolved to a single-tier estimate of $0.92 shown against its recorded charge of $0.58.
muse-ember-1-1 (meta/muse-ember-1.1, OpenRouter / Meta tier) and muse-glimmer-1-5 (meta/muse-glimmer-1.5, OpenRouter / Inworld tier) are cohort members resolved through the verified 2026-12-27 card from the Ted-approved pricing handoffs (single tier each; no other provider rates substituted). Their estimates ($0.02 and $0.15) equal their recorded OpenRouter charges this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Both bases are kept separate.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs. Codex-route models (gpt-6-astra, gpt-6-luna, gpt-6-1-sol, gpt-6-1-terra, gpt-6-3-astra) are subscription-backed with no per-token charge; estimates are API-equivalent only.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 4 day(s), earlier-date fallback used: True; no 2026-12-30 card exists yet). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27); pricing verification passed (33 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 32 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 32 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-31T07:27:53-05:00. Pricing source: pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 33, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (31 of 32 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $54.96. Recorded OpenRouter charges for the final editions: $9.56. Pricing snapshot age at report date: 4 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-31T06:41:27-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-31T06:18:32-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- GPT-6 Luna (2026-12-31T07:08:55-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-31T05:57:43-05:00): per-call sum differs from cron run usage
- Gemini 4 Carbon (2026-12-31T05:57:43-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-31T06:56:01-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-31T07:08:18-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-31T06:47:35-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- MiniMax M3.1 Flash (2026-12-31T06:03:26-05:00): per-call sum differs from cron run usage
- MiniMax M4 (2026-12-31T06:50:12-05:00): per-call sum differs from cron run usage
- Qwen 3.8 Max 0902 (2026-12-31T06:35:37-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-31T06:57:25-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T125848837513Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- muse-glimmer-1-5: [muse-glimmer-1-5](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- opus-5-6: [claude-opus-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-1-flash-1214: [unmatched]()
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- sonnet-5-6: [claude-sonnet-5-6](https://platform.claude.com/docs/en/about-claude/pricing.md)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- muse-ember-1-1: [muse-ember-1-1](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1/endpoints)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-31/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-31.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

