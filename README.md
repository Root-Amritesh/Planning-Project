<div align="center">

<!-- ─────────────────────────  XIN  ───────────────────────── -->

<img src="assets/logo.svg" alt="Xin logo" width="140" height="140">

# ⬡ XIN

### *The Autonomous Cyber Intelligence System*

**Not a chatbot. Not a copilot. An operator.**

[![Status](https://img.shields.io/badge/status-planning-22D3EE?style=for-the-badge&logo=terminal&logoColor=black)](#-what-xin-is)
[![Layers](https://img.shields.io/badge/architecture-12--layer-8B5CF6?style=for-the-badge)](#-architecture)
[![Docs](https://img.shields.io/badge/docs-16%20files-0EA5E9?style=for-the-badge)](#-documentation)
[![SelfTeaching](https://img.shields.io/badge/self--teaching-yes-10B981?style=for-the-badge&logo=openai&logoColor=black)](#-the-four-pillars)
[![Gate](https://img.shields.io/badge/access-gated%20%26%20scoped-F59E0B?style=for-the-badge&logo=lock&logoColor=black)](#-access--governance)

<img src="assets/banner.svg" alt="Xin banner" width="100%">

</div>

---

## <img src="assets/logo.svg" alt="" width="22"> What Xin Is

Xin is a **domain-specialized autonomous AI for cybersecurity**. You give it an outcome in
plain language — the way you'd brief a human operator — and it does the whole job: plans,
executes, verifies, and returns a finished, evidenced deliverable.

> *"Recon Acme Corp"* → full cited dossier in under 10 minutes.
> *"This machine is infected, take it"* → contained, cleaned, and a complete incident report.
> *"Attack this system — you have authorization"* → an engagement-scoped red-team operation.

**Every action is scoped, logged, and attributable. Nothing runs without a signed authorization** —
passive recon included.

### The one-liner

<table>
<tr><td>

**Xin = one command → one complete job → real evidence → no hand-holding — and it gets better
every week it runs.**

</td></tr>
</table>

---

## <img src="assets/logo.svg" alt="" width="22"> See It In Action

| You say | Xin does |
|:---|:---|
| 🗣️ *"Recon this company: `Acme Corp`"* | Resolves the entity, fans out across DNS, certificates, ASN, tech stack, people, exposure & breaches — returns a **structured dossier, every claim cited** |
| 🗣️ *"OSINT on this person / this image"* | Username pivoting, breach correlation, social graph, EXIF recovery, perceptual hashing, face & reverse-image pivoting |
| 🗣️ *"Write me a cloud security architecture"* | Drafts it, then **attacks its own design** six different ways, patches every flaw it finds, re-attacks, and hands you a hardened package |
| 🗣️ *"Find everything on this company"* | Multi-source intelligence fusion with confidence scores and a full source appendix |
| 🗣️ *"This system has malware — take it and clean it"* | Takes host control, contains, eradicates, recovers — then emits a **minute-by-minute timeline of how it drove the attacker out** |
| 🗣️ *"Hack into this system (authorized)"* | Chief Red Team Officer execution — strictly inside signed Rules of Engagement |
| 🗣️ *"Teach yourself"* | Ingests **surface, deep & dark web**, distills it, writes its own practice scenarios, drills its weak spots — through a **human-gated** release cycle |
| 🗣️ *"Simulate what happens if…"* | What-if prediction in seconds · full cyber ranges · **digital twins** of client environments · **real 3D immersive simulations** |
| 🖼️ *Any image, screenshot, video, document* | **Computer vision** is a first-class sense — reads them, reasons over them, acts on them |

---

## <img src="assets/logo.svg" alt="" width="22"> The Four Pillars

<table>
<tr>
<td width="50%" valign="top">

### ⚡ 1 · Autonomous Operator
Not a Q&A machine. A **plan → execute → verify → replan** runtime with parallel fan-out,
bounded retries, and a verifier that proves every step before calling it done.

- Task DAG planning, not a chain
- Sub-second intent parsing
- Hard latency & cost budgets on everything
- Deterministic replay of every run

➡️ [Capability map](docs/02-capability-map.md) · [Runtime](docs/05-agent-runtime-and-tools.md)

</td>
<td width="50%" valign="top">

### 🧠 2 · Self-Teaching
It finds its own gaps and drills them.

- Ingests **surface / deep / dark web** — provenance-tagged, malware-sandboxed
- Generates its own scenarios, trajectories & adversarial variants
- **Self-play**: Xin-vs-Xin in simulation
- *Autonomy in learning. Human authority in deployment.*

➡️ [Self-Teaching Engine](docs/12-self-learning-flywheel.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎮 3 · Simulation & 3D
Rehearse before you act.

- **S1** What-if prediction — before any consequential action
- **S2** Cyber range — reproducible worlds with ground truth (powers RL)
- **S3** Digital twin — rehearse IR/red-team ops without touching production
- **S4** Real-time **3D** — walk the network, watch attack paths move, scrub the timeline

➡️ [Simulation & 3D Engine](docs/13-simulation-engine.md)

</td>
<td width="50%" valign="top">

### 👁️ 4 · Computer Vision
It has eyes.

- Image OSINT · document & diagram reading
- **Screen/UI operation** — drives GUI tools like a human (big IR unlock)
- Video analysis · facility assessment
- Report & 3D scene generation

➡️ [Computer Vision](docs/14-computer-vision.md)

</td>
</tr>
</table>

---

## <img src="assets/logo.svg" alt="" width="22"> Architecture

```mermaid
flowchart TB
    OP["<b>L0 · OPERATOR</b><br/>Voice · CLI · Console — plain-language tasking"]
    GATE["<b>L1 · POLICY GATE</b> ⛔<br/>RBAC · signed ROE tokens · deny-by-default<br/><i>the Constitution — A5 unbounded mode does not exist</i>"]
    ORCH["<b>L2 · ORCHESTRATION</b><br/>intent → task DAG → executor → verify → replan"]
    MODEL["<b>L3 · MODEL LAYER</b><br/>router: fast · deep · code · vision · long-context"]
    MEM["<b>L4 · MEMORY</b><br/>case files · evidence store · hash-chained"]
    TOOLS["<b>L5 · TOOL BUS</b><br/>typed · rate-limited · re-checks scope"]
    EXEC["<b>L6 · EXECUTION PLANE</b><br/>Firecracker micro-VMs · egress allowlist"]
    HOST["<b>L7 · HOST AGENT</b><br/>boots with system · eBPF telemetry · brokered root"]
    OUT["<b>L8 · REPORTING &amp; EVIDENCE</b><br/>ATT&amp;CK-mapped · tamper-evident"]
    VIS["<b>L9 · VISION</b> 👁️<br/>image · document · screen · video · facility"]
    SIM["<b>L10 · SIMULATION</b> 🎮<br/>what-if · range · digital twin · 3D"]
    LEARN["<b>L11 · SELF-LEARNING</b> 🧠<br/>surface/deep/dark → distill → practice → gated promotion"]

    OP --> GATE --> ORCH
    ORCH --> MODEL
    ORCH --> MEM
    ORCH --> TOOLS --> EXEC --> HOST --> OUT
    OUT --> VIS --> SIM --> LEARN
    LEARN -.->|"improves"| MODEL

    classDef gate fill:#7f1d1d,stroke:#ef4444,color:#fff
    classDef newPillar fill:#1e1b4b,stroke:#8b5cf6,color:#fff
    class GATE gate
    class VIS,SIM,LEARN newPillar
```

> **Four independent verifications** of every scope token (L1 → L5 → egress proxy → L7). A compromised
> orchestrator *still* can't act outside authorization.

Full detail → [System Architecture](docs/03-system-architecture.md)

---

## <img src="assets/logo.svg" alt="" width="22"> The Honest Answers

### ⏱️ How long?

```mermaid
gantt
    title Xin roadmap (T0 → 48 months)
    dateFormat  YYYY-MM
    axisFormat  %b %y
    section Foundation
    Skeleton: gate · audit · sandbox        :a1, 2027-01-01, 3M
    section Delivery
    Agent MVP (recon + OSINT + vision v1)   :a2, after a1, 6M
    Self-teaching loop v1                   :a3, 2027-07-01, 6M
    section Intelligence
    Cyber range + RL domain model           :a4, 2027-10-01, 9M
    Digital twins + vision across caps      :a5, 2028-01-01, 12M
    section Autonomy
    Autonomous ops + host agent             :a6, 2028-01-01, 12M
    3D immersive + full self-improvement    :a7, 2028-07-01, 12M
    section World class
    Best-in-class + third-party validation  :a8, 2029-01-01, 24M
```

| Milestone | When |
|:---|:---|
| Working agent MVP (supervised) | **6–9 months** |
| Self-teaching loop v1 | **6–12 months** |
| Cyber range at scale + RL-trained model | **9–15 months** |
| Digital twins + CV across all capabilities | **12–18 months** |
| Autonomous ops + privileged host agent | **12–24 months** |
| 3D immersive + full self-improvement cycle | **18–30 months** |
| Genuinely world-class | **24–48 months** |

> There is no shortcut to "world class." But you do **not** need to pretrain a frontier model
> to get 90% of the value — see [Model Strategy](docs/04-model-strategy.md).

### 👥 Who's building it?

**Us — the founding team: 8–10 college members, including the founder.** The entire project is
built by us, collaboratively, at our own pace. No hired team, no funded headcount — every member
owns multiple technical domains and contributes directly to building the technology.

| Phase | Team | Focus of the founding team |
|:---|:---:|:---|
| **0 · Foundation** | **8–10** | Architecture, policy gate, evals, tool bus |
| **1 · Agent MVP** | **8–10** | Capabilities, planner, reporting, vision v1 |
| **2 · Model + self-teaching** | **8–10** | Training, cyber range, data pipeline |
| **3 · Autonomy** | **8–10** | Host agent, IR, red team, twins, 3D |
| **4 · World-class** | **8–10** | Hardening, research depth, compliance groundwork |

**Hiring happens later** — only after commercialisation, funded by revenue or investment, and only
as the business genuinely requires it.

**Our rarest asset:** someone who is *both* a strong ML engineer and a practicing security
professional. We can't hire that profile — so we cross-train into it.

➡️ [Founding seats, skill matrix & future hiring](docs/09-team-and-hiring.md)

### 💰 How much?

**Right now: $0 payroll.** We build the entire project ourselves — the costs below are what a
*funded company* would spend, kept as reference for the day we commercialise.

**Our actual founding-phase budget:**

| What we spend | Cost |
|:---|---:|
| **Everything during development** — compute, CI, storage, data, models, tooling | **$0** — free tiers (Colab/Kaggle/HF) + our own machines |
| **Extra storage, when disks fill up** | **Ad-hoc, as needed** — a drive now and then (~$30–100 each) |
| **Recurring monthly cost** | **$0 — always** |

**No money exists until we sell the fully completed project.** Until then the *only* thing
this project ever buys is extra storage when we need it — nothing else, ever.

> The constraint in the founding phase is **time, not money** — we pay with pace, never with
> quality.
>
> **How we actually run it:** our own machines (HP Victus 15 as an always-on Ubuntu server,
> the founder's Legion 5, every member's laptop) + **GitHub as our control plane / "servers"**
> + free-tier GPUs and free-tier model APIs — **$0/month, always**. Paid model APIs (including
> Ergo) unlock **only after the first sale**. The one thing we ever buy: extra storage, when
> disks fill up.
> ➡️ [Full zero-budget infrastructure plan](docs/15-infrastructure-zero-budget.md)

**Reference — what it costs a funded company (post-commercialisation):**

```mermaid
xychart-beta
    title "Funded-company reference cost (USD millions)"
    x-axis ["Lean 1yr", "Lean 3yr", "Serious 1yr", "Serious 3yr", "Frontier 3yr"]
    y-axis "USD M" 0 --> 500
    bar [6, 40, 22, 88, 325]
```

| Path (funded reference) | 12-month | 3-year | What you get |
|:---|---:|---:|:---|
| 🟢 **Lean** — open weights + great harness | $4–8M | $26–54M | Working operator in year one |
| 🟡 **Serious** — in-house post-training | $14–30M | $58–119M | **Best-in-domain + a moat nobody can copy** |
| 🔴 **Frontier** — pretrain your own base | $60M+ | $150–500M+ | Usually the wrong call for a specialist |

**Strategy still applies to us now:** we follow the **Lean** approach (open weights + strong
harness + evals), graduate to **Serious**-style in-house training as compute budget allows, and
never consider **Frontier** unfunded. The moat isn't the base model — everyone can download the
same one. It's your **verified trajectory corpus + your cyber range**, which competitors cannot
download.

➡️ [Full cost model](docs/10-budget-and-cost.md)

---

## <img src="assets/logo.svg" alt="" width="22"> Access & Governance

<table>
<tr>
<td width="50%" valign="top">

**🔒 Gated by design** — there is no anonymous mode.

| Tier | Who |
|:---|:---|
| T0 Observer | Leadership, auditors |
| T1 Analyst | Defensive analysts |
| T2 Operator | Red team / IR practitioners |
| T3 Lead | Engagement leads (annual re-vetting) |

- Hardware security key **mandatory**
- Every engagement needs a **signed scope token**
- Destructive actions need **dual control**
- Recertification every **90 days**

</td>
<td width="50%" valign="top">

**📜 Five non-negotiables**

1. **No unscoped action** — verified at independent points (gate, tool bus, egress, host agent)
2. **No ambient root** — a brokered, allowlisted privilege layer, never a root shell
3. **Every action attributable** — hash-chained, append-only, dual-written audit
4. **Kill switch** — tested quarterly, drops to read-only telemetry
5. **It never promotes itself** — learning is autonomous, deployment is human-gated

</td>
</tr>
</table>

➡️ [Governance](docs/06-security-governance-and-access.md) · [Risks, Legal & Ethics](docs/11-risks-legal-and-ethics.md)

---

## <img src="assets/logo.svg" alt="" width="22"> Design Principles

<table>
<tr>
<td width="33%" valign="top">

**1.** Task in, result out
**2.** Speed is a feature
**3.** Evidence or it didn't happen
**4.** Deny by default
**5.** Privilege is brokered, never ambient

</td>
<td width="33%" valign="top">

**6.** The system attacks itself first
**7.** Boring reliability beats clever autonomy
**8.** It teaches itself — but never promotes itself
**9.** Rehearse before you act
**10.** It has eyes

</td>
<td width="33%" valign="top">

> **Autonomy in learning.**
> **Human authority in deployment.**
>
> The line that makes a
> self-improving offensive system
> defensible — and auditable.

</td>
</tr>
</table>

---

## <img src="assets/logo.svg" alt="" width="22"> Documentation

<div align="center">

| | | |
|:---:|:---|:---|
| [01](docs/01-vision-and-scope.md) | **Vision & Scope** | Thesis, autonomy levels, what "done" means |
| [02](docs/02-capability-map.md) | **Capability Map** | 11 capabilities · ~60 modules · I/O & latency budgets |
| [03](docs/03-system-architecture.md) | **System Architecture** | The full 12-layer design & tech choices |
| [04](docs/04-model-strategy.md) | **Model Strategy** | How to actually build the LLM: DAPT → SFT → RL → DPO |
| [05](docs/05-agent-runtime-and-tools.md) | **Agent Runtime & Tools** | Planner, tool catalog, sandboxing, memory |
| [06](docs/06-security-governance-and-access.md) | **Governance & Access** | Roles, scope tokens, audit, kill switch |
| [07](docs/07-self-evaluation-and-red-team.md) | **Self-Evaluation** | How Xin attacks its own architecture |
| [08](docs/08-roadmap-timeline.md) | **Roadmap & Timeline** | Phase-by-phase with exit criteria |
| [09](docs/09-team-and-hiring.md) | **Team & Hiring** | 8–10 founding seats, skill matrix, future hiring |
| [10](docs/10-budget-and-cost.md) | **Budget & Cost** | Founding $0-payroll budget + funded reference scenarios |
| [11](docs/11-risks-legal-and-ethics.md) | **Risks, Legal & Ethics** | Threat model, legal design rules, misuse resistance |
| [12](docs/12-self-learning-flywheel.md) | 🧠 **Self-Teaching Engine** | Surface/deep/dark ingestion → practice → gated promotion |
| [13](docs/13-simulation-engine.md) | 🎮 **Simulation & 3D** | What-if · range · digital twin · immersive 3D |
| [14](docs/14-computer-vision.md) | 👁️ **Computer Vision** | Vision as a first-class function |
| [15](docs/15-infrastructure-zero-budget.md) | 🖥️ **Zero-Budget Infrastructure** | Our own systems + GitHub as servers + free-tier compute |
| [16](docs/16-build-start.md) | 🚀 **Build Start** | Decisions, first 90 days, open questions |
| [contracts](contracts/) | **Contracts** | Machine-checked schemas for task, token, tool, audit |

</div>

---

## <img src="assets/logo.svg" alt="" width="22"> Responsible Use

Xin is built for **authorized defensive and red-team operations only**. Deployment requires
signed Rules of Engagement per target, verifiable operator identity, and full audit logging.

Every capability is scoped, logged, and attributable — the design makes misuse *harder* than the
status quo, and always traceable.

---

<div align="center">

<img src="assets/logo.svg" alt="Xin logo" width="60">

**⬡ XIN** · *The Autonomous Cyber Intelligence System*

`one command → one complete job`

<sub>Planning Phase · Internal Documentation · Last updated 2026-12-26</sub>

</div>
