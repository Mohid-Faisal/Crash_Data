# BTAI Crash Telemetry — Project Documentation

High-speed chest-mounted accelerometer data from crash/sled tests, processed into injury indices, biofidelity checks, and interactive dashboards. This repository contains:

| Component | Path | Role |
|-----------|------|------|
| **Web dashboard** (primary) | `dashboard/` | Next.js app — full analytics UI, charts, compare mode, AI report, export |
| **Python visualizer** | `CrashVisuals.py` | Matplotlib “BTAI Crash Telemetry Dashboard” — animated deflection + VC plots |
| **Raw data** | `CrashData.csv` | `SampleNumber, X_g, Y_g, Z_g` at 3,200 Hz |
| **Metric guides** | `metrics_explained.txt`, `fft_explained.txt` | In-repo notes on HIC, CSI, FFT |

---

## Quick start

### Web dashboard

```bash
cd dashboard
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000). Default data loads from `dashboard/public/CrashData.csv` (copy or symlink your root `CrashData.csv` there).

Optional: set `GEMINI_API_KEY` in `dashboard/.env.local` for live AI analysis (falls back to a template report without it).

### Python visualizer

```bash
pip install pandas numpy matplotlib scipy
python CrashVisuals.py
```

Requires `CrashData.csv` in the same folder.

---

## Data format

CSV columns:

| Column | Description |
|--------|-------------|
| `SampleNumber` | Integer sample index (0-based) |
| `X_g` | Lateral acceleration (g), occupant left/right |
| `Y_g` | Vertical acceleration (g), toward head |
| `Z_g` | Anterior–posterior acceleration (g), outward from chest |

**Timing:** \( t_i \,\text{(ms)} = \text{SampleNumber}_i \times \frac{1000}{3200} \)

**Hardware:** ADXL375 ±200 g; values are clamped to ±200 g before analysis.

---

## Signal processing pipeline (shared logic)

Both `dashboard/src/lib/processData.ts` and `CrashVisuals.py` follow the same core steps:

```
CrashData.csv
  → Parse X, Y, Z (g)
  → Clamp to ±200 g
  → 15-sample rolling mean (smoothing)
  → Total G = √(X² + Y² + Z²)
  → Injury metrics (HIC, CSI, deflection, VC, phases, FFT)
  → UI / plots
