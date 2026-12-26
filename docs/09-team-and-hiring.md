# 09 · Founding Team & Hiring Philosophy

---

## 9.1 Founding philosophy

> **We are the founding team.** This project is being built entirely by us — a small group of
> college students — collaboratively, regardless of how long it takes. We research, learn,
> engineer, experiment, test and develop every essential component ourselves, using our
> collective abilities.

Three disciplines matter more than three job titles:

1. **ML/AI research** — the ability to learn, reproduce and advance model-building techniques
2. **Cybersecurity practice** — red team, IR, OSINT, architecture, malware analysis
3. **Systems engineering** — the ability to build things that don't fall over

**Our advantage does not come from headcount.** It comes from engineering ability, research
discipline, intelligence, execution and commitment. We are the founding engineers, researchers,
architects and builders — **we make this happen ourselves first**, and we hire only when the
technology and the business justify expanding the company.

**This is not a college assignment to obtain academic marks.** We are building the foundation of
a company we intend to establish after successfully developing the technology. Our lack of
initial funding determines **when** we hire — it never determines the **standard** of engineering
we achieve.

> **Small founding team. Enormous technical ambition. No compromise on engineering quality.**

---

## 9.2 Founding team size — 8 to 10 (firm)

**Total founding team: 8–10 members, including the founder.** This is a fixed requirement.

| Principle | What it means in practice |
|---|---|
| **Small by design** | 8–10 members total. No 20, 50 or 100-person founding team. |
| **Every member counts** | Each member holds meaningful technical responsibilities with real ownership. |
| **Multi-domain ownership** | Members own multiple technical domains — responsibilities distributed by individual strength. |
| **Collective coverage** | We collectively acquire the knowledge required across AI research, cybersecurity, systems engineering and infrastructure. |
| **Quality of person over quantity** | We prioritise capable, curious and genuinely committed people over headcount. |
| **Everyone builds** | Every team member contributes directly to building the technology. No pure-management seats, no chart-filling. |

**No artificial positions.** We do not create roles to fill an organisational chart. The objective
is the **highest possible engineering output from 8–10 founding members**.

---

## 9.3 Reference responsibility allocation (8–10 members)

Members are allocated by **strength, not title**. The table below is a reference structure for a
**9-member** team — it compresses to 8 (merge seats 3 into 2) or expands to 10 (add an
Assurance & Documentation seat). Every seat is hands-on.

| # | Seat | Primary domain | Secondary domains | Core ownership |
|---|---|---|---|---|
| 1 | **Founder · Chief Architect** | Architecture & vision | Policy gate (L1), technical docs | Overall architecture, scope discipline, cross-domain design decisions, the quality bar |
| 2 | **ML Systems Lead** | Model layer (L3) | Data curation, inference optimization | Training pipeline (DAPT/SFT), model serving, quantization, throughput |
| 3 | **Post-Training & Evaluation Lead** | RL / DPO / evals | Cyber range scoring | RLVR training, preference tuning, **eval harness**, held-out discipline, release gates |
| 4 | **Agent Runtime Lead** | Orchestration (L2, L4, L5) | Reporting pipeline (L8) | Planner, executor loop, tool bus, memory, verification, bounded replan |
| 5 | **Offensive Security Lead** | C1–C4, C6 | Threat modeling, ROE design | Recon/OSINT/intelligence capabilities, red-team engine, architecture self-attack |
| 6 | **Defensive Security & Malware Lead** | C5, internal red team | Detection engineering | IR pipeline, forensics, malware analysis, **attacks Xin itself** |
| 7 | **Systems & Host Agent Lead** | Execution (L6), host agent (L7) | Deployment, supply chain | Sandbox/microVMs, eBPF telemetry, root broker, Linux/Windows internals |
| 8 | **Data & Self-Teaching Lead** | Knowledge acquisition (L11) | Knowledge graph, provenance | Surface/deep/dark ingestion, distillation, self-generated practice, learning gates |
| 9 | **Vision, Simulation & 3D Lead** | Vision (L9), simulation (L10) | Report/3D rendering | Vision pipeline, scenario-as-code range, digital twins, immersive 3D |

