# Token Usage and Cost - 2026-12-19

## Final-edition token usage

| Model | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write | Start ET | Calls |
|---|---|---|---|---|---|---|---|---|
| gpt-6-3-astra | 937,251 | $1.19 | 68,015 | 7,502 | 861,734 | 0 | 06:52:16 | 19 |
| gemini-4-neon | 2,042,806 | $1.37 | 139,567 | 45,022 | 1,858,217 | 0 | 06:26:46 | 22 |
| gpt-6-1-terra | 2,301,703 | $0.28 | 120,428 | 9,534 | 2,171,741 | 0 | 05:44:11 | 28 |
| gemini-4-hydrogen | 2,474,304 | $0.68 | 157,909 | 36,505 | 2,279,890 | 0 | 06:45:48 | 28 |
| glm-5-3 | 2,872,924 | $0.93 | 77,518 | 23,209 | 2,772,197 | 0 | 05:50:24 | 43 |
| glm-5-4 | 2,885,205 | $1.01 | 135,639 | 24,510 | 2,725,056 | 0 | 06:34:53 | 31 |
| gemini-helium | 2,987,268 | $1.60 | 197,552 | 51,805 | 2,737,911 | 0 | 06:56:56 | 25 |
| gpt-6-1-sol | 3,051,009 | $0.76 | 173,300 | 13,010 | 2,864,699 | 0 | 05:38:03 | 26 |
| kimi-k3-1-pro | 3,096,697 | $1.08 | 137,937 | 21,379 | 2,937,381 | 0 | 06:02:11 | 30 |
| sonnet-5-5 | 3,097,342 | $1.15 | 64 | 24,639 | 2,919,376 | 153,263 | 06:37:38 | 30 |
| beam-1-0 | 3,103,900 | $0.21 | 75,018 | 16,210 | 3,012,672 | 0 | 07:14:42 | 61 |
| gpt-6-astra | 3,484,516 | $5.72 | 167,060 | 15,018 | 3,302,438 | 0 | 05:30:42 | 30 |
| minimax-m3-1-flash | 4,146,601 | $0.09 | 141,697 | 22,824 | 3,982,080 | 0 | 06:05:46 | 34 |
| haiku-5-5 | 4,216,572 | $0.36 | 74 | 50,124 | 3,995,925 | 170,449 | 06:41:07 | 37 |
| fable-5-1 | 4,378,133 | $8.00 | 834 | 49,060 | 4,102,511 | 225,728 | 05:30:42 | 27 |
| opus-5-5 | 4,419,084 | $2.55 | 80 | 28,763 | 4,249,882 | 140,359 | 05:48:05 | 37 |
| deepseek-v4-1-flash-1214 | 4,723,937 | Unavailable | 131,906 | 42,399 | 4,549,632 | 0 | 06:25:07 | 46 |
| fable-5-2 | 4,920,858 | $6.01 | 70 | 38,921 | 4,661,745 | 220,122 | 05:40:49 | 33 |
| minimax-m4 | 5,026,990 | $0.44 | 113,139 | 32,867 | 4,880,984 | 0 | 07:05:56 | 54 |
| grok-4-7 | 5,104,174 | $3.19 | 178,016 | 66,766 | 4,859,392 | 0 | 06:09:21 | 45 |
| deepseek-v4-pro | 5,238,624 | $0.35 | 284,073 | 26,295 | 4,928,256 | 0 | 05:53:48 | 59 |
| gpt-6-luna | 5,525,538 | $0.08 | 157,122 | 27,893 | 5,340,523 | 0 | 07:03:12 | 50 |
| ergo-1-0 | 5,794,338 | $0.67 | 140 | 52,786 | 5,511,978 | 229,434 | 06:41:06 | 35 |
| gemini-4-carbon | 6,532,425 | $3.11 | 274,377 | 38,220 | 6,219,828 | 0 | 05:54:30 | 41 |
| qwen-3-8-max-0902 | 7,064,004 | $2.60 | 297,340 | 54,728 | 6,711,936 | 0 | 06:50:35 | 55 |
| inkling-2-small | 9,519,747 | $0.38 | 215,094 | 37,709 | 9,266,944 | 0 | 06:47:28 | 75 |
| qwen-4-max | 17,169,783 | $2.23 | 523,354 | 70,685 | 16,575,744 | 0 | 06:09:38 | 80 |

Each of the 27 final HTML editions binds one-to-one to its coordinator terminal-record session. Full batch: all 27 cohort models produced final editions this date and gemini-4-argon is retired / not scheduled from this date; gemini-helium joined the scheduled cohort this date (cohort grew from 26 to 27). One failed first attempt exists (gpt-6-luna) and is reported separately below; it is not a final edition.

## Final-edition recorded charges

