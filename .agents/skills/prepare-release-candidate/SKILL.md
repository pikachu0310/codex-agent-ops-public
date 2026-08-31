---
name: prepare-release-candidate
description: Audit and finish a software product, website, game, service, or content artifact before a public release, launch, or announcement. Use when the user asks for a release-readiness review, final pre-release improvements, launch blockers, P0/P1/P2/P3 classification, a release candidate, a GO or NO-GO decision, or a short human launch checklist. Supports audit-only requests and explicitly authorized implementation, but never treats preparation as permission to deploy or publish. Do not use for a simple already-validated deployment when no readiness audit is requested.
---

# Prepare Release Candidate

Produce a defensible release decision from the actual product state. Optimize for preventing severe user harm and launch failure, not for adding the most features.

## Define the release boundary

1. Identify the exact artifact, intended audience, release channel, target time, and supported platforms.
2. Read project instructions, current-state documents, recent diffs, and relevant domain skills.
3. Separate audit authority, local-fix authority, and external-release authority.
4. Preserve unrelated changes, publication state, collaborators, data, and credentials.
5. Read [references/release-lenses.md](references/release-lenses.md) and select the applicable checks.

If the request is audit-only, report findings without editing. If it asks to finish or fix the release candidate, implement safe in-scope blockers locally. Never deploy, publish, announce, push, merge, send, purchase, or mutate production data unless the current request explicitly authorizes that exact action.

## Establish the candidate

- Record the branch or revision, working-tree state, runtime environment, configuration assumptions, and known unverified dependencies.
- Compare public claims, screenshots, documentation, and announcement copy with the behavior actually present.
- Identify the smallest core journey that proves the release promise, plus the most damaging failure paths.
- Prefer a reproducible local or test environment. Keep production checks read-only and minimal unless live mutation is explicitly authorized.

## Audit by severity

Classify every actionable finding:

- **P0 — stop immediately:** destructive behavior, critical security/privacy exposure, unrecoverable data loss, or the product fundamentally cannot operate.
- **P1 — release blocker:** the primary journey fails, common users become stuck, a major platform is broken, claims materially contradict behavior, or rollback/operations are unsafe.
- **P2 — fix if safely achievable:** significant confusion, accessibility or performance problems, weak failure recovery, or visible quality defects that do not block the core journey.
- **P3 — defer deliberately:** low-impact polish, optional features, rare edge cases with safe recovery, and improvements without release risk.

For each P0-P2 finding, include evidence, affected users, reproduction, likely cause, proposed correction, verification, and rollback implications.

## Fix the candidate

When changes are authorized:

1. Fix P0 and P1 before adding features.
2. Take only short, low-risk P2 fixes that can be verified within the current release window.
3. Keep every change independently understandable and reversible.
4. Re-run the affected core journey after each material fix.
5. Avoid broad refactors, schema changes, dependency churn, or visual rewrites unless they are necessary to remove a blocker.

Do not hide a blocker by weakening a test, suppressing an error, removing disclosure, or narrowing supported behavior without making that product decision explicit.

## Verify the candidate

Use the real supported surface and cover, as applicable:

- new-user entry through first value;
- normal returning-user flow;
- empty, loading, partial, offline, permission-denied, and failure recovery states;
- desktop/mobile/VR/controller/browser variants in the stated support boundary;
- authentication, authorization, ownership, input validation, public visibility, privacy, and abuse resistance;
- persistence, migration, backup, rollback, monitoring, capacity, and dependency failure;
- accessibility, performance, console/log health, build, automated tests, and major links;
- announcement, help, policy, screenshots, and product behavior consistency.

Do not claim a visual, gameplay, multiplayer, migration, or production result that was not actually exercised. Mark it as a human check or remaining risk.

## Issue the release decision

Choose exactly one:

- **GO:** no open P0/P1; core journeys and rollback are verified; remaining risks are acceptable and explicit.
- **CONDITIONAL GO:** no open P0; narrowly bounded P1-equivalent uncertainty or operational prerequisites remain, with named owners and checks before release.
- **NO-GO:** any P0, unresolved P1, unverified destructive migration, unsafe rollback, or inability to test the product's main promise.

Report:

1. candidate identity and scope;
2. severity table and fixes made;
3. verification evidence and untested areas;
4. GO / CONDITIONAL GO / NO-GO with rationale;
5. a roughly five-minute human launch checklist;
6. deferred P2/P3 work and rollback/monitoring notes.

Treat the decision as advice. External release remains a separate action requiring current authorization.
