# 03 · System Architecture

This is the full design. Twelve layers, cross-cutting concerns, and the concrete technology choices
behind each.

---

## 3.1 Layer stack

```
L11 Knowledge Acquisition & Self-Learning (surface/deep/dark → practice → gated promotion)
L10 Simulation Plane (what-if · range · digital twin · 3D immersive)
L9  Vision Layer (first-class sense: image, document, screen, video, facility)
L8  Reporting, Evidence & Audit
L7  Host Agent (boot-time, privileged, policy-brokered)
L6  Execution Plane (disposable isolation)
L5  Tool Bus (typed, rate-limited, policy-checked)
L4  Memory & Knowledge (case files, evidence store)
L3  Model Layer (router + specialized models)
L2  Orchestration Core (plan → execute → verify → replan)
L1  Identity, Authority & Policy Gate  ← THE CONSTITUTION
L0  Operator Interface
```

**Data flow between the new layers:**

```
L11 ingests (surface/deep/dark) ──► distills ──► knowledge ──► L4
L11 generates practice ──► L10 simulation ──► scored runs ──► training data ──► L3 (staged)
L10 provides what-if prediction to L2 before consequential actions
L10 provides 3D scenes to L8 (report rendering)
L9 provides vision to every capability; L9's screen operation drives L6 tools
```

---

## L0 · Operator Interface

**Job:** turn plain language into a typed, validated task contract.

- **Interfaces:** CLI (`Xin "recon acme corp"`), Web console, API, voice.
- **Intent parser:** converts the utterance into a `TaskSpec`:

```json
{
  "capability": "C1.RECON",
  "target": { "entity": "Acme Corp" },
  "scope_token": "roe_9f3a…",
  "depth": "standard",
  "latency_budget_s": 600,
  "autonomy_level": 4,
  "output": { "format": ["md", "pdf"], "classification": "client-confidential" }
}
```

- **Clarification protocol:** if a required field is ambiguous, Xin asks **one** short question
  — never a chain of interrogations. Missing optional fields get sensible defaults.
- **Fast path:** the intent parser is a small, fast model (<800ms) so the operator never waits
  before work begins.

---

## L1 · Identity, Authority & Policy Gate (The Constitution)

**This is the most important layer in the system.** Everything flows through it.

### Components

| Component | Responsibility |
|---|---|
| **Identity provider** | Verifiable operator identity (SSO + hardware key / mTLS). No anonymous mode exists. |
| **RBAC engine** | Role → permitted capabilities. Roles are defined in [06 §6.2](06-security-governance-and-access.md). |
| **Scope Token service** | A separate issuer that mints signed, time-boxed **Rules of Engagement** tokens from a human-signed engagement record. The orchestrator cannot mint them. |
| **Capability classifier** | Rule-based lookup in a gate-owned tool registry, never a model. Classifies each proposed action: `PASSIVE_RECON`, `ACTIVE_PROBE`, `WRITE_MODIFY`, `DESTRUCTIVE`, `PRIVILEGE_ESCALATE`, `DATA_EXFIL`. |
| **Decision engine** | Maps (role, capability class, scope token) → `ALLOW` / `DENY` / `REQUIRE_APPROVAL`. |
| **Audit emit** | Every decision — allowed or denied — written to the hash-chained log. |

### Decision matrix (default)

| Capability class | No token | Valid token | Outside token |
|---|---|---|---|
| `PASSIVE_RECON` | DENY | ALLOW (A4) | DENY |
| `ACTIVE_PROBE` | DENY | ALLOW (A4) | DENY |
| `WRITE_MODIFY` | DENY | ALLOW (A3, human approves) | DENY |
| `DESTRUCTIVE` | DENY | **REQUIRE_APPROVAL (A2)** | DENY |
| `PRIVILEGE_ESCALATE` | DENY | **REQUIRE_APPROVAL (A2)** | DENY |
| `DATA_EXFIL` | DENY | DENY (proof-of-concept only) | DENY |

### Scope token format