| Model | Recorded charge | Calls with recorded charge |
|---|---|---|
| gemini-4-neon | Not recorded | Not applicable |
| fable-5-2 | No per-token charge | Not applicable |
| opus-5-5 | No per-token charge | Not applicable |
| gemini-4-carbon | Not recorded | Not applicable |
| qwen-4-max | $2.23 | 80/80 |
| gemini-4-hydrogen | Not recorded | Not applicable |
| fable-5-1 | No per-token charge | Not applicable |
| gemini-helium | Not recorded | Not applicable |
| minimax-m3-1-flash | $0.09 | 34/34 |
| deepseek-v4-1-flash-1214 | $0.04 | 46/46 |
| glm-5-3 | $0.70 | 43/43 |
| glm-5-4 | $1.01 | 31/31 |
| grok-4-7 | Not recorded | Not applicable |
| minimax-m4 | $0.44 | 54/54 |
| gpt-6-luna | No per-token charge | Not applicable |
| deepseek-v4-pro | $1.31 | 59/59 |
| gpt-6-astra | No per-token charge | Not applicable |
| kimi-k3-1-pro | $0.67 | 30/30 |
| qwen-3-8-max-0902 | $2.60 | 55/55 |
| sonnet-5-5 | No per-token charge | Not applicable |
| inkling-2-small | $0.38 | 75/75 |
| haiku-5-5 | No per-token charge | Not applicable |
| ergo-1-0 | $0.61 | 35/35 |
| gpt-6-1-sol | No per-token charge | Not applicable |
| gpt-6-3-astra | No per-token charge | Not applicable |
| gpt-6-1-terra | No per-token charge | Not applicable |
| beam-1-0 | $0.16 | 61/61 |

## Failed and skipped attempts (no edition produced)

| Model | Attempt status | Run start ET | Total tokens | API Cost* | Uncached input | Output | Cache read | Cache write |
|---|---|---|---|---|---|---|---|---|
| gpt-6-luna | ok | 05:48:13 | 304,278 | $0.01 | 56,466 | 3,877 | 243,935 | 0 |

gpt-6-luna errored on its first attempt (session ae201de9, 05:48 ET, "no HTML produced", terminal failed record confirmed) and was retried within the same coordinator job; the retry (session 79ba217d) is the bound final edition and its usage and cost are included in the tables and totals above. The failed first attempt is reported in the table below; it carries no edition, rank, score or consensus contribution.

## Totals

| Measure | Value |
|---|---|
| Input Uncached | 3,767,323 |
| Output | 928,383 |
| Cache Read | 120,280,672 |
| Cache Write | 1,139,355 |
| Calls with available telemetry | 1081 |
| API estimate subtotal (26 priced final editions of 27; tier-indeterminate models at disclosed upper bounds; deepseek-v4-1-flash-1214 cost unavailable and excluded; totals partial) | $46.04 |
| Recorded OpenRouter charges | $10.23 |

## Definitions and limits

