# Token Usage and Cost - 2026-12-16

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 1,179,769 | $1.41 | 80,755 | 8,236 | 1,090,778 | 0 | 07:31:04 | 21 |
| gpt-6-1-terra | 2,338,697 | $0.27 | 113,066 | 8,706 | 2,216,925 | 0 | 05:48:51 | 28 |
| kimi-k3-1-pro | 2,707,410 | $1.01 | 124,877 | 25,026 | 2,557,507 | 0 | 06:06:59 | 29 |
| gemini-4-neon | 2,749,010 | $1.80 | 200,648 | 55,194 | 2,493,168 | 0 | 06:47:43 | 23 |
| sonnet-5-5 | 3,047,854 | $1.11 | 66 | 23,212 | 2,877,807 | 146,769 | 07:21:25 | 31 |
| gemini-4-hydrogen | 3,067,798 | $0.92 | 270,943 | 40,374 | 2,756,481 | 0 | 06:36:08 | 31 |
| glm-5-4 | 3,119,832 | $1.08 | 134,512 | 27,112 | 2,958,208 | 0 | 06:56:09 | 32 |
| fable-5-1 | 3,783,606 | $8.48 | 674 | 45,622 | 3,471,247 | 266,063 | 05:30:38 | 22 |
| gpt-6-astra | 3,936,067 | $6.28 | 174,772 | 15,710 | 3,745,585 | 0 | 05:30:34 | 32 |
| gpt-6-1-sol | 4,379,794 | $0.97 | 190,331 | 16,713 | 4,172,750 | 0 | 05:39:49 | 34 |
| deepseek-v4-pro | 4,575,378 | $0.32 | 246,692 | 31,982 | 4,296,704 | 0 | 05:54:21 | 55 |
| gpt-6-luna | 4,603,264 | $0.07 | 165,938 | 27,326 | 4,410,000 | 0 | 05:53:40 | 43 |
| fable-5-2 | 4,608,852 | $5.60 | 68 | 36,467 | 4,367,907 | 204,410 | 05:41:02 | 33 |
| minimax-m3-1-flash | 4,630,440 | $0.10 | 119,612 | 27,756 | 4,483,072 | 0 | 06:11:41 | 48 |
| gemini-4-carbon | 4,972,989 | $3.78 | 323,114 | 78,738 | 4,571,137 | 0 | 06:11:29 | 29 |
| opus-5-5 | 5,016,328 | $2.71 | 88 | 29,883 | 4,842,974 | 143,383 | 05:48:26 | 41 |
| beam-1-0 | 5,164,870 | $0.30 | 68,812 | 26,042 | 5,070,016 | 0 | 07:13:09 | 87 |
| qwen-3-8-max-0902 | 5,193,884 | $2.11 | 256,056 | 63,332 | 4,874,496 | 0 | 06:42:01 | 53 |
| grok-4-7 | 5,935,858 | $3.76 | 243,969 | 76,657 | 5,615,232 | 0 | 09:31:09 | 46 |
| haiku-5-5 | 5,994,405 | $0.51 | 84 | 61,663 | 5,726,226 | 206,432 | 06:27:49 | 42 |
| glm-5-3 | 6,138,334 | $1.88 | 160,558 | 24,670 | 5,953,106 | 0 | 06:04:58 | 53 |
| inkling-2-small | 6,319,372 | $0.30 | 309,446 | 31,814 | 5,978,112 | 0 | 07:13:58 | 79 |
| ergo-1-0 | 7,341,623 | $0.62 | 308 | 57,774 | 7,141,568 | 141,973 | 07:03:42 | 77 |
| minimax-m4 | 7,591,593 | $0.60 | 141,980 | 38,305 | 7,411,308 | 0 | 07:01:09 | 63 |
| deepseek-v4-1-flash-1214 | 7,775,217 | Unavailable | 165,562 | 41,783 | 7,567,872 | 0 | 06:17:32 | 60 |
| qwen-4-max | 8,726,596 | $1.34 | 372,481 | 50,499 | 8,303,616 | 0 | 06:31:00 | 57 |

