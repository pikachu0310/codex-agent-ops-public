---
name: iterate-to-evidence
description: Improve an existing software product, website, game, 3D experience, UI, or content surface through repeated observation, implementation, and verification. Use when the user asks to make something "feel better," polish or brush it up, spend substantial time improving quality, inspect screenshots or real gameplay repeatedly, find additional improvements autonomously, or continue until the result is genuinely finished rather than merely implemented.
---

# Iterate To Evidence

Turn broad quality requests into an evidence-backed improvement loop. Treat elapsed time and implementation volume as budgets, not proof of quality.

Scale the loop to the request. Use one observe-change-verify cycle for a narrow adjustment; use multiple cycles only when the request is broad or the re-observation reveals another material in-scope problem. Combine this orchestration skill with domain skills, which remain authoritative for tool and platform mechanics.

## Establish the contract

1. Read project instructions and the domain skills relevant to the surface.
2. Inspect the working tree and protect existing changes.
3. Restate the outcome, invariants, authorized mutations, and forbidden external actions.
4. Convert subjective language such as "good," "polished," or "easy to use" into a compact acceptance matrix.
5. Read [references/review-lenses.md](references/review-lenses.md) and select only the lenses relevant to this task.

Do not broaden authorization. Diagnose only when the user asked for investigation only. Do not publish, deploy, push, purchase, delete, or change live data unless the current request clearly authorizes that exact action.

## Build a baseline from the real surface

- Inspect source and documentation, but do not accept them as proof that the runtime experience works.
- Observe the ordinary user path with the actual browser, editor, game view, device size, or executable available for the project.
- Capture the minimum useful evidence: screenshots, timings, interaction counts, logs, failing tests, console output, or a short before-state note.
- Reproduce reported failures before changing code when practical.
- Separate facts seen directly from hypotheses that still need testing.

If the real surface cannot be observed, strengthen static checks and say exactly what remains unverified. Do not describe an unobserved visual or gameplay result as finished.

## Run the improvement loop

Repeat the following cycle:

1. Rank observed problems by user impact, confidence, effort, and regression risk.
2. Choose one coherent, high-impact slice. Avoid spreading work across many unfinished features.
3. Implement the smallest complete change that materially improves the acceptance matrix.
4. Run targeted static checks and tests.
5. Re-observe the changed surface through the ordinary user path.
6. Compare before and after. Look for new regressions, awkward transitions, unclear hierarchy, broken edge states, and platform-specific failures.
7. Record the remaining highest-impact problem and begin another cycle when it is still in scope.

Use screenshots as evidence to inspect, not as ceremonial attachments. When visual judgment matters, zoom into the affected area and also check the surrounding composition.

## Keep the loop disciplined

- Prefer several verified vertical slices over a large unverified rewrite.
- Preserve successful information architecture, gameplay contracts, data schemas, and user-owned content unless the request calls for changing them.
- Do not add features merely to make the task look substantial.
- Do not optimize for a requested number of hours by waiting or inventing scope. Continue doing useful work while meaningful, authorized improvements remain.
- Ask only for facts, credentials, taste decisions, or authority that cannot be derived safely. Make routine implementation decisions autonomously.
- Commit only when requested or when project instructions explicitly make incremental commits part of the workflow.

## Finish with evidence

Stop when all of the following are true:

- the requested outcome and selected acceptance criteria are met;
- the real surface has been re-observed after the last material change;
- relevant tests and diagnostics pass, or failures are clearly bounded;
- another iteration would be low-value, out of scope, or require new user authority;
- no temporary artifacts or accidental unrelated changes remain.

Report the baseline problems, completed iterations, verification evidence, and the most important remaining limitation. Do not call the result complete solely because the first implementation works.
