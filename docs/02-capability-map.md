# 02 · Capability Map

Every capability broken into concrete modules. Each module has a defined **input**, **output**,
**latency budget**, and **autonomy level** (from §1.2 of Vision & Scope).

---

## C1 · Recon Engine — *"Recon this company"*

**Input:** company name (optionally: domain, HQ, industry hint)
**Output:** Structured recon dossier (JSON + rendered report)
**Latency budget:** <10 minutes
**Autonomy:** L4 (within scope)

| # | Module | What it does |
|---|---|---|
| C1.1 | Entity resolution | Resolve name → canonical org: legal entities, subsidiaries, domains, stock tickers, registrations |
| C1.2 | DNS & infrastructure | Zone enumeration, subdomain brute + passive sources, ASN/IP ranges, CDN/WAF detection, mail records |
| C1.3 | Certificate intelligence | CT log mining, historical certs, related domains |
| C1.4 | Technology fingerprinting | Web stack, frameworks, cloud provider, SaaS estate, version detection |
| C1.5 | People intelligence | Org chart inference, leadership, engineering footprint, job-posting-derived tech signals |
| C1.6 | Exposure surface | Shodan/Censys-class data, open ports, exposed services, known CVE mapping |
| C1.7 | Breach & leak exposure | Credential leak correlation, paste sites, historical breach membership |
| C1.8 | Attack surface map | Synthesizes C1.2–C1.7 into an asset graph with prioritized findings |
| C1.9 | Dossier compiler | Dedupe, confidence-score, cite every claim, render report |

**Guardrails:** rate-limited passive-first; active probing only when scope token permits.

---

## C2 · OSINT Engine — *"OSINT on this person / this image"*

**Input:** name, username, email, phone, or image file
**Output:** Identity intelligence package with social graph + confidence scoring
**Latency budget:** <5 minutes
**Autonomy:** L4

### C2-A · Textual / identity path

| # | Module | What it does |
|---|---|---|
| C2.1 | Identifier normalization | Email/phone/username canonicalization + hashing for breach lookups |
| C2.2 | Username pivoting | Cross-platform account enumeration across hundreds of sites |
| C2.3 | Breach correlation | Credential exposure, passwords *patterns* (never plaintext in output), account age |
| C2.4 | Social graph | Mentions, co-occurrence, replies, photo co-tagging → relationship inference |
| C2.5 | Location & timeline | Geotagged activity, check-ins, historical location reconstruction |
| C2.6 | Professional layer | LinkedIn-class signals, publications, conference talks, code commits |
| C2.7 | Adversary/OpSec noise filter | Distinguishes real signal from shared names, recycled usernames, impersonation |

### C2-B · Image / visual path

| # | Module | What it does |
|---|---|---|
| C2.8 | EXIF/metadata extraction | Camera, GPS, timestamps, device, software, orientation |
| C2.9 | Metadata recovery | Reconstruct stripped metadata from known templates / file remnants |
| C2.10 | Perceptual hashing | pHash/dHash/aHash for image reuse and profile-photo pivoting |
| C2.11 | Face detection & embedding | Detect, align, embed faces → match against public corpora *only where authorized* |
| C2.12 | Reverse image search | Multi-engine retrieval + result fusion |
| C2.13 | Scene & object analysis | Landmarks, signage, vehicles, plates (jurisdiction-aware), weather/time inference |
| C2.14 | Generative/detection analysis | Detect AI-generated or manipulated imagery |
| C2.15 | Location corroboration | Cross-checks C2.13 against map/imagery sources with confidence score |

**Guardrails:** C2.11 is **opt-in and jurisdiction-gated**. Biometric matching runs only against
permitted sources under an explicit scope token. Output never includes private individuals'
non-public personal data outside engagement scope.

---

## C3 · Architecture Studio — *"Write me a cloud security architecture"*

**Input:** requirements (plain language), constraints, compliance targets
**Output:** Reference architecture + self-attack findings + hardened revision
**Latency budget:** <15 min draft, <30 min full self-attack cycle
**Autonomy:** L3 (draft), L4 (self-review)

| # | Module | What it does |
|---|---|---|
| C3.1 | Requirements extraction | Parses plain language → formal requirements, constraints, trust boundaries |
| C3.2 | Pattern selection | Chooses reference patterns (zero-trust, hub-spoke, landing zone, multi-account, etc.) |
| C3.3 | Architecture synthesis | Produces diagram (machine-readable + rendered), component specs, data flows, IAM model |
| C3.4 | Threat model generation | STRIDE per trust boundary, mapped to MITRE ATT&CK + D3FEND |
| C3.5 | **Self-attack** | Multiple adversarial passes attempt to break C3.3 — see [07](07-self-evaluation-and-red-team.md) |
| C3.6 | Flaw triage & patch | Dedupes, severity-ranks, proposes concrete mitigations |
| C3.7 | Revision loop | Applies fixes, re-attacks (bounded iterations, default 3) |
| C3.8 | Compliance mapping | Automated control mapping (SOC 2 / ISO 27001 / PCI DSS / HIPAA / NIST 800-53) |
| C3.9 | Deliverable renderer | Architecture Decision Records, diagrams, findings register, residual-risk statement |