Each of the 26 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 26 cohort models produced final editions this date (grok-4-7 on its successful 14:31 UTC rerun; its two morning pre-dispatch scheduler skips are reported below) and gemini-4-argon is retired / not scheduled from this date. One collector retry row (the sonnet-5-5 first attempt, session 39e4cab5) carries a session label and is reported separately; the two no-session rows are the grok-4-7 scheduler skips. There are no other unbound or spurious collection rows.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| deepseek-v4-1-flash-1214 | $0.05 | 60/60 |
| gemini-4-neon | Not recorded | Not applicable |
| qwen-4-max | $1.34 | 57/57 |
| fable-5-2 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| qwen-3-8-max-0902 | $2.11 | 53/53 |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-4-hydrogen | Not recorded | Not applicable |
| minimax-m4 | $0.60 | 62/63 |
| inkling-2-small | $0.27 | 75/79 |
| gemini-4-carbon | Not recorded | Not applicable |
| glm-5-3 | $0.94 | 53/53 |
| sonnet-5-5 | No per-token charge | Not applicable |
| glm-5-4 | $1.08 | 32/32 |
| haiku-5-5 | No per-token charge | Not applicable |
| deepseek-v4-pro | $0.95 | 55/55 |
| kimi-k3-1-pro | $1.26 | 29/29 |
| gpt-6-astra | No per-token charge | Not applicable |
| gpt-6-luna | No per-token charge | Not applicable |
| ergo-1-0 | $0.57 | 77/77 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| minimax-m3-1-flash | $0.10 | 47/48 |
| gpt-6-1-terra | No per-token charge | Not applicable |
| grok-4-7 | Not recorded | Not applicable |
| beam-1-0 | $0.30 | 87/87 |
| gpt-6-3-astra | No per-token charge | Not applicable |

## Failed and skipped attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| sonnet-5-5 | error | 06:26:18 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| grok-4-7 | skipped (pre-dispatch) | 06:16:33 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |
| grok-4-7 | skipped (pre-dispatch) | 07:20:19 | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable |

sonnet-5-5 errored on its first attempt (session 39e4cab5, 14 seconds, no per-call telemetry available) and was retried; the retry (session fc2c8213) is the bound final edition. The failed first attempt carries no usage data, so its tokens and cost are unavailable, not zero. grok-4-7 was twice skipped before dispatch in the morning ("trigger condition not met", the two no-session rows above, no worker session or tokens), then successfully rerun at 14:31 UTC under coordinator job 70bb0234; the rerun (session d976e9d0) is the bound final edition and its usage and cost are included in the tables and totals above. These separate rows carry no edition, rank, score or consensus contribution.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,865,412 |
| Output | 970,596 |
| Cache Read | 118,953,802 |
| Cache Write | 1,109,030 |
| Calls with available telemetry | 1149 |
| API estimate subtotal (25 priced final editions of 26; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $47.34 |
| Recorded OpenRouter charges | $9.57 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 26 final editions of the 2026-12-16 cohort (full batch: 26 of 26, grok-4-7 included via its successful afternoon rerun; gemini-4-argon retired).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.05 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 25 of 26 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.11) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 141,973 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.57 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.30/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.30), not observed billing; the recorded OpenRouter charge is $0.30. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.30) is displayed; the recorded OpenRouter charge of $0.27 falls between the Cloudflare lower bound ($0.24) and the conservative maximum, consistent with an undetermined provider mix. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.08 exactly matches the recorded OpenRouter charge of $1.08 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $1.88 against a recorded OpenRouter charge of $0.94; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.

*Pricing uses the collector-selected snapshot (pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=True. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 26 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 26 collected final runs bind one-to-one to the coordinator-selected final editions; 1 failed-attempt row (the sonnet-5-5 first attempt) and 2 no-session scheduler-skip rows (the grok-4-7 morning skips) are reported separately and excluded from totals. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
**grok-4-7 revision note:** this report supersedes the earlier 25-of-26 finalization (commit d699860) after grok-4-7's successful coordinator-authorized rerun. grok-4-7 pricing resolves through the verified card key grok-4.7 (xAI Standard short tier, all 46 calls) at an API-equivalent estimate of $3.76; it ran on the direct xAI route, so no OpenRouter charge is recorded for it.
Collector generated: 2026-12-16T09:48:45-05:00. Pricing source: pricing/2026-12-11T211735913958Z/api-pricing.json, as of 2026-12-11; earlier-date fallback: True. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (25 of 26 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $47.34. Recorded OpenRouter charges for the final editions: $9.57. Pricing snapshot age at report date: 5 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-16T07:03:42-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-16T06:17:32-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-16T06:11:29-05:00): tier not determinable from usage (Standard)
- Grok-4.7 (2026-12-16T06:16:33-05:00): run has no session (failed before start)
- Grok-4.7 (2026-12-16T07:20:19-05:00): run has no session (failed before start)
- Inkling 2 Small (2026-12-16T07:13:58-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-16T06:42:01-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-16T07:13:09-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)
- Sonnet 5.5 subscription (2026-12-16T06:26:18-05:00): no per-call telemetry or native session binding available

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-11T211735913958Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- deepseek-v4-1-flash-1214: [unmatched](None)
- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-16/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-16.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

