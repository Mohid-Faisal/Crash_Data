# Structural Blueprint — Reference FYP Thesis (*Dexter 6+: An Improved Multi-purpose 6-DOF Cobot*)

> **Purpose:** Replicate this thesis’s *architecture*, page economy, tone, and presentation conventions — not its robotics content.  
> **Source:** `group18_fyp_report.docx` (~90 numbered body pages + front matter ≈ **~100 pages total**).  
> **Institution pattern:** UET Lahore · Mechatronics & Control Engineering · HCRL / NCRA lab context.

---

## 1. Document macro-architecture

```
┌─────────────────────────────────────────────────────────────┐
│  BLOCK A — Administrative & certification (~6 pp)           │
├─────────────────────────────────────────────────────────────┤
│  BLOCK B — Front matter, roman numerals (~9 pp)             │
│    Acknowledgements → LoF → LoT → Abbreviations → Abstract  │
├─────────────────────────────────────────────────────────────┤
│  BLOCK C — Technical core, arabic numerals (~64 pp)         │
│    Ch 1–5: Intro → Lit Review → Methods → Results → Concl.  │
├─────────────────────────────────────────────────────────────┤
│  BLOCK D — Program compliance & impact (~18 pp)           │
│    Ch 6–9: Engineering map → Society → SDG/Business → LL  │
├─────────────────────────────────────────────────────────────┤
│  BLOCK E — Appendix + References (~14 pp)                   │
│    Code listings, MATLAB, extra analysis → Bibliography   │
└─────────────────────────────────────────────────────────────┘
```

**Style system (Word paragraph styles used as hierarchy):**

| Style | Role in this thesis |
|--------|---------------------|
| `ChapHeading` | Literal label: “Chapter *n*” |
| `Heading10` | **Chapter title** (e.g. Introduction, Methods and Materials) |
| `Heading2` | **Section** — maps to `n.1`, `n.2` in TOC |
| `Heading3` | **Subsection** |
| `Heading4` | **Sub-subsection** (hardware blocks, analysis stages) |
| `Heading5` | **Micro-section** (sequences, formulations, PLC modes) |
| `Heading6` | **Finest grain** (business drivers/restraints only) |
| `GeneralText` | Body prose |
| `Caption` | Figure/Table captions (`Figure n:` / `Table n:`) |
| `TableParagraph` | In-table cell text |
| `TOC1` / `TOC2` | Auto table of contents entries |

---

## 2. Complete chapter & sub-section outline map

### BLOCK A — Preliminary pages (unnumbered → roman)

| Order | Section | Est. pages |
|-------|---------|------------|
| A.1 | Title page (project title, group names, roll numbers) | 1 |
| A.2 | Submission declaration (“Submitted to… B.Sc. Mechatronics…”) | 1 |
| A.3 | Approval / examiner signature sheet | 1 |
| A.4 | Department chair / dean signature blocks | 1–2 |
| A.5 | Plagiarism / originality certificate (signatures per member) | 1–2 |

---

### BLOCK B — Front matter (roman numerals)

| Section | TOC page | Est. length |
|---------|----------|-------------|
| **Acknowledgements** | iii | ~1 pp |
| **List of Figures** | vii | ~2 pp (60 figures) |
| **List of Tables** | ix | ~1 pp (10 tables) |
| **Abbreviations** | x | ~1 pp (dense acronym list) |
| **Abstract** | xi | ~1 pp (single dense paragraph) |

---

### Chapter 1 — Introduction *(starts p. 1)*

| § | Title | Start page | ~Pages |
|---|--------|------------|--------|
| — | Chapter label + **Introduction** | 1 | — |
| **1.1** | Global Emergence of Collaborative Robots | 1 | ~1 |
| **1.2** | The Industrial Landscape of Pakistan | 2 | ~1 |
| **1.3** | Existing Gaps & rationale of [Project] | 3 | ~3 |
| **1.4** | Scope and Strategic vision | 6 | ~2 |

**§1.3 internal pattern (no numbered children):** prior lab iterations → competitor gap → local need bullets → comparison **Table 1**.

**Chapter 1 total: ~7 pages**

---

### Chapter 2 — Literature Review and Problem Statement *(starts p. 8)*

| § | Title | Start | ~Pages |
|---|--------|-------|--------|
| **2.1** | Literature Review | 8 | ~5 |
| **2.2** | Problem Statement | 13 | ~1 |

#### 2.1 nested tree (depth 3–4)

