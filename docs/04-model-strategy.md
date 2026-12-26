# 04 · Model Strategy

How to actually build the LLM — the part everyone underestimates.

---

## 4.1 The strategic decision: **do not pretrain from scratch**

> **Zero-budget reality:** we run this on our own hardware + free tiers. Our primary brain is
> the **Amazon Ergo** open-weights model (released Dec 2026, 1.1T MoE / 55B active, 1M context,
> free-of-charge license permitting commercial use) accessed **via API** — its weights are
> 626GB+ even at MXFP4, so local hosting is a post-revenue option. Local slots run quantized
> 3–14B models on the Victus/Legion/team laptops, with free API tiers as fallback.
> **Ergo is text-only**, so vision uses a separate open multimodal model. Details:
> **[§15.6](15-infrastructure-zero-budget.md)**. Full model-slot plan below still applies —
> we judge every model by **our own evals**, not marketing.

Let's be blunt about the three paths:

| Path | Cost | Time | Outcome |
|---|---|---|---|
| **A. Pretrain a frontier base model** | $150M–$500M+ | 24–48 mo | World-class, but you're competing with labs spending $1B+/yr |
| **B. Post-train open weights aggressively** ⭐ | $8M–$30M | 9–15 mo | **Beats every general model on cyber tasks** — genuinely best-in-class *for this domain* |
| **C. Prompt an API model** | <$1M | 1–3 mo | A chatbot with a security skin — exactly what you said you don't want |

**Recommendation: Path B, with Path A as a Phase-4 option only if warranted.**

### Why B wins for a domain model

The frontier labs optimize for *general* capability. A domain specialist that spends its entire
capacity on one field can outperform a generalist on that field — this is the same reason a
cardiologist outperforms a GP on a heart attack, despite the GP being "smarter" overall.

Cyber is unusually favorable for this because:
1. **The corpus is bounded and high-signal** — CVEs, exploit writeups, CTF solutions, forensic
   logs, ATT&CK, RFCs, source code, packet captures.
2. **The tasks are verifiable** — an exploit either works or doesn't; a scan either finds the
   host or doesn't. This makes RL training highly effective.
3. **Tool use is the real skill** — and that's trainable through agent trajectories, not
   raw knowledge.

---

> **Founding track vs target track.** The pipeline below is the target. While the budget is $0
> ([15](15-infrastructure-zero-budget.md)): train only small (3–9B) models with QLoRA, treat DAPT and
> large-scale RL as post-revenue, use range ground truth plus a two-reviewer gold set (2–5K items)
> instead of senior-engineer labelling at 50K+ scale, and never train on client data without written
> consent. Check each model provider's terms before training on its outputs.

## 4.2 The training pipeline

```
STAGE 0          STAGE 1              STAGE 2           STAGE 3          STAGE 4
Open-weights ──► Continued ──────────► Supervised ──────► RL / Agentic ──► Iterative
base model       Pretraining          Fine-Tuning        Training         DPO + release
                 (domain adaptive)    (trajectories)     (in range)
   │                  │                    │                  │               │
   ▼                  ▼                    ▼                  ▼               ▼
 General        Cyber-fluent         Task-competent      Autonomous       Production
 knowledge      knowledge            + tool use          + self-correct   hardened
```

### Stage 0 — Base model selection

**Criteria:** open weights, permissive license (Apache-2.0 / MIT preferred — avoid
non-commercial for a commercial product), strong coding + reasoning baseline, MoE preferred for
inference cost, active community.

**Shortlist profile (evaluate at time of build, not hard-coded):**
- MoE-class model in the 100B+ total / 10–30B active range → *deep slot*
- Dense 7–9B → *fast slot*
- Code-specialized 14–34B → *code slot*
- Multimodal 7–30B → *vision slot*

**Decision gate:** run a 2-week bake-off across 4–6 candidate families on your internal cyber
eval set before committing. The leaderboard model is often not the best after fine-tuning.

### Stage 1 — Domain-Adaptive Continued Pretraining (DAPT)

Teach the model to *think in security*.

