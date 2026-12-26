# Contracts

Machine-checked shapes that every layer must agree on before code is written.

| Schema | Used by | Design |
|---|---|---|
| `scope-token` | L1, L5, egress proxy, L7 | [06 §6.4](../docs/06-security-governance-and-access.md) |
| `task-spec` | L0 to L2 | [03 L0](../docs/03-system-architecture.md) |
| `tool` | Policy-gate tool registry | [05](../docs/05-agent-runtime-and-tools.md) |
| `audit-event` | Audit log | [06 §6.5](../docs/06-security-governance-and-access.md) |

```bash
pip install -r contracts/requirements.txt
python contracts/check.py
```

Schemas check shape only. Signature, expiry, revocation and subject checks belong to the policy gate.