```
2.1 Literature Review
├── 2.1.1 Cobots in the Global Market (H3)
│   ├── Methodological Innovations in Cobot Development (H4)
│   └── Application-Specific Advancements in Cobotic Systems (H4)
├── 2.1.2 Cobots in Pakistan (H3)
│   ├── [Industry player A] (H4)
│   ├── NCRA (H4)
│   └── HCRL Robot (H4)
├── 2.1.3 User Manuals and Reports (H3)
│   ├── Software Manuals (H4)
│   ├── TwinCAT Automation Software (H4)
│   └── Vendor actuator manuals (H4)
└── 2.1.4 Programming Challenges (H3)
```

**Chapter 2 total: ~6 pages**

---

### Chapter 3 — Methods and Materials *(starts p. 14)* — **largest technical chapter**

| § | Title | Start | ~Pages |
|---|--------|-------|--------|
| **3.1** | eRob Integrated Actuators | 14 | ~9 |
| **3.2** | Development of Multi-DOF Manipulator | 23 | ~9 |
| **3.3** | HMI Development | 32 | ~0.5 |
| **3.4** | Vibration Analysis of Joints | 32 | ~2 |
| **3.5** | Vision Integration | 34 | ~1 |
| **3.6** | Demonstration of Capabilities | 35 | ~2 |

#### 3.1 — Actuator subsystem (Methods)

```
3.1 eRob Integrated Actuators
├── Salient Features (H3)
│   ├── Communication protocols (H4) + Fig 7–8
│   ├── Dual absolute encoder / dual-loop (H4)
│   └── Friction brake (H4)
├── Hardware Setup (H3)
│   ├── EtherCAT (H4) + Figs 9–10
│   └── EtherCAT State Machine (H4) + Table 2 + Fig 11
├── Working (H3)
│   ├── Operation sequence (H4)
│   │   ├── Power on → Servo on (H5) + Fig 12
│   │   └── Servo on → Servo off (H5) + Fig 13
│   ├── Control Modes (H4)
│   │   ├── CSP / CSV / CST (H5) + Fig 14
│   │   └── Profile Pos / Vel / Torque (H5) + Fig 15
│   └── Control Techniques (H4)
│       ├── TwinCAT NC Motion (H5) + Fig 16
│       ├── PLC Based Control (H5) + Table 3
│       └── eTunner Software (H5) + Fig 17
│   ├── PID Tuning (H4) + Fig 18–19 (transfer function)
│   ├── Encoder and Position Feedback (H4)
│   │   ├── Resolution / single-turn (H5)
│   │   └── Multi-turn feedback (H5)
│   ├── Multi-Turn Power Supply Battery (H4)
│   └── Torque testbench (H4) + Fig 20
```

#### 3.2 — Manipulator build (Methods)

```
3.2 Multi-DOF Manipulator Development
├── CAD Design (H3) + Fig 21
├── Hardware Assembly (H3) + Fig 22
├── Wiring (H3)
│   ├── Power Wiring (H4) + Figs 23–24
│   └── Control Wiring (H4) + Fig 25
├── Control Implementation using TwinCAT (H3)
│   └── Control Algorithm (H4)
│       ├── Ladder Logic (H5) + Figs 26–27
│       ├── Multi-Motor Control (H5)
│       ├── Structured Text (H5) + Fig 28
│       └── Coordinated Motion (H5) + Figs 29–31
├── Path Planning & Trajectory Generation (H3)
│   └── Quintic polynomial + Table 4 + Figs 32–33
```

#### 3.4 — Signal processing pipeline (Methods)

```
3.4 Vibration Analysis
├── Data Collection and Preprocessing (H3)
├── Resampling (H3)
└── Frequency Domain Analysis (H3)
    ├── FFT (H4)
    ├── Peak Detection (H4)
    │   └── Peak Detection Formulation (H5)
    └── Trend Analysis (H4)
        └── Maximum Amplitude Calculation (H5)
```

#### 3.5–3.6 — Vision & demos (Methods)

```
3.5 Vision Integration
├── Selection of Programming Platform (H3)
├── Camera Selection Process (H3)
└── Vision Algorithm explanation (H4) + Figs 34–36

3.6 Demonstration of Capabilities
├── End-Effector Options (H3)
│   ├── Pen Holder (H4)
│   └── Adaptive Gripper + circuit (H4)
```

**Chapter 3 total: ~23 pages** (~38% of technical body)

