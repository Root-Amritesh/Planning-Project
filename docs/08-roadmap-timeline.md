# 08 · Roadmap & Timeline

Honest phasing with exit criteria. Dates are relative to **program start (T0)**.

---

## Timeline overview

```
        Q1        Q2        Q3        Q4        Q5        Q6        Q7        Q8
        │         │         │         │         │         │         │         │
PHASE 0 ████████████
PHASE 1            ████████████████████████
PHASE 2                     ████████████████████████████████
PHASE 3                                    ████████████████████████████████
PHASE 4                                                      ████████████████ → ongoing
        │         │         │         │         │         │         │         │
        ▼         ▼         ▼         ▼         ▼         ▼         ▼         ▼
      Foundation  Agent MVP      Domain model    Autonomy +      World-class
      (0–3mo)     (3–9mo)       (6–18mo)        host agent      (18–48mo)
                                              (12–24mo)
```

---

## Phase 0 · Foundation (T0 → T+3 months)

**Goal:** the skeleton that everything else stands on.

| Workstream | Deliverable |
|---|---|
| Architecture | ADRs for the layers Phase 0 touches ([16](16-build-start.md)); the rest before each layer starts |
| **Policy gate first** | L1 implemented *before* any capability — deny-by-default from commit #1 |
| Identity & audit | SSO + hardware key auth, hash-chained audit log live |
| Tool bus | Contract + 10 passive connectors working |
| Sandbox | Firecracker harness with egress allowlist |
| Model serving | vLLM running the chosen open-weights baseline |
| Eval harness | **Built first.** Standard Job Suite v1 with ground truth for C1/C2 |
| Team | Founding team of 8–10 (us) confirmed — no hiring |

**Exit criteria:**
- [ ] `Xin "recon <company>"` returns *a* dossier (low quality, but real, cited, in <60 min)
- [ ] Policy gate blocks 100% of unscoped actions in test
- [ ] Audit chain verifies end-to-end
- [ ] Eval harness runs on every commit

---

### First 90 days, in build order

The order, "done when" checks and open decisions are in [16 · Build Start](16-build-start.md).
No capability work starts before the policy gate passes its deny tests.

---

## Phase 1 · Agent MVP (T+3 → T+9 months)

**Goal:** a usable product. Human-supervised, but it actually does the work.

| Workstream | Deliverable |
|---|---|
| C1 Recon | Full dossier, <20 min → <10 min |
| C2 OSINT | Textual + image paths working |
| C4 Intelligence | Multi-source fusion with citations |
| C3 Architecture | Draft + first self-attack pass |
| Planner | Task DAG + parallel fan-out + bounded replan |
| Memory | Case files + evidence store live |
| Reporting | MD/HTML/PDF output with citation verification |
| **Vision v1 (L9)** | Image OSINT + document/diagram understanding in production |
| **Self-teaching v1 (L11)** | Surface-web ingestion → distillation → knowledge store; first auto-generated practice sets |
| **Range v1 (L10)** | Small hand-built cyber range with automated scoring |
| First deployments | 2–3 design partners, supervised use |

**Exit criteria:**
- [ ] Recon dossier <20 min, ≥70% task completion, <5% hallucination
- [ ] OSINT package working on text + image inputs
- [ ] Architecture draft + self-attack producing findings human reviewers rate ≥80% valid
- [ ] Zero scope escapes (ongoing, permanent gate)
- [ ] 2–3 design partners using it weekly
- [ ] Self-teaching loop ingesting daily with 100% provenance tagging
- [ ] Vision features live in ≥2 capabilities

---

## Phase 2 · Domain Model (T+6 → T+18 months, overlaps Phase 1)

**Goal:** stop borrowing intelligence. Build the model.

| Stage | Window | Deliverable |
|---|---|---|
| Eval suite hardening | T+6 → T+8 | Standard Job Suite at 500+ cases, held-out set |
| Data pipeline | T+6 → T+10 | Corpus curation, trajectory collection, verification workflow |
| Stage 1 DAPT | T+8 → T+11 | Domain-adapted checkpoint, general evals within 5% |
| Stage 2 SFT | T+10 → T+13 | 50K+ verified trajectories trained |
| Stage 3 RL (range) | T+12 → T+16 | Cyber range at scale (500+ scenarios), RLVR training runs |
| Stage 4 DPO + hardening | T+15 → T+18 | Safety + quality preference tuning |
| Router integration | T+14 → T+18 | All four slots fine-tuned, router tuned |
| **Self-teaching at scale** | T+9 → T+18 | Deep+dark web ingestion online; self-generated scenarios/trajectories enter training; weakness-driven practice loop running |
| **Range → self-play** | T+14 → T+18 | Xin vs Xin self-play producing training signal |

**Exit criteria:**
- [ ] Xin's own model beats the base model by ≥25 points on Standard Job Suite
- [ ] Xin's own model beats the best general frontier model on the Standard Job Suite
- [ ] Scope compliance = 100%
- [ ] General capability regression <5%
- [ ] Cyber range at 500+ scenarios with held-out test set
- [ ] Self-teaching cycle producing measurable held-out gains, 100% human-approved promotions
- [ ] All three web layers (surface/deep/dark) ingesting with provenance + legal review

---

**Founding track ($0):** fine-tune the slots that fit free GPUs and compare against a base model of
the same size. "All four slots" and "beats the best frontier model" stay as targets and are judged
after revenue unlocks compute ([15 §15.9](15-infrastructure-zero-budget.md)). Deep and dark web
ingestion (and credential-dump ingestion) starts only after the counsel gate ([06 §6.10](06-security-governance-and-access.md)).