**Scaling notes:**
- **8 members** → seat 3 merges into seat 2 (one person owns the entire model stack).
- **10 members** → add an **Assurance & Documentation seat** (test engineering, acceptance
  criteria enforcement, docs completeness).
- **Every seat has a designated second** — a member who reviews that domain's work and can
  cover it. Minimum bus factor of 2 on every critical domain.

**No seat is management-only.** Even the Founder writes code and reviews designs.

---

## 9.4 Coverage map — how 8–10 seats cover the full architecture

No layer of the system is left unowned.

| Layer / capability | Primary seat | Backup seat |
|---|---|---|
| L0 Operator interface · L2 Orchestration | 4 · Agent Runtime | 1 · Chief Architect |
| L1 Policy gate | 1 · Chief Architect | 7 · Systems |
| L3 Model layer (router, serving) | 2 · ML Systems | 3 · Post-Training |
| L4 Memory · L5 Tool bus | 4 · Agent Runtime | 8 · Data |
| L6 Execution plane (sandbox) | 7 · Systems | 4 · Agent Runtime |
| L7 Host agent (eBPF, root broker) | 7 · Systems | 6 · Defensive Security |
| L8 Reporting & evidence | 4 · Agent Runtime | 1 · Chief Architect |
| L9 Vision | 9 · Vision/Sim | 2 · ML Systems |
| L10 Simulation (range, twins, 3D) | 9 · Vision/Sim | 3 · Post-Training |
| L11 Self-learning & ingestion | 8 · Data | 3 · Post-Training |
| C1–C4, C6 offensive capabilities | 5 · Offensive Security | 1 · Chief Architect |
| C5 incident response · internal red team | 6 · Defensive Security | 7 · Systems |
| Evaluation harness & release gates | 3 · Post-Training | 1 · Chief Architect |
| Governance, audit, compliance groundwork | 1 · Chief Architect | 6 · Defensive Security |

---

## 9.5 Engineering standards — student-led ≠ compromised

Being college students does **not** mean producing a half-baked, simplified or low-quality
product. We hold ambitious standards and intend to build a world-class technology system.

### Non-negotiables

| Standard | Rule |
|---|---|
| **No capability downgrades** | We do not remove advanced capabilities because we are students. |
| **No architecture dilution** | We do not downgrade the architecture to make development artificially easier. |
| **No demo-ware** | We do not replace difficult engineering with superficial demonstrations. |
| **No false completion** | We do not mark unfinished components as completed. |
| **No broken shipping** | We do not ship broken, non-functional or untested features to show progress. |
| **No quality compromise** | Security, reliability, technical depth and documentation are never traded for speed. |

### Definition of done

A feature is **implemented** only when all of the following hold:

1. It genuinely works end-to-end (not a mock, not a stub, not a TODO behind a flag)
2. It has automated tests covering its acceptance criteria
3. It passes code review by at least one other member
4. Its documentation is written and accurate
5. Its security implications are reviewed

Anything less remains explicitly labelled **planned** or **under development** — in the code, in
the docs, and in every status report.

### Pace

Development is phased, but **we work at our own pace and develop capabilities properly**.
We would rather take longer to build something exceptional than rush something mediocre.
Timelines in [08 · Roadmap](08-roadmap-timeline.md) are targets, not excuses for shortcuts —
if a phase needs longer, it takes longer, and the status stays honest.

---

## 9.6 How we acquire the expertise (self-education plan)

We do not hire expertise. **We develop it.** Every founding member is expected to grow into
their seat's skill matrix through deliberate practice.

| Method | Purpose |
|---|---|
| **Paper reproduction** | Reimplement key papers (DAPT, RLVR, DPO, agent training) to truly understand them |
| **Build-first learning** | Learn eBPF/microVMs/RL by building real components, not tutorials |
| **CTFs & cyber ranges** | Sharpen offensive/defensive skills against measurable ground truth |
| **Open-source contribution** | Learn production-grade practice by contributing to the tools we depend on |
| **Internal tech talks** | Weekly: each member teaches the others their domain — cross-training is mandatory |
| **Design reviews** | Every significant design reviewed by a member outside its primary domain |
| **Advisory network** | Seek mentors (professors, industry practitioners) for guidance — advisors, not employees |
| **Benchmark-driven study** | Track our eval scores; study whatever is blocking the next gain |