---

### Chapter 4 — Results *(starts p. 37)*

| § | Title | Start | ~Pages |
|---|--------|-------|--------|
| **4.1** | eRob Rotary Actuators | 37 | ~4 |
| **4.2** | Multi-DOF Manipulator (mirrors 3.2) | 41 | ~9 |
| **4.3** | Demonstration of Capabilities | 50 | ~2 |

#### 4.1 Results subtree

```
4.1 eRob Rotary Actuators
├── Motion Analysis (H3)
│   ├── Motion Profiling (H4) + Figs 39–41
│   └── PID Tuning of Joints (H4) + Figs 42–47 (before/after pairs)
│   └── Torque testbench (H4) + Fig 48
```

#### 4.2 Results subtree (parallel to Methods)

```
4.2 Manipulator Results
├── CAD Design (H3)
├── Hardware Assembly (H3)
├── Control Implementation (H3)
├── HMI Integration (H3)
├── Vision Integration (H3)
└── Vibrational Analysis (H3)
    ├── Time Domain Analysis (H4)
    ├── Frequency Domain Analysis (H4)
    ├── Peak Detection (H4) + numeric frequency dumps
    └── Trend Analysis (H4)
        ├── Numerical Insights (H5)
        ├── Vibration Amplitude vs. Speed (H5) + Fig 51
        ├── Joint Comparison per Speed (H5) + Fig 52
        └── Best and Worst Operating Conditions (H5) + ranked lists
```

#### 4.3 Application results

```
4.3 Demonstration
├── Drawing Demonstration (H3) + Fig 53
└── Pick & place demonstration (H3) + Fig 54
```

**Chapter 4 total: ~15 pages**

---

### Chapter 5 — Conclusions and Future Directions *(starts p. 52)*

| § | Title | ~Pages |
|---|--------|--------|
| **5.1** | Hardware Features | ~0.5 |
| **5.2** | Application Demonstration | ~0.5 |
| | ├── Pick-and-Place (H3) | |
| | └── Drawing Application (H3) | |
| **5.3** | Framework of eRob Integrated Actuators | ~0.5 |
| **5.4** | Future Work (H2) | ~1 |
| | ├── Multi-DOF manipulator (H3) | |
| | ├── Structural Design and Materials (H3) | |
| | ├── Artificial Intelligence usage (H3) | |
| | └── Tailoring for Various Applications (H3) | |

**Chapter 5 total: ~3 pages** (short, declarative)

---

### Chapter 6 — Engineering Subjects Impacting FYP *(starts p. 55)*

| Content | ~Pages |
|---------|--------|
| **Table 5** mapping courses → project tasks | ~2 |

**No subsections in TOC** — single reflective chapter.

---

### Chapter 7 — Societal Impact *(starts p. 57)*

| § | Topic | ~Pages |
|---|--------|--------|
| **7.1** | Productivity | shared |
| **7.2** | Job Scope | ~3 total |
| **7.3** | Economic addons | (10 subsections |
| **7.4** | Avoiding dangers | on ~3 pages — |
| **7.5** | Ergonomic approach | bullet-dense) |
| **7.6** | Meeting Standards | |
| **7.7** | Liability Considerations | |
| **7.8** | Industry Insights | |
| **7.9** | Human-Robot Interaction (HRI) | |
| **7.10** | Control Systems Expertise | |

---

### Chapter 8 — Environment & SDGs + Project/Business *(starts p. 60)*

| § | Title | Start | ~Pages |
|---|--------|-------|--------|
| **8.1** | Environmental impact | 60 | ~0.5 |
| | ├── Material Selection (H3) | |
| | ├── Energy Efficiency (H3) | |
| | └── End-of-Life Disposal (H3) | |
| **8.2** | UN SDG mapping | 60 | ~2 |
| | └── **Table 6** SDG matrix | |
| **8.3** | Project planning & Gantt | 62 | ~1 |
| | ├── Project Plan (H3) + Fig 55 | |
| | └── Gantt Chart (H3) + Fig 56 | |
| **8.4** | Business Plan | 63 | **~12** |

#### 8.4 Business plan deep tree (H3–H6)

