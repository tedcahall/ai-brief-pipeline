# Token Usage and Cost - 2026-12-28

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|--- |
| gpt-6-3-astra | 1,052,780 | $1.21 | 68,508 | 6,863 | 977,409 | 0 | 08:57:51 | 22 |
| gpt-6-astra | 1,388,594 | $2.71 | 107,590 | 7,116 | 1,273,888 | 0 | 06:25:29 | 18 |
| gemini-4-neon | 2,179,163 | $1.43 | 156,262 | 44,103 | 1,978,798 | 0 | 08:33:45 | 23 |
| sonnet-5-6 | 2,535,926 | $1.19 | 44 | 23,083 | 2,332,290 | 180,509 | 09:32:29 | 20 |
| gpt-6-1-terra | 2,647,674 | $0.31 | 120,800 | 11,863 | 2,515,011 | 0 | 07:43:36 | 29 |
| muse-glimmer-1-5 | 2,825,563 | $0.15 | 83,270 | 16,709 | 2,725,584 | 0 | 09:35:26 | 33 |
| opus-5-6 | 2,943,310 | $2.91 | 40 | 26,411 | 2,685,934 | 230,925 | 09:27:48 | 18 |
| haiku-5-5 | 3,031,129 | $0.09 | 86 | 53,970 | 2,790,689 | 186,384 | 09:28:35 | 43 |
| muse-ember-1-1 | 3,043,024 | $0.02 | 124,675 | 20,733 | 2,897,616 | 0 | 09:25:18 | 37 |
| beam-1-0 | 3,101,555 | $0.17 | 73,883 | 18,456 | 3,009,216 | 0 | 09:25:57 | 62 |
| sonnet-5-5 | 3,142,553 | $1.14 | 68 | 28,519 | 2,974,284 | 139,682 | 08:45:15 | 32 |
| glm-5-3 | 3,363,437 | $1.07 | 96,370 | 21,760 | 3,245,307 | 0 | 07:50:15 | 52 |
| gemini-helium | 3,369,225 | $2.44 | 473,845 | 57,738 | 2,837,642 | 0 | 09:01:57 | 30 |
| gpt-6-1-sol | 3,522,790 | $0.84 | 184,461 | 14,294 | 3,324,035 | 0 | 07:36:07 | 29 |
| kimi-k3-1-pro | 3,539,838 | $1.16 | 115,671 | 25,383 | 3,398,784 | 0 | 07:58:15 | 39 |
| glm-5-4 | 3,723,159 | $1.21 | 136,534 | 22,017 | 3,564,608 | 0 | 08:40:58 | 33 |
| fable-5-2 | 3,961,120 | $5.70 | 60 | 35,828 | 3,705,154 | 220,078 | 07:36:06 | 28 |
| inkling-2-small | 4,514,526 | $0.22 | 196,345 | 30,181 | 4,288,000 | 0 | 08:54:24 | 59 |
| grok-4-7 | 5,566,758 | $3.67 | 344,776 | 66,398 | 5,155,584 | 0 | 08:21:56 | 44 |
| opus-5-5 | 5,729,094 | $3.29 | 92 | 31,385 | 5,502,577 | 195,040 | 07:43:04 | 43 |
| qwen-4-max | 5,768,064 | $1.00 | 217,802 | 70,582 | 5,479,680 | 0 | 08:19:59 | 42 |
| fable-5-1 | 5,788,527 | $9.72 | 802 | 50,351 | 5,445,622 | 291,752 | 06:25:29 | 26 |
| gemini-4-hydrogen | 6,173,166 | $1.31 | 272,224 | 61,644 | 5,839,298 | 0 | 09:09:09 | 41 |
| gemini-4-carbon | 6,828,131 | $4.34 | 289,636 | 94,446 | 6,444,049 | 0 | 07:54:46 | 39 |
| deepseek-v4-1-flash-1214 | 7,617,937 | Unavailable | 143,600 | 47,777 | 7,426,560 | 0 | 08:36:49 | 60 |
| qwen-3-8-max-0902 | 8,152,183 | $2.83 | 223,124 | 70,115 | 7,858,944 | 0 | 08:53:57 | 65 |
| deepseek-v4-pro | 8,189,104 | $0.34 | 139,021 | 36,771 | 8,013,312 | 0 | 07:48:12 | 99 |
| minimax-m4 | 8,655,853 | $0.68 | 160,039 | 40,246 | 8,455,568 | 0 | 09:16:33 | 66 |
| minimax-m3-1-flash | 8,777,470 | $0.23 | 439,485 | 60,609 | 8,277,376 | 0 | 08:11:25 | 65 |
| hy-4-1-flash | 9,563,285 | $0.02 (card-resolved) | 171,571 | 31,906 | 9,359,808 | 0 | 09:15:52 | 82 |
| ergo-1-0 | 9,844,261 | $0.94 | 176 | 62,489 | 9,476,663 | 304,933 | 08:45:30 | 44 |
| gpt-6-luna (failed attempts, no edition) | 394,415 | $0.01 (2 attempts) | 77,815 | 1,538 | 315,062 | 0 | — | 11 |
| haiku-5-5 (failed first attempt, superseded by successful rerun; not in final-edition totals) | 2,365,584 | $0.09 (1 attempt) | 70 | 34,787 | 2,074,279 | 256,448 | — | 35 |