**Cross-training rule:** every member is proficient in at least one secondary domain outside
their primary. A team of 9 specialists with no overlap is nine single points of failure.

---

## 9.7 Skill matrix — collective capability targets

These matrices are the **technical ambition of the founding team**. Levels are targets the team
must *collectively* reach; individual members specialise in one domain and grow toward working
proficiency in a second. **We do not lower these targets because we are students — we work
toward them.**

### ML Research

| Skill | Target level | Notes |
|---|---|---|
| LLM pretraining / continued pretraining | Expert | DAPT, LR schedules, catastrophic forgetting |
| SFT & instruction tuning | Expert | Trajectory data, packing, loss masking |
| RL / RLVR / DPO | Expert | **The scarcest skill — earliest to develop** |
| Agent training & evaluation | Expert | Trajectories, verifier design |
| PyTorch / distributed training | Expert | Multi-GPU, FSDP/Megatron-class |
| Inference optimization | Advanced | vLLM, quantization, speculative decoding |
| Eval design | Expert | Preventing contamination, held-out discipline |
| Cybersecurity domain knowledge | Working → Advanced | Read an ATT&CK technique and understand it |
| Continual / self-supervised learning | Advanced | Keeping a model improving without degrading it |
| Data curation at scale | Advanced | Provenance, dedup, poisoning resistance |

### Computer Vision & Simulation

| Skill | Target level | Notes |
|---|---|---|
| Multimodal model tuning | Advanced | Vision slot fine-tuning, VLM evals |
| Detection/segmentation (YOLO-class, modern equivalents) | Expert | UI elements, objects, faces |
| OCR / document understanding | Advanced | Degraded scans, multi-language |
| Screen/UI agent operation | Advanced | GUI-native task execution — big IR unlock |
| 3D rendering (Three.js / react-three-fiber, Unreal a plus) | Expert | Real-time, large scenes |
| Scenario-as-code / infra simulation | Advanced | Network emulation, reproducible worlds |
| Digital twin construction | Advanced | IaC/CMDB → faithful model |
| Graphics/performance (LOD, instancing) | Advanced | 10K+ node scenes at 60fps |

### Security Engineering

| Skill | Target level | Notes |
|---|---|---|
| Red team operations | Expert | Real engagements, not CTFs only |
| Incident response & forensics | Expert | Full cycle, memory + disk |
| OSINT & intelligence analysis | Expert | Source fusion, confidence scoring |
| Cloud security architecture | Expert | AWS/Azure/GCP deep, zero-trust, landing zones |
| Malware analysis / RE | Advanced | Required for C5 |
| Network security & protocol analysis | Advanced | |
| MITRE ATT&CK / D3FEND fluency | Expert | |
| Exploit development | Working → Advanced | Enough to evaluate, not to be reckless |
| Report writing | Expert | This is a deliverable product; clarity matters |

### Platform & Systems

| Skill | Target level | Notes |
|---|---|---|
| Rust or Go (systems core) | Expert | |
| Python (ML glue) | Expert | |
| Container & microVM isolation | Expert | Firecracker, gVisor, Kata |
| eBPF development | Advanced → Expert | CO-RE, libbpf, BTF |
| Linux internals | Expert | syscalls, cgroups, namespaces, boot |
| Windows internals | Advanced | ETW, services, registry, minifilters |
| Distributed systems | Advanced | |
| PostgreSQL + object storage + vector DB | Advanced | |
| Kubernetes / Terraform | Advanced | |
| Supply chain security | Advanced | SBOM, signing, reproducible builds |

### Product & Delivery

| Skill | Target level | Notes |
|---|---|---|
| Security product sense | Expert | Knows what a practitioner actually needs |
| Technical communication | Expert | Turns complex into usable |
| Requirements discipline | Expert | Kills scope creep |
| Test engineering & acceptance criteria | Advanced | Ensures "done" means done |

---

## 9.8 Capability priorities — what the founding team must master first

Not hires — **capability build priorities** for the 8–10 of us, in order. Each maps to a seat
in §9.3.