```
8.4 Business Plan
├── Cover Sheet + Fig 57
├── Executive Summary
├── Business
│   ├── Description of Business
│   ├── Products (Dexter 6+, Control Software)
│   ├── Services (Manufacturing, Support, Repair)
│   ├── Market Analysis
│   │   ├── Cobot Market Trends (H5)
│   │   │   ├── Drivers (H6)
│   │   │   ├── Restraints (H6)
│   │   │   ├── Opportunities (H6)
│   │   │   └── Challenges (H6)
│   │   └── Market segmentation (Global / Pakistani)
│   ├── Marketing Plan (audience, tactics H6)
│   ├── Location, Competition
│   └── Management and Operations
│       ├── Management Plan (named council H6)
│       ├── Organization Structure + Fig 60
│       └── Operations Plan
├── Application and Effect of Loan/Investment
├── Financial Data
│   ├── Projected Financial Statements (Tables 7–9)
│   ├── Break Even Analysis
│   └── Sources and Uses of Funds
```

**Chapter 8 total: ~15 pages** (business dominates)

---

### Chapter 9 — Life-Long Learning *(starts p. 75)*

| § | Title | ~Pages |
|---|--------|--------|
| **9.1** | Life-Long Learning | ~1.5 |
| | ├── Technical Skills (Robotics, Programming) | |
| | ├── Project Management | |
| | └── Collaboration & teamwork | |
| **9.2** | Future Recommendations | ~0.5 |
| **9.3** | Individual Contribution | ~1 |

**Chapter 9 total: ~3 pages**

---

### Chapter 10 — Appendix A *(starts p. 77)*

| § | Title | Start | ~Pages |
|---|--------|-------|--------|
| **10.1** | STL Implementation of Coordinated Motion | 77 | ~5 |
| **10.2** | MATLAB Quintic trajectory code | 82 | ~1 |
| **10.3** | Vibrational Analysis (extended) | 83 | ~7 |

**Appendix total: ~13 pages** (code-heavy, monospace blocks)

---

### Chapter 11 — References *(starts p. 90)*

| Content | ~Pages |
|---------|--------|
| Numbered bibliography ([1]…[n], DOI links) | ~1–2 |

---

## 3. Page budget summary (replication targets)

| Block | Chapters | Page range | **Budget** | % of ~100 pp |
|-------|----------|------------|------------|--------------|
| Admin | — | — | **6** | 6% |
| Front matter | — | iii–xi | **9** | 9% |
| Motivation | 1 | 1–7 | **7** | 7% |
| Scholarship | 2 | 8–13 | **6** | 6% |
| **Methods** | 3 | 14–36 | **23** | 23% |
| **Results** | 4 | 37–51 | **15** | 15% |
| Closure | 5 | 52–54 | **3** | 3% |
| Curriculum map | 6 | 55–56 | **2** | 2% |
| Society | 7 | 57–59 | **3** | 3% |
| SDG + Business | 8 | 60–74 | **15** | 15% |
| Reflection | 9 | 75–76 | **3** | 3% |
| Appendix | 10 | 77–89 | **13** | 13% |
| References | 11 | 90+ | **2** | 2% |
| **TOTAL** | | | **~100** | 100% |

**Replication rule of thumb:** Methods + Results = **~38%**; compliance chapters (6–9) = **~23%**; actuator/robot narrative split **Methods≈Results** in page count.

---

## 4. Academic tone & discourse conventions

### 4.1 Opening moves per chapter

| Chapter | Opening formula |
|---------|-----------------|
| **1 Introduction** | Global industry trend → national gap (Pakistan data) → institutional lineage (lab iterations) → project rationale |
| **2 Literature** | Paradigm shift statement → seminal citation (Colgate & Peshkin) → commercial landscape → local players → manuals as “methods sources” |
| **3 Methods** | “The Methodology chapter outlines…” + objective restatement; then **subsystem-by-subsystem** (actuator → arm → HMI → analysis) |
| **4 Results** | “This section presents systematic findings…” + passive observation of what **was observed** |
| **5 Conclusion** | Feature lists + application recap + future bullets (no new data) |

### 4.2 Equation introduction pattern

This thesis uses **light formalism** — math appears as **prose-embedded** or **named formulations**, not numbered equation environments.

**Standard sequence:**

1. **Name the operation** (e.g. “Peak Detection Formulation”, “Maximum Amplitude Calculation”).
2. **State variables in prose** (“top five peaks in the single-sided amplitude spectrum”).
3. **Use inline symbols** with parenthetical definitions: “Where \(A_i\) are the peak amplitudes and \(f_i\) are the corresponding frequencies.”
4. **Explicitly decline further formalism** when aggregation suffices: “No additional mathematical formulations are required beyond aggregation and comparison.”
5. **Move implementation to Appendix** (MATLAB/STL listings) — Methods describe *what*; Appendix holds *code*.

