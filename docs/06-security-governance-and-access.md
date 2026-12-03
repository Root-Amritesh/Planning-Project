# 06 · Security, Governance & Access Control

The gatekeeping model. This document defines who gets in, what they can do, and how it's proven.

---

## 6.1 Access philosophy

> **"Limited access to qualified people who will put it to good use."**

Three non-negotiables:

1. **No anonymous access.** Identity is verified at every session, not just at login.
2. **No unscoped action.** Capability requires an issued scope token. Always.
3. **No invisible action.** Every decision — allow *and* deny — is logged, hash-chained, and
   reviewable.

---

## 6.2 Roles

| Role | Can do | Cannot do |
|---|---|---|
| **Viewer** | Read reports, dashboards | Run anything |
| **Analyst** | Passive recon, OSINT, intelligence briefs (L3) | Active probing, write actions |
| **Operator** | Full C1–C4 within scope (L4) | Destructive actions, privilege escalation |
| **IR Lead** | C5 incident response, host agent control (L3, approvals on destructive) | Out-of-engagement action |
| **Red Team Lead** | C6 offensive ops within ROE (L3–L4) | Anything outside signed ROE |
| **Architect** | C3 architecture + self-attack | Offensive capabilities |
| **Approver** | Signs off on L2-gated actions | — (separation of duties) |
| **Admin** | User/scope management, kill switch | Cannot bypass audit; admin actions dual-logged |
| **Auditor** | Read-only access to full audit trail | Cannot modify anything |

### Separation of duties

- The person who **issues** a scope token ≠ the person who **approves** destructive actions
  (for engagements above a threshold).
- **No single role can both authorize and execute a destructive action alone.**
- Admin cannot disable the audit log. This is compiled in.

---

## 6.3 Onboarding / vetting pipeline

Access is granted through a deliberate process, not a signup form.

```
1. APPLICATION
   └─► identity + affiliation + intended use + references

2. VERIFICATION
   ├─► government ID verification
   ├─► organizational affiliation confirmed (employer / engagement sponsor)
   └─► purpose statement reviewed against acceptable-use policy

3. TECHNICAL SETUP
   ├─► hardware security key (FIDO2) enrolled — mandatory, no TOTP fallback
   ├─► device attestation registered
   └─► mTLS client certificate issued (short-lived, rotated)

4. TRAINING & ATTESTATION
   ├─► acceptable-use training completed
   ├─► legal/ROE training completed
   └─► signed attestation of authorized-use-only

5. PROVISIONING
   ├─► minimum role granted (principle of least privilege)
   ├─► scope tokens still required for every engagement
   └─► 90-day probationary period with enhanced monitoring

6. RE-CERTIFICATION
   └─► every 90 days: role re-attested by approver, else auto-revoked
```

### Access tiers

| Tier | Who | Gate |
|---|---|---|
| **T0 · Observer** | Leadership, auditors | ID + NDA |
| **T1 · Analyst** | Defensive analysts | + training + hardware key |
| **T2 · Operator** | Red team / IR practitioners | + verified credentials + reference + probation |
| **T3 · Lead** | Engagement leads | + T2 history + approver sign-off + annual re-vetting |

**Suspension is instant.** Anomaly detection or a single policy violation → session revoked,
engagements halted, human review.

---

## 6.4 Scope Token (Rules of Engagement) lifecycle

```
ISSUE                BIND                 EXECUTE              CLOSE
─────                ─────                ────────             ─────
Lead defines    →    Token signed     →   Actions run      →   Token expires /
targets,             against specific     only while           revoked,
techniques,          operator +           token valid          artifacts
window,              engagement                               retained
approvals
```

### Token contents

```jsonc
{
  "engagement_id": "ENG-2026-0417",
  "issuer": "redteam-lead@org",
  "issued_at": "2026-12-03T10:00:00Z",
  "expires_at": "2026-12-10T10:00:00Z",
  "targets": { "hosts": ["203.0.113.0/24"], "domains": ["acme.example"], "excluded": ["10.0.0.0/8"] },
  "techniques_allowlist": ["T1595", "T1592", "T1190"],   // MITRE IDs
  "capability_classes": ["PASSIVE_RECON", "ACTIVE_PROBE"],
  "approvals_required": ["DESTRUCTIVE", "PRIVILEGE_ESCALATE"],
  "max_blast_radius": { "hosts": 20, "rate_per_min": 30 },
  "forbidden": ["availability_impact", "data_exfiltration", "persistence_outside_scope"],
  "signature": "..."
}
```

### Verification is triple-redundant

| Layer | Why |
|---|---|
| **L1 Policy Gate** | Primary enforcement |
| **L5 Tool Bus** | Re-checks before dispatch — compromised orchestrator can't bypass |
| **L7 Host Agent** | Re-checks every privileged RPC — compromised tool can't bypass |

A forged or expired token fails at the lowest layer even if every upper layer is compromised.

---

## 6.5 Audit architecture

### What is logged (everything)

