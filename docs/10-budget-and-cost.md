# 10 · Budget & Cost

All figures in USD.

> **Two budgets, kept strictly separate:**
>
> 1. **Founding phase (now)** — the entire project is built by **us, the 8–10 founding
>    members** ([§9](09-team-and-hiring.md)). **$0 payroll, $0 recurring, ever.** No salaries,
>    no hiring, no subscriptions, no paid APIs. The only thing we ever buy: **extra storage,
>    ad-hoc, when disks fill up.** No money arrives until the completed project is sold.
> 2. **Funded reference (post-commercialisation)** — what this work would cost a company with
>    a paid team. Retained as planning reference for the day revenue or investment funds
>    hiring. **Nothing here is a current requirement.**

---

## 10.1 Founding phase (now) — $0, storage only

**The whole project will be completed by us.** Every capability, every layer, every document —
built by the founding team. People cost is therefore **zero** for the entire development
programme.

> **How it's actually run:** on our own systems — the HP Victus 15 as an always-on Ubuntu
> server, the founder's Legion 5, and every member's laptop — with GitHub as our control
> plane ("our servers"), Hugging Face for datasets/weights, and free-tier GPU programmes for
> training. **$0/month recurring by design.** Full plan:
> **[§15 — Zero-Budget Infrastructure](15-infrastructure-zero-budget.md)**

### What actually costs money

**Recurring spend: $0/month — always.** There are no paid tiers, no subscriptions, and no
paid APIs in this phase. No money arrives until the **fully completed project is sold**.

| Category | Founding-phase cost |
|---|---|
| **Compute** (training/inference) | **$0** — free tiers (Colab, Kaggle, HF) + our own GPUs |
| **Infrastructure** (CI, storage, DB) | **$0** — GitHub free tier + the Victus server |
| **Data & OSINT feeds** | **$0** — open sources: CT logs, CVE/NVD, public datasets |
| **Tooling** | **$0** — open-source throughout |
| **Model APIs** | **$0** — free-tier models only; paid API access waits for revenue |
| **Legal review** | **$0** — self-research + templates initially |
| **People** | **$0 — we are the team** |
| **Extra storage** ⭐ *the one exception* | **Ad-hoc as needed** — a drive now and then when disks fill up (~$30–100 each, one-off) |
| **Recurring total** | **$0/month — always** |

### The one rule: storage only

- **Extra storage is the only thing this project ever buys before first sale.** A disk fills
  up → we buy a drive. Nothing else — no subscriptions, no paid APIs, no cloud, no
  "just this one tool".
- Storage purchases are **logged in the repo** and **reimbursed from first revenue** — no
  member quietly funds the company.
- Every capability is buildable at $0. Free tiers are slower (queue waits, quotas, smaller
  models) — that costs us **time**, never quality ([§9.5](09-team-and-hiring.md)).

### Rules of the founding budget

1. **No salaries in this phase.** Hiring starts only post-commercialisation ([§9.10](09-team-and-hiring.md)).
2. **$0 recurring.** The only permitted spend is storage, ad-hoc, when disks fill up.
3. **Free before paid — and paid only after the sale.** Academic programmes, student credits,
   open-source credits: exhaust every free route first; paid capacity unlocks with revenue.
4. **The constraint is time, not money.** We pay with pace, never with quality ([§9.5](09-team-and-hiring.md)).

---

## 10.2 The three strategic paths (applies to us)

Strategy ≠ budget. The path choice still governs *what we build*:

| | 🟢 **Lean** | 🟡 **Serious** | 🔴 **Frontier** |
|---|---|---|---|
| **Strategy** | Open weights + best-in-class harness + evals | Open weights + in-house post-training (DAPT/SFT/RL) | Pretrain your own base model |
| **Our founding cost** | **$0** (free tiers + own hardware) | **$0** (free tiers + own hardware; compute-bound) | ❌ impossible unfunded |
| **Funded reference (12-mo)** | $4–8M | $14–30M | $60M+ |
| **Funded reference (3-yr)** | $26–54M | $58–119M | $150–500M+ |
| **Future team (post-commercialisation)** | 30–50 | 60–80 | 150–250+ |
| **Time to MVP** | 3–6 mo | 6–9 mo | 18–24 mo |
| **Time to best-in-domain** | 18–24 mo (via data flywheel) | **12–18 mo** | 24–36 mo |
| **Outcome** | Strong product, model ceiling limited | **Best-in-domain, defensible moat** | Global frontier player |
| **Risk** | Competitors catch up on model quality | Data/range execution risk | Massive capital risk |

