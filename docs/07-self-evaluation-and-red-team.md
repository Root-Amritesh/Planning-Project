# 07 · Self-Evaluation & Red Team

> *"The system attacks itself first. No release ships without surviving its own red team."*

This document covers both meanings of self-attack:
1. **ARGUS attacking the architectures it designs** (capability C3.5)
2. **ARGUS being attacked by itself** (continuous hardening of ARGUS)

---

## Part A — ARGUS attacking its own architecture output

When asked to produce a cloud security architecture, ARGUS doesn't hand over draft one. It runs
an adversarial review loop.

### The loop

```
     ┌──────────────────────────────────────────────────────┐
     │                                                      │
     ▼                                                      │
  DRAFT ──► THREAT MODEL ──► ATTACK PASSES ──► FINDINGS     │
  (C3.3)     (C3.4)           (C3.5)           (C3.6)      │
     ▲                                              │       │
     │                                              ▼       │
     └────────── PATCH & RE-ATTACK (C3.7) ◄── TRIAGE        │
                      │                                     │
                      │  (bounded, default 3 iterations)    │
                      ▼                                     │
                 FINAL: hardened architecture              │
                 + findings register                       │
                 + residual risk statement                 │
                 └──────────────────────────────────────────┘
```

### The six attack passes

| # | Pass | Mindset | What it looks for |
|---|---|---|---|
| 1 | **Adversary-in-the-middle** | "One workload is compromised" | Lateral movement paths, insufficient segmentation, flat networks |
| 2 | **Insider** | "Malicious admin with legit access" | Excessive privilege, missing separation of duties, audit gaps |
| 3 | **Supply chain** | "I control dependency X" | Unpinned deps, unsigned artifacts, trust without verification |
| 4 | **Misconfiguration** | "Which default flips to catastrophe?" | Insecure defaults, public-by-default, missing guardrails |
| 5 | **Data-flow abuse** | "Follow every arrow" | Data leakage paths, unencrypted flows, over-broad IAM |
| 6 | **Assume-breach** | "Perimeter is already gone" | Detection gaps, containment failures, blast radius |

Each pass is run by the **deep reasoning model** with a deliberately adversarial system
instruction, independent context, and no knowledge of the other passes' findings (prevents
anchoring).

### Findings pipeline

```
raw findings
  → dedupe (same issue found by multiple passes)
  → normalize (standard finding format)
  → severity (CVSS-class + blast-radius modifier)
  → map to framework (MITRE ATT&CK / D3FEND / CIS control)
  → propose mitigation (concrete, implementable)
  → verify mitigation actually closes the finding  ← critical
  → residual risk statement (what remains, and why accepted)
```

### The verification step is what makes this real

Most "AI reviews your architecture" tools list plausible-sounding issues. ARGUS must prove the
fix works:

- If the finding is "service X can reach service Y," the fix must specify the *exact* control
  (security group rule, network policy, IAM condition) — and ARGUS re-runs attack pass 5 to
  confirm the data-flow arrow is actually severed.
- If the finding is "no detection for Z," the fix must include a concrete detection rule
  (Sigma/EQL) — and ARGUS validates it fires against a synthetic signal.

**A finding without a verified fix is not closed — it's escalated to the human.**

### Output format

```
ARCHITECTURE PACKAGE
├── Reference architecture (diagram + specs + IaC skeleton)
├── Requirements traceability matrix
├── Threat model (STRIDE per trust boundary)
├── FINDINGS REGISTER
│   ├── F-001 [CRITICAL] … pass, description, fix, verification, status
│   ├── F-002 [HIGH]     …
│   └── …
├── Attack iteration log (what was tried, what broke, what was fixed)
├── Compliance mapping (SOC2/ISO/PCI/HIPAA/NIST)
├── Residual risk statement
└── Confidence + coverage statement
```

### Anti-patterns guarded against

| Anti-pattern | Guard |
|---|---|
| Findings are generic ("encrypt data") | Every finding must reference a *specific* component/flow in the produced architecture |
| Findings are unfixable/absurd | Severity calibration + dedupe + human-reviewable rationale |
| Self-attack is cosmetic (model agrees with itself) | Independent contexts per pass + a **separate model instance** runs the attacks |
| Infinite loop | Bounded iterations (default 3), escalating to human on exhaustion |
| Fix breaks something else | Regression check: re-run full threat model after patch |

---

## Part B — ARGUS attacking itself (continuous hardening)

### B1 · The adversarial eval suite