```

Constants (must match firmware/logger):

| Constant | Value | Meaning |
|----------|-------|---------|
| `SAMPLING_RATE_HZ` | 3200 | Assumed logger rate |
| `SMOOTHING_WINDOW` | 15 samples (~4.7 ms) | Rolling mean per axis |
| `IMPACT_THRESHOLD_G` | 15 g | Samples above this define “impact duration” for CSI |
| `INITIAL_CHEST_DEPTH_MM` | 182.0 | Measured outer chest depth (20 May 2026) — VC normalization |
| `MAX_CRUSH_DISTANCE_MM` | 109.0 | Internal clearance (documented; used for reference) |

---

## Web dashboard — what is shown

### Header

- Data source (`public/CrashData.csv` or imported file)
- Sample count and 3,200 Hz rate
- **Reload CSV**, **Import CSV**, **Auto-sync** (polls public CSV every ~4.5 s)
- **Export** (PDF/CSV summary via `ExportTools`)
- Dark/light theme (`D` shortcut)

### Tabs

1. **Analysis Dashboard** — single-run deep dive  
2. **Compare Tests** — up to 3 CSVs, side-by-side metrics and overlaid Total G curves

### Analysis tab sections

| Section | Component | Content |
|---------|-----------|---------|
| Sensor configuration | `SensorInfo` | ADXL375, ESP32, 3,200 Hz, sternum mount, axis diagram |
| Statistics grid | `StatsGrid` | Peak force, timing, per-axis peaks, HIC-15/36, CSI, chest deflection, VC |
| Time series | `CrashCharts` | X/Y/Z/Total G, overlay with crash phases, chest deflection, viscous criterion, FFT spectrum; replay animation |
| Force distribution | `AxisDistribution` | Bar chart of peak X/Y/Z |
| 3D trajectory | `ForceVector3D` | Resultant force direction over time (color = magnitude) |
| Body heatmap | `BodyHeatmap` | Stylized body colored by peak X/Y/Z |
| AI analysis | `AIAnalysis` | Gemini-generated or fallback narrative from stats |

### Compare tab

Imports up to 3 files; compares Peak G, impact time, duration, HIC-15/36, CSI, chest deflection, biofidelity, VC, and overlaid Total G vs time.

---

## Python dashboard (`CrashVisuals.py`)

Matplotlib window titled **“BTAI Crash Telemetry Dashboard”** with five dashboard columns:

1. **Core stats** — impact time, peak resultant G, impact duration (>15 g)  
2. **Axis distribution** — peak \|X\|, \|Y\|, \|Z\|  
3. **Structural insight** — primary force vector + severity (MODERATE / MAJOR / CRITICAL by peak G)  
4. **Skeleton validation** — \(D_{\max}\) and biofidelity band 35–45 mm  
5. **Soft tissue validation** — \(VC_{\max}\) and limit 1.0 m/s  

Below: animated **chest deflection** and **viscous criterion** vs time (30 FPS replay).

---

## Analytics — formal names, formulas, and how they are calculated

### 1. Resultant acceleration (vector magnitude)

**Name:** Resultant acceleration, **Total G**

\[
G_{\text{total}}(t) = \sqrt{X_s^2 + Y_s^2 + Z_s^2}
\]

\(X_s, Y_s, Z_s\) = smoothed axis accelerations (g).

**Displayed:** Peak Force (`peakTotalG`), Total G charts, HIC/CSI input.

---

### 2. Peak metrics

| Metric | Symbol / code | Calculation |
|--------|---------------|-------------|
| Peak resultant force | `peakTotalG` | \(\max_t G_{\text{total}}(t)\) |
| Impact time | `peakTimeMs` | Time at peak Total G |
| Peak X / Y / Z | `peakX`, `peakY`, `peakZ` | \(\max_t \|X_s\|\), same for Y, Z (whole trace) |
| Impact duration | `impactDurationMs` | \(t_{\text{last}} - t_{\text{first}}\) where \(G_{\text{total}} > 15\) g |
| Primary vector | `primaryAxis` | Axis label with largest peak absolute value |

**Severity** (heuristic, not a regulatory limit):

| Level | Condition |
|-------|-----------|
| CRITICAL | `peakTotalG` > 100 g |
| MAJOR | > 50 g |
| MODERATE | otherwise |

---

### 3. HIC — Head Injury Criterion

**Formal name:** **Head Injury Criterion (HIC)**  
**Regulatory context:** **FMVSS 208** (US), related limits in **ECE R94/R95** (Europe).  
**Historical basis:** **Wayne State Tolerance Curve** (cadaver/animal studies, ~1960s); exponent 2.5 from that work.

**Definition:**

\[
\text{HIC} = \max_{t_1,\,t_2} \left\{ (t_2 - t_1) \left[ \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} a(t)\,dt \right]^{2.5} \right\}
\]

Here \(a(t)\) = resultant acceleration in **g**, time in **seconds**.

**Variants in this project:**

| Metric | Window | FMVSS 208-style limit (displayed) |
|--------|--------|-----------------------------------|
| **HIC-15** | \((t_2 - t_1) \le 15\) ms | ≤ **700** |
| **HIC-36** | \((t_2 - t_1) \le 36\) ms | ≤ **1000** |

**Implementation:** Brute-force search over sample windows with prefix-sum integration (`computeHIC` in `processData.ts`). Values rounded to integers.

**Note:** Sensor is on the **chest**, not the head. HIC here uses chest resultant acceleration as a **proxy**; true head HIC requires head CG acceleration.

---

### 4. CSI — Chest Severity Index

**Formal name:** **Chest Severity Index (CSI)**  
**Regulatory context:** Used with thoracic instrumentation; dashboard cites **FMVSS 208** threshold **CSI ≤ 1000**.

**Definition:**

\[
\text{CSI} = \int_{\text{impact}} |a(t)|^{2.5}\,dt
\]

Integration runs only while \(G_{\text{total}} > 15\) g (impact indices). \(dt = 1/3200\) s.

**Difference from HIC:** HIC = **maximum** over sliding windows; CSI = **cumulative integral** over the whole impact — total “severity dose” to the chest.

---

### 5. Chest deflection (thoracic compression) — skeleton biofidelity

**Formal name:** **Chest (thoracic) deflection**; peak **\(D_{\max}\)**  
**Derived from:** Double integration of **Z-axis** acceleration (anterior–posterior), not direct potentiometer measurement.

**Steps:**

1. \(a_z = Z_s \times 9.81\) m/s²  
2. **2nd-order Butterworth high-pass**, \(f_c = 32\) Hz, zero-phase (`filtfilt`) — removes gravity bias and integration drift  
3. Velocity: \(v(t) = \int a_z\,dt\) (cumulative sum × \(dt\))  
4. Displacement: \(d(t) = \int v\,dt\), reported in **mm**  
5. **\(D_{\max} = \max_t |d(t)|\)** → `chestDeflectionMm`

**Skeleton biofidelity check (project-specific):**

| Status | Condition |
|--------|-----------|
| VALID | \(35.0 \le D_{\max} \le 45.0\) mm |
| STIFFNESS MISMATCH | outside that band |

This band targets **anthropomorphic test device (ATD) / skeleton biofidelity** for sled or dummy calibration (Hybrid III–class thorax response targets in side-impact literature), not a direct FMVSS pass/fail for a human occupant.

**Chart reference line:** **50 mm** dashed — commonly used as a **serious thoracic injury** deflection reference in crash research (display only; pass/fail in UI uses 35–45 mm for skeleton).

---

### 6. Viscous Criterion (Kroell) — soft tissue / aortic risk

**Formal name:** **Viscous Criterion (VC)** — also called **Kroell criterion** after Kroell, Schneider, and Nahum’s thoracic impact work.

**Classic reference:**

> Kroell, C.K., Schneider, D.C., Nahum, A.M. *Impact Tolerance and Response of the Human Thorax.* SAE Technical Paper **710851**, 1971.

**Definition used in code:**

\[
C(t) = \frac{d(t)}{D_0}, \qquad \text{VC}(t) = v(t) \cdot C(t)
\]

- \(d(t)\) = chest deflection (mm)  
- \(D_0\) = `INITIAL_CHEST_DEPTH_MM` = 182 mm  
- \(v(t)\) = velocity from first integration (m/s)  
- **\(VC_{\max} = \max_t |\text{VC}(t)|\)** → `vcMax`

**Soft tissue biofidelity / injury limit (displayed):**

| Status | Condition |
|--------|-----------|
| VALID | \(VC_{\max} \le 1.0\) m/s |
| HIGH RISK | \(VC_{\max} > 1.0\) m/s (UI: soft tissue / aortic rupture warning) |

The **1.0 m/s** limit aligns with **NHTSA side-impact thoracic criteria** (e.g. **FMVSS 214** / NCAP side barrier protocols) for VC on instrumented surrogates.

**Related metrics (not separately coded):** **AIS** (Abbreviated Injury Scale) is the clinical outcome scale often correlated with VC and deflection in literature; this app does not compute AIS.

---

### 7. Crash phase detection

**Name:** Event segmentation (heuristic)

Phases: **Pre-Impact**, **Primary Impact**, **Secondary Impact** (numbered), **Rebound**, **Post-Crash**.

| Phase | Detection idea |
|-------|----------------|
| Pre-Impact | Before sustained onset > 5 g |
| Primary / Secondary | Local maxima of Total G above 15 g; peaks within 5 ms grouped |
| Rebound | Between last impact group and settling |
| Post-Crash | Sustained Total G < 3 g |

Shown as colored bands on the **overlay** chart in `CrashCharts`.

---

### 8. FFT — frequency spectrum

**Formal name:** **Fast Fourier Transform (FFT)** magnitude spectrum  
**Method:** Cooley–Tukey radix-2, **Hanning window**, zero-pad to next power of 2; data downsampled to ~8192 points before transform.

**Purpose:** Separate low-frequency crash pulse (roughly 0–150 Hz) from high-frequency sensor noise / ringing. See `fft_explained.txt`.

---

### 9. AI structural analysis

**Component:** `dashboard/src/app/api/analyze/route.ts` + `AIAnalysis`  
Uses **Google Gemini** when `GEMINI_API_KEY` is set; otherwise a deterministic fallback report referencing FMVSS / NCAP-style thresholds.

---

## Summary table — metrics vs limits shown in UI

| Metric | Formal name | Typical regulatory / literature anchor | Limit in UI |
|--------|-------------|----------------------------------------|-------------|
| HIC-15 | Head Injury Criterion (15 ms) | FMVSS 208 | ≤ 700 |
| HIC-36 | Head Injury Criterion (36 ms) | FMVSS 208 | ≤ 1000 |
| CSI | Chest Severity Index | FMVSS 208 (thoracic) | ≤ 1000 |
| \(D_{\max}\) | Peak chest deflection | ATD biofidelity (project band) | 35–45 mm VALID |
| \(VC_{\max}\) | Viscous Criterion (Kroell) | FMVSS 214 / side NCAP VC | ≤ 1.0 m/s |
| Deflection chart line | Thoracic injury reference | Injury research | 50 mm (visual) |
| Peak G severity | Heuristic | Internal BTAI tiers | 50 / 100 g |

---

## Sensor orientation (chest-mounted)

| Axis | Direction | Color in UI |
|------|-----------|-------------|
| **X** | Occupant’s left (lateral) | Red `#ff3b5c` |
| **Y** | Toward head (superior) | Green `#00e878` |
| **Z** | Outward from chest (A–P) | Blue `#3b82f6` |