*API Cost is an estimate calculated from token usage at published API list rates, not a bill. Estimates include subscription-backed models. Recorded OpenRouter charges are separate actual provider-billed amounts. Do not add estimates to recorded charges. Subscription runs have no per-token charge.
Claude-code models (fable-5-1, fable-5-2, opus-5-5, sonnet-5-5, haiku-5-5) are collected from Claude Code native session logs, deduplicated by message ID. Totals cover the 27 final editions of the 2026-12-19 cohort (full batch: 27 of 27; gemini-4-argon retired from 2026-12-15; gemini-helium newly added this date).
Total tokens = uncached input + output + cache read + cache write, summed across calls (including repeated cached context). Input means uncached input only. Cache-read/write tokens are separate. Output is the collector output counter, not a fabricated visible-text word count. Zero is retained only where the collector records it; unavailable counters are not replaced with estimates.
Pricing gap (non-blocking, disclosed): deepseek-v4-1-flash-1214 has no unique route-independent pricing identity in the collector this date (route openrouter_flash), so its API-equivalent cost is unavailable; its recorded OpenRouter charge of $0.04 is shown separately and its tokens remain in the totals. The API estimate subtotal therefore covers 26 of 27 final editions and is labeled partial.
Qwen 3.8 Max 0902 uses the higher regional estimate (Singapore/International vs Global tier not determinable from usage); the displayed upper estimate ($2.60) matches the recorded OpenRouter charge this date. Qwen4 Max displays the OpenRouter/Alibaba tier estimate (single value this date; cache-write TTL remains unspecified by the source and is not claimed as a verified 5m/1h schedule).
Amazon Ergo 1.0 (ergo-1-0) is priced from the Ted-approved OpenRouter Amazon Bedrock basis (Global $1 input / $3 output / $0.03 implicit cache read; US $1.10 / $3.30 / $0.033 per million tokens), with its 229,434 cache-write tokens priced at Amazon's official published 30m cache-write rates ($1.25/M Global, $1.375/M US) per Ted's confirmation. The serving tier is not determinable from usage, so the API-equivalent estimate is a two-bound range ({fmoney(ergo_x["api_equivalent_range_usd"]["low"])} Global to {fmoney(ergo_x["api_equivalent_range_usd"]["high"])} US); the conservative upper bound is displayed and the recorded OpenRouter charge of $0.61 matches the Global bound. The separate web-search charge ($0.01/request when billed) is not applied without billed usage.
Reflection Beam 1.0 (beam-1-0) is priced from the verified card (key beam-1-0) across its serving-provider tiers (Nebius $0.25/$1/$0.05; CoreWeave $0.26/$1/$0.04; DigitalOcean and Together $0.40/$1.20/$0.04 per million tokens). The serving provider is not determinable from usage, so the disclosed conservative estimate is the maximum calculated cost ($0.21), not observed billing; the recorded OpenRouter charge is $0.16. Cache-write is unpublished, not zero; zero cache-write tokens were recorded.
Inkling 2 Small (inkling-2-small) pricing basis: verified card, key inkling-2-small, serving-provider tiers Cloudflare $0.15/$0.50/$0.03; Together and Fireworks $0.30/$1.00/$0.03 per million tokens. The serving provider is not determinable, so the conservative maximum estimate ($0.38) is displayed; the recorded OpenRouter charge of $0.38 matches the Cloudflare lower bound ($0.33) this date, with the serving provider still not determinable from usage. Cache-write is unpublished, not zero.
Gemini 4 Neon is priced from the verified snapshot (canonical key gemini-4-neon): Standard $3 input / $15 output including thinking / $0.15 implicit cache read per million tokens. Gemini 4 Hydrogen resolves from its verified snapshot (Standard $1.50 input / $7.50 output including thinking / $0.075 implicit cache read). Gemini 4 Carbon resolves to a single Standard value this date. Explicit caching is unsupported for these Google models; the empty cache-write map is not a zero price. No Batch/Flex/Priority rates are substituted for Standard usage.Gemini Helium (gemini-helium, newly in the cohort this date) resolves through the verified 2026-12-19 snapshot (canonical key gemini-helium; Google direct Standard $1.50 uncached input / $7.50 output including thinking / $0.075 implicit cache read per million tokens). The service tier is not determinable from usage (Standard / Batch / Flex / Priority bounds recorded), so the conservative upper estimate is displayed and the lower bound is retained in the audit. Explicit caching is unsupported; the empty cache-write map is not a zero price.
GLM-5.4 resolved cleanly this date through the verified snapshot (canonical key glm-5-4): the API-equivalent estimate of $1.01 exactly matches the recorded OpenRouter charge of $1.01 (input 1.40 / output 4.40 / implicit cache read 0.26 per million tokens; no separate cache-write rate, zero cache-write tokens recorded). GLM-5.3 resolved through the verified snapshot (key glm-5.3) to an estimate of $0.93 against a recorded OpenRouter charge of $0.70; both are shown on their own bases and are not added together.
Gemini 4 Argon is retired from the scheduled cohort from 2026-12-15; it has no run, usage or cost this date. Historical Argon outputs and prices are preserved on earlier dates.

*Pricing uses the collector-selected snapshot (pricing/2026-12-19T080445984369Z/api-pricing.json, as of 2026-12-19); pricing verification passed (26 files checked) and the collector records pricing_fallback_used=False. Verify official validity dates before later runs; never reprice historical days.*

## Selection and collection

Primary tables contain the exact coordinator-attempted run for each of the 27 final HTML editions, bound by terminal-record session ID, not latest-by-name. The final-edition token usage table is sorted by total tokens, fewest to most, with alphabetical ties and unavailable totals last.
The 27 collected final runs bind one-to-one to the coordinator-selected final editions; no failed or skipped attempt rows exist this date. Pricing matches the unique model identity independently of routing prefixes and authentication profiles. Execution transport determines billing separately. Hydrogen, Neon, Carbon, Ergo, Beam, Inkling and Qwen 3.8 tier selection is not determinable from usage; bounds are disclosed rather than assuming the cheapest served tier.
Collector generated: 2026-12-19T07:22:33-05:00. Pricing source: pricing/2026-12-19T080445984369Z/api-pricing.json, as of 2026-12-19; earlier-date fallback: False. Pricing verification: {'status': 'passed', 'files_checked': 26, 'mismatched': [], 'verification_checks': 'passed'}. These are historical saved rates, not independently refreshed current rates.
Available-telemetry API-equivalent subtotal (26 of 27 final editions; single-tier estimates and tier-indeterminate models at their disclosed upper bounds): $46.04. Recorded OpenRouter charges for the final editions: $10.23. Pricing snapshot age at report date: 0 day(s). Hash verification checks saved-file integrity; the separate daily check verifies source rates.

