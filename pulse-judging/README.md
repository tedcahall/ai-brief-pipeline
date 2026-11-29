# Pulse Judging

## Leaderboard

Moving average of the last 7 judged run(s) (window: up to 7), 11-23 to 11-29. Each date column is that day's panel average for the model (all judges); a dash means the model did not run that day. Avg is the mean of the days the model ran. SD is the standard deviation of those days: low means consistent, high means it swings.

| Rank | Model | Avg | SD | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-28 | 11-29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gpt-6-2-astra | **3.56** | 0.17 | 3.70 | 3.70 | 3.40 | 3.40 | 3.80 | 3.50 | 3.40 |
| 2 | deepseek-v4-1-flash-1017 | **3.44** | 0.36 | 3.80 | 3.00 | 3.20 | 3.50 | 3.20 | 4.00 | 3.40 |
| 3 | gpt-6-2-sol | **3.29** | 0.27 | 3.50 | 3.60 | 3.20 | 3.30 | 2.90 | 3.50 | 3.00 |
| 4 | fable-5-2 | **3.24** | 0.19 | 3.40 | 3.20 | 3.30 | 3.50 | 3.00 | 3.00 | 3.30 |
| 5 | gemini-4-neon | **3.24** | 0.30 | 3.10 | 3.10 | 3.60 | 3.40 | 3.30 | 3.50 | 2.70 |
| 6 | deepseek-v4-pro | **3.20** | 0.19 | 3.30 | 3.50 | 2.90 | 3.30 | 3.20 | 3.10 | 3.10 |
| 7 | qwen-4-max | **3.19** | 0.35 | 2.60 | 3.20 | 3.10 | 3.50 | 3.40 | 3.60 | 2.90 |
| 8 | opus-5-5 | **3.17** | 0.13 | 3.10 | 3.20 | 3.10 | 3.20 | 3.40 | 3.00 | 3.20 |
| 9 | sonnet-5-5 | **3.16** | 0.25 | 3.20 | 3.10 | 3.50 | 3.20 | 2.90 | 3.40 | 2.80 |
| 10 | fable-5-1 | **3.11** | 0.31 | 3.20 | 2.80 | 2.60 | 3.20 | 3.50 | 3.20 | 3.30 |
| 11 | qwen-3-8-max-0902 | **3.07** | 0.40 | 3.10 | 3.70 | 2.60 | 3.10 | 3.00 | 2.60 | 3.40 |
| 12 | haiku-5-5 | **3.03** | 0.53 | 3.20 | 2.20 | 3.40 | 3.10 | 2.60 | 2.90 | 3.80 |
| 13 | grok-4-7 | **2.99** | 0.30 | 3.20 | 3.10 | 2.80 | 3.40 | 2.80 | 2.50 | 3.10 |
| 14 | kimi-k3-1-pro | **2.96** | 0.35 | 3.50 | 2.70 | 2.60 | 2.80 | 3.10 | 3.30 | 2.70 |
| 15 | gemini-4-hydrogen | **2.94** | 0.52 | 2.70 | 2.90 | 3.30 | 2.60 | 3.80 | 3.10 | 2.20 |
| 16 | glm-5-3 | **2.94** | 0.39 | 3.20 | 3.40 | 2.50 | 2.40 | 2.90 | 3.30 | 2.90 |
| 17 | minimax-m3-1-flash | **2.83** | 0.51 | 2.60 | 2.80 | 2.70 | 2.10 | 2.80 | 3.00 | 3.80 |
| 18 | gpt-6-1-sol | **2.71** | 0.23 | 2.50 | 3.10 | 2.90 | 2.70 | 2.50 | 2.80 | 2.50 |
| 19 | gpt-6-astra | **2.71** | 0.20 | 2.50 | 2.90 | 2.50 | 3.00 | 2.80 | 2.60 | 2.70 |
| 20 | gemini-4-carbon | **2.70** | 0.45 | 3.10 | 2.80 | 2.60 | 2.10 | 3.40 | 2.30 | 2.60 |
| 21 | gpt-6-luna | **2.59** | 0.33 | 2.50 | 2.90 | 2.60 | 3.10 | 2.50 | 2.40 | 2.10 |
| 22 | gemini-4-argon | **2.56** | 0.21 | 2.60 | 2.70 | 2.30 | 2.40 | 2.90 | 2.60 | 2.40 |
| 23 | gpt-6-1-terra | **2.27** | 0.24 | 2.30 | 2.30 | 2.40 | 2.20 | 2.30 | 2.60 | 1.80 |

**Most consistent:** opus-5-5 (0.13), gpt-6-2-astra (0.17), fable-5-2 (0.19).
**Most volatile:** haiku-5-5 (0.53), gemini-4-hydrogen (0.52), minimax-m3-1-flash (0.51).
(Models with at least 3 days in the window.)

---

## About

Daily blind judging of each model's "AI Industry Pulse" summary from `daily-results/`. Maintained by Ogilvy.

- [SCORE-GRADERS.md](SCORE-GRADERS.md): which judge grades hardest and easiest.
- `daily/YYYY-MM-DD.md`: that day's ranking, per-judge scores, grader averages, self-preference check and judge notes.
- `json/YYYY-MM-DD.json`: the same data, machine-readable. The scripts use it to rebuild the leaderboard and to tell which days are already judged.
- [PROMPT.md](PROMPT.md): the exact judge prompt (v2, strict).
- [LEADERBOARD.md](LEADERBOARD.md): the same leaderboard as above, as its own file.

**Method.** Once a day's `token-costs/Usage-and-Cost-<date>.md` and `model-comparison/daily/Model-Consensus-<date>.md` both exist, the Pulse section is extracted from each HTML file and model names are removed. Each judge (opus = anthropic/claude-opus-5-5, glm = openrouter_eich/z-ai/glm-5.3, astra = openai/gpt-6-astra, grok = openrouter_grok/x-ai/grok-4.7, dsflash = openrouter_flash/deepseek/deepseek-v4.1-flash-1017; a 5-judge panel since Nov 11, applied to every day) gets its own random label shuffle and scores every summary from 1 to 5 against fixed anchors. A grammar error caps a summary at 3, and repeated hedging caps it at 3.5. The judges never see model names or each other's scores. Each judge also competes as a model, so every report includes a self-preference check.