1. **ML systems & training pipeline** — sets the technical floor for everything
2. **Security capability design** — sets the quality bar; if it's mediocre, the product is mediocre
3. **RL / post-training** — the scarcest skill; the model's ceiling depends on it
4. **Agent runtime** — the difference between a demo and a product
5. **Cyber range / evaluation environments** — without a range, RL and honest evals are impossible
6. **Host agent & systems work** — kernel-level work is unforgiving; demands real rigor
7. **Internal red teaming** — someone must break Xin before anyone else can
8. **Data & corpus quality** — data quality *is* model quality
9. **Evaluation harness** — everything else is measured against it; build it first
10. **Self-teaching loop** — owns the autonomous learning cycle and its human gates
11. **Simulation & 3D** — ranges, twins, immersive layer
12. **Computer vision** — turns vision into a cross-cutting capability
13. **Architecture & scope discipline** — the founder's own standing responsibility

---

## 9.9 Development phases — the team stays 8–10

Headcount does **not** grow during development. What changes is *where the 8–10 of us focus*.

| Phase | Period | Team | Focus of the founding team |
|---|---|---|---|
| **Phase 0** | T0 → T+3 | **8–10** | Architecture, policy gate, eval harness, tool bus |
| **Phase 1** | T+3 → T+9 | **8–10** | Capabilities C1–C4, planner, reporting, vision v1, self-teaching v1 |
| **Phase 2** | T+6 → T+18 | **8–10** | Model training, cyber range, data pipeline, self-teaching at scale |
| **Phase 3** | T+12 → T+24 | **8–10** | Host agent, C5/C6, assurance, digital twins, 3D |
| **Phase 4** | T+18 → T+48 | **8–10** | Hardening, research depth, compliance groundwork, full self-improvement |

> A 8–10 person team delivering this scope is only possible because we follow §9.5 (no
> demo-ware, phased honesty) and §9.6 (deliberate cross-training). The timeline stretches before
> the quality does.

---

## 9.10 Future hiring philosophy (post-commercialisation)

Hiring is a **future stage**, not a current requirement. No paid headcount, no funded team, no
salary expenditure is assumed anywhere in this plan until the business can support it.

### Our intended progression

1. We establish an **8–10 member founding student team**.
2. We **collectively develop the entire project ourselves**.
3. We establish a genuinely functional, technically impressive and **validated** system.
4. We demonstrate its capabilities to legitimate **enterprise, government and defence** customers.
5. We pursue **commercial contracts, partnerships, investment and revenue**.
6. Once financially viable, we **establish and expand the company**.
7. We recruit specialised AI researchers, cybersecurity professionals, infrastructure engineers
   and other experts **as actual business requirements demand**.

**Financing rule:** future hiring is funded through sustainable business revenue, investment, or
secured commercial agreements — never assumed in advance.

---

## 9.11 Post-commercialisation organisation (indicative future structure)

> ⚠️ **FUTURE / INDICATIVE ONLY.** This structure describes a possible organisation *after*
> commercialisation. It is **not** our current requirement and must never be read as a present
> headcount plan. Our current development organisation is exactly 8–10 founding members (§9.2).

```
Leadership (4–5)
├── Founder / Chief Architect
├── Head of ML Research
├── Head of Security Engineering
├── Head of Product
└── Head of Operations

ML RESEARCH (30–36)
├── Pretraining / DAPT team (4–5)
├── Post-training: SFT, RL, DPO (6–8)          ← highest priority future hires
├── Cyber range / RL environments (4–5)
├── Evaluation & benchmarking (4–5)
├── Data engineering & corpus curation (5–6)
├── Continual / self-teaching learning (3–4)
└── Inference optimization (3–4)

SIMULATION & 3D (8–10)
├── Scenario-as-code / range engine (3–4)
├── Digital twin construction (2–3)
└── 3D rendering & immersive (2–3)

COMPUTER VISION (4–5)
├── Multimodal model tuning (2)
└── Detection/segmentation heads, screen & UI operation (2–3)

SECURITY ENGINEERING (30–35)
├── Capability: Recon & OSINT (5–6)
├── Capability: Architecture & threat modeling (4–5)
├── Capability: Incident response (5–6)
├── Capability: Red team ops (5–6)
├── Internal red team — attacks Xin (4–5)       ← never cut this
├── Malware analysis / reverse engineering (3–4)
└── Threat intel & detection engineering (3–4)

PLATFORM & SYSTEMS (25–30)
├── Agent runtime / orchestrator (4–5)
├── Tool bus & integrations (4–5)
├── Sandbox & isolation (3–4)
├── Host agent — Linux (3–4)
├── Host agent — Windows (2–3)
├── SRE / deployment / infrastructure (5–6)
└── Model serving / MLOps (4–5)

PRODUCT & DESIGN (6–8)
├── Product management (2–3)
├── UX / console design (2)
├── Technical writing & docs (2–3)

ASSURANCE & GOVERNANCE (6–9)
├── Security governance / policy (2)
├── Compliance (SOC2/ISO) (2)
├── QA / test engineering (3–4)
└── Legal & privacy (1–2, partly external)

GO-TO-MARKET (post-revenue, 10–15)
├── Solutions engineering (3–4)
├── Sales (3–5)
└── Customer success (3–4)
```