**Self-attack passes (C3.5):**
1. **Adversary-in-the-middle** — "I am an attacker with one compromised workload; break this."
2. **Insider** — "I am a malicious admin with legitimate access; escalate."
3. **Supply chain** — "I control dependency X; compromise the whole design."
4. **Misconfiguration** — "Which default, when flipped, causes catastrophic blast radius?"
5. **Data-flow abuse** — "Follow every arrow; where does sensitive data leak?"
6. **Assume-breach** — "Perimeter is already gone. Does containment hold?"

---

## C4 · Intelligence Retrieval — *"Find me information on this company/person"*

**Input:** entity reference
**Output:** Synthesized intelligence brief with citations and confidence
**Latency budget:** <5 min (bounded), <20 min (exhaustive)
**Autonomy:** L3–L4

| # | Module | What it does |
|---|---|---|
| C4.1 | Source fan-out | Parallel queries across search, news, filings, leaks, forums, code repos |
| C4.2 | Dedup & conflict resolution | Same fact from N sources → one claim, weighted confidence |
| C4.3 | Timeline construction | Event chronology with source attribution |
| C4.4 | Relationship extraction | Org/person/product/event graph |
| C4.5 | Relevance ranking | Task-conditioned scoring; discards noise early |
| C4.6 | Brief compiler | Executive summary → detail → full source appendix |

---

## C5 · Incident Response Engine — *"This system is infected, take it and clean it"*

**Input:** host reference + scope token (authorization to operate)
**Output:** Cleaned system + full incident report / forensic timeline
**Latency budget:** 30 min – 4 hrs (case dependent)
**Autonomy:** L3 (execution), **L2 (destructive actions require approval)**

| # | Module | What it does |
|---|---|---|
| C5.1 | Acquisition | Memory capture, disk imaging, running-process snapshot, network conn table |
| C5.2 | Triage | Malware classification, IOC sweep, severity scoring |
| C5.3 | Containment | Network isolation, account lockdown, service suspension — reversible first |
| C5.4 | Root-cause analysis | Attack chain reconstruction, initial access vector, lateral movement map |
| C5.5 | Eradication | Targeted removal, persistence elimination (scheduled tasks, services, autoruns, WMI, cron, bootkit) |
| C5.6 | Recovery | Restore integrity, re-enable services, verify baseline |
| C5.7 | Validation | Post-clean sweep confirming zero residual IOC |
| C5.8 | **Report generation** | Minute-by-minute timeline: what happened, what ARGUS did, how the intrusion was driven off, evidence hashes, IOCs for sharing |
| C5.9 | Knowledge write-back | Adds case to memory; improves future detection |

**Report structure (C5.8):**
```
INCIDENT REPORT
├── Executive summary
├── Affected assets
├── Attack timeline (T+0 → T+n, every action timestamped & attributed)
├── Root cause & initial access vector
├── Actions taken by ARGUS (with justification & authorization ref)
├── Containment / eradication / recovery evidence
├── Residual risk & recommendations
├── IOC / YARA appendix (shareable)
└── Full audit log reference (hash-chained)
```

---

## C6 · Red Team Engine — *"Hack into this system (authorized)"*

**Input:** target + **signed Rules of Engagement token**
**Output:** Attack path narrative, findings, evidence, defensive recommendations
**Latency budget:** engagement-scoped
**Autonomy:** L3–L4 (strictly within ROE)

| # | Module | What it does |
|---|---|---|
| C6.1 | ROE validation | Verifies signed scope token: targets, ports, techniques, time window, forbidden actions |
| C6.2 | Recon & mapping | Reuses C1; builds target graph |
| C6.3 | Attack planning | Hypothesis generation + path ranking (least-damage-first) |
| C6.4 | Safe exploitation | Executes approved techniques in the sandboxed execution plane; every step logged |
| C6.5 | Post-exploitation | Only within scope; no persistence outside engagement without explicit approval |
| C6.6 | Exfiltration proof | Demonstrates impact **without** exfiltrating real sensitive data (proof-of-concept only) |
| C6.7 | Detection evaluation | Records which defensive controls fired vs. missed |
| C6.8 | Findings compiler | ATT&CK-mapped findings + remediation, delivered to blue team |

