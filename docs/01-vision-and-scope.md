# 01 · Vision & Scope

## 1.1 The thesis

Security work is bottlenecked by **people**, not tools. The tools exist — the scanners, the OSINT
platforms, the SIEMs, the forensic suites. What doesn't exist is a system that can take a
one-line instruction like a human operator would, decompose it, run the right tools in the right
order, fuse the results, and hand back a finished deliverable.

Current "AI for security" products are chatbots. They answer questions. They do not **do the job**.

Xin closes that gap.

> **One sentence:** Xin is an autonomous cyber operator that accepts a plain-language outcome
> and returns a completed, evidenced, reviewable work product.

## 1.2 What "autonomous" actually means here

Autonomy is a spectrum. Xin operates at **Level 3–4** of the autonomy ladder below for routine
work, and drops to Level 1–2 for high-consequence actions.

| Level | Name | Behavior |
|---|---|---|
| A0 | Manual | Operator drives every step |
| A1 | Assisted | AI suggests, human executes |
| A2 | Supervised | AI plans + executes, human approves key steps |
| A3 | Delegated | AI executes full task, human reviews output **(default for recon/OSINT/reporting)** |
| A4 | Autonomous | AI executes and self-corrects with no human in loop **(only within pre-authorized scope)** |
| A5 | Unbounded | Full self-directed action — **never enabled** |

Autonomy levels are written **A0–A5** so they never collide with architecture layers L0–L11.

**A5 is permanently disabled at the architecture level**, not by policy. The policy gate (L1 in
the architecture) has no code path that permits unscoped action.

## 1.3 Definition of "world class"

We do not use this as marketing. It is measured:

1. **Benchmark superiority** — top result on public cyber agent evals (Cybench, NYU CTF Bench,
   InterCode-SEC, and successors) *and* on a private internal range that is harder than public
   sets.
2. **Task completion rate** — ≥85% end-to-end completion on the internal "standard job" suite
   (recon dossiers, OSINT packages, architecture reviews, incident reports) with zero human
   mid-task intervention.
3. **Latency** — recon dossier in <10 min, OSINT package in <5 min, architecture draft in
   <15 min, self-attack report in <30 min.
4. **Hallucination rate** — <2% unverifiable factual claims in final deliverables (every claim
   is source-bound; unsourced claims are structurally flagged).
5. **Self-consistency** — passes its own adversarial eval suite at ≥95% before any release.
6. **Self-improvement** — measurable held-out eval gains per learning cycle, with 100% of
   promoted behavior human-approved and provenance-verified.
7. **Vision coverage** — vision-assisted output in ≥50% of deliverables by month 18.

Full eval design → [07 · Self-Evaluation & Red Team](07-self-evaluation-and-red-team.md)

## 1.4 In scope

- External and internal reconnaissance
- Multi-source OSINT and identity intelligence
- Image/visual intelligence and metadata forensics
- Reference architecture authoring with adversarial self-review
- Threat intelligence and company intelligence reporting
- Incident response on Xin-hosted systems (containment → eradication → recovery → report)
- Authorized red-team operations under signed ROE
- Continuous self-hardening
- **Autonomous self-teaching** — ingestion from surface/deep/dark web, self-generated practice,
  weakness-driven drilling, human-gated promotion of learned behavior
- **Simulation** — what-if prediction, cyber ranges, client digital twins, 3D immersive worlds
- **Computer vision** — image OSINT, document/diagram comprehension, screen/UI operation, video
  analysis, physical facility assessment

## 1.5 Out of scope (v1)

- General-purpose chat / non-security assistance
- Autonomous action without a scope token
- Operations against targets outside an active engagement
- Any capability exposed to unauthenticated or unvetted users
- Cloud-hosted multi-tenant SaaS (v1 is **single-tenant, self-hosted** — see §1.7)

## 1.6 Deployment postures

| Posture | Description | Use |
|---|---|---|
| **P0 · Air-gapped** | Full offline, local model weights, no egress | Classified / high-sensitivity clients |
| **P1 · Private cloud** | Dedicated VPC, egress through allowlist proxy | Enterprise red team |
| **P2 · On-prem appliance** | Xin host agent + local inference node | IR / DFIR teams |
| **P3 · Vendor-secured SaaS** | Multi-tenant (post-v1, requires mature governance) | Future |

v1 targets **P0–P2**. This is deliberate: the customers who need Xin most handle the most
sensitive data, and self-hosting is a sales requirement, not just a safety one.

## 1.7 The host agent question (kernel-level presence)

The requirement "boots with the system, has kernel-level access" is real and necessary for IR and
deep inspection. The design decision is **how that privilege is shaped**:

- ✅ A **signed boot-time service** (systemd / Windows service) with measured boot + Secure Boot.
- ✅ **eBPF-based sensors** for syscall, network, and file telemetry — kernel *visibility*
  without an out-of-tree kernel module where possible.
- ✅ A **minimal root broker**: a small, audited, capability-limited daemon that exposes a fixed
  set of privileged operations (process injection for quarantine, memory capture, disk imaging,
  service control) through a policy-checked RPC.
- ❌ **Not** a general-purpose root shell handed to the model.

> **Rationale:** "Full root" is a liability, not a feature. A compromised or confused Xin with
> ambient root is a company-ending breach. A brokered, allowlisted, fully-audited privilege layer
> gives you the same *operational* capability with a fraction of the risk — and it makes the
> audit story defensible to any client's security team.

## 1.8 Success criteria

Every target is kept. They are staged by what the $0 founding phase can reach
([08](08-roadmap-timeline.md), [15](15-infrastructure-zero-budget.md)).

### 12 months (founding, $0)

- [ ] One-command recon dossier for a named company, <10 min, cited
- [ ] One-command OSINT package (person or image), <5 min, cited
- [ ] Architecture authoring with automated self-attack and patch cycle
- [ ] Full audit trail: 100% of actions attributable to operator + scope token
- [ ] Zero A5-capable code paths (verified by internal red team)
- [ ] Self-teaching loop v1 live: ingestion → distill → auto-generated practice → gated eval
- [ ] Cyber range running with ≥100 scenarios and automated scoring
- [ ] Computer vision in production for image OSINT + document/diagram comprehension
- [ ] Linux host-agent prototype on our own lab machine
- [ ] 2–3 design partners using it under written authorization

### After first revenue

- [ ] Host agent ships on Linux + Windows, boots with system, passes third-party audit
- [ ] ≥3 paying/operational deployments in the target segment