At rest, Z ≈ 1 g gravity when the sensor lies flat on the sternum.

---

## References and standards cited in this project

### Regulations and test protocols

- **FMVSS 208** — Occupant crash protection (frontal); HIC and CSI thresholds in dashboard  
- **FMVSS 214** — Side impact protection; **Viscous Criterion** limits for thoracic injury  
- **ECE R94 / R95** — European frontal/side impact (HIC-related frameworks)  
- **Euro NCAP** — Referenced in AI analysis text for modern vehicle assessment  

### Biomechanics and injury criteria

- **Wayne State Tolerance Curve** — Basis for HIC exponent 2.5  
- **HIC** — NHTSA / SAE standard injury metric (SAE J211, injury research corpus)  
- **CSI** — Thoracic severity index (chest accelerometer integration)  
- **Viscous Criterion (VC)** — **Kroell, Schneider, Nahum**, SAE 710851 (1971)  
- **AIS** — Abbreviated Injury Scale (outcome scale; mentioned in `metrics_explained.txt`, not computed here)  
- **Hybrid III / THOR ATD** — Implicit context for chest deflection biofidelity band (35–45 mm)

### Signal processing

- **Butterworth filter** — 2nd-order high-pass, 32 Hz, `scipy.signal.butter` + `filtfilt` (Python) or bilinear coefficients + `filtfilt` (TypeScript)  
- **Cooley–Tukey FFT** — Radix-2 implementation in `processData.ts`  
- **SAE J211** — Channel classes and filtering practices (common in crash data; filtering choices should be validated against your test plan)