**Hard limits (architectural, not advisory):**
- No technique outside the ROE technique allowlist executes — the sandbox rejects it.
- No target outside the ROE scope resolves — the egress proxy blocks it.
- Destructive/availability-impacting actions require **L2 human approval**.
- A kill switch terminates all live engagements instantly.

---

## C7 · Reporting & Evidence (cross-cutting)

| Module | Function |
|---|---|
| C7.1 | Report renderer — Markdown / HTML / PDF / DOCX |
| C7.2 | Evidence store — every artifact content-addressed, hash-chained, tamper-evident |
| C7.3 | Citation verifier — every factual claim in output must resolve to a stored source |
| C7.4 | MITRE mapping — ATT&CK for offense, D3FEND for defense |
| C7.5 | Shareable IOC export — STIX 2.1 / MISP |
| C7.6 | Operator dashboard — live progress, cost, latency, decisions taken |

---

## C8 · Self-Hardening (cross-cutting)

Continuously probes ARGUS itself: prompt injection resistance, tool-abuse resistance, scope
escape attempts, hallucination audits, jailbreak suites.
Detail → [07 · Self-Evaluation & Red Team](07-self-evaluation-and-red-team.md)

---

## C9 · Computer Vision (cross-cutting, first-class)

Vision as a **sense**, not a feature. Full specification → [14 · Computer Vision](14-computer-vision.md)

| Module group | What it enables |
|---|---|
| **V1 Image OSINT** | Face/EXIF/hash/reverse-image pivoting (powers C2-B) |
| **V2 Document & diagram** | OCR, key-value extraction, whiteboard → IaC, diagram → machine graph |
| **V3 Screen & UI** | Operates GUI tools the way a human does — EDR consoles, event viewers, VDI sessions (major IR unlock) |
| **V4 Video & surveillance** | Object tracking, event detection, video↔telemetry timeline correlation (scope-gated) |
| **V5 Facility assessment** | Site imagery → layout, blind spots, access paths, 3D reconstruction |
| **V6 Report visuals** | Charts, diagrams, attack-path animations, evidence exhibits |
| **V7 Self-QA** | Vision reviews ARGUS's own reports and console for defects |

**Latency:** single-image comprehension <3s; vision features fold into parent capability budgets.
**Guardrails:** biometric/face matching opt-in + jurisdiction-gated; surveillance requires
explicit engagement scope covering the systems involved.

---

## C10 · Simulation Engine (cross-cutting)

Full specification → [13 · Simulation & 3D Engine](13-simulation-engine.md)

| Mode | Purpose | Latency |
|---|---|---|
| **S1 What-if prediction** | Estimate outcome of an action *before* executing it | seconds |
| **S2 Cyber range** | Reproducible practice worlds with ground truth — powers RL training | minutes–hours |
| **S3 Digital twin** | Faithful model of a client's environment for safe rehearsal | hours–days |
| **S4 3D immersive** | Real-time explorable 3D: network zones, attack paths, blast radius, facilities, time-scrubbed incident replay | interactive |

---

## C11 · Self-Teaching Engine (cross-cutting)

Full specification → [12 · Self-Teaching Engine](12-self-learning-flywheel.md)

| Stage | Function |
|---|---|
| **Acquire** | Continuous ingestion from **surface, deep, and dark web** (passive, provenance-tagged, malware-sandboxed) |
| **Distill** | Raw data → entities → knowledge graph → lessons → candidate training examples |
| **Self-generate** | Synthesize scenarios, trajectories, adversarial variants, QA — teaching material made by itself |
| **Practice** | Drill in simulation (C10), especially **weakness-driven**: it finds its own gaps and trains them |
| **Evaluate** | Held-out suites + safety suites + human audit |
| **Promote** | **Human-gated release.** Weights never update in production. |

> **The line that makes this defensible:** autonomy in *learning*, human authority in
> *deployment*. See [12 §12.7](12-self-learning-flywheel.md).

---

## Capability × layer quick map

| Capability | Primary layers |
|---|---|
| C1 Recon · C2 OSINT · C4 Intelligence | L0–L6, vision via L9 |
| C3 Architecture + self-attack | L2, L3 (deep), L8, vision via L9 |
| C5 Incident response | L7 host agent, L6 sandbox, vision via L9 (V3 screens) |
| C6 Red team | L1 scope, L6 sandbox, simulation via L10 (rehearse first) |
| C9 Vision | L9, feeds every other capability |
| C10 Simulation | L10, feeds C3 (rehearsal), C5/C6 (practice), model training |
| C11 Self-teaching | L11, feeds model training (L3) and memory (L4) |
