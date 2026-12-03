# 14 · Computer Vision (First-Class Function)

> Computer vision is not a feature bolted onto ARGUS — it is one of its senses.

Vision is what lets ARGUS work with the *physical and visual* world: images, video, screens,
documents, facilities, diagrams, and imagery-derived intelligence.

---

## 14.1 Where vision plugs in

```
┌────────────────────────────────────────────────────────────┐
│                    COMPUTER VISION LAYER                    │
│                                                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │ IMAGE OSINT  │  │ DOCUMENT &  │  │ SCREEN / UI      │  │
│  │ (C2-B)       │  │ DIAGRAM      │  │ UNDERSTANDING    │  │
│  │              │  │ UNDERSTANDING│  │                  │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │ VIDEO &      │  │ PHYSICAL     │  │ REPORT / DIAGRAM │  │
│  │ SURVEILLANCE │  │ FACILITY     │  │ GENERATION       │  │
│  │ ANALYSIS     │  │ ASSESSMENT   │  │                  │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└────────────────────────────────────────────────────────────┘
        │                │                  │
        ▼                ▼                  ▼
   OSINT engine     IR / red team      architecture studio
   (C2)             (C5/C6)            (C3) + 3D sim (S4)
```

---

## 14.2 Capability modules

### V1 · Image OSINT (extends C2-B)

Already specified in [02 · Capability Map §C2-B](02-capability-map.md): EXIF recovery, perceptual
hashing, face detection/embedding, reverse image search, scene analysis, AI-generated content
detection, location corroboration.

**Jurisdiction note:** face matching and biometric correlation are opt-in, jurisdiction-gated,
and scope-token-bound. See [06 §6.9](06-security-governance-and-access.md).

### V2 · Document & Diagram Understanding

| Module | Function |
|---|---|
| V2.1 OCR | Multi-language, degraded scans, handwriting (where reliable) |
| V2.2 Document classification | Contract / invoice / ticket / manual / log / badge |
| V2.3 Key-value extraction | Names, dates, IDs, amounts, serials → structured records |
| V2.4 Diagram understanding | Read architecture diagrams, network diagrams, flowcharts → machine-readable graph |
| V2.5 Diagram → model | Reverse-engineer an IaC draft from a hand-drawn or Visio architecture |
| V2.6 Whiteboard capture | Photo of a whiteboard → structured design + discussion notes |
| V2.7 Barcode / QR | Decode → decode payload → classify risk (malicious QR, credential in code) |
| V2.8 Badge / credential visual analysis | Photo of a badge → security posture observations (for authorized physical assessments) |

### V3 · Screen & UI Understanding (GUI-native operation)

This is what lets ARGUS **operate systems the way a human does** — critical for IR on machines
where CLI access isn't available or for legacy/GUI-only tooling.

| Module | Function |
|---|---|
| V3.1 Screenshot comprehension | Read any screen → understand state, errors, warnings |
| V3.2 UI element detection | Locate buttons, dialogs, menus, fields |
| V3.3 Action planning | Decide the next click/keystroke to achieve a goal |
| V3.4 Error recognition | Recognize crash dialogs, BSODs, warning states during IR |
| V3.5 EDR/console navigation | Operate third-party security consoles visually |
| V3.6 VDI / remote session support | Work through remote desktop where agents can't install |

**Why this matters for IR:** half of real incident response happens inside GUI tools — EDR
consoles, event viewers, vendor portals. A vision-driven agent can complete those workflows
without requiring an API for every tool.

### V4 · Video & Surveillance Analysis (authorized engagements only)

| Module | Function |
|---|---|
| V4.1 Object/person detection & tracking | Across frames, multi-camera re-ID (where lawful) |
| V4.2 Event detection | Intrusion, tailgating, abandoned object, unusual hours |
| V4.3 Timeline correlation | Align video events with network/host telemetry → unified incident timeline |
| V4.4 Change detection | Before/after comparison of sites, systems, files |
| V4.5 Frame → evidence | Timestamped, hashed, chain-of-custody-ready stills for reports |

**Guardrails:** surveillance analysis requires an explicit engagement scope covering the camera
systems. Never used for general-purpose monitoring of individuals outside authorized scope.

### V5 · Physical Facility Assessment (red team / physical security)

