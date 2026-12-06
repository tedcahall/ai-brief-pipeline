# Pulse Judging

## Leaderboard

Moving average of the last 7 judged run(s) (window: up to 7), 11-30 to 12-6. Each date column is that day's panel average for the model (all judges); a dash means the model did not run that day. Avg is the mean of the days the model ran. SD is the standard deviation of those days: low means consistent, high means it swings.

| Rank | Model | Avg | SD | 11-30 | 12-1 | 12-2 | 12-3 | 12-4 | 12-5 | 12-6 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gpt-6-2-astra | **3.49** | 0.39 | 3.50 | 3.40 | 4.10 | 3.20 | 3.00 | 3.90 | 3.30 |
| 2 | deepseek-v4-1-flash-1017 | **3.47** | 0.52 | 3.40 | 3.80 | 4.30 | 2.60 | 3.50 | 3.20 | 3.50 |
| 3 | deepseek-v4-pro | **3.38** | 0.33 | – | 3.60 | 3.50 | 2.80 | 3.20 | 3.70 | 3.50 |
| 4 | sonnet-5-5 | **3.34** | 0.24 | 3.40 | 3.50 | 3.10 | 3.60 | 3.00 | 3.60 | 3.20 |
| 5 | gpt-6-2-sol | **3.31** | 0.41 | 2.90 | 3.60 | 2.90 | 3.20 | 4.00 | 3.10 | 3.50 |
| 6 | qwen-3-8-max-0902 | **3.31** | 0.23 | 3.20 | 3.40 | 3.20 | 3.00 | 3.60 | 3.60 | 3.20 |
| 7 | qwen-4-max | **3.31** | 0.36 | 3.40 | 3.20 | 3.30 | 2.90 | 3.60 | 2.90 | 3.90 |
| 8 | glm-5-3 | **3.26** | 0.34 | 3.10 | 3.50 | 3.20 | 3.20 | 3.80 | 3.30 | 2.70 |
| 9 | opus-5-5 | **3.17** | 0.19 | 3.20 | 3.20 | 2.90 | 3.00 | 3.10 | 3.40 | 3.40 |
| 10 | minimax-m4 | **3.13** | 0.15 | – | – | – | – | 3.10 | 3.30 | 3.00 |
| 11 | gemini-4-hydrogen | **3.13** | 0.29 | 3.10 | 3.50 | 2.80 | 2.80 | 3.00 | 3.50 | 3.20 |
| 12 | fable-5-2 | **3.07** | 0.29 | 2.90 | 3.50 | 3.10 | 3.40 | 2.70 | 2.90 | 3.00 |
| 13 | fable-5-1 | **3.04** | 0.29 | 3.10 | 2.90 | 3.20 | 2.50 | 3.40 | 3.20 | 3.00 |
| 14 | glm-5-4 | **3.02** | 0.37 | – | – | 2.90 | 2.90 | 3.10 | 3.60 | 2.60 |
| 15 | ergo-1-0 | **3.00** | 0.20 | – | – | – | 2.90 | 3.30 | 2.90 | 2.90 |
| 16 | kimi-k3-1-pro | **2.97** | 0.35 | 3.30 | 2.40 | 2.90 | 3.40 | 3.20 | 2.90 | 2.70 |
| 17 | grok-4-7 | **2.94** | 0.34 | 2.60 | 3.30 | 3.20 | 2.90 | 2.40 | 3.20 | 3.00 |
| 18 | gemini-4-carbon | **2.89** | 0.22 | 2.80 | 2.90 | 2.50 | 3.20 | 2.80 | 3.00 | 3.00 |
| 19 | haiku-5-5 | **2.84** | 0.56 | 3.60 | 3.20 | 3.00 | 2.40 | 2.00 | 2.50 | 3.20 |
| 20 | gemini-4-neon | **2.81** | 0.38 | 2.20 | 2.80 | 2.60 | 3.00 | 2.60 | 3.30 | 3.20 |
| 21 | minimax-m3-1-flash | **2.77** | 0.52 | 2.80 | 3.40 | 2.80 | 2.30 | 3.40 | 2.00 | 2.70 |
| 22 | gpt-6-1-sol | **2.76** | 0.34 | 2.60 | 3.20 | 2.50 | 3.20 | 2.70 | 2.80 | 2.30 |
| 23 | gpt-6-luna | **2.76** | 0.38 | 2.50 | 3.20 | 3.20 | 3.00 | 2.70 | 2.40 | 2.30 |
| 24 | gpt-6-astra | **2.66** | 0.23 | 2.70 | 2.90 | 2.80 | 2.60 | 2.80 | 2.20 | 2.60 |
| 25 | gpt-6-1-terra | **2.49** | 0.20 | 2.70 | 2.50 | 2.50 | 2.40 | 2.60 | 2.60 | 2.10 |
| 26 | gemini-4-argon | **2.43** | 0.29 | 2.10 | 2.60 | 2.20 | 2.60 | 2.40 | 2.90 | 2.20 |

**Most consistent:** minimax-m4 (0.15), opus-5-5 (0.19), gpt-6-1-terra (0.20).
**Most volatile:** haiku-5-5 (0.56), deepseek-v4-1-flash-1017 (0.52), minimax-m3-1-flash (0.52).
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
