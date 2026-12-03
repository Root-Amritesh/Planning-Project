# 13 · Simulation & Predictive Engine

> *"It creates simulations to test possibilities — including real-life 3D simulations."*

ARGUS doesn't just act on the world; it **rehearses**. Before executing, it can model the
outcome. To practice, it builds entire simulated worlds. To explain, it renders them in 3D.

---

## 13.1 Why simulation is central

| Purpose | Value |
|---|---|
| **Safety** | Test dangerous actions in simulation before touching reality |
| **Speed** | Practice thousands of scenarios per hour, not per week |
| **Ground truth** | In simulation, you *know* the answer — enabling objective scoring and RL |
| **Prediction** | "If I do X, what happens?" — before committing |
| **Training data** | Every simulation run is a labeled example |
| **Communication** | 3D visualization lets non-experts *see* an attack path or architecture |

Simulation is what makes self-teaching ([12](12-self-learning-flywheel.md)) measurable, and what
makes the RL stage of [model training](04-model-strategy.md) possible at all.

---

## 13.2 The four simulation modes

```
┌────────────────────────────────────────────────────────────────┐
│  S1 · WHAT-IF PREDICTION     (seconds — before acting)        │
│  S2 · CYBER RANGE            (minutes-hours — practice/RL)     │
│  S3 · DIGITAL TWIN           (hours-days — client rehearsal)   │
│  S4 · 3D IMMERSIVE SIM       (interactive — visualize/explain) │
└────────────────────────────────────────────────────────────────┘
```

---

### S1 · What-If Prediction (pre-execution simulation)

**Job:** estimate the outcome of an action *before* performing it.

| Example | Prediction produced |
|---|---|
| "Scan these 200 hosts" | Estimated time, rate-limit risk, likely alerting, false-positive exposure |
| "Exploit service X" | Success probability, crash risk, detection probability, blast radius |
| "Isolate this host now" | Downstream service impact, user disruption, likely ripple effects |
| "Ship this architecture fix" | Which findings it closes, which new risks it introduces |

**Mechanics:**
- Lightweight model-based rollouts (100s of candidate futures, scored)
- Historical analog lookup from episodic memory ("we did something similar; here's what happened")
- Rule-based constraint checking (blast radius, rate limits, SLA impact)
- Returns: `predicted_outcome + confidence + risks + recommended_ordering`

**Property:** S1 runs *before* the policy gate commits the action. It's a decision aid, not a
blocker — but high-risk predictions auto-escalate to human approval.

---

### S2 · Cyber Range (autonomous practice environment)

**Job:** reproducible simulated networks where ARGUS practices and is scored.

| Property | Design |
|---|---|
| Scenario-as-code | Entire environments defined declaratively; spin up in seconds |
| Ground truth | Known hosts, vulns, identities, malware, objectives — **by construction** |
| Two-sided | Blue scenarios (IR, planted malware) + Red scenarios (authorized targets) |
| Generative | Scenarios synthesized from real-world patterns + self-generated variants ([12 §12.5](12-self-learning-flywheel.md)) |
| Scale | 1,000+ variants at maturity; thousands of runs/day |
| Held-out | Test set ARGUS never trains on — the only honest score |
| Full telemetry | Every syscall, packet, and action recorded → training signal + evidence |

**This is the RL environment.** Reward = objective ground truth. No human labeling needed.

Detail on range-as-a-training-environment → [04 · Model Strategy §4.2 Stage 3](04-model-strategy.md)

---

### S3 · Digital Twin (client environment rehearsal)

**Job:** build a faithful model of a *specific* client's environment, then rehearse.

```
CLIENT ENVIRONMENT                 DIGITAL TWIN
(real, must not be                 (ARGUS may freely
 disturbed during ops)              experiment inside)
        │                                  │
        ├── read-only discovery ──► build twin
        │                                  │
        │                    rehearse IR / red team / changes
        │                                  │
        │                    validate approach works
        │                                  │
        └──────────── validated plan ──────┘
                          │
                          ▼
                 execute on real environment
                 (only the rehearsed, verified plan)
```

**Why it matters:** IR and red-team work on production systems carries real risk of collateral
damage. A digital twin lets ARGUS rehearse the entire operation, discover what breaks, and
arrive with a validated plan — the same reason airlines train on simulators.

**Construction inputs:** IaC, CMDB, discovery scans (passive), cloud APIs, architecture docs,
operator knowledge.

**Fidelity levels:**

| Level | Content | Used for |
|---|---|---|
| L1 Logical | Services, ports, dependencies, IAM | Most IR/red team rehearsal |
| L2 Behavioral | Traffic models, user behavior, timing | Detection tuning, anomaly work |
| L3 Full | Complete VM/image replicas | Destructive operation validation |

---

### S4 · 3D Immersive Simulation

**Job:** render simulated worlds in real, explorable 3D — for analysis, rehearsal, and
communication.

#### What gets rendered

