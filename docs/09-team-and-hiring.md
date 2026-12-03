# 09 · Team & Hiring

---

## 9.1 Philosophy

Three kinds of people, in roughly equal weight:

1. **ML researchers** who can actually ship (not just publish)
2. **Security practitioners** who've done the work for real (red team, IR, OSINT, architecture)
3. **Systems engineers** who build things that don't fall over

**The rarest and most valuable hire:** someone who is *both* a strong ML engineer and a
practicing security professional. There are perhaps a few hundred of these on earth. Find them,
pay them well, give them authority.

**Hiring principle:** hire senior, hire few, hire people who've done it. This program cannot
afford a learning curve on the security side — a junior mistake here is a legal incident.

**Note on the three new pillars** (self-teaching, simulation/3D, computer vision): these add
three specialist groups that most AI-security teams entirely lack — **ML data/continual-learning
engineers**, **simulation/graphics engineers**, and **computer-vision engineers with security
domain sense**. Hire leads for these during Phase 1–2, before the pillars are built, not after.

---

## 9.2 Headcount by phase

| Phase | Period | Headcount | Focus |
|---|---|---|---|
| **Phase 0** | T0 → T+3 | **8–12** | Architecture, policy gate, evals, tool bus |
| **Phase 1** | T+3 → T+9 | **20–30** | Capabilities C1–C4, planner, reporting, vision v1 |
| **Phase 2** | T+6 → T+18 | **50–80** | Model training, cyber range, data pipeline, self-teaching v1 |
| **Phase 3** | T+12 → T+24 | **80–120** | Host agent, C5/C6, platforms, assurance, digital twins, 3D |
| **Phase 4** | T+18 → T+48 | **100–150** | Hardening, product, research, compliance, full self-improvement |

---

## 9.3 Core team — Phase 0 (the first 8–12)

These are the founding hires. Everything depends on them.

| # | Role | Count | Why they're essential |
|---|---|---|---|
| 1 | **Program Lead / Chief Architect** | 1 | Owns the vision, makes the hard calls, keeps scope from exploding |
| 2 | **ML Systems Lead** | 1 | Owns model strategy, serving, training infra |
| 3 | **Security Research Lead** | 1 | Owns capability design, red team, the "is this actually good" bar |
| 4 | **Agent/Backend Lead** | 1 | Owns orchestrator, tool bus, runtime |
| 5 | **Infrastructure/SRE Lead** | 1 | Owns sandbox, deployment, the host agent foundation |
| 6 | **ML Engineers** | 2 | Eval harness, training pipeline, data work |
| 7 | **Security Engineers (practitioners)** | 2 | Build C1–C4, know what good output looks like |
| 8 | **Backend Engineers** | 1–2 | Tool connectors, memory, reporting |

> Note who's missing in Phase 0: **no junior hires, no PMs yet, no dedicated QA.** The founding
> team does everything. Add process later; add it carefully.

---

## 9.4 Full team structure at scale (Phase 3–4, ~120 people)

```
Leadership (4–5)
├── Program Lead / Chief Architect
├── Head of ML Research
├── Head of Security Engineering
├── Head of Product
└── Head of Operations

ML RESEARCH (30–36)
├── Pretraining / DAPT team (4–5)
├── Post-training: SFT, RL, DPO (6–8)          ← highest priority hires
├── Cyber range / RL environments (4–5)
├── Evaluation & benchmarking (4–5)
├── Data engineering & corpus curation (5–6)
├── Continual / self-teaching learning (3–4)     ← runs the autonomous learning loop
└── Inference optimization (3–4)

SIMULATION & 3D (8–10)
├── Scenario-as-code / range engine (3–4)
├── Digital twin construction (2–3)
└── 3D rendering & immersive (2–3)               ← Three.js/Unreal-class talent

COMPUTER VISION (4–5)
├── Multimodal model tuning (2)
└── Detection/segmentation heads, screen & UI operation (2–3)

SECURITY ENGINEERING (30–35)
├── Capability: Recon & OSINT (5–6)
├── Capability: Architecture & threat modeling (4–5)
├── Capability: Incident response (5–6)
├── Capability: Red team ops (5–6)
├── Internal red team — attacks ARGUS (4–5)     ← never cut this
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

GO-TO-MARKET (Phase 4, 10–15)
├── Solutions engineering (3–4)
├── Sales (3–5)
├── Customer success (3–4)
```