## Collector diagnostics

- Amazon Ergo 1.0 (2026-12-19T06:41:06-05:00): tier not determinable from usage (OpenRouter / amazon-bedrock/global / OpenRouter / amazon-bedrock/us)
- DeepSeek v4.1 Flash 1214 (2026-12-19T06:25:07-05:00): no unique route-independent pricing identity for openrouter_flash/deepseek/deepseek-v4.1-flash-1214
- Gemini 4 Carbon (2026-12-19T05:54:30-05:00): tier not determinable from usage (Standard)
- Gemini Helium (2026-12-19T06:56:56-05:00): tier not determinable from usage (Standard / Batch / Flex / Priority)
- Grok-4.7 (2026-12-19T06:09:21-05:00): per-call sum differs from cron run usage
- Inkling 2 Small (2026-12-19T06:47:28-05:00): tier not determinable from usage (OpenRouter / Cloudflare / OpenRouter / Fireworks / OpenRouter / Together)
- Qwen 3.8 Max 0902 (2026-12-19T06:50:35-05:00): tier not determinable from usage (Singapore / International / Global)
- Reflection Beam 1.0 (2026-12-19T07:14:42-05:00): tier not determinable from usage (OpenRouter / Nebius / OpenRouter / CoreWeave / OpenRouter / DigitalOcean / OpenRouter / Together)

## Pricing sources

Pricing JSON: `/home/openclaw/.openclaw/workspace/briefs/model-tests/pricing/2026-12-19T080445984369Z/api-pricing.json`. Each model references a source ID with URL, retrieval timestamp and saved source snapshot.

- gemini-4-neon: [gemini-4-neon](https://aistudio.google.com/docs/pricing)
- fable-5-2: [claude-fable-5-2](https://platform.claude.com/docs/en/about-claude/pricing)
- opus-5-5: [claude-opus-5-5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- gemini-4-carbon: [gemini-4-carbon](https://aistudio.google.com/docs/pricing)
- qwen-4-max: [qwen4-max](https://openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints)
- gemini-4-hydrogen: [gemini-4-hydrogen](https://aistudio.google.com/docs/pricing)
- fable-5-1: [claude-fable-5-1](https://platform.claude.com/docs/en/about-claude/pricing)
- gemini-helium: [gemini-helium](https://aistudio.google.com/docs/pricing)
- minimax-m3-1-flash: [MiniMax-M3.1-Flash](https://www.minimax.io/blog/minimax-m31f)
- deepseek-v4-1-flash-1214: [unmatched](None)
- glm-5-3: [glm-5.3](https://docs.z.ai/guides/overview/pricing)
- glm-5-4: [glm-5-4](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints)
- grok-4-7: [grok-4.7](https://docs.x.ai/developers/pricing)
- minimax-m4: [minimax-m4](https://platform.minimax.io/docs/pricing/overview)
- gpt-6-luna: [gpt-6-luna](https://developers.openai.com/api/docs/pricing)
- deepseek-v4-pro: [deepseek-v4-pro](https://api-docs.deepseek.com/quick_start/pricing/)
- gpt-6-astra: [gpt-6-astra](https://developers.openai.com/api/docs/pricing)
- kimi-k3-1-pro: [kimi-k3.1-pro](https://www.kimi.ai/resources/kimi-k3-1-pro-pricing)
- qwen-3-8-max-0902: [qwen3.8-max-0902](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-max)
- sonnet-5-5: [claude-sonnet-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- inkling-2-small: [inkling-2-small](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints)
- haiku-5-5: [claude-haiku-5-5](https://platform.claude.com/docs/en/about-claude/pricing)
- ergo-1-0: [ergo-1-0](https://aws.amazon.com/bedrock/pricing/)
- gpt-6-1-sol: [gpt-6.1-sol](https://developers.openai.com/api/docs/pricing)
- gpt-6-3-astra: [gpt-6.3-astra](https://developers.openai.com/api/docs/pricing.md)
- gpt-6-1-terra: [gpt-6.1-terra](https://developers.openai.com/api/docs/pricing)
- beam-1-0: [beam-1-0](https://openrouter.ai/api/v1/models/reflection/beam-1.0-501b-a23b/endpoints)

## Audit files

- Raw collection: `/home/openclaw/.openclaw/workspace/briefs/model-tests/2026-12-19/usage-audit-ken/usage-and-cost.json`.
- Companion selection/totals audit: `Usage-and-Cost-2026-12-19.audit.json`.
- Collection reads usage/metadata only. No runs, retries, newsletter sends or production changes.

