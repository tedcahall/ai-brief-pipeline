# Pulse Judging

## Leaderboard

Moving average of the last 7 judged run(s) (window: up to 7), 11-28 to 12-4. Each date column is that day's panel average for the model (all judges); a dash means the model did not run that day. Avg is the mean of the days the model ran. SD is the standard deviation of those days: low means consistent, high means it swings.

| Rank | Model | Avg | SD | 11-28 | 11-29 | 11-30 | 12-1 | 12-2 | 12-3 | 12-4 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deepseek-v4-1-flash-1017 | **3.57** | 0.54 | 4.00 | 3.40 | 3.40 | 3.80 | 4.30 | 2.60 | 3.50 |
| 2 | gpt-6-2-astra | **3.44** | 0.34 | 3.50 | 3.40 | 3.50 | 3.40 | 4.10 | 3.20 | 3.00 |
| 3 | gpt-6-2-sol | **3.30** | 0.42 | 3.50 | 3.00 | 2.90 | 3.60 | 2.90 | 3.20 | 4.00 |
| 4 | glm-5-3 | **3.29** | 0.29 | 3.30 | 2.90 | 3.10 | 3.50 | 3.20 | 3.20 | 3.80 |
| 5 | qwen-4-max | **3.27** | 0.29 | 3.60 | 2.90 | 3.40 | 3.20 | 3.30 | 2.90 | 3.60 |
| 6 | sonnet-5-5 | **3.26** | 0.29 | 3.40 | 2.80 | 3.40 | 3.50 | 3.10 | 3.60 | 3.00 |
| 7 | deepseek-v4-pro | **3.22** | 0.29 | 3.10 | 3.10 | – | 3.60 | 3.50 | 2.80 | 3.20 |
| 8 | qwen-3-8-max-0902 | **3.20** | 0.33 | 2.60 | 3.40 | 3.20 | 3.40 | 3.20 | 3.00 | 3.60 |
| 9 | fable-5-2 | **3.13** | 0.29 | 3.00 | 3.30 | 2.90 | 3.50 | 3.10 | 3.40 | 2.70 |
| 10 | minimax-m4 | **3.10** | – | – | – | – | – | – | – | 3.10 |
| 11 | ergo-1-0 | **3.10** | 0.28 | – | – | – | – | – | 2.90 | 3.30 |
| 12 | fable-5-1 | **3.09** | 0.30 | 3.20 | 3.30 | 3.10 | 2.90 | 3.20 | 2.50 | 3.40 |
| 13 | opus-5-5 | **3.09** | 0.12 | 3.00 | 3.20 | 3.20 | 3.20 | 2.90 | 3.00 | 3.10 |
| 14 | minimax-m3-1-flash | **3.07** | 0.50 | 3.00 | 3.80 | 2.80 | 3.40 | 2.80 | 2.30 | 3.40 |
| 15 | kimi-k3-1-pro | **3.03** | 0.37 | 3.30 | 2.70 | 3.30 | 2.40 | 2.90 | 3.40 | 3.20 |
| 16 | haiku-5-5 | **2.99** | 0.63 | 2.90 | 3.80 | 3.60 | 3.20 | 3.00 | 2.40 | 2.00 |
| 17 | glm-5-4 | **2.97** | 0.12 | – | – | – | – | 2.90 | 2.90 | 3.10 |
| 18 | gemini-4-hydrogen | **2.93** | 0.40 | 3.10 | 2.20 | 3.10 | 3.50 | 2.80 | 2.80 | 3.00 |
| 19 | grok-4-7 | **2.86** | 0.36 | 2.50 | 3.10 | 2.60 | 3.30 | 3.20 | 2.90 | 2.40 |
| 20 | gpt-6-1-sol | **2.79** | 0.30 | 2.80 | 2.50 | 2.60 | 3.20 | 2.50 | 3.20 | 2.70 |
| 21 | gemini-4-neon | **2.77** | 0.40 | 3.50 | 2.70 | 2.20 | 2.80 | 2.60 | 3.00 | 2.60 |
| 22 | gemini-4-carbon | **2.73** | 0.29 | 2.30 | 2.60 | 2.80 | 2.90 | 2.50 | 3.20 | 2.80 |
| 23 | gpt-6-astra | **2.73** | 0.11 | 2.60 | 2.70 | 2.70 | 2.90 | 2.80 | 2.60 | 2.80 |
| 24 | gpt-6-luna | **2.73** | 0.42 | 2.40 | 2.10 | 2.50 | 3.20 | 3.20 | 3.00 | 2.70 |
| 25 | gpt-6-1-terra | **2.44** | 0.30 | 2.60 | 1.80 | 2.70 | 2.50 | 2.50 | 2.40 | 2.60 |
| 26 | gemini-4-argon | **2.41** | 0.20 | 2.60 | 2.40 | 2.10 | 2.60 | 2.20 | 2.60 | 2.40 |

**Most consistent:** gpt-6-astra (0.11), glm-5-4 (0.12), opus-5-5 (0.12).
**Most volatile:** haiku-5-5 (0.63), deepseek-v4-1-flash-1017 (0.54), minimax-m3-1-flash (0.50).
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