Each of the 31 final HTML editions binds one-to-one to its coordinator terminal-record session. Partial batch: 31 of the 32 scheduled cohort models produced final editions this date; gpt-6-luna failed after two attempts with no HTML and haiku-5-5 failed once before a successful rerun (their available per-attempt usage is shown separately above and excluded from final-edition totals); gemini-4-argon is retired / not scheduled from 2026-12-15.
## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|--- |
| gemini-4-neon | Not recorded | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| muse-ember-1-1 | $0.02 | 37/37 |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-4-max | $1.00 | 42/42 |
| glm-5-4 | $1.03 | 33/33 |
| minimax-m4 | $0.68 | 65/66 |
| fable-5-2 | No per-token charge | Not applicable |
| sonnet-5-6 | No per-token charge | Not applicable |
| deepseek-v4-1-flash-1214 | $0.07 | 60/60 |
| glm-5-3 | $0.27 | 52/52 |
| inkling-2-small | $0.22 | 59/59 |
| gemini-4-carbon | Not recorded | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| haiku-5-5 | No per-token charge | Not applicable |
| kimi-k3-1-pro | $1.16 | 35/39 |
| muse-glimmer-1-5 | $0.15 | 33/33 |
| opus-5-6 | No per-token charge | Not applicable |
| sonnet-5-5 | No per-token charge | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| qwen-3-8-max-0902 | $2.83 | 65/65 |
| hy-4-1-flash | $0.02 | 82/82 |
| ergo-1-0 | $0.85 | 44/44 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-1-sol | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.23 | 65/65 |
| deepseek-v4-pro | $0.86 | 99/99 |
| beam-1-0 | $0.16 | 62/62 |

All 32 cohort rows are terminal (31 ok with final HTML; gpt-6-luna failed terminal). The 31 collected final runs bind one-to-one to those editions by terminal-record session ID. gpt-6-luna contributes two failed-attempt rows and haiku-5-5 one failed-attempt row, all bound by session ID. No unbound collector rows exist this date; every row binds to a coordinator attempt.

## Totals

| Measure | Value |
|---|--- |
| Input Uncached | 4,340,860 |
| Output | 1,189,746 |
| Cache Read | 143,259,290 |
| Cache Write | 1,749,303 |
| Calls with available telemetry | 1323 |
| API estimate subtotal (30 priced final editions of 31; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $52.35 |
| gpt-6-luna failed attempts estimate (no edition; separate basis, not added to the final-edition subtotal) | $0.01 |
| haiku-5-5 failed first attempt estimate (superseded by successful rerun; separate basis, not added to the final-edition subtotal) | $0.09 |
| Recorded OpenRouter charges | $9.57 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5, opus-5-6, sonnet-5-6) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 31 final editions of the 2026-12-28 cohort (partial batch, 31 of 32; gpt-6-luna failed with no edition; haiku-5-5 rerun after one failed attempt; gemini-4-argon retired from 2026-12-15).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing and telemetry gaps (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.07 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 30 of 31 final editions and is labeled partial. No per-call vs cron-aggregate token mismatches were flagged this date (cron_usage_check exact for all non-claude-code rows; claude-code rows use the session-log basis).
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.83) is conservative and equals the recorded OpenRouter charge of $2.83 this date.
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with cache-write tokens (304,933 this date) priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ($0.85 Global to $0.94 US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.85 equals the Global-bound low this date. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified 2026-12-27 card (key beam-1-0) across its serving-provider tiers (CoreWeave and DigitalOcean; the Together tier is not on this card). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.17), not observed billing; the recorded OpenRouter charge of $0.16 equals the CoreWeave-bound low this date. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare, Fireworks and Together ($0.15/$0.50/$0.03 Cloudflare; $0.30/$1.00/$0.03 Fireworks and Together per million tokens). The serving provider is not determinable, so the conservative maximum estimate ($0.22) is displayed; the recorded OpenRouter charge is $0.22 and equals the upper bound this date. Cache-write is unpublished, not zero.
Gemini 4 Carbon is priced from the verified card (canonical key gemini-4-carbon, single Standard tier effective 2026-12-01 at $4 input / $20 output including thinking / $0.20 implicit cache read per million tokens; introductory rates expired 2026-11-30); the estimate ($4.34) is a single-tier value this date and no provider charge is recorded on the google route. Gemini 4 Neon resolves from its verified snapshot (Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens) to a single value this date. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini Helium resolves through the verified snapshot (Standard / Batch / Flex / Priority tiers; tier not determinable, upper estimate $2.44 displayed). Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
hy-4-1-flash resolves through the verified pricing-handoff to canonical key hy-4-1-flash in the date-appropriate 2026-12-27 card (SHA-256 86a0fa4115632146...): Tencent FP8 only, $0.035 per million input / $0.1405 output / $0.0015 cache read, discount included. The collector could not bind the route identity (openrouter_hy/tencent/hy4.1-flash), so the estimate ($0.02) is computed from the run's exact counters at those card rates; the recorded OpenRouter charge of $0.02 is shown on its own basis. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Not generic OpenRouter or DeepInfra rates.
GLM-5.4 resolved through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.21 appears against a recorded OpenRouter charge of $1.03 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded); both are shown on their own bases and are not added together. GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.07 against a recorded OpenRouter charge of $0.27.
DeepSeek V4 Pro resolved through its verified card identity this date (off-peak tier selected from call times in UTC) to an estimate of $0.34 against a recorded OpenRouter charge of $0.86; both are shown separately and are not added. Minimax M3.1 Flash and Minimax M4 resolved to estimates that equal their recorded OpenRouter charges this date, and Kimi K3.1 Pro resolved to a single-tier estimate shown against its recorded charge.
muse-ember-1-1 (meta/muse-ember-1.1, OpenRouter / Meta tier) and muse-glimmer-1-5 (meta/muse-glimmer-1.5, OpenRouter / Inworld tier) are new cohort members this date, resolved through the verified 2026-12-27 card from the Ted-approved pricing handoffs (single tier each; no other provider rates substituted). Their estimates ($0.02 and $0.15) equal their recorded OpenRouter charges this date. Cache write is unpublished, never zero; zero cache-write tokens were recorded. Both bases are kept separate.
claude-opus-5-6 and claude-sonnet-5-6 (opus-5-6, sonnet-5-6) ran on the subscription claude-code route and resolved through their verified 2026-12-23 cards for identity; subscription runs have no per-token charge, so no API-equivalent estimate is billed and no recorded charge exists. Their token counters are collected from Claude Code native logs.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.
Grok-4.7 runs on the xai gateway route, for which recorded provider-billed charges are not available; its API-equivalent estimate is shown on its own basis.
Pricing snapshot note: the collector used the verified 2026-12-27 card (as of 2026-12-27, age 1 day(s), earlier-date fallback used: True; no 2026-12-28 card exists yet). The card identity and hashes verify, and the day-specific hy-4-1-flash resolution uses the same card's Tencent FP8 tier (50% discount included). Pricing problems are non-blocking per the standing instruction and no result was suppressed for pricing.

