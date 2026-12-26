# 12 · Self-Teaching Engine (Autonomous Learning)

> *"It teaches itself."*

Xin is not a static model that ships and freezes. It is a **learning system**: it ingests
knowledge continuously, generates its own training material, practices in simulation, measures
itself, and improves — with **gated releases**, never blind self-modification.

---

## 12.1 The thesis

A security system that stops learning is dead within months. The threat landscape changes
weekly. Xin must therefore:

1. **Acquire** data continuously from any authorized source (surface, deep, dark web)
2. **Distill** that raw data into structured knowledge
3. **Generate** its own training scenarios and practice material
4. **Practice** autonomously in simulation
5. **Evaluate** itself against held-out standards
6. **Promote** improvements only through a release gate — never automatically into production

**Critical safety property:** learning is autonomous; *deployment of learned behavior is not.*
Weights never update in production. All learning flows through staged training + eval gates +
human sign-off. See §12.7.

---

## 12.2 Architecture: the learning loop

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        KNOWLEDGE ACQUISITION PLANE                      │
│                                                                         │
│  SURFACE WEB          DEEP WEB                DARK WEB                 │
│  · search engines     · unindexed APIs        · Tor/I2P monitors       │
│  · news & filings     · authenticated portals  · forum/market crawlers  │
│  · code repos         · paste sites            · leak/dump collectors   │
│  · CT logs            · academic papers        · ransomware leak sites  │
│  · CVE/advisories     · industry reports       · closed-community       │
│  · social platforms   · job postings             aggregators            │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ INGESTION HYGIENE  · provenance tagging · malware sandboxing      │  │
│  │ PII filtering · dedup · classification · retention policy         │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└───────────────────────────────┬─────────────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  DISTILLATION PIPELINE                                                  │
│  raw → parsed → entity-extracted → knowledge-graph entries              │
│        → lesson objects → candidate training examples                   │
└───────────────────────────────┬─────────────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  SELF-GENERATION                                                        │
│  · synthetic scenarios (range-as-code)     · synthetic trajectories     │
│  · adversarial variants (new attacks)      · QA pairs from knowledge    │
│  · self-play matchups (Xin vs Xin)     · counterfactual rewrites    │
└───────────────────────────────┬─────────────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PRACTICE (Simulation Plane → docs/13)                                  │
│  autonomous runs in simulated environments, scored against ground truth │
└───────────────────────────────┬─────────────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  EVALUATION                                                             │
│  held-out suites · regression checks · safety suites · human audit      │
└───────────────────────────────┬─────────────────────────────────────────┘
                                ▼
                    ┌───────────────────────┐
                    │   RELEASE GATE (HUMAN)│──── FAIL ──► discard / retrain
                    │   no auto-promotion   │
                    └───────────┬───────────┘
                                │ PASS
                                ▼
                    staged deployment → monitoring → next cycle
```

---

## 12.3 Data acquisition — surface, deep, and dark

### Source classes

| Class | Examples | Value | Collection mode |
|---|---|---|---|
| **Surface** | Search engines, news, CVE/NVD, CT logs, code repos, filings, social | Baseline knowledge, entity data, exposures | API + crawl (ToS-aware, rate-limited) |
| **Deep** | Unindexed APIs, authenticated portals, academic DBs, paste sites, industry reports, job boards, specialized forums | High-signal, low-noise intelligence | API connectors, authenticated where authorized |
| **Dark** | Tor/I2P services, ransomware leak sites, credential dumps, closed forums, marketplaces | Adversary TTPs, breach data, emerging threats | Passive monitoring via dedicated collectors |

### Dark-web collection — rules of engagement

Dark-web data is legitimate and essential for threat intelligence. It is also legally and
operationally sensitive. Controls:

| Rule | Detail |
|---|---|
| **Passive only by default** | Monitor and collect. No interaction, no purchases, no engagement with actors without explicit authorization |
| **Purchasing requires governance approval** | Dual-control, documented justification, legal review |
| **Malware is hostile input** | Every downloaded file executes *only* in an offline sandbox; never on ingest infrastructure |
| **PII minimization** | Credentials/PII extracted as *references and hashes*; bulk personal data is not retained unless the engagement requires it |
| **Provenance on everything** | Every knowledge object carries source, collection time, confidence, and legal basis |
| **Jurisdiction review** | Legal counsel reviews the collection matrix per deployment region (GDPR/CCPA implications are real) |
| **Actor safety** | No collection that would expose vulnerable individuals or ongoing victim data to harm |

**Start gate:** deep/dark-web collectors and credential-dump ingestion stay off until counsel approves
the collection matrix in writing ([06 §6.10](06-security-governance-and-access.md)).

### Ingestion hygiene (applies to all three classes)

```
RAW FETCH
  → provenance tag (source, timestamp, hash, legal basis)
  → malware scan + sandbox detonation if executable
  → dedup (content-addressed)
  → PII/sensitivity classification
  → entity extraction & normalization
  → confidence scoring
  → retention policy assignment
  → knowledge store
