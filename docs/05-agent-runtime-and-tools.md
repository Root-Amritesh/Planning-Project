# 05 · Agent Runtime & Tools

The runtime is what turns a model into an *operator*. This is where most "AI security" projects
fail — they have a good model and no engineering around it.

---

## 5.1 Runtime principles

1. **The model proposes; the runtime disposes.** Model output is a *suggestion*. The runtime
   validates, checks policy, and only then executes.
2. **Parallel by default.** Independent work fans out. Sequential = slow = bad product.
3. **Verify every result.** "Done" is proven by an assertion, not claimed.
4. **Bounded everything.** Replans, retries, tokens, wall-clock, cost — all capped.
5. **Observable.** Every decision is streamable and replayable.
6. **Degrade gracefully.** A failed tool → structured error → replan. Never a silent hang.

---

## 5.2 The execution loop

```python
def run(task_spec):
    plan = planner.decompose(task_spec)          # → task DAG
    trace = TraceRecorder(task_spec)

    while not plan.complete():
        node = plan.next_runnable()              # parallel-ready nodes
        scope_gate.validate(node, task_spec.scope_token)   # L1
        result = executor.run(node, parallel=True)         # L5 tool bus → L6 sandbox
        verified = verifier.check(node.assertion, result)

        if verified:
            plan.mark_done(node, result)
            trace.record(node, result, "PASS")
        else:
            plan.record_failure(node, result)
            if plan.can_replan(node):
                plan.replan(node, failure=result)          # bounded
            else:
                escalate_to_operator(node, trace)          # never fake success

    return deliverable.compile(plan, trace)        # L8
```

**Key:** `verifier.check` is the difference between an agent and a liar. Every node declares what
"success" means *before* it runs.

---

## 5.3 Planner design

| Aspect | Approach |
|---|---|
| Decomposition | Capability-specific templates + model-driven expansion for novel tasks |
| Parallelism | Independent nodes auto-identified and dispatched concurrently |
| Budgeting | Each node gets a time/token/cost budget from the parent |
| Replanning | On failure, planner sees the failure *and* the partial state, re-plans the remainder |
| Novel tasks | Falls back to general ReAct-style planning with tighter bounds |

**Template-first, not freeform.** C1–C6 have known good decompositions. Use them — it's faster,
cheaper, and more reliable than asking the model to invent a plan every time. Freeform planning
is only for genuinely novel requests.

---

## 5.4 Tool catalog (v1)

### Passive intelligence (no scope token beyond identity required, but still audited)

| Tool | Function |
|---|---|
| `entity_resolve` | Name → canonical organization/person |
| `dns_enum` | Records, subdomains, zone transfers (passive sources) |
| `ct_log_search` | Certificate transparency mining |
| `whois_rdap` | Registration data |
| `web_search` | Multi-engine search with result fusion |
| `news_search` | News + filings |
| `breach_lookup` | Credential exposure (hashed identifiers only) |
| `code_search` | Public code repos, commits, leaked configs |
| `social_lookup` | Username/account enumeration (platform ToS-aware) |
| `file_metadata` | EXIF, hashes, structure |
| `image_hash` | pHash/dHash for reuse detection |
| `reverse_image` | Multi-engine visual search |
| `tech_fingerprint` | Web/app stack detection |
| `shodan_class` | Internet-wide exposure data |

### Active (scope-gated, `ACTIVE_PROBE`)

| Tool | Function |
|---|---|
| `dns_resolve` | Direct resolution |
| `port_scan` | Rate-limited, ROE-constrained |
| `http_probe` | Header/tech enumeration |
| `tls_inspect` | Certificate/protocol analysis |
| `service_enum` | Version detection (non-intrusive) |

### Analysis & security (scope-gated)

| Tool | Function |
|---|---|
| `log_search` | SIEM/log pipeline queries |
| `edr_query` | Endpoint telemetry (via connector) |
| `memory_forensics` | Volatility-class analysis (in sandbox) |
| `disk_forensics` | Imaging + parsing (in sandbox) |
| `yara_scan` | Malware signature matching |
| `sigma_match` | Detection rule matching |
| `ioc_sweep` | IOC enumeration across estate |