---

## 9.5 Skill matrix — what each role must have

### ML Research

| Skill | Level | Notes |
|---|---|---|
| LLM pretraining / continued pretraining | Expert | DAPT, LR schedules, catastrophic forgetting |
| SFT & instruction tuning | Expert | Trajectory data, packing, loss masking |
| RL / RLVR / DPO | Expert | **Scarcest skill on the team** — hire first |
| Agent training & evaluation | Expert | Trajectories, verifier design |
| PyTorch / distributed training | Expert | Multi-GPU, FSDP/Megatron-class |
| Inference optimization | Advanced | vLLM, quantization, speculative decoding |
| Eval design | Expert | Preventing contamination, held-out discipline |
| Cybersecurity domain knowledge | Working → Advanced | Can read an ATTCK technique and understand it |
| Continual / self-supervised learning | Advanced | Keeping a model improving without degrading it |
| Data curation at scale | Advanced | Provenance, dedup, poisoning resistance |

### Computer Vision & Simulation

| Skill | Level | Notes |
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

| Skill | Level | Notes |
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

| Skill | Level | Notes |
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

### Product

| Skill | Level | Notes |
|---|---|---|
| Security product sense | Expert | Knows what a practitioner actually needs |
| Technical communication | Expert | Turns complex into usable |
| Requirements discipline | Expert | Kills scope creep |

---

## 9.6 The 10 hires that matter most (priority order)

1. **ML Systems Lead** — sets the technical floor for everything
2. **Security Research Lead** — sets the quality bar; if they're mediocre, the product is mediocre
3. **RL/Post-training Lead** — the scarcest skill; the model's ceiling depends on this
4. **Agent Runtime Lead** — the difference between a demo and a product
5. **Cyber Range Lead** — without a range, RL is impossible
6. **Host Agent / Systems Lead** — kernel work is unforgiving; needs a real expert
7. **Internal Red Team Lead** — someone whose full-time job is breaking ARGUS
8. **Data/Corpus Lead** — data quality is the model quality
9. **Evaluation Lead** — builds the harness that everything else is measured against
10. **Program Lead** — holds the vision and says no to scope creep
11. **Self-Teaching Lead** — owns the autonomous learning loop and its gates
12. **Simulation/3D Lead** — owns ranges, twins, and the immersive layer
13. **Computer Vision Lead** — turns vision into a cross-cutting capability

---

## 9.7 Compensation benchmarks (USD, Bay Area / remote-premium adjusted)

| Level | ML Research | Security Engineering | Platform/Systems |
|---|---|---|---|
| Senior Engineer | $220–320K | $200–300K | $210–310K |
| Staff Engineer | $300–450K | $280–420K | $290–430K |
| Principal / Lead | $400–600K | $380–550K | $390–570K |
| Director | $500–750K | $480–700K | — |
| Research Scientist (PhD, published) | $350–700K | — | — |

*Includes base + bonus + equity. Security-clearance-eligible candidates command a premium.
Fully-remote can reduce 10–25% but narrows the talent pool for the scarcest roles.*

**Rule of thumb:** people with *both* deep ML and deep security experience are 1.5–2× the
market rate. Pay it. They're the reason the product works.

---

## 9.8 Sourcing

| Channel | Best for |
|---|---|
| Security conference communities (DEF CON, Black Hat, BSides, ShmooCon) | Practitioners |
| ML research networks + arXiv authors in agent/RL work | Researchers |
| Open-source contributions to security tooling | Proven practitioners |
| Specialized recruiting (security + ML boutiques) | Hard-to-fill roles |
| Referrals from Phase 0 hires | Highest quality — build a strong referral bonus |
| Academic partnerships | Interns → full-time pipeline |

**Visa note:** many of the best people are international. Budget for immigration support if
you're serious about the top 1% of talent.

---

## 9.9 What to avoid

| Anti-pattern | Why it kills |
|---|---|
| Hiring juniors for security roles | A mistake here is a legal incident, not a bug |
| Building the security team from CTF players only | Real engagements ≠ CTFs; you need judgment |
| Research-only ML hires who can't ship | Beautiful papers, no product |
| No internal red team | The system will fail in public instead of in private |
| Scaling headcount before the eval harness exists | More people, no measurement, chaos |
| Hiring a PM before Phase 2 | Too early; the founding team owns scope until then |