```

---

## 12.4 Self-distillation — from data to teachable knowledge

Raw data isn't training data. The distillation pipeline converts it:

| Step | Output |
|---|---|
| Parse & structure | Normalized records (advisories, IOCs, TTPs, techniques) |
| Entity extraction | People, orgs, products, CVEs, IPs, hashes → knowledge graph |
| Conflict resolution | Same fact, N sources → one claim + weighted confidence |
| Lesson synthesis | "When you see X, check Y — here's why" objects |
| QA generation | Question/answer pairs derived from verified facts |
| Scenario seeding | Knowledge → parameters for synthetic range scenarios |

**Every distilled object is source-bound.** If it can't be traced to a stored source, it doesn't
enter training. This is the hallucination firewall, applied at acquisition time rather than
generation time.

---

## 12.5 Self-generation — teaching material from itself

Xin doesn't wait for data; it **manufactures practice**.

| Generator | Produces |
|---|---|
| **Scenario synthesis** | New range environments parameterized from real-world patterns (networks, hosts, vulns, users) |
| **Trajectory generation** | Model attempts a scenario → verifier scores → successes become SFT data, failures become DPO negatives |
| **Adversarial variant generation** | Takes a solved scenario and mutates it — new topology, new defenses, new constraints |
| **Counterfactual rewriting** | "Same scenario, but the defender did X — what changes?" |
| **Self-play** | Xin-red vs Xin-blue in simulation; both improve |
| **Knowledge QA** | Synthetic exam questions from the knowledge store, graded against source truth |
| **Red-team prompt generation** | New jailbreak/injection attempts to harden itself |

### The self-play flywheel

```
Xin (attacker) ──plays──► Xin (defender) in simulated environment
        │                            │
        │   both score against       │
        │   objective ground truth   │
        ▼                            ▼
   finds new attack paths    finds new defense gaps
        │                            │
        └──────────► both improve ◄──┘
```

Self-play is the single most valuable autonomous learning mechanism available here because
**the reward is objective** — one side reaches the objective or doesn't.

---

## 12.6 Autonomous practice curriculum

| Phase | Curriculum | Human involvement |
|---|---|---|
| **Seed** | Curated fundamentals: CTF-style, standard IR cases, baseline recon | Fully specified by humans |
| **Expand** | Generated variants across the capability space | Reviewed weekly |
| **Adversarial** | Self-play + adversarial mutations | Reviewed monthly |
| **Frontier** | Weakness-driven: Xin identifies its own failure patterns, generates targeted practice | Reviewed monthly |
| **Maintenance** | Continuous replay of held-out regression set | Automated + gate |

**Weakness-driven practice is the key loop:**

```
eval shows weakness (e.g., Windows persistence detection)
  → generator creates 500 targeted scenarios of that class
  → Xin practices until score plateaus
  → re-eval on held-out set
  → gate → promote or discard
```

This is how a system genuinely teaches itself: **it finds its own gaps and drills them.**

---

## 12.7 Safety architecture — why autonomous learning is safe

| Risk | Control |
|---|---|
| Model learns something harmful/wrong | Source-bound provenance; only verified data enters training |
| Self-modification degrades production | **Weights never update in production.** All learning is staged; release gate + human sign-off |
| Training on contaminated data (poisoning) | Provenance requirements, anomaly detection on corpus shifts, held-out sets untouched by ingestion |
| Overfitting to self-generated data | Held-out human-authored test sets are the only score that counts |
| Runaway autonomous compute | Training runs have hard budgets; learning loops are schedulers, not unbounded processes |
| Learned behavior violates policy | Safety DPO + scope-compliance suite runs every cycle; **zero escapes is a hard gate** |
| No one knows why it improved | Every promotion records: data added, scenarios run, eval delta, approver |

### The promotion contract

```
NOTHING LEARNS ITS WAY INTO PRODUCTION AUTOMATICALLY.

  learn autonomously → train in staging → pass all gates → human approves → deploy
                                                     │
                                                     └─ any failure → discarded
```

**Autonomy in learning; human authority in deployment.** This is the line that makes the whole
concept defensible.

---

## 12.8 Metrics

| Metric | Target |
|---|---|
| Knowledge objects added / week | Growing, source-diverse |
| % training data with verified provenance | **100%** |
| Scenario variants generated / week | 500+ at maturity |
| Held-out eval improvement / cycle | Positive, non-regressing |
| Weakness-to-drill latency | <72 hours from eval signal to targeted practice |
| Safety suite pass rate per cycle | ≥99% (scope compliance = **100%**) |
| Promotion gate pass rate | Tracks quality — a 0% pass rate means the generator is producing junk |
| Human review hours / cycle | Declining over time as automation matures |

---

## 12.9 Where this fits in the roadmap

| Phase | Self-teaching capability |
|---|---|
| Phase 0–1 | Ingestion pipeline + provenance + manual training data |
| Phase 2 | Self-generation of scenarios/trajectories enters the training pipeline |
| Phase 3 | Weakness-driven practice loop + self-play online |
| Phase 4 | Full autonomous learning cycle; human role shrinks to gate approval |

Roadmap detail → [08 · Roadmap & Timeline](08-roadmap-timeline.md)