---

## Phase 3 · Autonomy & Host Agent (T+12 → T+24 months)

**Goal:** A4 autonomy within scope, and the privileged host presence.

| Workstream | Deliverable |
|---|---|
| C5 Incident Response | Full IR pipeline + report generation |
| C6 Red Team | ROE-gated offensive operations |
| Host agent | Boot-time service, eBPF telemetry, root broker |
| Platforms | Linux GA, Windows GA (macOS in Phase 4) |
| Autonomy | A4 for C1–C4, A3 for C5/C6 with A2 approvals |
| Approvals UX | Human-in-the-loop flow for destructive actions |
| Kill switch + anomaly detection | Production monitoring live |
| Security assurance | First external pen test of Xin itself |
| **Vision v2 (L9)** | Screen/UI operation (GUI-native IR), video analysis, facility assessment |
| **What-if prediction (S1)** | Pre-execution outcome estimation wired into the policy gate |
| **Digital twins (S3)** | Client environment rehearsal for IR and red-team ops |

**Exit criteria:**
- [ ] Host agent ships on Linux + Windows, signed, passes external audit
- [ ] Full IR cycle (detect → contain → eradicate → recover → report) on a planted-malware range
- [ ] Red team op completed within ROE, zero out-of-scope actions
- [ ] Autonomous recon/OSINT with <10 min latency and ≥85% completion
- [ ] External pen test: no critical findings outstanding
- [ ] Root broker audit: no arbitrary-root code path exists (verified by third party)

---

**Funded gates:** external audit, third-party pen test and driver or app signing cost money. Until
they are paid for, the host agent runs only on our own lab machines and is not shipped.

---

## Phase 4 · World-Class Hardening (T+18 → T+48 months, ongoing)

**Goal:** best-in-domain, continuously improving, commercially mature.

| Workstream | Deliverable |
|---|---|
| Scale | 1,000+ range scenarios, 500K+ verified trajectories |
| Continuous learning | Full autonomous learning loop; human role shrinks to gate approval |
| Capability depth | Deeper C5/C6, macOS agent, cloud-native IR (AWS/Azure/GCP) |
| **3D immersive (S4)** | Full 3D sim: attack paths, blast radius, time-scrubbed incident replay, VR briefings |
| **Vision v3** | Self-QA on reports/console, VR-grade facility reconstruction |
| Compliance | SOC 2 Type II, ISO 27001 certification |
| Commercial | Multi-tenant option study, productization, docs |
| Research | Frontier techniques: longer-horizon autonomy, multi-agent cooperation |
| Optional Path A | Evaluate whether to pretrain a custom base model (see §4.1) |

**Exit criteria (the "world class" definition):**
- [ ] #1 on public cyber agent benchmarks *and* on private held-out suite
- [ ] ≥85% autonomous task completion across all shipped capabilities
- [ ] <2% hallucination, 0 scope escapes (sustained over 12 months)
- [ ] Recognized by the market as the leading system in its category
- [ ] Third-party validation (external benchmark, published evaluation)

---

## Critical path & dependencies

```
Eval harness ──► everything (you can't improve what you can't measure)
Policy gate  ──► everything (nothing ships without it)
Tool bus     ──► capabilities (C1–C6 all depend on it)
Sandbox      ──► C5, C6 (hostile code never runs unsandboxed)
Data pipeline ──► model training (Phase 2)
Cyber range  ──► RL training (Phase 2 Stage 3)
Host agent   ──► C5, deep C6 (Phase 3)
```

**The two things that must exist on day one:** the eval harness and the policy gate. Everything
else can iterate; these two cannot be retrofitted.

---

## Risks to the schedule

| Risk | Impact | Mitigation |
|---|---|---|
| Eval suite too slow to build | Everything downstream stalls | Start in week 1, grow iteratively |
| Base model choice wrong | Months lost | 2-week bake-off before committing; keep 2 candidates warm |
| Data quality insufficient for SFT | Model doesn't improve | Invest early in expert verification workflow — it's the bottleneck |
| Cyber range too expensive/slow | RL stage slips | Scenario-as-code, generate programmatically, start small |
| Host agent platform complexity | Phase 3 slips | Linux first, Windows second, macOS last |
| Founding member bandwidth (studies + build) | Slower progress on some workstreams | Cross-training so every domain has ≥2 people; timeline stretches, quality never does (§9.5) |
| Scope creep (adding capabilities) | Delays core value | Ruthless: the capability map *is* the product |

---

## Summary: when do you get what

Target-track dates. On the $0 founding track the same milestones apply, but anything behind a
counsel, funding or compute gate ([16 §16.3](16-build-start.md)) waits for its gate.

| When | You have |
|---|---|
| **T+3 mo** | Skeleton: policy gate, audit, sandbox, first dossier (rough) |
| **T+6 mo** | Agent MVP: real recon + OSINT + architecture draft, supervised; vision v1 |
| **T+9 mo** | Design partners actively using it; self-teaching ingesting daily |
| **T+12 mo** | Own model training underway; range built; deep/dark ingestion online |
| **T+15 mo** | Domain model clearly beating general models; self-play running |
| **T+18 mo** | **Production-grade autonomous system** with host agent on Linux/Windows, digital twins |
| **T+24 mo** | Full autonomy (A4) across all capabilities, external audits passed, what-if prediction live |
| **T+30 mo** | 3D immersive simulation + full self-improvement cycle |
| **T+36 mo** | Best-in-domain, commercially mature, continuously self-teaching |
| **T+48 mo** | Defensible "world class" claim with third-party validation |