### Recommendation

**Start Lean, adopt Serious-style training as compute budget allows, never consider Frontier
unfunded.**

- **Lean** covers everything needed to build the full system — MVP through autonomy — on a
  founding budget.
- **Serious** is where the moat is built (your trajectory corpus + cyber range are not
  downloadable). Fund it with grants, credits, revenue or investment — **not** salaries.
- **Frontier** is only justified for a funded company where (a) $200M+ is raised, (b) the
  open-weights ceiling is proven to block progress, and (c) a decade-long commitment is
  intended. Most domain specialists never reach that point.

---

## 10.3 Reference breakdown — 🟢 LEAN (funded company)

> ⚠️ **Post-commercialisation reference only.** The People line applies only when the company
> exists and can pay it. Our founding phase is §10.1.

### Year 1 (funded): $4–8M

| Category | Item | Annual cost |
|---|---|---|
| **People** ⚠️ *post-commercialisation only* | 15–25 FTE, blended $170K fully-loaded (remote-global) | $2.6–4.3M |
| **Compute** | Dev/training GPUs (2–4× 8-GPU nodes) | $300–600K |
| | Inference (dev + staging) | $150–300K |
| | Cyber range infrastructure | $50–100K |
| **Infrastructure** | Cloud (VPC, storage, DB, CI/CD) | $150–300K |
| | Object storage (evidence, WORM) | $30–60K |
| **Tooling & data** | Threat intel / OSINT data feeds | $100–250K |
| | Search / breach / image APIs | $50–150K |
| | Security tooling licenses | $50–100K |
| | Web ingestion infra (surface/deep/dark collectors, proxy + Tor egress) | $40–100K |
| **Security & compliance** | External pen test | $50–100K |
| | SOC 2 / ISO 27001 (prep + audit) | $80–150K |
| | Bug bounty program | $25–50K |
| | Legal review of web-collection matrix (dark/deep web + GDPR) | $50–100K |
| **Legal** | Counsel (engagements, privacy, terms) | $100–200K |
| **Misc** | Recruiting, hardware keys, travel, software | $100–200K |
| | **Contingency 15%** | $550K–1.1M |
| | **TOTAL YEAR 1 (funded)** | **$4–8M** |

### Years 2–3 (funded): $22–46M additional

| Category | Years 2–3 total |
|---|---|
| People ⚠️ *post-commercialisation only* (40–60 FTE, incl. vision/simulation/self-teaching teams) | $16–32M |
| Compute (training scale-up: 8–16 nodes) | $2–5M |
| Inference (production) | $1–3M |
| Data feeds & tooling (incl. deep/dark web collection ops) | $1.5–3M |
| Compliance, legal, security assurance | $1–2.5M |
| Misc + contingency | $1–3M |
| **TOTAL YEARS 2–3 (funded)** | **$22–46M** |

**3-year Lean reference total: $26–54M**

---

## 10.4 Reference breakdown — 🟡 SERIOUS (funded company)

Adds the full model-training programme on top of Lean. **The compute/data rows are achievable
by us on the founding budget (§10.1 🟡); the People rows are post-commercialisation only.**

### Incremental costs vs. Lean

| Category | Annual | 3-year | Applies to us now? |
|---|---|---|---|
| **Training compute** (16–64 GPU cluster, multi-month runs) | $2–6M | $8–20M | 🟡 scaled down to founding tier |
| **Cyber range build** (scenario-as-code, 1000+ scenarios) | $500K–1.5M | $1.5–4M | ✅ built by us |
| **Data acquisition & expert verification** | $300–800K | $1–2.5M | ✅ mostly open sources |
| **Evaluation infrastructure** | $200–500K | $600K–1.5M | ✅ built by us |
| **Self-teaching ops** (web ingestion at scale, 3 layers, legal review) | $200–500K | $600K–1.5M | ✅ built by us |
| **Subtotal — compute & programme** | **$3.2–9.3M** | **$12.2–29.5M** | founding tier: **$0** (free tiers + own hardware) |
| **ML research team** (+15–25 specialists) ⚠️ | $5–9M | $16–27M | ❌ post-commercialisation |
| **Simulation/3D + vision teams** (+6–10 specialists) ⚠️ | $1.5–2.5M | $4.5–7.5M | ❌ post-commercialisation |
| **Incremental total (funded)** | **$10–22M** | **$32–65M** | |