**Transition rule:** each function above is *first built by a founding member* (§9.3). Future
hires inherit working systems and defined processes — they do not replace founding-team work
that was never done.

---

## 9.12 Future compensation benchmarks (indicative, post-commercialisation only)

> ⚠️ **Not a current expense.** No salary budget exists for the founding phase — the founding
> team is unfinanced and self-funded by definition. These figures are retained solely as
> market reference data for planning future hiring after revenue or investment exists.

| Level | ML Research | Security Engineering | Platform/Systems |
|---|---|---|---|
| Senior Engineer | $220–320K | $200–300K | $210–310K |
| Staff Engineer | $300–450K | $280–420K | $290–430K |
| Principal / Lead | $400–600K | $380–550K | $390–570K |
| Director | $500–750K | $480–700K | — |
| Research Scientist (PhD, published) | $350–700K | — | — |

*Includes base + bonus + equity. Fully-remote can reduce 10–25%.*

**Rule of thumb for the future:** people with *both* deep ML and deep security experience
command 1.5–2× the market rate. When we can afford them, we should.

---

## 9.13 Future sourcing (post-commercialisation)

| Channel | Best for |
|---|---|
| Referrals from founding team members | Highest quality — we will know who is exceptional |
| Open-source contributors to our stack | Proven builders who already know our code |
| Security conference communities (DEF CON, Black Hat, BSides) | Practitioners |
| ML research networks + arXiv authors in agent/RL work | Researchers |
| Specialized recruiting (security + ML boutiques) | Hard-to-fill roles |
| Academic partnerships | Interns → full-time pipeline |

---

## 9.14 What to avoid

### Founding-phase anti-patterns

| Anti-pattern | Why it kills us |
|---|---|
| Growing beyond 10 before the technology exists | Coordination cost explodes; funding doesn't exist |
| Creating titles instead of shipping code | Every seat must produce technology |
| One member as the only expert in a domain | Single point of failure — bus factor must be ≥2 |
| Marking unfinished work as done | Corrupts our own roadmap; we lose the ability to trust our status |
| Downgrading architecture "because we're students" | The ambition *is* the advantage — dilute it and there's nothing left |
| Rushing features to look impressive | Broken features cost more credibility than slow progress costs time |
| Skipping tests/docs "temporarily" | Temporary debt becomes permanent |
| Working without the eval harness | No measurement → no improvement → vibes-driven development |
| Nobody assigned to attack Xin | The system will fail in public instead of in private |
| Treating this as a course project | It's the foundation of a company — act accordingly |

### Post-commercialisation anti-patterns (future)

| Anti-pattern | Why it kills the company |
|---|---|
| Hiring ahead of revenue | Payroll before product-market fit is how startups die |
| Building an org chart before a second product need | Headcount for its own sake |
| Hiring juniors for security roles | A mistake here is a legal incident, not a bug |
| Building the security team from CTF players only | Real engagements ≠ CTFs; you need judgment |
| Research-only ML hires who can't ship | Beautiful papers, no product |
| Scaling headcount before the eval harness exists | More people, no measurement, chaos |

---

<div align="center">

**Small founding team · Enormous technical ambition · No compromise on engineering quality**

*We are the founding engineers, researchers, architects and builders. We will make this happen
ourselves first. We hire when the technology and business justify expanding the company.*

</div>
