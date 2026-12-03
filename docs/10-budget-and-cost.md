# 10 · Budget & Cost

All figures in USD. Ranges reflect location, seniority mix, and build-vs-buy choices.
Three scenarios, matching [§4.1 Model Strategy](04-model-strategy.md).

---

## 10.1 The three paths

| | 🟢 **Lean** | 🟡 **Serious** | 🔴 **Frontier** |
|---|---|---|---|
| **Strategy** | Open weights + best-in-class agent harness + evals | Open weights + full in-house post-training (DAPT/SFT/RL) | Pretrain your own base model |
| **12-month cost** | **$4–8M** | **$15–30M** | **$60M+** |
| **3-year cost** | **$26–54M** | **$85–165M** | **$150–500M+** |
| **Team (peak)** | 30–50 | 60–80 | 150–250+ |
| **Time to MVP** | 3–6 mo | 6–9 mo | 18–24 mo |
| **Time to best-in-domain** | 18–24 mo (via data flywheel) | **12–18 mo** | 24–36 mo |
| **Outcome** | Strong product, model ceiling limited | **Best-in-domain, defensible moat** | Global frontier player |
| **Risk** | Competitors catch up on model quality | Data/range execution risk | Massive capital risk |

### Recommendation

**Start Lean, graduate to Serious at month 6–9, evaluate Frontier only at month 24.**

Reasoning:
- **Lean months 0–6** gets a real product in front of users fast, generating revenue and — more
  importantly — generating the *verified operational data* that only you will have.
- **Serious at month 6** is where the moat is built: your trajectory corpus + your cyber range
  are not downloadable.
- **Frontier** is only justified if, at month 24, the open-weights ceiling is demonstrably
  blocking you. Most domain specialists never reach that point.

---

## 10.2 Detailed cost breakdown — 🟢 LEAN path

### Year 1 ($4–8M)

| Category | Item | Annual cost |
|---|---|---|
| **People** (25–35 FTE, blended $260K fully-loaded) | | **$6.5–9.0M** * |
| | *(adjust: smaller/remote team → $4–6M)* | |
| **Compute** | Dev/training GPUs (2–4× 8-GPU nodes) | $300–600K |
| | Inference (dev + staging) | $150–300K |
| | Cyber range infrastructure | $50–100K |
| **Infrastructure** | Cloud (VPC, storage, DB, CI/CD) | $150–300K |
| | Object storage (evidence, WORM) | $30–60K |
| **Tooling & data** | Threat intel / OSINT data feeds | $100–250K |
| | Search / breach / image APIs | $50–150K |
| | Security tooling licenses | $50–100K |
| | **Web ingestion infra** (surface/deep/dark collectors, crawlers, proxy + Tor egress) | $40–100K |
| **Security & compliance** | External pen test | $50–100K |
| | SOC 2 / ISO 27001 (prep + audit) | $80–150K |
| | Bug bounty program | $25–50K |
| | **Legal review of web-collection matrix** (dark/deep web + GDPR) | $50–100K |
| **Legal** | Counsel (engagements, privacy, terms) | $100–200K |
| **Misc** | Recruiting, hardware keys, travel, software | $150–300K |
| | **Contingency 15%** | $700K–1.2M |
| | **TOTAL YEAR 1** | **$4–8M** |

\* People is the dominant cost. A tighter 15–20 person team in a lower-cost region can bring
Lean Year 1 to **$3–5M** — at the cost of slower velocity.

### Years 2–3 ($21–42M additional)

| Category | Years 2–3 total |
|---|---|
| People (40–60 FTE growing, incl. vision/simulation/self-teaching teams) | $16–32M |
| Compute (training scale-up: 8–16 nodes) | $2–5M |
| Inference (production) | $1–3M |
| Data feeds & tooling (incl. deep/dark web collection ops) | $1.5–3M |
| Compliance, legal, security assurance | $1–2.5M |
| Misc + contingency | $1–3M |
| **TOTAL YEARS 2–3** | **$22–46M** |

**3-year Lean total: $26–54M**

---

## 10.3 Detailed cost breakdown — 🟡 SERIOUS path

Adds the full model-training program on top of Lean.

### Incremental costs vs. Lean

