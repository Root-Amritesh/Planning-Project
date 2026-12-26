# 15 · Infrastructure — Zero-Budget Build Plan

> **No money. No investment. No cloud bills.** Everything is built and run on our own systems,
> with GitHub as our control plane and free-tier resources for everything else. When we sell,
> revenue buys hardware and pays the team — **quality never depends on budget.**

---

## 15.1 Principles

1. **Our gear is the datacenter.** Laptops in our hands, one Ubuntu box as the server.
2. **GitHub is the control plane** — code, CI, secrets, releases. It is not a file server and
   not a GPU; big data and weights live elsewhere (free), compute comes from laptops + free tiers.
3. **Free ≠ lower quality.** Acceptance criteria ([§9.5](09-team-and-hiring.md)) do not change
   because resources are free. We pay with time, never with standards.
4. **Zero recurring cost, by design.** **$0/month, always.** No paid APIs, no subscriptions,
   no cloud — free tiers and our own machines only. **The one permitted spend: extra storage,
   bought ad-hoc when disks fill up** (~$30–100, logged and reimbursed from first revenue).
   Money only exists after the completed project is sold.
5. **Revenue buys the physical upgrade** — and pays the 8–10 of us (§15.10).

---

## 15.2 Hardware inventory (what we actually have)

| Asset | Specs | Role |
|---|---|---|
| **🖥️ "Xin-Server"** — HP Victus 15 *(extra system, dedicated)* | Ubuntu · Ryzen 5 5600H (6C/12T) · **16GB RAM** · **RTX 3050 (≈4GB VRAM)** · 512GB NVMe | Always-on dev server, databases, evidence store, small-model inference, **Linux testbed for the host agent (L7)** |
| **💻 Founder machine** — Lenovo Legion 5 | Core Ultra 9 · **RTX 5070 (≈8GB VRAM)** · (RAM per config) | Primary dev station, heavier local inference (7–14B Q4), QLoRA experiments, Windows host-agent dev (VM) |
| **💻 Team laptops** — every member | "Good laptops" (GPU-class, per member) | Dev stations, local tooling/tests, small-model inference, review |
| **🐙 GitHub** | Free tier | Source of truth: code, issues, CI, secrets, releases, docs |
| **🤗 Hugging Face** | Free tier | Datasets, model weights, small artifacts — never on GitHub |
| **🎓 College/student programmes** | Free | GitHub Student Pack, Kaggle, Colab, Azure for Students, etc. |

**Honest limits of our gear (planned for, not denied):**
- **No local big-model inference.** Even Ergo's smallest checkpoint is **626GB (MXFP4)** — it
  runs via **API only**, never on our machines. Local slots = quantized **3–14B** models.
- **4–8GB VRAM** = QLoRA only on ~1–3B models on 4GB; 3–7B on the 8GB Legion; bigger training runs use free cloud GPUs.
- **512GB disk** = curated datasets only. Raw web dumps are processed, distilled, discarded —
  which is what the self-teaching pipeline ([§12](12-self-learning-flywheel.md)) does anyway.

---

## 15.3 The Xin-Server (HP Victus) — what runs on it

One Docker Compose stack, ~12GB of the 16GB allocated (zram + swap for headroom):

| Service | Purpose |
|---|---|
| **CI** | GitHub-hosted runners while the repo is public. A self-hosted runner is added only if the repo is private, inside a disposable VM with no access to the database or evidence store |
| **PostgreSQL + pgvector** | Case files, knowledge graph, vector memory ([§L4](03-system-architecture.md)) |
| **Evidence store** | Content-addressed files (SHA-256) + hash chain behind an S3-like interface ([§C7](02-capability-map.md)). Pick a maintained S3 server later; MinIO's community repo is archived |
| **Ollama / llama.cpp** | Local 1–3B Q4 models (4GB VRAM): intent parsing, classification, embeddings, offline fallback |
| **Uptime Kuma + Grafana** (optional) | Service health, run metrics |
| **Restic backups** | Encrypted 3-2-1 backups (§15.5) |
| **Linux testbed** | eBPF, root broker, sandbox (Firecracker) experiments for L7/L6 — the box we can safely break |

**Access:** Tailscale/ZeroTier (free tiers) or self-hosted Headscale — **zero public ports**,
no exposed SSH. Dynamic home IP doesn't matter behind the mesh VPN.

**Why this box matters:** it's the only *always-on* machine — databases and the evidence
store must not depend on someone closing their laptop lid.

---

## 15.4 GitHub as our "servers" — what goes where