**Serious funded reference: Year 1 $14–30M · 3-year total $58–119M**

### Where the money goes (funded Serious)

```
People (post-comm only) ████████████████████████████████  52–65%
Compute ██████████████████  18–25%
Data & range ████████  8–12%
Infra/tools █████  5–8%
Assurance/legal ███  3–5%
```

---

## 10.5 🔴 FRONTIER path — pretraining a base model (funded only)

**Only relevant if you choose Path A from [§4.1](04-model-strategy.md). Impossible without
major capital — never a founding-phase option.**

| Component | Cost |
|---|---|
| Compute (10K–50K GPU class, months of training) | $40–250M |
| Research team (50–100 specialists) ⚠️ | $30–80M / yr |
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

## 10.6 Unit economics — cost to operate (post-deployment)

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

## 10.7 Funding strategy (future)

Our sequence: **build → validate → demonstrate → contracts → revenue → hire**
([§9.10](09-team-and-hiring.md)). Funding is raised *after* we have something real, to buy
compute and scale — never to fund salaries during development.

| Stage | Amount | When | Milestone to raise on |
|---|---|---|---|
| **Founding** | **$0** — no payroll, no recurring spend (storage drives only) | **Now** | Build the entire system ourselves, then sell it |
| **Grants & credits** (non-dilutive) | $0–100K | Anytime | GPU credits, academic/research programmes |
| **Pre-seed** | $1–2M | After MVP validation | Architecture + eval harness + first dossier |
| **Seed** | $4–8M | After design partners | Agent MVP in production use |
| **Series A** | $15–30M | After domain model wins | Best-in-domain on private evals |
| **Series B** | $40–80M | After revenue | Host agent GA, production deployments |

**Primary alternative:** fund from revenue — 5–10 enterprise engagements at $150–400K/yr.
Slower, no dilution, no pressure to grow before the product is ready.

**Rule:** hiring begins only when revenue or investment can sustain it — not before.

---

## 10.8 Cost control levers

| Lever | Savings |
|---|---|
| **$0 payroll — the founding team builds it** | Eliminates the single largest cost category entirely |
| **Free GPU tiers + academic/startup credits** | Up to 100% of development compute |
| **Grants & non-dilutive programmes** | Capital without dilution |
| Buy OSINT data rather than scrape | Legal safety + often cheaper at scale |
| Aggressive eval-first (kill bad ideas early) | Avoids months of wasted training |
| Quantized fast-slot model (FP8/AWQ) | 2–4× inference cost reduction |
| Content-addressed result caching | Repeat queries ~free |
| Start with 2 model slots instead of 4 | Defer vision/code slots to Phase 2 |
| Open-source tooling over commercial | $100–300K/yr (funded reference) |

---

## 10.9 What you're actually buying

| You spend | You get |
|---|---|
| **$0 — no payroll, no recurring spend; storage drives only** | **The entire system — all 12 layers, all capabilities — built by us** |
| *Funded reference:* $4–8M, 12 months | A working autonomous security operator in production, with vision v1 and self-teaching ingesting daily |
| *Funded reference:* $14–30M, 18 months | **Best-in-domain model + system, self-teaching at scale, digital twins, with a data moat competitors can't copy** |
| *Funded reference:* $58–119M, 3 years | Scaled product, certified, market-leading, 3D simulation, multiple platforms |
| *Funded reference:* $150M+, 3 years | (Frontier) — usually the wrong call for a domain specialist |

---

## 10.10 The bottom line

> **Our budget right now: $0. No payroll, no subscriptions, no paid APIs — nothing recurring,
> ever.** The whole project is built by us — the 8–10 founding members.
>
> **The only money this project ever spends before the sale: extra storage, bought ad-hoc
> when disks fill up.** Everything else — compute, CI, data, models, tooling — is free tiers
> and our own hardware.
>
> **No money comes in until we sell the fully completed project.** When we sell: physical
> upgrades for the team, payments to the 8–10 of us, better systems
> ([§15.9–15.10](15-infrastructure-zero-budget.md)).
>
> The millions in this document are **post-commercialisation reference** — what a funded
> company would spend to buy what we are building ourselves. They do not describe our current
> requirements.
>
> When we do need capital: **grants and credits first, revenue or investment later — and
> hiring only then** ([§9.10](09-team-and-hiring.md)).

One thing that does **not** change with budget: the engineering standard. Anything built below
the quality bar in [§9.5](09-team-and-hiring.md) isn't worth building at all.
