# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Saycho224/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Saycho224/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass. It sets the agent's role (the staff engineer who owns the codebase), names concrete non-negotiable constraints (strict typing with no escape hatches, explicit typed error handling, vitest coverage), and closes with a verification loop (`tsc --noEmit`, `eslint`, `vitest run`, `npm run build` — all four must exit 0) plus the proof artefacts the agent must show before calling the app shipped. Placeholders `{{APP}}` and `{{STACK}}` make it adaptable to any project.

`main.py` (Python 3.13, stdlib only) copies `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt` and verifies the copy by SHA-256.

## Entry

See [entry.txt](entry.txt).