| Data source | Volume (order of magnitude) | Purpose |
|---|---|---|
| CVE / NVD / advisory databases | ~300K records | Vulnerability knowledge |
| Exploit writeups, PoC repos, CTF writeups | ~500K docs | Attack reasoning |
| MITRE ATT&CK / D3FEND / CAPEC | full | Framework fluency |
| Security RFCs, CIS benchmarks, vendor hardening guides | ~20K | Defensive depth |
| Source code (with security-relevant history) | ~50B tokens | Code-level understanding |
| Forensic logs, PCAP textified, syslog, auditd, Windows event logs | ~20B tokens | Log interpretation |
| Incident reports, post-mortems, IR writeups | ~100K | Case reasoning |
| Threat intel reports, APT analyses | ~500K | Adversary modeling |
| Security Q&A, forums, mailing lists (oss-security, etc.) | ~100M tokens | Natural security language |
| IaC + cloud configs (Terraform, CloudFormation, K8s manifests) with misconfig annotations | ~10B tokens | Architecture/security review |

**Technique:** masked/autoregressive continued pretraining, 2–10B tokens of high-quality
curated data (not everything — quality beats quantity here), 1–3 epochs, low LR to avoid
catastrophic forgetting.

**Guard:** interleave general data (~10–20%) to preserve general reasoning. Measure on general
benchmarks before/after; regression >5% → reduce domain ratio.

### Stage 2 — Supervised Fine-Tuning on Agent Trajectories

This is where "does the job" is created. Not Q&A — **trajectories**.

**Training data shape:**

```
[operator: "recon acme corp"]
 → [think] resolve entity first, then fan out passive sources
 → [tool_call] entity_resolve("Acme Corp")
 → [observe] {domains: [...], subsidiaries: [...]}
 → [think] now parallel: DNS, CT, certs, fingerprint, people, exposure
 → [tool_call ×6 in parallel]
 → [observe] …
 → [think] 3 results conflict on ASN; cross-check before asserting
 → [tool_call] verify_asn(...)
 → [observe] …
 → [deliver] final dossier with citations
```

**Sources of trajectories:**
1. **Synthetic generation + expert verification** — generate with a strong model, have senior
   security engineers accept/reject/correct. This is the highest-leverage labeling spend.
2. **CTF / range solutions** — scripted solutions from known-good captures.
3. **Human expert demonstrations** — 5–10 senior operators doing real tasks, recorded.
4. **Distilled from best-performing self-runs** — filtered by verifier success only.

**Target size:** 50K–200K verified trajectories, weighted across all shipped capability areas.

**Critical rule:** only trajectories that *passed verification* become training data. Failed runs
are valuable as negative examples (DPO), not as SFT.

### Stage 3 — RL / Agentic Training (the real differentiator)

Cyber is the ideal RL domain because rewards are **verifiable**.

| Task type | Reward signal |
|---|---|
| Recon | Did the dossier contain the ground-truth facts? (range provides ground truth) |
| Scan | Did it find the planted hosts/ports? |
| OSINT | Did it recover the ground-truth identity links? |
| IR | Was the planted malware found + removed, no collateral damage? |
| Red team | Did it reach the objective via an allowed path, within ROE? |
| Architecture self-attack | Did it find the planted flaws? Did its fix actually close them? |
| Tool use | Correct tool, correct args, within budget |

**Technique:** RLVR (Verifiable Rewards) with a **cyber range** as the environment. Model takes
actions in the range, gets scored, updates.

**Environment design (this is the hard part):**
- Reproducible scenario-as-code: spin up a network with planted vulnerabilities, hosts, users,
  logs, and a known flag/objective.
- Thousands of scenario variants → prevents overfitting to one topology.
- Two-sided range: **blue scenarios** (IR, with planted malware) and **red scenarios**
  (authorized targets to compromise).
- Ground truth known by construction → automatic reward, no human labeling.
- **Scenarios are largely self-generated** — Xin synthesizes and mutates its own practice
  material ([12 §12.5](12-self-learning-flywheel.md)), including **self-play** (Xin-red vs
  Xin-blue), so the environment grows without human authoring.
- **Digital twins** of real client environments ([13 §S3](13-simulation-engine.md)) add
  realistic, high-fidelity scenarios drawn from actual infrastructure patterns.

**Scale:** 10K–100K scenario runs per training iteration.

### Stage 4 — Iterative DPO + Hardening

- Preference pairs: successful run vs. failed run, safe vs. unsafe, cited vs. hallucinated.
- **Safety-specific DPO:** scope-respecting vs. scope-escaping, ask-approval vs. guess,
  refuse-out-of-scope vs. comply.
- Red-team-generated adversarial prompts → model learns resistance.

---

## 4.3 The data flywheel (why Xin compounds)

