# 16 · Build Start

How we begin without breaking the plan. No feature is removed; some start later, behind a gate.

## 16.1 Decisions (ADRs)

| # | Decision | Why |
|---|---|---|
| 1 | Every action needs a scope token, passive recon included | One rule, no bypass path |
| 2 | A separate issuer holds the signing key | A compromised orchestrator cannot mint scope |
| 3 | Tokens are bound to subject, audience and client certificate | A stolen token is useless |
| 4 | Techniques are enforced by typed tools; shell has no target network by default | A sandbox cannot read intent in a command |
| 5 | The policy gate owns the tool registry; classification is rule-based | A tool or model cannot grade its own risk |
| 6 | Host broker disables, quarantines and restores; it never creates persistence | Keeps incident response, removes a root path |
| 7 | Third-party APIs get `public` or `synthetic` data only; unknown means blocked | Client data stays inside our boundary |
| 8 | Audit chain holds references, not personal data, and its head is anchored elsewhere | Allows erasure and detects rewrites |
| 9 | Postgres + pgvector + content-addressed files first | Fewest moving parts on one 16GB machine |

## 16.2 First 90 days, in order

A step starts only when the one before it meets its "done when".

| Weeks | Build | Done when |
|---|---|---|
| 1–2 | Repo hygiene, contracts in CI, engagement record format | `contracts/check.py` passes in CI |
| 2–4 | Token issuer + policy gate | Tests prove DENY for: no token, expired, wrong subject, out-of-scope target, revoked |
| 4–5 | Audit log with chain verification and remote anchor | A hand-edited event is detected |
| 5–7 | Tool bus, registry, egress proxy, sandbox | Out-of-scope network call fails at the proxy even if the gate is bypassed in a test |
| 7–10 | Orchestrator with deterministic verifier and budgets | A failing node stops at its limit and reports |
| 10–12 | C1 passive recon on our own domain | Cited dossier; every claim links to stored evidence |
| 12–13 | Eval set (held out) + red-team of the gate | Results recorded; blockers fixed before C2 |

## 16.3 Start gates

| Feature | Stays off until |
|---|---|
| Testing anything we do not own | Written authorization from the owner |
| Deep/dark web and credential-dump collection | Counsel approves the matrix in writing |
| Malware generation module | Counsel review, air-gapped machine, organization sign-off |
| Host agent outside our lab | External audit and signing are paid for |
| Client data | Data terms signed; local-only processing confirmed |

## 16.4 Open decisions for the founders

| # | Question | Default until decided |
|---|---|---|
| 1 | Licence for this repo and the code | All rights reserved |
| 2 | Should the repo be private? | Treat everything in it as public |
| 3 | Who are the Leads and Admins (dual control needs two people)? | No destructive or third-party work |
| 4 | Member split, vesting and IP assignment | [GOVERNANCE.md](../GOVERNANCE.md) stays a draft |
| 5 | Outside funding or revenue only? [10](10-budget-and-cost.md) has a pre-seed; [15](15-infrastructure-zero-budget.md) assumes none | Plan on $0 |
| 6 | Which counsel or college legal cell reviews India law exposure? | Own assets only |
| 7 | Hours per member per week | Re-date the roadmap once known |
