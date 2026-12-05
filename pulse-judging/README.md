# Pulse Judging

## Leaderboard

Moving average of the last 7 judged run(s) (window: up to 7), 11-29 to 12-5. Each date column is that day's panel average for the model (all judges); a dash means the model did not run that day. Avg is the mean of the days the model ran. SD is the standard deviation of those days: low means consistent, high means it swings.

| Rank | Model | Avg | SD | 11-29 | 11-30 | 12-1 | 12-2 | 12-3 | 12-4 | 12-5 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gpt-6-2-astra | **3.50** | 0.38 | 3.40 | 3.50 | 3.40 | 4.10 | 3.20 | 3.00 | 3.90 |
| 2 | deepseek-v4-1-flash-1017 | **3.46** | 0.52 | 3.40 | 3.40 | 3.80 | 4.30 | 2.60 | 3.50 | 3.20 |
| 3 | qwen-3-8-max-0902 | **3.34** | 0.22 | 3.40 | 3.20 | 3.40 | 3.20 | 3.00 | 3.60 | 3.60 |
| 4 | deepseek-v4-pro | **3.32** | 0.34 | 3.10 | – | 3.60 | 3.50 | 2.80 | 3.20 | 3.70 |
| 5 | glm-5-3 | **3.29** | 0.29 | 2.90 | 3.10 | 3.50 | 3.20 | 3.20 | 3.80 | 3.30 |
| 6 | sonnet-5-5 | **3.29** | 0.32 | 2.80 | 3.40 | 3.50 | 3.10 | 3.60 | 3.00 | 3.60 |
| 7 | gpt-6-2-sol | **3.24** | 0.41 | 3.00 | 2.90 | 3.60 | 2.90 | 3.20 | 4.00 | 3.10 |
| 8 | minimax-m4 | **3.20** | 0.14 | – | – | – | – | – | 3.10 | 3.30 |
| 9 | qwen-4-max | **3.17** | 0.28 | 2.90 | 3.40 | 3.20 | 3.30 | 2.90 | 3.60 | 2.90 |
| 10 | opus-5-5 | **3.14** | 0.16 | 3.20 | 3.20 | 3.20 | 2.90 | 3.00 | 3.10 | 3.40 |
| 11 | glm-5-4 | **3.12** | 0.33 | – | – | – | 2.90 | 2.90 | 3.10 | 3.60 |
| 12 | fable-5-2 | **3.11** | 0.30 | 3.30 | 2.90 | 3.50 | 3.10 | 3.40 | 2.70 | 2.90 |
| 13 | fable-5-1 | **3.09** | 0.30 | 3.30 | 3.10 | 2.90 | 3.20 | 2.50 | 3.40 | 3.20 |
| 14 | ergo-1-0 | **3.03** | 0.23 | – | – | – | – | 2.90 | 3.30 | 2.90 |
| 15 | gemini-4-hydrogen | **2.99** | 0.45 | 2.20 | 3.10 | 3.50 | 2.80 | 2.80 | 3.00 | 3.50 |
| 16 | kimi-k3-1-pro | **2.97** | 0.35 | 2.70 | 3.30 | 2.40 | 2.90 | 3.40 | 3.20 | 2.90 |
| 17 | grok-4-7 | **2.96** | 0.34 | 3.10 | 2.60 | 3.30 | 3.20 | 2.90 | 2.40 | 3.20 |
| 18 | haiku-5-5 | **2.93** | 0.66 | 3.80 | 3.60 | 3.20 | 3.00 | 2.40 | 2.00 | 2.50 |
| 19 | minimax-m3-1-flash | **2.93** | 0.64 | 3.80 | 2.80 | 3.40 | 2.80 | 2.30 | 3.40 | 2.00 |
| 20 | gemini-4-carbon | **2.83** | 0.24 | 2.60 | 2.80 | 2.90 | 2.50 | 3.20 | 2.80 | 3.00 |
| 21 | gpt-6-1-sol | **2.79** | 0.30 | 2.50 | 2.60 | 3.20 | 2.50 | 3.20 | 2.70 | 2.80 |
| 22 | gemini-4-neon | **2.74** | 0.35 | 2.70 | 2.20 | 2.80 | 2.60 | 3.00 | 2.60 | 3.30 |
| 23 | gpt-6-luna | **2.73** | 0.42 | 2.10 | 2.50 | 3.20 | 3.20 | 3.00 | 2.70 | 2.40 |
| 24 | gpt-6-astra | **2.67** | 0.23 | 2.70 | 2.70 | 2.90 | 2.80 | 2.60 | 2.80 | 2.20 |
| 25 | gemini-4-argon | **2.46** | 0.27 | 2.40 | 2.10 | 2.60 | 2.20 | 2.60 | 2.40 | 2.90 |
| 26 | gpt-6-1-terra | **2.44** | 0.30 | 1.80 | 2.70 | 2.50 | 2.50 | 2.40 | 2.60 | 2.60 |

**Most consistent:** opus-5-5 (0.16), qwen-3-8-max-0902 (0.22), gpt-6-astra (0.23).
**Most volatile:** haiku-5-5 (0.66), minimax-m3-1-flash (0.64), deepseek-v4-1-flash-1017 (0.52).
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