GitHub is the **control plane**, not the warehouse. Respecting its limits keeps us out of
trouble:

| Data | Where | Why |
|---|---|---|
| Source code, IaC, docs, issues, PRs | **GitHub** (keep private; check the current setting) | Built for it |
| CI/CD | **GitHub Actions** | Hosted runners are free for public repos; private repos have a monthly free quota. Never attach a self-hosted runner to a public repo |
| Secrets/keys | **GitHub Secrets** + SOPS/age encryption in-repo | Never in code |
| Releases/binaries | **GitHub Releases** (≤2GB each) | Distribution |
| Training datasets, corpora | **Hugging Face Datasets** (free, large) | GitHub: 100MB/file hard limit, ~1GB/repo warning |
| Model weights (ours + downloaded) | **Hugging Face Hub** | Free weight hosting; never Git |
| Large raw files | **Not GitHub.** HF/Zenodo (50GB, DOI) or local only | Git LFS free = 1GB total / 1GB per month — too tight to rely on |
| Client evidence / sensitive data | **Victus local evidence store** + encrypted offsite copy | Never on third-party clouds |
| Archives with DOI (public datasets we publish) | **Zenodo** (free, 50GB/record) | Citation-grade permanence |

**Backup rule (3-2-1):** 3 copies · 2 media (NVMe + external) · 1 offsite (encrypted copy on a
*different* member's disk, or encrypted HF private repo for small items). Automated via restic,
verified quarterly.

**Claim immediately:** [GitHub Student Developer Pack](https://education.github.com/pack) —
free Copilot for students (huge velocity win), free domains/certificates, cloud credits.
Also: **Kaggle** (30 GPU-hours/week free), **Google Colab** free tier,
**Azure for Students** (~$100, no card), **AWS Educate/Academy** if your college offers it.

---

## 15.5 Compute — the free-tier stack

We don't rent compute; we **orchestrate free capacity**:

| Source | What we get | Used for |
|---|---|---|
| **Our laptops** (Victus + Legion + team) | Always available, 4–8GB VRAM each | Dev, tests, local 3–14B inference (size per machine), small QLoRA |
| **Kaggle** | ~30 GPU-hrs/week (T4 class) | Fine-tuning runs, eval batches |
| **Google Colab** (free tier) | Intermittent T4/L4 | Experiments, notebook training |
| **HF Inference Providers** | Rate-limited free inference on open models | Lighter inference bursts |
| **Groq / Cerebras / Gemini / Mistral free tiers** | Fast rate-limited APIs | Fast-slot tasks, high-volume classification |
| **OpenRouter `:free` endpoints** | Free model variants | Overflow + fallback diversity |
| **Modal / Lightning AI free credits** | Small monthly GPU/CPU credit | Spot experiments |
| **Azure for Students / AWS Educate** | One-time student credits | Burst if free tiers queue too long |

**Discipline:** all inference goes through Xin's model router ([§L3](03-system-architecture.md))
with a **cost ledger per run** — even at $0 we track tokens, so when paid capacity arrives we
know exactly what every capability costs.

---

## 15.6 Model access — Amazon Ergo + the free fleet

### Amazon Ergo (our primary brain) — verified facts

| Fact | Detail |
|---|---|
| Released | **December 1, 2026**, by Amazon Frontier Model Research |
| Size | **1.1T total params, 55B active** MoE · **1M-token context** · 128K max output |
| License | **Amazon Ergo Open-Weights License — free of charge**, run/fine-tune/modify/redistribute, **commercial use allowed** (acceptable-use policy; the >$20M-revenue MaaS clause doesn't apply to us) |
| Quality | Top-tier **open-weights** for coding/agentic work (74.2% DeepSWE, 46.2% Terminal-Bench 4.0) — among the best open models independent tests rank |
| **Honest caveat** | Its own model card says it **trails the strongest closed models** on some benchmarks — it's not literally "above Claude" everywhere. We judge every model by **our own evals**, not by marketing |
| **Honest caveat 2** | **Text-only — no vision.** Our vision slot needs a separate open multimodal model |
| **Hardware reality** | Weights: MXFP4 **626GB** · MXFP8 1.17TB · BF16 2.22TB → **API only for us**, self-hosting is a post-revenue option |
| Access (post-sale) | Amazon Bedrock: **$1 in / $3 out per million tokens** ($0.03/M cached input) · also HuggingFace/OpenRouter endpoints — **paid access unlocks only after the first sale** |
| Cost per Xin task (post-sale) | A full recon dossier ≈ **$0.30–0.80**; OSINT ≈ **$0.10–0.40**. Pennies per job |
| Cost during founding | **$0** — free-tier APIs (public/synthetic data) + local models serve every slot |

### How we use it without a budget

```
                 ┌── FREE local models (Victus/Legion/team) ── fast slot:
                 │    intent, classification, embeddings, triage
TASK ── router ──┼── FREE API tiers (Groq/Cerebras/Gemini/HF/OpenRouter :free)
                 │    ── deep reasoning, planning, code, long-context (now, $0)
                 │
                 └── ERGO PAID API ── deep/code/teacher slots at full quality
                                      UNLOCKS ONLY AFTER THE FIRST SALE (§15.9 U1)
```

1. **Ergo = deep/code/long-context slots — paid API only AFTER the first sale.** Before
   revenue: **$0, always** — free-tier model APIs (Groq/Cerebras/Gemini/HF/OpenRouter `:free`)
   and local models serve every slot. Every task has a token budget; free-tier models are the
   *default*, not the fallback. **The system degrades gracefully — it never stops working,
   and it never costs a cent.** Paid Ergo API unlocks with revenue (§15.9 U1).
2. **Ergo as the teacher (post-sale).** We generate training trajectories *from Ergo's outputs*
   (pennies) and distill them into our own small models trained on free GPUs
   ([§4.2 Stage 2–3](04-model-strategy.md)). Until then, free-tier models generate the
   trajectories — slower and smaller-scale, same pipeline.
3. **Check the licence before distilling.** It permits commercial use, but its acceptable-use
   policy restricts some monitoring and system-attack uses. Read it against C2 and C6, and get
   counsel before relying on Ergo for offensive or OSINT work.
4. **Fallback chain (quality insurance):** Ergo → other open-weights APIs → local models.
   One provider's outage or price change never blocks us.

**Data rule:** free and paid third-party APIs receive only `public` or `synthetic` data
([06 §6.8](06-security-governance-and-access.md)). Anything else runs on local models, even if
quality is lower.

### The free fleet (model slots, zero-budget edition)

| Slot | Choice (founding phase, $0) | Run where | Fine-tune where |
|---|---|---|---|
| **Deep / long-context** | Free-tier API models now; **Amazon Ergo (paid API) after first sale** | HF/OpenRouter free → Bedrock post-sale | Never locally (626GB) — distill instead |
| **Fast** | 3B open instruct on Victus, 7–9B on the Legion (permissive license) | Local Q4 + free APIs (public/synthetic data only) | QLoRA: Kaggle/Colab free GPUs |
| **Code** | Best free code model now; **Ergo API + 14B local fallback after first sale** | API + local | Code SFT on free GPUs |
| **Vision** | Open multimodal 4–14B (Qwen3-VL/InternVL-class) — **because Ergo is text-only** | Local Q4 + HF free inference | Vision SFT on free GPUs |

Base-model bake-off ([§4.2](04-model-strategy.md)) still applies: test candidates on **our**
Standard Job Suite before committing. Popularity is not a selection criterion.

---

## 15.7 Training on zero budget

| Stage | Zero-budget route |
|---|---|
| **Data collection** | Self-teaching ingestion ([§12](12-self-learning-flywheel.md)) on our own bandwidth — free by definition |
| **SFT (3–9B)** | QLoRA on **Kaggle 30 GPU-hrs/week** + Colab. DAPT and 14B+ wait for revenue ([§4.2](04-model-strategy.md)) |
| **Trajectory generation** | **Free-tier models as teacher now ($0)**; Ergo API as teacher **after first sale** — then a few dollars buys tens of thousands of verified examples |
| **Eval runs** | Local models on Victus/Legion — evals are cheap, they're just runs |
| **RL (Stage 3)** | Small-model RL in our cyber range on free GPUs at reduced scale; **full-scale RL waits for revenue** — and that's honest, not a downgrade: the eval gates don't move |
| **Release** | Same gates as everyone: §4.4 / §9.5. **Free resources never relax a single criterion.** |

---

## 15.8 Security of our own infrastructure

| Control | Implementation |
|---|---|
| Full-disk encryption | LUKS on Victus + team laptops |
| No public exposure | Mesh VPN only (Tailscale/ZeroTier/Headscale); zero open ports |
| Access control | SSH keys only, per-member keys, no passwords |
| Service isolation | Docker Compose networks; no host-level root for services |
| Secrets | GitHub Secrets + age/SOPS encrypted files |
| Vulnerability scanning | Trivy/Dependabot in CI (free) |
| Host-agent experiments | Destructive eBPF/root tests on Victus **only** — never on a member's daily driver |
| Backup integrity | Restic with verification; encrypted, offsite (§15.4) |

---

## 15.9 Revenue → physical upgrade roadmap

**We sell → we upgrade.** In order, triggered by actual revenue — never before:

| Phase | Trigger | What we buy | Approx. cost |
|---|---|---|---|
| **U0 · Now** | — | Current gear (Victus + Legion + team laptops) | **$0** |
| **U0+ · Storage, ad-hoc** | A disk fills up | **Extra storage drives, time to time, only when needed** — the single thing we ever buy before the sale | ~$30–100 each, as needed |
| **U1 · First revenue** | First contract/sale | **+2TB NVMe & +32GB RAM for Victus** (storage/RAM pain relief), small UPS, backups drives · paid model APIs (Ergo) unlock | ~$150–300 |
| **U2 · First real revenue** | Recurring customers | **GPU workstation** (used RTX 3090 24GB class + 64GB RAM) → local 14–32B Q4 inference + serious QLoRA | ~$1.5–3K |
| **U3 · Growing revenue** | Multiple contracts | **Dual-GPU node** (2× 3090/A6000 class) → 70B-class Q4 + real RL loops at scale | ~$6–15K |
| **U4 · Scale** | Matches [§10 funded reference](10-budget-and-cost.md) | Multi-GPU server, paid compute, office | per §10 |

**Every team member's machine gets upgraded in the same wave** — nobody funds the company's
hardware out of pocket.

---

## 15.10 Revenue allocation (who gets paid, and when)

On the **first receipts**, allocate (then refine as revenue grows):

| Share | Purpose |
|---|---|
| **40%** | **Hardware & infrastructure upgrades** (§15.9 — team machines + servers) |
| **30%** | **Payments to the 8–10 founding members** (fair split by contribution — agreed in writing *before* first revenue) |
| **20%** | **Compute, APIs, legal, compliance** (Ergo API, certifications, counsel) |
| **10%** | **Reserve** ( emergencies, opportunities, runway ) |

**Rules:**
- Member payment terms are **agreed in writing before the first sale** — contribution shares,
  split method, and vesting documented in the repo (a `GOVERNANCE.md`). No handshake deals.
- Salaries-as-such begin only at sustained revenue, benchmarked to [§9.12](09-team-and-hiring.md).
- **Nobody pays for anything out of pocket** to make the company run — with **one exception:
  storage drives**, bought ad-hoc when disks fill up, **logged in the repo and reimbursed
  from first revenue**. Everything else (APIs, compute, tooling) is free-tier now and waits
  for revenue — it never becomes a personal expense.

---

## 15.11 Risks of the zero-budget posture

| Risk | Likelihood | Mitigation |
|---|---|---|
| Victus disk failure (512GB, single disk) | Medium | 3-2-1 backups from day one; U1 adds second disk; HF/Zenodo for artifacts |
| Home power/broadband outage | Medium | Everything restartable from GitHub; small UPS at U1; work continues offline (local models) |
| Free-tier rate limits / queue times | High | Multi-provider fallback chain; Kaggle weekly quota planned around; local models absorb overflow |
| Ergo paid-API unlock delayed or price change | Low | Founding phase needs it $0 anyway — free-tier and local models serve every slot; hard per-task token budgets + cost ledger once paid |
| GitHub outage | Low | Local clones on every machine; Victus mirrors; work is never blocked |
| LFS/size limits hit by accident | Medium | Pre-commit size hooks (block >50MB files); datasets live on HF, not Git |
| Single-maintainer bus factor | Medium | §9.3 backup seats; every domain ≥2 people |
| Free tier discontinued | Medium | Abstraction layer: all providers behind Xin's router — swap in minutes |

---

## 15.12 The quality guarantee

> **Zero budget changes where compute comes from. It never changes what "done" means.**

- The definition of done ([§9.5](09-team-and-hiring.md)) is identical regardless of resources.
- Release gates ([§4.4](04-model-strategy.md)) are identical — free GPU or paid GPU, the
  held-out suite decides.
- The architecture ([§03](03-system-architecture.md)) is not simplified to fit our hardware —
  big-model inference happens via API, sandboxing runs on the Victus, everything else is
  phased honestly.
- If a capability needs more compute than we have, it is **labelled planned/under-development**
  — never faked, never shipped broken.

**We would rather take longer to build something exceptional than rush something mediocre.**
The budget is small. The standard is not.