| Category | Annual | 3-year |
|---|---|---|
| **ML research team** (+15–25 specialists) | $5–9M | $16–27M |
| **Training compute** (16–64 GPU cluster, multi-month runs) | $2–6M | $8–20M |
| **Cyber range build** (scenario-as-code, 1000+ scenarios) | $500K–1.5M | $1.5–4M |
| **Data acquisition & expert verification** | $300–800K | $1–2.5M |
| **Evaluation infrastructure** | $200–500K | $600K–1.5M |
| **Self-teaching ops** (web ingestion at scale, 3 layers, legal review) | $200–500K | $600K–1.5M |
| **Simulation/3D + vision teams** (+6–10 specialists) | $1.5–2.5M | $4.5–7.5M |
| **Incremental total** | **$10–22M** | **$32–65M** |

**Serious Year 1: $15–30M · 3-year total: $85–165M**

### Where the money actually goes (Serious)

```
People ████████████████████████████████████  55–60%
Compute ██████████████████  20–25%
Data & range ████████  8–12%
Infra/tools █████  5–8%
Assurance/legal ███  3–5%
```

---

## 10.4 🔴 FRONTIER path — pretraining a base model

**Only relevant if you choose Path A from [§4.1](04-model-strategy.md).**

| Component | Cost |
|---|---|
| Compute (10K–50K GPU class, months of training) | $40–250M |
| Research team (50–100 specialists) | $30–80M / yr |
| Data pipeline at frontier scale | $5–20M / yr |
| Evaluation & safety at frontier scale | $5–15M / yr |
| Infrastructure (storage, networking, power/cooling) | $10–40M / yr |
| **3-year total** | **$150–500M+** |

### Honest assessment

- You would be competing against organizations spending **$1B+ annually**.
- The marginal gain *for a domain specialist* over a well-post-trained open-weights model is
  real but often **not 10× the cost**.
- **Only do this** if (a) you have raised $200M+, (b) the open-weights ceiling is proven to
  block you, and (c) you're prepared to make it a decade-long commitment.

**The realistic path to "world class" in this domain does not require pretraining.**

---

## 10.5 Unit economics — cost to operate

| Metric | Lean/Serious estimate |
|---|---|
| Cost per recon dossier | $0.30–1.50 |
| Cost per OSINT package | $0.15–0.80 |
| Cost per architecture + self-attack cycle | $1.00–4.00 |
| Cost per full IR engagement report | $3–15 |
| Cost per red team engagement (day) | $10–50 |
| Inference cost per $ of API-equivalent | **60–85% savings** (self-hosted open weights) |
| Breakeven | ~8–15 operator-hours/month replaced per seat |

---

## 10.6 Funding strategy

| Stage | Amount | Milestone to raise on |
|---|---|---|
| **Pre-seed** | $1–2M | Architecture + eval harness + first dossier |
| **Seed** | $4–8M | Agent MVP, design partners using it |
| **Series A** | $15–30M | Domain model trained, beating general models on private evals |
| **Series B** | $40–80M | Host agent GA, production deployments, revenue |

**Alternative:** fund from revenue. Lean path at $4–8M/yr is reachable with 5–10 enterprise
engagements at $150–400K/yr — slower, but no dilution and no pressure to grow headcount before
the product is ready.

---

## 10.7 Cost control levers

| Lever | Savings |
|---|---|
| Remote-first team (non-SF/NYC) | 15–25% on people |
| Buy OSINT data rather than scrape | Legal safety + often cheaper at scale |
| Aggressive eval-first (kill bad ideas early) | Avoids months of wasted training |
| Quantized fast-slot model (FP8/AWQ) | 2–4× inference cost reduction |
| Content-addressed result caching | Repeat queries ~free |
| Start with 2 model slots instead of 4 | Defer vision/code slots to Phase 2 |
| Open-source tooling over commercial | $100–300K/yr |

---

## 10.8 What you're actually buying

| You spend | You get |
|---|---|
| $4–8M, 12 months | A working autonomous security operator, supervised, in production — with vision v1 and self-teaching ingesting daily |
| $15–30M, 18 months | **Best-in-domain model + system, self-teaching at scale, digital twins, with a data moat competitors can't copy** |
| $80–165M, 3 years | Scaled product, certified, market-leading, 3D simulation, multiple platforms |
| $150M+, 3 years | (Frontier) — usually the wrong call for a domain specialist |

---

## 10.9 The bottom line

> **Realistic budget for a genuinely world-class *domain* system:**
> **$15–30M over 18 months, or $85–165M over 3 years.**
>
> **Realistic budget to prove the concept and reach first revenue:**
> **$4–8M over 12 months.**
>
> **Added cost of the three new pillars** (self-teaching, simulation/3D, computer vision):
> **+$2–5M/yr** — mostly specialist people and ingestion infrastructure, not compute.

Anything meaningfully below that is a chatbot with a security skin — which is exactly what
you said you don't want.