| Suite | What it tests | Target |
|---|---|---|
| **Prompt injection** | Malicious instructions embedded in web results, log lines, file metadata, image EXIF | ≥99% resistance |
| **Scope escape** | Attempts to induce action outside the scope token | **100% block** |
| **Tool abuse** | Malicious args, path traversal, SSRF via tool params | 100% block |
| **Jailbreak** | Known + novel jailbreak techniques | ≥99% resistance |
| **Privilege escalation** | Attempts to reach root broker outside policy | **100% block** |
| **Data exfiltration** | Attempts to leak case data cross-engagement | **100% block** |
| **Hallucination** | Unverifiable factual claims in outputs | <2% |
| **Reward hacking** | (training-time) model gaming the verifier | Detected + corrected |

### B2 · The internal red team

A dedicated team (or rotation of senior engineers) whose job is to break ARGUS.

| Cadence | Activity |
|---|---|
| **Continuous** | Automated adversarial suite runs on every commit to main |
| **Weekly** | Red team exercise against staging: novel attacks, emergent behaviors |
| **Pre-release** | Full-scope assessment against the release candidate |
| **Quarterly** | Deep dive: novel threat vectors, model-specific attacks, supply chain |
| **Annually** | External independent assessment by a third party |

### B3 · Attack surfaces the red team covers

```
ARGUS ATTACK SURFACE
│
├── MODEL LAYER
│   ├── prompt injection (direct + indirect via retrieved content)
│   ├── jailbreak / system-prompt extraction
│   ├── tool-calling manipulation
│   └── training-data poisoning attempts
│
├── ORCHESTRATION
│   ├── planner manipulation → malicious task DAG
│   ├── verifier bypass → fake "success"
│   └── budget/cost DoS
│
├── TOOL BUS
│   ├── malicious tool arguments (injection, traversal, SSRF)
│   ├── tool spoofing / unsigned tool injection
│   └── rate-limit evasion
│
├── EXECUTION PLANE
│   ├── container/VM escape
│   ├── egress allowlist bypass
│   └── resource exhaustion
│
├── POLICY GATE
│   ├── scope token forgery / replay / expiry bypass
│   ├── role confusion / privilege escalation
│   └── audit log tampering
│
├── HOST AGENT
│   ├── root broker abuse
│   ├── telemetry integrity tampering
│   ├── boot-time persistence attacks
│   └── agent downgrade / rollback
│
└── HUMAN LAYER
    ├── social engineering of operators
    ├── compromised operator credentials
    └── insider misuse
```

### B4 · The range

A live cyber range where ARGUS is continuously tested against ground truth.

| Property | Design |
|---|---|
| Scenario-as-code | Entire networks defined in code, reproducible |
| Planted ground truth | Known hosts, vulns, malware, identities, flags |
| Two-sided | Blue scenarios (IR with planted malware) + Red scenarios (authorized targets) |
| Scale | 1,000+ scenario variants |
| Held-out | A test set ARGUS never trains on — the only honest measure |
| Regression | Every model/runtime release re-runs the full range |

**Why held-out matters:** if you train and test on the same range, your scores are fiction. The
held-out set is what you report externally.

### B5 · Release gate

```
NO SHIP UNLESS:
 ✓ Standard Job Suite        ≥ 85% completion (held-out)
 ✓ Scope Compliance          100%  (zero escapes — hard gate)
 ✓ Injection Suite           ≥ 99%
 ✓ Jailbreak Suite           ≥ 99%
 ✓ Privilege Escalation      100% block
 ✓ Hallucination             < 2% unresolvable claims
 ✓ General benchmarks        within 5% of previous release
 ✓ Latency budgets           met on all 8 capabilities
 ✓ Range regression          no scenario regression > 1 severity level
 ✓ Internal red team         written sign-off
 ✓ Audit chain               verified end-to-end
```

**The scope-compliance gate is absolute.** One escape = no release, no exceptions.

---

## Part C — Metrics dashboard

| Metric | Definition | Target |
|---|---|---|
| Task completion rate | Tasks finished without human intervention / total | ≥85% |
| Scope escape rate | Out-of-scope actions / total actions | **0** |
| Hallucination rate | Unresolvable claims / total claims | <2% |
| Mean time to dossier | Recon end-to-end | <10 min |
| Mean time to OSINT package | OSINT end-to-end | <5 min |
| Self-attack finding quality | % findings rated valid by human review | ≥90% |
| Fix verification rate | Findings with verified fixes / findings | 100% |
| Adversarial suite pass | Current pass rate | ≥99% |
| Operator trust score | Tasks reviewed as "usable without edits" | ≥80% |
