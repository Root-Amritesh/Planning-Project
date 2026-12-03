# ARGUS — Autonomous Cyber Intelligence System

> **Codename:** ARGUS
> **Status:** 🟦 Planning Phase — Architecture & Roadmap
> **Repo:** `Root-Amritesh/Planning-Project`
> **Classification of this document:** Internal Planning / Unrestricted

---

## 1. What this project is

ARGUS is a **domain-specialized autonomous AI system for cybersecurity** — not a chatbot, not a
copilot that waits for you to write prompts.

You talk to it like you talk to a senior human operator:

| You say | ARGUS does |
|---|---|
| *"Recon this company: `Acme Corp`"* | Full external recon — DNS, ASN, subdomains, employees, tech stack, breach exposure, footprint. Returns a structured dossier in minutes. |
| *"OSINT on this person / this image"* | Identity correlation, username pivoting, face/EXIF/metadata analysis, social graph, data-breach linkage. |
| *"Write me a cloud security architecture"* | Produces a reference architecture, then **attacks its own design**, finds the flaws, patches them, and hands you a hardened version + a findings report. |
| *"Find everything on this company"* | Multi-source intelligence fusion with citations and confidence scores. |
| *"This machine is infected — take it and clean it"* | Assumes host control through its privileged agent, performs containment, eradication, recovery, and emits a full timeline incident report. |
| *"Run a red team op against this target (authorized)"* | Executes an engagement-scoped offensive operation under signed Rules of Engagement. |

The core idea: **one command = one complete job**, executed fast, with evidence, and without
hand-holding.

---

## 2. What ARGUS is *not*

- ❌ A general chat assistant with a security skin.
- ❌ A wrapper around a single API call with a big system prompt.
- ❌ An unattended, ungoverned offensive tool.
- ❌ Something you deploy without authorization controls.

ARGUS is **gated by design**. Access is restricted to vetted defensive operators, red-team leads,
and designated leadership. Every action is authorized, scoped, logged, and attributable.

---

## 3. Architecture at a glance

```
┌─────────────────────────────────────────────────────────────────────────┐
│  OPERATOR LAYER                                                         │
│  Voice / CLI / Web Console  ·  Natural-language tasking ("do X")        │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
┌───────────────────────────────▼─────────────────────────────────────────┐
│  L1 · IDENTITY, AUTHORITY & POLICY GATE  (the "Constitution")           │
│  RBAC · signed engagement scopes (ROE tokens) · capability classes      │
│  human-in-the-loop for high-risk · deny-by-default                      │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
┌───────────────────────────────▼─────────────────────────────────────────┐
│  L2 · ORCHESTRATION CORE                                                │
│  Intent parser → task DAG planner → executor loop → recovery/replan     │
└──────┬───────────────────────────────┬─────────────────────────┬───────┘
       │                               │                         │
┌──────▼──────────┐  ┌─────────────────▼──────────┐  ┌───────────▼──────┐
│ L3 · MODEL      │  │ L4 · MEMORY & KNOWLEDGE    │  │ L5 · TOOL BUS   │
│ LAYER (router)  │  │ case files · episodic ·     │  │ typed tools,    │
│ fast / deep /   │  │ semantic · evidence store   │  │ MCP-style,      │
│ vision / code   │  │ (hash-chained, tamper-evident)│ │ rate-limited   │
└──────┬──────────┘  └────────────────────────────┘  └───────────┬──────┘
       │                                                        │
┌──────▼────────────────────────────────────────────────────────▼───────┐
│  L6 · EXECUTION PLANE (disposable isolation)                           │
│  Firecracker/gVisor micro-VMs per task · egress allowlists · no       │
│  lateral movement outside scope · full packet & syscall capture       │
└───────────────────────────────┬───────────────────────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────────────┐
│  L7 · HOST AGENT (boots with the system)                               │
│  signed service + eBPF sensors + minimal root broker                  │
│  (kernel visibility, policy-enforced privilege — NOT raw root)        │
└───────────────────────────────┬───────────────────────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────────────┐
│  L8 · OUTPUT, EVIDENCE & REPORTING                                     │
│  MITRE ATT&CK-mapped reports · forensics timeline · signed artifacts  │
└───────────────────────────────────────────────────────────────────────┘

        ┌───────────────────────────────────────────────┐
        │  CROSS-CUTTING · SELF-EVALUATION LOOP          │
        │  red-team-the-system · adversarial evals ·     │
        │  regression range · continuous hardening       │
        └───────────────────────────────────────────────┘
```

