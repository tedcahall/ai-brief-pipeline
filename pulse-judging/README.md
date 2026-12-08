# Pulse Judging

## Leaderboard

Moving average of the last 7 judged run(s) (window: up to 7), 12-2 to 12-8. Each date column is that day's panel average for the model (all judges); a dash means the model did not run that day. Avg is the mean of the days the model ran. SD is the standard deviation of those days: low means consistent, high means it swings.

| Rank | Model | Avg | SD | 12-2 | 12-3 | 12-4 | 12-5 | 12-6 | 12-7 | 12-8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gpt-6-2-astra | **3.54** | 0.40 | 4.10 | 3.20 | 3.00 | 3.90 | 3.30 | 3.80 | 3.50 |
| 2 | deepseek-v4-pro | **3.39** | 0.46 | 3.50 | 2.80 | 3.20 | 3.70 | 3.50 | 4.10 | 2.90 |
| 3 | deepseek-v4-1-flash-1017 | **3.37** | 0.55 | 4.30 | 2.60 | 3.50 | 3.20 | 3.50 | 2.90 | 3.60 |
| 4 | gpt-6-2-sol | **3.36** | 0.37 | 2.90 | 3.20 | 4.00 | 3.10 | 3.50 | 3.60 | 3.20 |
| 5 | qwen-3-8-max-0902 | **3.31** | 0.32 | 3.20 | 3.00 | 3.60 | 3.60 | 3.20 | 2.90 | 3.70 |
| 6 | sonnet-5-5 | **3.29** | 0.23 | 3.10 | 3.60 | 3.00 | 3.60 | 3.20 | 3.20 | 3.30 |
| 7 | qwen-4-max | **3.26** | 0.39 | 3.30 | 2.90 | 3.60 | 2.90 | 3.90 | 2.90 | 3.30 |
| 8 | glm-5-3 | **3.16** | 0.35 | 3.20 | 3.20 | 3.80 | 3.30 | 2.70 | 3.00 | 2.90 |
| 9 | fable-5-2 | **3.14** | 0.30 | 3.10 | 3.40 | 2.70 | 2.90 | 3.00 | 3.40 | 3.50 |
| 10 | minimax-m4 | **3.12** | 0.30 | – | – | 3.10 | 3.30 | 3.00 | 2.70 | 3.50 |
| 11 | opus-5-5 | **3.09** | 0.25 | 2.90 | 3.00 | 3.10 | 3.40 | 3.40 | 2.70 | 3.10 |
| 12 | fable-5-1 | **3.03** | 0.29 | 3.20 | 2.50 | 3.40 | 3.20 | 3.00 | 3.00 | 2.90 |
| 13 | gemini-4-hydrogen | **3.00** | 0.26 | 2.80 | 2.80 | 3.00 | 3.50 | 3.20 | 2.90 | 2.80 |
| 14 | gemini-4-neon | **3.00** | 0.30 | 2.60 | 3.00 | 2.60 | 3.30 | 3.20 | 3.30 | 3.00 |
| 15 | grok-4-7 | **3.00** | 0.30 | 3.20 | 2.90 | 2.40 | 3.20 | 3.00 | 3.00 | 3.30 |
| 16 | kimi-k3-1-pro | **2.99** | 0.23 | 2.90 | 3.40 | 3.20 | 2.90 | 2.70 | 2.90 | 2.90 |
| 17 | gemini-4-carbon | **2.90** | 0.28 | 2.50 | 3.20 | 2.80 | 3.00 | 3.00 | 3.20 | 2.60 |
| 18 | glm-5-4 | **2.89** | 0.38 | 2.90 | 2.90 | 3.10 | 3.60 | 2.60 | 2.60 | 2.50 |
| 19 | ergo-1-0 | **2.88** | 0.29 | – | 2.90 | 3.30 | 2.90 | 2.90 | 2.90 | 2.40 |
| 20 | gpt-6-1-sol | **2.81** | 0.34 | 2.50 | 3.20 | 2.70 | 2.80 | 2.30 | 3.10 | 3.10 |
| 21 | gpt-6-luna | **2.71** | 0.32 | 3.20 | 3.00 | 2.70 | 2.40 | 2.30 | 2.60 | 2.80 |
| 22 | haiku-5-5 | **2.66** | 0.41 | 3.00 | 2.40 | 2.00 | 2.50 | 3.20 | 2.60 | 2.90 |
| 23 | minimax-m3-1-flash | **2.66** | 0.44 | 2.80 | 2.30 | 3.40 | 2.00 | 2.70 | 2.80 | 2.60 |
| 24 | gpt-6-1-terra | **2.46** | 0.17 | 2.50 | 2.40 | 2.60 | 2.60 | 2.10 | 2.50 | 2.50 |
| 25 | gemini-4-argon | **2.44** | 0.34 | 2.20 | 2.60 | 2.40 | 2.90 | 2.20 | 2.80 | 2.00 |
| 26 | gpt-6-astra | **2.44** | 0.34 | 2.80 | 2.60 | 2.80 | 2.20 | 2.60 | 2.00 | 2.10 |

**Most consistent:** gpt-6-1-terra (0.17), kimi-k3-1-pro (0.23), sonnet-5-5 (0.23).
**Most volatile:** deepseek-v4-1-flash-1017 (0.55), deepseek-v4-pro (0.46), minimax-m3-1-flash (0.44).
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