| Domain | 3D representation |
|---|---|
| **Network topology** | Buildings/floors as zones, racks as objects, hosts as nodes — walk through the network physically |
| **Attack paths** | Animated traversal through the 3D space — see the intrusion *move* |
| **Blast radius** | Volumetric visualization of what a compromise reaches |
| **Data flows** | Sensitive data rendered as flowing light through the topology |
| **Physical sites** | Facility layouts from blueprints/imagery — camera coverage, access control paths, tailgating routes |
| **Incident timelines** | 4th dimension — scrub through time, watch the attack unfold |
| **Architecture reviews** | Walk inside your own cloud architecture before it's built |

#### Capabilities

| Feature | Description |
|---|---|
| **Real-time rendering** | WebGL/Unreal-class engine, runs in browser or desktop client |
| **Interactive** | Click any node → live telemetry, findings, evidence |
| **Time scrubbing** | Drag a timeline slider; watch the incident replay in 3D |
| **Annotation** | Operators tag, comment, export views into reports |
| **VR optional** | Full immersive walkthrough for high-value briefings (Phase 4) |
| **Export** | Rendered frames/video embedded directly in incident reports and exec briefings |
| **Co-presence** | Multiple operators in the same 3D sim for joint rehearsal |

#### Why 3D is not decoration

1. **Comprehension speed.** A CISO understands a 3D attack-path walkthrough in 60 seconds
   that would take 20 minutes of diagram reading.
2. **Spatial reasoning.** Network segmentation, blast radius, and physical-digital attack paths
   are *spatial* problems. 2D diagrams flatten exactly the structure that matters.
3. **Rehearsal fidelity.** Walking a facility layout in 3D finds camera blind spots and access
   control gaps that a floor plan hides.
4. **Report impact.** An incident report with a 3D timeline is categorically more persuasive —
   and clearer — than one with bullet points.

#### Technical approach

| Layer | Choice |
|---|---|
| Engine | Web-first: Three.js / react-three-fiber (universal access) → Unreal/Unity-class for high-fidelity VR |
| Scene definition | Same scenario-as-code that drives S2 — **one source of truth** |
| Data binding | Live connection to telemetry/evidence store — the 3D view is a *window on reality*, not a mockup |
| Asset generation | Automated: topology → scene conversion; CV-derived facility models ([§14](14-computer-vision.md)) |
| Performance | LOD, instancing for large networks (10K+ nodes), progressive loading |

**Key design rule:** the 3D scene is *generated from the same data* as the report. It can never
disagree with the evidence because it's a rendering of it.

---

## 13.3 Simulation architecture

```
┌──────────────────────────────────────────────────────────────┐
│  SIMULATION ORCHESTRATOR                                      │
│  scenario selection → instantiation → execution → scoring     │
└───────┬──────────────────────────────┬───────────────────────┘
        │                              │
        ▼                              ▼
┌───────────────────┐        ┌─────────────────────────┐
│  ENVIRONMENT      │        │  PREDICTION ENGINE (S1)  │
│  FACTORY (S2/S3)  │        │  model rollouts +        │
│  scenario-as-code │        │  historical analogs +    │
│  → live sim world │        │  constraint solving      │
└─────────┬─────────┘        └─────────────────────────┘
          │
   ┌──────┴───────┐
   ▼              ▼
┌────────┐  ┌─────────────┐
│ SIM    │  │ SIMULATED   │
│ ACTORS │  │ TELEMETRY   │
│ (ARGUS,│  │ full capture│
│  hosts,│  │ → evidence  │
│  users,│  │   store     │
│  threats)  └──────┬──────┘
   └──────┬─────────┘
          ▼
┌──────────────────────────────────────────────┐
│  SCORING — ground truth comparison           │
│  → reward signal (RL)                        │
│  → training examples (SFT/DPO)               │
│  → eval scores (held-out)                    │
└──────────────────────────────────────────────┘
          │
          ▼
┌──────────────────────────────────────────────┐
│  3D RENDER LAYER (S4) — same scene data      │
│  browser / desktop / VR                      │
└──────────────────────────────────────────────┘
```

---

## 13.4 Simulation metrics

| Metric | Target |
|---|---|
| Scenario spin-up time | <30s (S2), <10 min for S3 twin build |
| Simulation runs / day | 1,000+ at maturity |
| Prediction accuracy (S1) | ≥75% directional correctness, calibrated confidence |
| Ground-truth coverage | 100% of scored scenarios |
| 3D scene generation | Automatic from scenario data, zero manual modeling |
| Render performance | 60fps at 10K nodes (web), graceful degradation |
| Twin fidelity validation | Drift checked weekly against live discovery |

---

## 13.5 Where this fits in the roadmap

| Phase | Simulation capability |
|---|---|
| Phase 0–1 | S2 range v1 (small, hand-built scenarios) + basic eval scoring |
| Phase 2 | S2 at scale (500+ scenarios) — **this powers RL training** |
| Phase 3 | S1 prediction engine + S3 digital twins + S4 2D/3D topology views |
| Phase 4 | Full S4 immersive/VR, large-scale twins, continuous self-play |

Dependencies: S2 gates Phase 2 model training. S4 needs the CV pipeline ([14](14-computer-vision.md))
for facility/scene reconstruction.