*Pricing uses the collector-selected snapshot (pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27); pricing verification passed (33 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 31 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last. gpt-6-luna's two failed attempts and haiku-5-5's failed first attempt are shown on separate rows and separate cost bases.
The 31 collected final runs bind one-to-one to the coordinator-selected final editions; no other bound rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Carbon, Helium, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-28T09:40:50-05:00. Pricing source: pricing/2026-12-27T125848837513Z/api-pricing.json, as of 2026-12-27; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 33, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (30 of 31 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $52.35. Recorded OpenRouter charges for the final editions: $9.57. Pricing snapshot age at report date: 1 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-28T08:45:30-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-28T08:36:49-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-28T07:54:46-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-28T09:01:57-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Hy4.1 Flash (2026-12-28T09:15:52-05:00): no unique route-independent pricing identity for openrouter_hy/tencent/hy4.1-flash
- Inkling 2 Small (2026-12-28T08:54:24-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-28T08:53:57-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-28T09:25:57-05:00): tier not determinable from usage (OpenRouter / CoreWeave / OpenRouter / DigitalOcean)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-27T125848837513Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon]()
- gemini-helium: [gemini-helium]()
- muse-ember-1-1: [muse-ember-1-1]()
- opus-5-5: [claude-opus-5-5]()
- qwen-4-max: [qwen4-max]()
- glm-5-4: [glm-5-4]()
- minimax-m4: [minimax-m4]()
- fable-5-2: [claude-fable-5-2]()
- sonnet-5-6: [claude-sonnet-5-6]()
- deepseek-v4-1-flash-1214: [unmatched]()
- glm-5-3: [glm-5.3]()
- inkling-2-small: [inkling-2-small]()
- gemini-4-carbon: [gemini-4-carbon]()
- gemini-4-hydrogen: [gemini-4-hydrogen]()
- haiku-5-5: [claude-haiku-5-5]()
- kimi-k3-1-pro: [kimi-k3.1-pro]()
- muse-glimmer-1-5: [muse-glimmer-1-5]()
- opus-5-6: [claude-opus-5-6]()
- sonnet-5-5: [claude-sonnet-5-5]()
- fable-5-1: [claude-fable-5-1]()
- grok-4-7: [grok-4.7]()
- qwen-3-8-max-0902: [qwen3.8-max-0902]()
- hy-4-1-flash: [hy-4-1-flash](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash/endpoints)
- ergo-1-0: [ergo-1-0]()
- gpt-6-1-terra: [gpt-6.1-terra]()
- gpt-6-3-astra: [gpt-6.3-astra]()
- gpt-6-astra: [gpt-6-astra]()
- gpt-6-1-sol: [gpt-6.1-sol]()
- minimax-m3-1-flash: [MiniMax-M3.1-Flash]()
- deepseek-v4-pro: [deepseek-v4-pro]()
- beam-1-0: [beam-1-0]()

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-28/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-28.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