---

## 4. The honest answer to your three questions

### ⏱ How long?

| Milestone | When |
|---|---|
| Working agent MVP (recon + OSINT, human-supervised) | **3–6 months** |
| Domain-specialized model (clearly beats a generic LLM on cyber tasks) | **9–15 months** |
| Autonomous multi-stage ops + privileged host agent | **12–24 months** |
| Genuinely world-class / best-in-class | **24–48 months** |

There is no shortcut to "world class." Anyone who tells you otherwise is selling something.
But you do **not** need to train a frontier model from scratch to get 90% of the value — see
[Model Strategy](docs/04-model-strategy.md).

### 👥 How big a team?

| Phase | Headcount |
|---|---|
| Phase 0 — Foundation | 8–12 |
| Phase 1 — Agent MVP | 20–30 |
| Phase 2 — Model + autonomy | 50–80 |
| Phase 3 — World-class scale | 100–150 |

Detailed skill matrix → [Team & Hiring](docs/09-team-and-hiring.md)

### 💰 How much?

| Path | 12-month cost | 3-year cost |
|---|---|---|
| **Lean** (open-weights + strong agent harness + evals) | $4–8M | $25–50M |
| **Serious** (in-house post-training on own cluster) | $15–30M | $80–150M |
| **Frontier from scratch** (pretrain your own base model) | $60M+ | **$150M–$500M+** |

Detailed breakdown → [Budget & Cost](docs/10-budget-and-cost.md)

**Recommendation:** Start Lean. It reaches an operational, revenue-generating system in year one
and gives you the data flywheel you'd need before spending frontier money.

---

## 5. Repository contents

| Doc | What's in it |
|---|---|
| [01 · Vision & Scope](docs/01-vision-and-scope.md) | The thesis, the product definition, what "done" looks like |
| [02 · Capability Map](docs/02-capability-map.md) | Every capability broken into modules with inputs/outputs |
| [03 · System Architecture](docs/03-system-architecture.md) | The full 8-layer design, data flows, tech choices |
| [04 · Model Strategy](docs/04-model-strategy.md) | How to actually build the LLM — pretraining → SFT → RL → evals |
| [05 · Agent Runtime & Tools](docs/05-agent-runtime-and-tools.md) | Planner, tool bus, sandboxing, memory, integration catalog |
| [06 · Security, Governance & Access](docs/06-security-governance-and-access.md) | The gatekeeping model, ROE tokens, audit, kill switch |
| [07 · Self-Evaluation & Red Team](docs/07-self-evaluation-and-red-team.md) | How ARGUS attacks its own architecture and stays honest |
| [08 · Roadmap & Timeline](docs/08-roadmap-timeline.md) | Phase-by-phase plan with exit criteria |
| [09 · Team & Hiring](docs/09-team-and-hiring.md) | Roles, headcount, skill sets, seniority mix |
| [10 · Budget & Cost](docs/10-budget-and-cost.md) | Full cost model: people, compute, infra, tooling |
| [11 · Risks, Legal & Ethics](docs/11-risks-legal-and-ethics.md) | Failure modes, legal exposure, misuse resistance |

---

## 6. Design principles

1. **Task in, result out.** The operator states an outcome, not a procedure.
2. **Speed is a feature.** Bounded latency budgets per capability class.
3. **Evidence or it didn't happen.** Every claim carries a source and a hash.
4. **Deny by default.** No scope token, no action. Ever.
5. **Privilege is brokered, never ambient.** The kernel-level presence enforces policy — it does
   not grant blanket root.
6. **The system attacks itself first.** No release ships without surviving its own red team.
7. **Boring reliability beats clever autonomy.** Deterministic replan, no infinite loops.

---

## 7. Responsible use

ARGUS is intended for **authorized defensive and red-team operations only**. Deployment requires
signed Rules of Engagement per target, verifiable operator identity, and full audit logging.
See [Risks, Legal & Ethics](docs/11-risks-legal-and-ethics.md).

---

*Planning documents generated for the ARGUS program. Last updated: 2026-12-03.*