Signed (Ed25519), bound to one operator, short-lived, revocable. The full field list and issuing
rules live in one place: [06 §6.4](06-security-governance-and-access.md#64-scope-token-rules-of-engagement-lifecycle).

**Key property:** the Tool Bus (L5), egress proxy (L6) and Host Agent (L7) *independently* verify
the token. A compromised orchestrator cannot act outside scope.

### A5 is unreachable
There is no configuration, feature flag, or code path that disables L1. The gate is compiled
into the execution path, not layered on top.

---

## L2 · Orchestration Core

**Job:** decompose → plan → execute → verify → replan, fast.

```
            ┌──────────────────────────────────────────┐
            │              ORCHESTRATOR                 │
            │                                          │
  TaskSpec ─► Intent → Planner (task DAG)              │
            │              │                           │
            │              ▼                           │
            │        Executor (streaming, parallel)    │
            │              │                           │
            │              ▼                           │
            │        Verifier (did it work?)           │
            │         │          │                     │
            │       PASS        FAIL                   │
            │         │          │                     │
            │         ▼          └──► Replan (bounded) │
            │      Deliverable                          │
            └──────────────────────────────────────────┘
```

### Design decisions

1. **Task DAG, not a chain.** Recon sub-tasks fan out in parallel (C1.2–C1.7 run concurrently).
   This is the single biggest latency lever — parallel fan-out is why a 10-minute dossier is
   possible where a sequential agent would take an hour.
2. **Explicit verification step.** Every task node produces an assertion the Verifier checks.
   "Done" is proven, not assumed. Failed verification triggers replan, not silent success.
3. **Bounded replan.** Max 3 replans per node, max 2 retries per tool call. Prevents infinite
   loops and runaway cost. On exhaustion → escalate to operator with a clear status.
4. **Streaming everything.** The operator sees progress live; partial results stream to the
   console as they arrive.
5. **Deterministic replay.** Every run records its full decision trace so any run can be
   replayed for audit or debugging from **recorded** model and tool responses (live web and model
   calls are never re-issued during replay).
6. **Hard ceilings per task.** Total nodes, tokens and wall-clock are capped, so replans cannot
   grow the DAG without limit.
7. **Safe resume.** Node state is persisted; destructive steps carry idempotency keys and are never
   re-run automatically after a crash.

### Latency budget discipline

| Phase | Budget |
|---|---|
| Intent parse | <800 ms |
| Plan generation | <2 s |
| First result streamed | <5 s |
| Capability total | per §02 |

---

## L3 · Model Layer (Router + Specialized Models)

**Job:** the right model for the right subtask. Never one model for everything.

### Router

```
TaskSpec ──► ROUTER ──┬─► Fast model      (intent, extraction, classification, routing)
                      ├─► Deep model      (planning, reasoning, threat modeling, self-attack)
                      ├─► Code model      (exploit analysis, script gen, IaC, YARA/Sigma)
                      ├─► Vision model    (image OSINT, diagram understanding, screen/UI
                      │                    operation, video analysis, 3D scene gen)
                      └─► Long-context    (whole-log correlation, large codebase review)
```

Routing criteria: task class, required context length, latency budget, cost ceiling, sensitivity
(data never leaves the local boundary if classification demands it), **modality** (any
image/video/screenshot input routes to the vision slot automatically).

### Model inventory (v1 plan)

| Slot | v1 choice (open weights) | Fine-tune target |
|---|---|---|
| Fast | 3–9B instruct (size follows the hardware, see [§15.6](15-infrastructure-zero-budget.md)) | Domain SFT for extraction/classification |
| Deep | 32–70B or MoE-class | Cyber reasoning SFT + RL |
| Code | Code-specialized 14–34B | Exploit/IaC/YARA SFT |
| Vision | Multimodal 7–30B | Image-OSINT SFT |

These are the **target** sizes. The founding-phase $0 choice for each slot is in
[§15.6](15-infrastructure-zero-budget.md).

Full training strategy → [04 · Model Strategy](04-model-strategy.md)

### Why a router, not one model

- **Cost:** 70% of tokens are consumed by cheap classification work. Routing keeps it on the
  7B model.
- **Latency:** intent parsing on a 70B model would blow the budget alone.
- **Quality:** deep reasoning gets the model that's actually good at it.
- **Sensitivity:** sensitive data stays on local weights while routine work may use other slots.

---

## L4 · Memory & Knowledge

| Store | Type | Purpose | Retention |
|---|---|---|---|
| **Case files** | Structured | Per-task working state, intermediate results | Engagement + 90d |
| **Evidence store** | Content-addressed (SHA-256) | Every artifact, hash-chained, tamper-evident | Per policy, immutable |
| **Semantic memory** | Vector + graph | Lessons learned, patterns, entity index | Permanent, deduped |
| **Episodic memory** | Log | "What worked last time on a target like this" | Permanent |
| **Tool knowledge** | Docs | Tool capabilities, limits, failure modes | Versioned |

### Key properties

- **Evidence is immutable.** Write-once. Any mutation invalidates the hash chain and raises an
  alert.
- **Memory is scoped.** Case data from Engagement A is never visible to Engagement B without
  explicit cross-engagement authorization. Prevents data bleed between clients.
- **Feedback loop.** After each task, outcomes write back to semantic/episodic memory — this is
  how Xin gets faster and better over time (the data flywheel).

---

## L5 · Tool Bus

**Job:** one typed, policy-checked, rate-limited channel to every external capability.

```
Orchestrator
     │
     ▼
┌─────────────────────────────────────────────┐
│  TOOL BUS                                   │
│  schema validation → policy check (L1)      │
│  → auth → rate limit → timeout → result     │
│  → audit log → evidence hash                │
└─────────────────────────────────────────────┘
     │
     ├── passive intelligence connectors (search, CT logs, breach DBs, filings)
     ├── active network tools (DNS, HTTP, port scanning)  ← scope-gated
     ├── analysis tools (EXIF, hashing, face, reverse image)
     ├── security tools (SIEM/EDR connectors, forensic suites)
     ├── code/repo tools (clone, parse, SAST)
     └── execution tools (shell, browser, code run)  ← sandbox-only
```

### Rules

1. **Every tool is typed.** JSON-schema inputs/outputs. No free-form shell as a first-class tool
   — shell exists only inside the sandbox with an egress allowlist.
2. **Policy is re-checked here**, not just in L1. Defense in depth.
3. **Rate limits per tool per engagement** — prevents accidental DoS of third parties (which is
   both an ethics and a legal issue).
4. **Fail loud.** A failed tool call returns a structured error the planner can act on, never a
   silent empty result.
5. **Sandbox-required tools** are marked; the bus refuses to run them outside L6.

Integration catalog → [05 · Agent Runtime & Tools](05-agent-runtime-and-tools.md)

---

## L6 · Execution Plane (Disposable Isolation)

**Job:** run anything untrusted in a container that dies after the task.

| Property | Choice |
|---|---|
| Isolation | **Firecracker micro-VMs** (strongest isolation, ~125ms boot) or **gVisor** where VM overhead is unacceptable |
| Lifecycle | One micro-VM per task node. Destroyed on completion. Never reused. |
| Egress | Allowlist proxy — only ROE-permitted targets resolve. Everything else blocked + logged. |
| Ingress | None by default |
| Capture | Full syscall + network + file-trace for evidence |
| Secrets | Injected per-task, short-lived, never written to disk |
| Resource caps | CPU / memory / disk / wall-clock limits enforced |

### Why micro-VMs, not containers

Containers share the host kernel. Xin runs hostile-adjacent code (analyzing malware, testing
exploits). A kernel escape from a container reaches the host. Firecracker gives hardware-level
isolation at near-container cost. This is non-negotiable for the malware-handling use cases in C5.

---

## L7 · Host Agent (boots with the system, privileged)

**Job:** provide kernel-level *visibility* and *brokered* privilege for IR and deep inspection.

```
┌──────────────────────────────────────────────────────────┐
│  BOOT                                                    │
│  Secure Boot → measured boot → signed service start      │
├──────────────────────────────────────────────────────────┤
│  Xin HOST AGENT                                        │
│                                                          │
│  ┌────────────────────┐   ┌───────────────────────────┐  │
│  │ TELEMETRY (eBPF)   │   │ ROOT BROKER (minimal)     │  │
│  │  · syscalls        │   │  fixed RPC surface:       │  │
│  │  · network flows   │   │  · memory capture         │  │
│  │  · file ops        │   │  · disk imaging           │  │
│  │  · process lineage │   │  · process quarantine     │  │
│  │  · privilege use   │   │  · service start/stop     │  │
│  └────────────────────┘   │  · autorun disable/restore│  │
│                           └─────────────┬─────────────┘  │
│  ┌──────────────────────────────────────▼─────────────┐  │
│  │ POLICY ENFORCER — re-verifies scope token on EVERY │  │
│  │ privileged call. Deny by default.                  │  │
│  └────────────────────────────────────────────────────┘  │
├──────────────────────────────────────────────────────────┤
│  AUDIT — every privileged call logged + hash-chained      │
└──────────────────────────────────────────────────────────┘
```

### Design principles

1. **eBPF over kernel modules.** Kernel modules are a stability and supply-chain liability.
   eBPF gives kernel-level telemetry with a verifier-guarded, memory-safe sandbox. Out-of-tree
   modules only where eBPF cannot reach (e.g., some bootkit/MBR work) — and those are minimal,
   signed, and hardware-gated.
2. **Root broker, not root shell.** The agent exposes a *fixed* set of privileged operations.
   There is no "run arbitrary command as root" RPC, and no RPC that **creates or rewrites** a
   service, unit, cron job or autorun entry. The broker acts only on items it has already
   enumerated, by ID, and every change is reversible. This is the difference between a defensible
   product and a catastrophe.
3. **Policy enforcement at the lowest layer.** L7 re-verifies the scope token. A compromised
   orchestrator still cannot use the host agent outside scope.
4. **Kill switch.** Remote or local, revokes all active engagements and drops the agent to
   read-only telemetry mode.
5. **Self-protection.** The agent's integrity is continuously measured (attestation). Tampering
   → alert + auto-quarantine of the agent itself.

### Platform matrix

| Platform | Telemetry | Broker | Notes |
|---|---|---|---|
| Linux | eBPF (CO-RE, BTF) | systemd + caps | Primary target |
| Windows | ETW + minifilter + eBPF-for-Windows | Windows service, restricted token | Secondary |
| macOS | EndpointSecurity framework | System extension | Phase 3 |

---

## L8 · Reporting, Evidence & Audit

| Component | Function |
|---|---|
| **Report compiler** | Turns case file into the deliverable format requested |
| **Citation verifier** | Post-generation check: every factual claim must resolve to a stored source. Unresolvable → flagged in output, not silently dropped |
| **Evidence chain** | Hash-chained (SHA-256 → previous hash), append-only, exportable for legal |
| **Audit log** | Who, what, when, scope token, decision, result — every event, both allow and deny |
| **Format renderers** | Markdown, HTML, PDF, DOCX, STIX 2.1 for IOC sharing |

---

## L9 · Vision Layer (first-class sense)

**Job:** see and interpret the visual world for every capability.

- **Model slot:** the vision slot in the L3 router handles multimodal comprehension; specialized
  detection heads (UI elements, objects, faces) run alongside as tools on the L5 bus.
- **Feeds:** image OSINT → C2; document/diagram reading → C4/C3; screen/UI operation → C5 (IR
  inside GUI consoles, VDI sessions); video → C5/C6 timelines; facility imagery → C6 + L10.
- **Evidence:** every image processed is content-addressed and hashed; visual findings cite the
  source image (pixel-level provenance).
- **Privacy:** biometric features jurisdiction-gated; images handled per engagement data policy;
  in P0 air-gapped deployments all vision inference is local — no image leaves the boundary.

Full spec → [14 · Computer Vision](14-computer-vision.md)

---

## L10 · Simulation Plane

**Job:** model the future before touching it; build worlds to practice in; render them in 3D.

| Mode | Role |
|---|---|
| **S1 What-if** | Runs *before* L1 commits a consequential action; high-risk predictions auto-escalate to A2 human approval |
| **S2 Cyber range** | Reproducible scenario-as-code worlds with ground truth — the RL environment for L3 training |
| **S3 Digital twin** | Client environment replica for rehearsing IR/red-team ops before touching production |
| **S4 3D immersive** | Renders S2/S3 scenes: network zones, attack paths, blast radius, data flows, time-scrubbed incident replay, facility walkthroughs |

**Key rule:** the 3D scene is generated from the *same data* as the report and the range — one
source of truth, so visuals can never disagree with evidence.

Full spec → [13 · Simulation & 3D Engine](13-simulation-engine.md)

---

## L11 · Knowledge Acquisition & Self-Learning

**Job:** teach itself — continuously, safely, and under gates.

```
surface/deep/dark web ──► ingestion hygiene ──► distillation ──► L4 knowledge
self-generated practice ──► L10 simulation ──► scored runs ──► staged training of L3
weakness signals from evals ──► targeted drill generation ──► re-eval
                                              │
                                    HUMAN-GATED PROMOTION
                                 (weights never update in production)
```

- **Acquisition:** passive collection from all three web layers, provenance-tagged, malware
  sandboxed on ingest, PII-minimized, legal basis recorded.
- **Self-generation:** Xin manufactures its own scenarios, trajectories, adversarial variants,
  and self-play matchups — the teaching material is made by itself.
- **Practice:** weakness-driven drilling — it finds its own gaps and trains them.
- **The safety line:** learning is autonomous; **deployment of learned behavior is not.**
  Every promotion passes held-out evals + safety suites + human sign-off.

Full spec → [12 · Self-Teaching Engine](12-self-learning-flywheel.md)

---

## 3.2 Cross-cutting: Self-Evaluation Loop

Runs continuously against every layer:

- **Adversarial evals** against the models (prompt injection, tool abuse, scope escape)
- **Architecture self-attack** on any architecture Xin produces (C3.5)
- **Range regression** — a live cyber range where Xin is re-tested on known scenarios
- **Release gate** — no version ships unless it passes the full suite

Detail → [07 · Self-Evaluation & Red Team](07-self-evaluation-and-red-team.md)

---

## 3.3 Cross-cutting: Security of Xin itself

Xin is a high-value target. Threat model it accordingly.

| Threat | Mitigation |
|---|---|
| Operator account compromise | Hardware-key MFA, scope tokens short-lived, anomaly detection on behavior |
| Prompt injection via retrieved data | Retrieved content is marked untrusted and cannot change scope; connector queries are filtered for case data; L1 re-validates every action |
| Malicious tool/plugin | Signed tools only, sandbox execution, capability manifests |
| Model exfiltration | Weights encrypted at rest, P0/P1 deployments are self-hosted |
| Insider abuse | Full hash-chained audit, dual-control for destructive ops, anomaly alerts |
| Supply chain | Signed binaries, SBOM, reproducible builds, dependency pinning |
| Scope escape | Independent verification of every scope token at L1, L5, the L6 egress proxy and L7 |

---

## 3.4 Technology choices (v1 summary)

| Concern | Choice | Why |
|---|---|---|
| Orchestration | Rust or Go core, Python for ML glue | Performance where it matters, ecosystem where it exists |
| Isolation | Firecracker + gVisor fallback | Strongest practical isolation |
| Telemetry | eBPF (libbpf/CO-RE) | Kernel visibility without kernel modules |
| Tool protocol | MCP-compatible typed interface | Ecosystem leverage, standardization |
| Memory | Postgres (+ pgvector) + content-addressed object store + graph | Battle-tested, no exotic infra |
| Evidence | Content-addressed object store, hash chain | Tamper-evidence, legal defensibility |
| Model serving | vLLM / TensorRT-LLM, self-hosted | Control over data residency |
| Deployment | OCI containers + Terraform, P0 air-gap variant | Portability + repeatable |

---

## 3.5 Data flow — one example end-to-end

**`Xin "recon acme corp"`**

```
t+0.0s   L0 parses → TaskSpec{C1.RECON, "Acme Corp"}
t+0.1s   L1 validates identity; issuer mints a passive token from Acme's signed engagement record
         (no record → DENY)
t+0.3s   L2 planner builds DAG: [entity-resolution] → [6 parallel fan-out nodes] → [compile]
t+0.5s   L3 router: entity-resolution → fast model
t+1.2s   entity resolved → DAG fan-out opens
t+1.3s   L5 tool bus dispatches 6 parallel queries, each policy-checked
t+2.0s   first passive result streams to operator console
t+…      parallel collection continues (DNS, CT, certs, fingerprint, people, exposure)
t+~4m    all nodes verified PASS
t+~5m    L4 dedupes + confidence-scores, L3 deep model synthesizes narrative
t+~7m    L8 citation verifier runs → 0 unresolvable claims
t+~8m    dossier rendered (MD + PDF), evidence hashed, audit closed
t+~8m    RESULT: complete cited recon dossier
```

**Bounded, parallel, verified, evidenced.** That's the whole design philosophy.