### Execution (sandbox-only, never on host)

| Tool | Function |
|---|---|
| `run_shell` | Shell in micro-VM, egress allowlisted |
| `run_code` | Python/JS execution, isolated |
| `browse` | Headless browser with interception |
| `render_arch` | Architecture diagram generation |
| `render_report` | Report → MD/HTML/PDF/DOCX |

### Host agent RPCs (privileged, policy-re-checked at L7)

| RPC | Function |
|---|---|
| `capture_memory` | Full RAM dump |
| `capture_disk` | Forensic disk image |
| `quarantine_process` | Isolate a running process |
| `control_service` | Start/stop/disable service |
| `edit_autorun` | Modify persistence points (registry/run keys, cron, systemd) |
| `read_telemetry` | eBPF event stream query |

> Note: **no `arbitrary_root_command` exists.** By design.

---

## 5.5 Tool interface contract (MCP-compatible)

```jsonc
{
  "name": "port_scan",
  "description": "Rate-limited TCP connect scan against ROE-scoped targets",
  "input_schema": {
    "type": "object",
    "properties": {
      "targets": { "type": "array", "items": { "type": "string" } },
      "ports":   { "type": "string", "description": "e.g. '1-1024,8080'" },
      "timeout_ms": { "type": "integer", "maximum": 30000 }
    },
    "required": ["targets", "ports"]
  },
  "capability_class": "ACTIVE_PROBE",
  "requires_scope": true,
  "sandbox_required": false,
  "rate_limit": { "req_per_min": 30, "burst": 10 },
  "max_runtime_ms": 120000
}
```

**Every tool declares its own capability class.** The bus and L1 both use it. A tool that lies
about its class is caught at code review + at runtime via behavior monitoring.

---

## 5.6 Memory implementation

| Store | Tech | Notes |
|---|---|---|
| Case state | PostgreSQL | Structured, transactional, per-engagement schema isolation |
| Evidence | S3-compatible object store, content-addressed | SHA-256 keys, immutable (object lock) |
| Semantic | pgvector or Qdrant | Entity index, lessons learned |
| Graph | Neo4j or pgRouting | Relationship/social-graph queries |
| Audit | Append-only Postgres table + hash chain | Queryable, exportable, tamper-evident |

**Isolation rule:** engagements are separate schemas/namespaces. Cross-engagement queries
require explicit authorization and are themselves audited.

---

## 5.7 Sandboxing details

| Concern | Implementation |
|---|---|
| Strong isolation | Firecracker micro-VM (default) |
| Light-weight fallback | gVisor (runsc) for non-hostile workloads |
| Egress control | Squid/Envoy allowlist proxy, DNS filtered, per-engagement rules |
| Network capture | tcpdump/eBPF at micro-VM boundary → evidence store |
| Syscall trace | eBPF inside guest → evidence store |
| Resource limits | cgroups v2 + wall-clock watchdog |
| Secret injection | Ephemeral, task-scoped, memory-only where possible |
| Cleanup | Micro-VM destroyed on completion; no reuse ever |

### Malware handling protocol (C5)

1. Malware samples are **never** executed on the host. Ever.
2. Analysis happens in an **offline** micro-VM (no egress) unless network behavior analysis is
   explicitly required and ROE-gated.
3. Samples are content-addressed, encrypted at rest, access-logged.
4. Any detonation is recorded in full for the incident report.

---

## 5.8 Performance engineering

| Technique | Effect |
|---|---|
| Parallel tool fan-out | 5–10× latency reduction on recon-class tasks |
| Fast-path intent model | Sub-second start |
| Speculative decoding | 1.5–2× decode throughput |
| Quantization (FP8/AWQ) for fast slot | 2–4× cheaper, minimal quality loss |
| Result caching (content-addressed) | Repeat queries ~free |
| Streaming results | Perceived latency ≈ first result, not last |
| Prefetched common follow-ups | Speculative parallel execution of likely next steps |

**Target:** first visible result <5s; full recon dossier <10 min.