**Trajectory math (quintic):** coefficients described as “six coefficients determined by solving a system of six equations enforcing initial and final positions, velocities, and accelerations” — **no displayed matrix** in body; full code in Appendix 10.2.

**Transfer functions:** referenced via **block diagram figure** (Fig 19), not derived step-by-step in LaTeX.

### 4.3 Transitions: mechanical → electronics → math

The thesis uses a **recurring “platform stack” descent**:

```
Commercial context (Intro)
    ↓
Literature / manuals / protocols (Ch 2–3.1)
    ↓
Physical hardware & wiring (CAD, machining, Figs 21–25)
    ↓
Communication fieldbus (EtherCAT state machine, Table 2)
    ↓
Control software (TwinCAT NC, PLC LD/ST, HMI)
    ↓
Signal processing (resampling → FFT → peak detection → trends)
    ↓
Integrated demos (vision, pick-place, drawing)
```

**Bridge phrases observed:**

- “The initial step in the hardware setup involved…”
- “These actuators have been evaluated using various control methods…”
- “An in-depth examination of motion in the eTunner software reveals…”
- “The resampled acceleration data for each axis was plotted…”
- “Coordinated control motion was implemented to allow multiple joints…”

Each transition **anchors math to a tool** (TwinCAT, eTunner, MATLAB) before showing abstract steps.

### 4.4 Passive voice & agency conventions

| Convention | Example pattern |
|------------|-----------------|
| **Work done by system** | “was implemented”, “was observed”, “was plotted”, “was utilized”, “was successfully machined” |
| **Student team as implicit subject** | “Our understanding was enriched…”, “we thank…” (only Acknowledgements / Contribution) |
| **Objects as agents** | “The actuator comes with…”, “The PID tuning process serves as…” |
| **Requirements as constraints** | “requires users to modify…”, “demanded complete study of…” |
| **Past passive for results** | “Improvement in performance was seen after tuning, visualized below” |
| **Minimize first person in technical chapters** | Methods/Results almost entirely third-person passive |

**Tone register:** formal but accessible; long compound sentences; repeated nominalizations (“implementation”, “integration”, “establishment”).

### 4.5 Literature integration style

- **Intro:** trade statistics + figures from external sources (TradeMap).
- **Lit review:** thematic H3 buckets (global / Pakistan / manuals / challenges).
- **Methods:** vendor manuals treated as **primary technical references**.
- **Citations:** numeric bracket [n] in body; full DOI list in References.

---

## 5. Data presentation & validation framing

### 5.1 Figure taxonomy (60 figures)

| Category | Numbering | Caption format | Text coupling |
|----------|-----------|----------------|---------------|
| **Market / motivation** | Fig 1–6 | Short descriptive title | Figure often **precedes** interpretive paragraph; caption repeated in List of Figures |
| **Vendor / protocol** | Fig 7–20 | Multi-panel hardware screenshots | Paragraph lists specs **then** figure confirms |
| **Design / wiring** | Fig 21–31 | CAD, flowcharts, state machines | **Figure → immediate procedural text** |
| **Tuning validation** | Fig 39–47 | **Before/after pairs** per control loop | Single bridging sentence; **no separate error matrix table** |
| **Physical proof** | Fig 48–50 | Testbench, assembled robot | “successfully machined and utilized…” |
| **Analysis output** | Fig 51–52 | MATLAB-style plots | **Narrative interprets trends** after figure |
| **Application proof** | Fig 53–54 | Demo photos | Capability claim + figure |
| **Planning** | Fig 55–56 | Gantt / project plan | Ch 8 compliance |
| **Business** | Fig 57–60 | Marketing / org chart | Executive document style |

**Caption rule:** `Figure n: <noun phrase>` — no period at end in body; page number appended only in List of Figures.

### 5.2 Table taxonomy (10 tables)

| Table | Role | Framing |
|-------|------|---------|
| **1** | Conceptual comparison (Robots vs Cobots) | Introduced by rationale §; rows = features |
| **2** | EtherCAT state definitions | **Placed immediately after** state machine prose |
| **3** | LD vs ST comparison | Method selection justification |
| **4** | Joint space vs operational space | Trajectory theory bridge |
| **5** | Engineering subjects map | Entire Ch 6 |
| **6** | UN SDG mapping | Ch 8.2 |
| **7–9** | Financial statements | Business plan — tables **are** the evidence |
| **10** | Cash flow | Same |