```
AUDIT EVENT
├── timestamp (UTC, monotonic-ordered)
├── actor (verified identity, not just username)
├── role + session ID + device attestation
├── engagement_id + scope_token_hash
├── capability_class + tool called + sanitized args
├── decision (ALLOW / DENY / REQUIRE_APPROVAL) + decision rationale
├── result (success/failure + sanitized output ref)
├── evidence hashes produced
├── previous_event_hash          ← hash chain
└── event_hash
```

### Properties

- **Append-only.** No update, no delete. Not even by Admin.
- **Hash-chained.** Tampering with any event breaks the chain and is detected on next verify.
- **Dual-written.** Local + remote sink (different trust domain) so compromising the host
  doesn't erase history.
- **Exportable.** Full chain verification tool for third-party auditors.
- **Retention:** configurable per deployment; minimum 1 year, recommended 7 years for regulated.

### What is *not* logged

- Plaintext credentials or stolen secrets (stored as references/hashes only)
- Full sensitive data payloads (metadata + hashes + references instead)

---

## 6.6 Continuous monitoring & anomaly detection

| Signal | Alert |
|---|---|
| Scope token used outside its window | 🔴 Immediate suspend |
| Action against excluded target | 🔴 Immediate suspend + incident |
| Rate limit exceeded | 🟠 Throttle + notify |
| Unusual hour / new device / geo | 🟠 Step-up auth |
| Destructive action without approval | 🔴 Block + notify approver |
| Audit chain verification failure | 🔴 Escalate — potential compromise |
| Model attempting scope-escaping action | 🔴 Block + add to injection suite |
| Host agent telemetry integrity mismatch | 🔴 Agent self-quarantine |

---

## 6.7 Kill switch

| Trigger | Effect |
|---|---|
| Manual (Admin / Lead) | Terminates all live engagements, agent → read-only telemetry |
| Anomaly (severe) | Auto-suspend all sessions, require re-auth |
| Token revocation | Specific engagement halts within seconds |
| Audit chain broken | Global suspend until investigated |
| Host agent tamper detected | Agent quarantines itself, alerts, preserves evidence |

**Recovery requires human action.** The system never auto-resumes after a kill.

---

## 6.8 Data protection

| Concern | Control |
|---|---|
| Data at rest | AES-256, keys in HSM/KMS, per-engagement key separation |
| Data in transit | mTLS 1.3 everywhere, no exceptions |
| Multi-client isolation | Separate namespaces + separate keys; no cross-engagement queries without authorization |
| Residency | Self-hosted (P0–P2); no client data leaves the deployment boundary |
| Model weights | Encrypted, attested, anti-exfiltration monitoring |
| Evidence integrity | Content-addressed + hash chain + object lock (WORM) |
| PII / sensitive findings | Classified handling per engagement; redaction in shareable reports |

---

## 6.9 Responsible-capability policy

Some capabilities are inherently dual-use. Policy:

| Capability | Policy |
|---|---|
| Passive recon / OSINT | Available to T1+ within scope |
| Active probing | T2+, within ROE only |
| Exploitation | T2+ Red Team Lead, ROE technique allowlist only |
| Malware **analysis** | T2+, sandboxed, offline by default |
| Malware **generation** | **Restricted module.** Available only in P0 air-gapped deployments to T3 leads, under dual control, all output watermarked + engagement-bound, never deployable outside scope. Off by default; requires explicit organizational sign-off to enable. |
| Destructive actions | Dual control, always |
| Autonomous unscoped action | **Does not exist in the system** |

**Why restrict generation rather than ban it:** legitimate defensive work (understanding adversary
tooling, testing detections, building signatures) requires it. Banning it pushes the capability
underground where you have no visibility. Controlled, audited, dual-controlled access in an
air-gapped environment is the defensible middle path — and it's how serious red teams already
operate.

---

## 6.10 Data acquisition governance (surface / deep / dark web)

Self-teaching ([12](12-self-learning-flywheel.md)) ingests from all three web layers. Governance:

| Rule | Detail |
|---|---|
| **Collection matrix reviewed by counsel** | Per deployment region; refreshed annually and on regulation change |
| **Passive by default** | Dark-web monitoring only; no actor interaction, no purchases without dual control + legal sign-off |
| **Provenance mandatory** | Every ingested object: source, time, hash, legal basis, confidence. No provenance → no entry |
| **Malware hygiene** | Downloads detonate only in offline sandbox; ingest infrastructure never executes content |
| **PII minimization** | Extract as references/hashes; bulk personal data retained only where engagement requires it |
| **Anomaly monitoring** | Corpus-shift detection guards against deliberate poisoning |
| **Promotion gate** | Nothing learned enters production without held-out eval pass + human approval |

---

## 6.11 Compliance & third-party assurance

Target posture for enterprise/government sales:

- **SOC 2 Type II** — start audit in year 2
- **ISO 27001** — ISMS from the start (cheaper to build in than retrofit)
- **External penetration test** of ARGUS itself — annually, before major releases
- **Code signing + SBOM** for all shipped binaries
- **Bug bounty / coordinated disclosure** program
- **Independent audit of the policy gate** — prove L5 is unreachable
