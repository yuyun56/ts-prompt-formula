# One-Shot TypeScript Prompt Formula

[![Competition](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yuyun56/ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yuyun56/ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [make.fun](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty **"One-Shot TypeScript Prompt Formula"** ($2).

## The entry

> You are a staff TypeScript engineer. Build {APP} for {USERS} on {STACK} in one pass.
>
> CONTRACT FIRST: restate the spec as (1) typed inputs/outputs, (2) invariants, (3) failure modes. Implement only that contract - no extras or TODOs.
>
> RULES: strict:true; never any, @ts-ignore, non-null assertions or unchecked casts; narrow unknown at every boundary (I/O, network, env) via discriminated unions and zod schemas. Errors are values: return Result<T, E>; throw only at top level; handle every rejection. Pure functions first, effects at the edges. No new dependency without one line justifying it.
>
> DELIVER full files, never snippets: src/, tests for the happy path, every failure mode and boundary case, README with run commands.
>
> PROVE IT before saying done: run and paste output of npx tsc --noEmit, npm run lint, npm test, npm run build. Any failure: fix the cause, rerun all four. End with files changed, 3 design bullets, known limits. Ambiguous? State your assumption in one line, then proceed.

999 characters. The formula works in four moves a staff engineer would recognise. **Contract first** forces the agent to turn a vague request into typed inputs/outputs, invariants and failure modes before writing code, and forbids scope creep ("only that contract"). **Rules** close every TypeScript escape hatch — no `any`, no `@ts-ignore`, no non-null assertions, no unchecked casts — and push validation to the boundaries with discriminated unions and zod, while errors-as-values (`Result<T, E>`) makes failure handling explicit instead of hopeful. **Deliver** demands full files and tests for the happy path, every failure mode and boundary cases, so "done" cannot mean a snippet. **Prove it** is the part most prompts skip: the agent must actually run typecheck, lint, tests and build, paste the real output, and loop until all four pass — the proof, not the claim, is what ships. Three placeholders ({APP}, {USERS}, {STACK}) make the same text reusable on any project, and the ambiguity clause (state the assumption in one line, then proceed) keeps one shot from stalling on a clarifying question.

## The gate

A sealed scorer checks that `/output/entry.txt` is UTF-8 text of 1 to 1000
characters, not only whitespace. Only a valid entry goes before the judge
model, which compares formulas two at a time on which one a senior staff
engineer would hand their own team before a sprint.

## How it works

`main.py` writes the formula to `/output/entry.txt` (with a local
`output/entry.txt` fallback) and validates it first: UTF-8 text, 1–1000
characters, not only whitespace. After writing, it re-reads the file and
re-validates what actually landed on disk.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