| Module | Function |
|---|---|
| V5.1 Site imagery analysis | Satellite/street-level imagery → facility layout, access points, perimeter |
| V5.2 Camera placement mapping | Identify coverage and blind spots |
| V5.3 Access control path analysis | Visual routes, tailgating opportunities (authorized engagements) |
| V5.4 Signage & label reading | Equipment labeling, warning signs → asset identification |
| V5.5 3D scene reconstruction | Imagery → 3D model feeding the simulation S4 layer ([13](13-simulation-engine.md)) |

### V6 · Report & Visualization Generation

| Module | Function |
|---|---|
| V6.1 Chart/graph generation | Findings, timelines, exposure trends → rendered visuals |
| V6.2 Architecture diagram rendering | C3 output → polished diagrams (SVG + 3D) |
| V6.3 Attack path visualization | ATT&CK-mapped path → animated walkthrough |
| V6.4 Evidence collage | Key screenshots/frames composed into report exhibits |
| V6.5 Chart QA | Vision model *verifies* generated charts match their underlying data (catches misleading visuals) |

### V7 · Vision for Self-Improvement

| Module | Function |
|---|---|
| V7.1 Report visual QA | Check reports: broken diagrams, unreadable evidence, layout failures |
| V7.2 UI testing of ARGUS itself | Vision agent exercises ARGUS's own console — catching UX regressions |
| V7.3 Simulation scene validation | Verify generated 3D scenes match scenario definitions |

---

## 14.3 Technical approach

| Aspect | Design |
|---|---|
| Base vision model | Multimodal open-weights model (7–30B class) — the *vision slot* in the model router ([03 §L3](03-system-architecture.md)) |
| Specialized heads | Detectors/segmenters for UI elements, objects, faces — served alongside the LLM |
| Tool interface | Vision calls go through the tool bus like any other tool — typed, policy-checked, audited |
| Where it runs | Cloud-side inference in P1/P2; fully local in P0 air-gapped (no image ever leaves) |
| Evidence handling | Every image processed is content-addressed and hashed; derived findings cite the source image |
| Latency | Image OSINT within the C2 budget (<5 min total); single-image comprehension <3s |
| Privacy | Face/biometric features jurisdiction-gated; images of individuals handled per engagement data policy |

### Pipeline

```
IMAGE INPUT
  → classify (what kind of image is this?)
  → route to appropriate heads (EXIF / hash / face / scene / OCR / UI)
  → extract findings (each tied to pixel evidence)
  → cross-reference (reverse image, knowledge graph, breach data)
  → confidence-score + cite
  → feed into OSINT package / IR report / architecture deliverable
```

---

## 14.4 Vision + everything else (the compounding part)

Vision's real value is **fusion with the other layers**:

| Combination | Result |
|---|---|
| Vision + OSINT | A profile photo → face embedding → reverse image → identity correlation |
| Vision + IR | Screenshot of a crash → error signature → knowledge graph → known malware family |
| Vision + Red team | Photo of a badge → clone workflow analysis (authorized) → physical attack path |
| Vision + Architecture | Whiteboard sketch → IaC draft → self-attack cycle |
| Vision + Simulation | Facility imagery → 3D twin → rehearsed physical entry path |
| Vision + Timeline | CCTV frame + host telemetry → single correlated incident narrative |
| Vision + Self-teaching | Vision agent reviews ARGUS's own report visuals → quality feedback loop |

---

## 14.5 Roadmap placement

| Phase | Vision capability |
|---|---|
| Phase 0–1 | V1 image OSINT + V6 basic rendering (already in C2/C3) |
| Phase 2 | V2 document/diagram understanding + vision slot fine-tuning |
| Phase 3 | V3 screen/UI operation (major IR unlock) + V4 video + V5 facility |
| Phase 4 | V7 self-QA, VR-grade 3D reconstruction, full fusion |

---

## 14.6 Vision-specific risks

| Risk | Mitigation |
|---|---|
| Biometric misuse (face matching on private individuals) | Opt-in, jurisdiction-gated, scope-token-bound, fully audited |
| Surveillance overreach | Engagement scope must explicitly cover camera systems; anomaly alerts on out-of-scope queries |
| Deepfake / manipulated imagery fooling analysis | V1.14 detection module; confidence flags; never sole basis for a finding |
| OCR hallucination on degraded text | Confidence thresholds; low-confidence text flagged, not asserted |
| Screenshot contains secrets | Evidence store classification; redaction in shareable outputs |
| Video data volume/storage | Event-driven extraction (frames on events), not full retention; retention policy enforced |