### Hardware datasheets

- **Analog Devices ADXL375** — ±200 g accelerometer (`SensorInfo`)  
- **Espressif ESP32-WROOM-32** — Logger MCU  

### In-repo documentation

- `metrics_explained.txt` — HIC, CSI, 3D vector interpretation  
- `fft_explained.txt` — FFT purpose and frequency interpretation  

---

## Project structure

```
Crash_Data/
├── CrashData.csv              # Raw accelerometer log
├── CrashVisuals.py            # Python matplotlib dashboard
├── README.md                  # This file
├── metrics_explained.txt
├── fft_explained.txt
└── dashboard/
    ├── public/CrashData.csv   # Default load path for web app
    ├── src/
    │   ├── app/page.tsx       # Main dashboard page
    │   ├── lib/processData.ts # All analytics (authoritative for web)
    │   ├── lib/crashWorker.ts # Web Worker wrapper
    │   └── components/        # UI modules
    └── package.json
```

---

## Keyboard shortcuts (web)

| Key | Action |
|-----|--------|
| `D` | Toggle dark/light theme |
| `R` | Reload public CSV |
| `1` | Analysis tab |
| `2` | Compare tab |

---

## Disclaimer

Metrics are computed from a **single triaxial accelerometer** on the chest. Deflection and VC are **reconstructed** via integration and filtering, not direct displacement transducers. Regulatory pass/fail in a certified lab requires official instrumentation, filter classes (e.g. SAE J211 CFC), and approved ATD channels. Use this dashboard for **research, development, and BTAI biofidelity tuning**, not as a substitute for homologation testing.

---

**BTAI Research Laboratory** — Automotive safety analytics