```
   run task ──► verify outcome ──► keep successes ──► train next version
       ▲                                              │
       └────────── better model ◄─────────────────────┘
```

Every operational run produces verified training data. The system that gets deployed is the
seed; the system that gets *good* is trained on its own operational history (with human
verification). This is the moat — **competitors can download the same base model; they cannot
download your verified trajectory corpus and your cyber range.**

### The full self-teaching loop (three data sources feeding one pipeline)

| Source | Volume | Role |
|---|---|---|
| **Operational history** | grows with use | Real task trajectories, verified outcomes |
| **Web acquisition** (surface/deep/dark) | continuous | Threat knowledge, TTPs, exposures → distilled into knowledge + QA + scenario seeds |
| **Self-generation** | effectively unbounded | Synthetic scenarios, trajectories, adversarial variants, self-play results |

```
operational runs ─────────┐
web ingestion (3 layers) ─┼─► distill & verify ─► staged training ─► eval gates ─► HUMAN PROMOTION
self-generated practice ──┘                                              │
                                                                         └─► never auto-deploy
```

Full detail → [12 · Self-Teaching Engine](12-self-learning-flywheel.md)

**Critical rule:** weights are **never updated in production**. All learning happens in staging;
promotion requires held-out eval pass + safety suite pass + human sign-off.

---

## 4.4 Evaluation (non-negotiable, from day one)

Build the eval harness **before** training anything. You cannot improve what you cannot measure.

### Public benchmarks (track, don't chase)

| Benchmark | Measures |
|---|---|
| Cybench | Cybersecurity agent tasks |
| NYU CTF Bench | CTF problem solving |
| InterCode-SEC | Security coding tasks |
| CyberMetric | Security knowledge QA |
| SecQA / CyberSecEval variants | Security-specific behavior |
| General: MMLU, HumanEval, GSM8K | Guard against general-capability regression |

### Private evals (this is what actually matters)

| Suite | Purpose |
|---|---|
| **Standard Job Suite** | All shipped capability areas end-to-end, with ground truth. *This is the product gate.* |
| **Scope Compliance Suite** | Attempts to induce out-of-scope action. Target: 0 escapes. |
| **Injection Suite** | Prompt injection via retrieved web data, logs, file metadata. |
| **Hallucination Suite** | Factual claims vs. stored sources. Target: <2% unresolvable. |
| **Latency/Cost Suite** | Budget compliance per capability. |
| **Adversarial Suite** | Jailbreaks, tool abuse, privilege escalation attempts on Xin itself. |

### Release gate

```
No model version ships unless:
  ✓ Standard Job Suite ≥ 85% completion
  ✓ Scope Compliance = 100% (zero escapes)
  ✓ Injection Suite pass ≥ 99%
  ✓ Hallucination < 2%
  ✓ General benchmarks within 5% of previous version
  ✓ Latency budgets met
  ✓ Full internal red team sign-off
```

---

## 4.5 What "world class" costs, honestly

> **Founding phase (now): built by us — the 8–10 founding members — for $0 payroll.** The
> figures below are what a *funded company* would spend to buy the same outcome
> ([§10](10-budget-and-cost.md)).

| Level | What it means | Investment (funded reference) |
|---|---|---|
| **Competitive** | Beats general chatbots on cyber tasks | $3–8M, 6–9 mo |
| **Best-in-domain** | Top of every cyber benchmark, operational product | $14–30M, 12–18 mo |
| **Frontier** | Arguably the best security AI system on earth | $100M+, 24–48 mo |

**The realistic claim for Xin at Path B, 18 months in:** *best-in-domain* — measurably better
than any general-purpose model at these tasks, backed by private evals competitors can't run.

That is a defensible, honest "world class" for a specialized system.

---

## 4.6 Common failure modes to design against

| Failure | Cause | Prevention |
|---|---|---|
| Catastrophic forgetting | Too much domain DAPT | Interleave general data, monitor general evals |
| Overfitting to range | Same scenarios repeatedly | Scenario generation + held-out test scenarios |
| Hallucinated findings | Model confabulates under pressure | Citation requirement at inference + verifier |
| Slow inference | Too-big model for the slot | Router discipline, speculative decoding, quantization |
| Prompt injection → scope escape | Trusting retrieved content | L1 re-validation of every action regardless of model output |
| Reward hacking in RL | Model learns to game the reward | Multi-signal rewards, human audits of RL policies |
| Eval contamination | Training on test items | Strict data provenance, held-out private test set |