**Table discussion pattern:** rarely “Table X shows…” — instead **embed table between definitional rows** (Status / Meaning pairs) or use as **whole-page exhibit**.

### 5.3 Calibration & encoder content

- Presented as **manufacturer-spec blocks** (resolution bits, arc-seconds, multi-turn behavior).
- **Figure 19** transfer-function diagram substitutes for calibration mathematics.
- Boundary jumps at encoder rollover explained **narratively** with figure callout — not error matrix.

### 5.4 Validation & error reporting (what it does *not* do)

| Expected in rigorous thesis | This thesis approach |
|----------------------------|----------------------|
| RMSE / confusion matrix | **Not used** |
| Uncertainty bands on plots | **Not shown** |
| Statistical hypothesis tests | **Not present** |
| Before/after metrics table | **Visual-only** (Figs 42–47) |

**Validation framing instead:**

1. **Qualitative:** “Improvement in performance was seen after tuning, visualized below.”
2. **Comparative pairs:** Before/after position, speed, current loops.
3. **Operational envelopes:** Best/worst speed–joint combinations with **numeric peak lists** (frequency/amplitude dumps).
4. **Application tests:** Drawing accuracy + pick-place <4 kg as **functional acceptance**.

### 5.5 Results chapter mirroring rule

**Methods §3.x** has a **near-isomorphic** **Results §4.x**:

| Methods | Results |
|---------|---------|
| Describes procedure + theory | Reports “what was observed” + same figure types |
| FFT formulation (H5) | FFT plots + peak frequency tables in prose |
| PID tuning steps | Before/after screenshots |
| CAD/assembly steps | Photos of machined/assembled hardware |

→ Replicate this **structural parallelism** for examiner familiarity.

### 5.6 Appendix presentation

- **Full source code** (STL, MATLAB) — not in body.
- Extended vibration analysis duplicated/explored deeper.
- Body cites appendix implicitly through implementation mentions.

---

## 6. Replication checklist for your FYP thesis

### Structural must-haves

- [ ] ~6 admin pages before roman numerals  
- [ ] Front matter: Acknowledgements → LoF → LoT → Abbreviations → Abstract  
- [ ] **7-page** Intro with national/industrial gap + prior work lineage  
- [ ] **6-page** Lit review with H3 thematic buckets + explicit Problem Statement  
- [ ] **~23-page** Methods with deepest heading tree (H4–H5)  
- [ ] **~15-page** Results mirroring Methods structure  
- [ ] **Short** Conclusions (~3 pp)  
- [ ] Compliance chapters: Engineering map (table), Society (10× H2), SDG+Business (~15 pp)  
- [ ] Appendix for code/raw analysis; References with DOIs  

### Tone must-haves

- [ ] Third-person passive in Methods/Results  
- [ ] Tool-first transitions (hardware → bus → software → math)  
- [ ] Inline math + named “Formulation” headings; numbered equations optional  
- [ ] Figures captioned `Figure n: <description>`; validate with before/after or trend narrative  

### Asset targets

- [ ] ~60 figures, ~10 tables (scale to project)  
- [ ] At least one **comparison table** in Intro  
- [ ] At least one **state-machine / protocol table** in Methods  
- [ ] One **course-mapping table** for Ch 6  
- [ ] One **SDG table** for Ch 8  

---

## 7. Mapping this blueprint to a crash-telemetry / biomechanics FYP

If your project is **Crash_Data**-style (sensor + dashboard + injury metrics), mirror the same skeleton:

| Reference § | Your equivalent |
|-------------|-----------------|
| 3.1 Actuators + DAQ | Sensor (ADXL375), ESP32 logger, sampling protocol |
| 3.2 Mechanical rig / mount | Test fixture, chest mounting, calibration constants |
| 3.4 Vibration FFT pipeline | **Signal processing:** filter → integrate → HIC/CSI/VC |
| 4.1 Tuning before/after | Filter cutoff / integration drift: before-after plots |
| 4.2 System results | Dashboard metrics vs FMVSS/Kroell thresholds |
| 4.3 Demos | Crash replay UI, compare mode |
| Appendix | `processData.ts` / Python analysis listings |

---

*Generated from structural analysis of `group18_fyp_report.docx` — typography and page breaks may vary when recompiled.*
