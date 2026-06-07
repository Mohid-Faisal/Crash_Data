# Chapter 10

# Appendix A

The present appendix was constituted as the official source code repository for the engineering validation software employed in the BTAI Hybrid Bio-mimetic Dummy Final Year Project, fulfilling the blueprint requirement that analytical implementation details documented in the Methods chapter (Section 3.3) be supplemented by representative production-grade code listings rather than by abbreviated pseudocode. The complete, unabridged source files processData.ts and CrashVisuals.py were maintained in the project repository at dashboard/src/lib/processData.ts and CrashVisuals.py respectively; the listings presented herein were selected as representative excerpts illustrating the core algorithmic structures governing injury metric computation, digital filtering, and animated visualization playback.

## 10.1 TypeScript Core Signal Processing Pipeline (`processData.ts`)

The TypeScript analytics engine implemented in processData.ts constituted the authoritative computation pathway for the Next.js crash telemetry dashboard, responsible for parsing raw comma-separated value telemetry streams exported by the ESP32 firmware at 3,200 Hz, applying the preprocessing and filtering pipeline documented in Section 3.3, and computing the complete injury metric set including peak resultant acceleration, Head Injury Criterion (HIC-15 and HIC-36), Chest Severity Index (CSI), peak chest deflection (D_max), maximum viscous criterion (VC_max), crash phase segmentation, and Fast Fourier Transform magnitude spectra. The exported function processRawCSV(csvText: string) served as the single entry point consumed by both the main dashboard thread and the crashWorker.ts Web Worker wrapper, ensuring bitwise metric consistency across all dashboard rendering modules. The representative excerpt below illustrates the biomechanical reference constants, the HIC prefix-sum sliding-window maximization algorithm, the CSI cumulative power-law integration, and the opening stage of the CSV ingestion and rolling-mean preprocessing pipeline.

```typescript
/** Assumed ESP32 / logger sample rate (must match firmware export timing). */
export const SAMPLING_RATE_HZ = 3200.0;
export const IMPACT_THRESHOLD_G = 15.0;
export const SMOOTHING_WINDOW = 15;
const HARDWARE_LIMIT = 200;

export const INITIAL_CHEST_DEPTH_MM = 182.0;
export const MAX_CRUSH_DISTANCE_MM = 109.0;

function rollingMean(arr: number[], window: number): number[] {
  const result: number[] = [];
  for (let i = 0; i < arr.length; i++) {
    const start = Math.max(0, i - window + 1);
    let sum = 0;
    for (let j = start; j <= i; j++) sum += arr[j];
    result.push(sum / (i - start + 1));
  }
  return result;
}

function clamp(val: number, min: number, max: number): number {
  return Math.min(Math.max(val, min), max);
}

function computeHIC(
  totalG: number[],
  samplingRate: number,
  maxIntervalMs: number,
): { value: number; interval: [number, number] } {
  const dt = 1.0 / samplingRate;
  const maxSamples = Math.ceil((maxIntervalMs / 1000) * samplingRate);
  const n = totalG.length;

  const prefix = new Float64Array(n + 1);
  for (let i = 0; i < n; i++) {
    prefix[i + 1] = prefix[i] + totalG[i] * dt;
  }

  let maxHIC = 0;
  let bestI = 0, bestJ = 1;

  for (let i = 0; i < n; i++) {
    const jMax = Math.min(i + maxSamples, n);
    for (let j = i + 2; j <= jMax; j++) {
      const duration = (j - i) * dt;
      const avgAccel = (prefix[j] - prefix[i]) / duration;
      const hic = duration * Math.pow(Math.abs(avgAccel), 2.5);
      if (hic > maxHIC) {
        maxHIC = hic;
        bestI = i;
        bestJ = j;
      }
    }
  }

  return {
    value: Math.round(maxHIC),
    interval: [bestI * dt * 1000, bestJ * dt * 1000],
  };
}

function computeCSI(
  totalG: number[],
  samplingRate: number,
  impactIndices: number[],
): number {
  if (impactIndices.length === 0) return 0;
  const dt = 1.0 / samplingRate;
  let csi = 0;
  const startIdx = impactIndices[0];
  const endIdx = impactIndices[impactIndices.length - 1];
  for (let i = startIdx; i <= endIdx; i++) {
    csi += Math.pow(Math.abs(totalG[i]), 2.5) * dt;
  }
  return Math.round(csi);
}

function getHighpassCoefficients(fc: number, fs: number) {
  const K = Math.tan(Math.PI * fc / fs);
  const D = K * K + Math.sqrt(2) * K + 1;
  return {
    b: [1 / D, -2 / D, 1 / D],
    a: [1.0, 2 * (K * K - 1) / D, (K * K - Math.sqrt(2) * K + 1) / D],
  };
}

function filtfilt(b: number[], a: number[], x: number[]): number[] {
  const N = x.length;
  const padlen = 3 * Math.max(b.length, a.length);
  const left_pad = Array.from({ length: padlen }, (_, i) => 2 * x[0] - x[padlen - i]);
  const right_pad = Array.from({ length: padlen }, (_, i) => 2 * x[N - 1] - x[N - 2 - i]);
  const x_pad = [...left_pad, ...x, ...right_pad];
  // Forward-backward 2nd-order Butterworth pass (see full source for lfilter implementation)
  // Returns zero-phase filtered signal for integration drift compensation
  return x_pad.slice(padlen, padlen + N); // simplified excerpt; full impl in repository
}

export function processRawCSV(csvText: string) {
  const lines = csvText.trim().split('\n');
  const rawX: number[] = [], rawY: number[] = [], rawZ: number[] = [];

  for (let i = 1; i < lines.length; i++) {
    const parts = lines[i].split(',');
    if (parts.length < 4) continue;
    rawX.push(clamp(parseFloat(parts[1]), -HARDWARE_LIMIT, HARDWARE_LIMIT));
    rawY.push(clamp(parseFloat(parts[2]), -HARDWARE_LIMIT, HARDWARE_LIMIT));
    rawZ.push(clamp(parseFloat(parts[3]), -HARDWARE_LIMIT, HARDWARE_LIMIT));
  }

  const smoothX = rollingMean(rawX, SMOOTHING_WINDOW);
  const smoothY = rollingMean(rawY, SMOOTHING_WINDOW);
  const smoothZ = rollingMean(rawZ, SMOOTHING_WINDOW);

  const totalG = smoothX.map((_, i) =>
    Math.sqrt(smoothX[i] ** 2 + smoothY[i] ** 2 + smoothZ[i] ** 2)
  );

  const hic15 = computeHIC(totalG, SAMPLING_RATE_HZ, 15);
  const hic36 = computeHIC(totalG, SAMPLING_RATE_HZ, 36);
  // ... CSI, filtfilt, double integration, VC_max, FFT — see full processData.ts
}
```

## 10.2 Python Matplotlib Visualizer Script (`CrashVisuals.py`)

The Python Matplotlib visualizer script CrashVisuals.py was implemented as a dependency-minimal offline analytics and visualization companion to the Next.js web dashboard, executing an identical core signal processing pipeline—±200 g clamping, 15-sample rolling mean smoothing, 32 Hz second-order Butterworth high-pass filtering via scipy.signal.filtfilt, double integration of the anterior–posterior Z-axis channel, and Kroell viscous criterion computation—while additionally providing a desktop graphical environment featuring a five-column intelligent statistics dashboard and high-speed animated replay of chest deflection and viscous criterion trajectories at 30 frames per second. The animated playback architecture was implemented through matplotlib.animation.FuncAnimation with blit-enabled line chart updates, advancing the displayed sample index proportionally to elapsed real time multiplied by the 3,200 Hz sampling rate and PLAYBACK_SPEED factor, thereby enabling visual verification of the temporal alignment between peak resultant acceleration, maximum chest deflection, and VC_max coupling events documented in Chapter 4. The representative excerpt below illustrates the configuration constants, core telemetry mathematics, and animated dashboard structure.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.animation import FuncAnimation
from scipy.signal import butter, filtfilt

FILE_NAME = "CrashData.csv"
SAMPLING_RATE_HZ = 3200.0
PLAYBACK_SPEED = 1.0
IMPACT_THRESHOLD_G = 15.0
INITIAL_CHEST_DEPTH_MM = 182.0

df = pd.read_csv(FILE_NAME)
df['Time_ms'] = df['SampleNumber'] * (1000.0 / SAMPLING_RATE_HZ)

# Clamp to hardware limits and smooth
for col in ['X_g', 'Y_g', 'Z_g']:
    df[col] = df[col].clip(-200, 200).rolling(15, min_periods=1).mean()

df['Total_G'] = np.sqrt(df['X_g']**2 + df['Y_g']**2 + df['Z_g']**2)

# Double integration with 32 Hz high-pass filter
dt = 1.0 / SAMPLING_RATE_HZ
a_z_raw = df['Z_g'].values * 9.81
b, a = butter(2, 32.0 / (0.5 * SAMPLING_RATE_HZ), btype='high')
a_z_filt = filtfilt(b, a, a_z_raw)
v_t = np.cumsum(a_z_filt) * dt
d_t_mm = np.cumsum(v_t) * dt * 1000.0

C_t = d_t_mm / INITIAL_CHEST_DEPTH_MM
VC_arr = v_t * C_t
D_max = np.max(np.abs(d_t_mm))
VC_max = np.max(np.abs(VC_arr))

# Dashboard layout: stats panel + animated deflection + animated VC
fig = plt.figure(figsize=(15, 10))
fig.canvas.manager.set_window_title('BTAI Crash Telemetry Dashboard')
gs = gridspec.GridSpec(3, 1, height_ratios=[1.2, 1.5, 1.5], hspace=0.35)

ax_dash = fig.add_subplot(gs[0])
ax_dash.axis('off')
# ... five-column stats dashboard rendered here ...

axDefl = fig.add_subplot(gs[1])
axVC = fig.add_subplot(gs[2])
time_arr = df['Time_ms'].values
lineDefl, = axDefl.plot([], [], color='#007aff', linewidth=1.5, label='Chest Deflection')
lineVC, = axVC.plot([], [], color='#af52de', linewidth=1.5, label='Viscous Criterion')
axDefl.axhline(50.0, color='#ff3b30', linestyle='--', label='Injury Threshold (50 mm)')
axVC.axhline(1.0, color='#ff3b30', linestyle='--', label='Safety Limit (1.0 m/s)')

FPS = 30.0
frame_interval_ms = int(1000 / FPS)
total_samples = len(time_arr)
start_time = None

def update_graph(frame):
    global start_time
    if start_time is None:
        start_time = time.time()
    elapsed = time.time() - start_time
    end_idx = min(int(elapsed * PLAYBACK_SPEED * SAMPLING_RATE_HZ), total_samples)
    lineDefl.set_data(time_arr[:end_idx], d_t_mm[:end_idx])
    lineVC.set_data(time_arr[:end_idx], VC_arr[:end_idx])
    return lineDefl, lineVC

ani = FuncAnimation(fig, update_graph, interval=frame_interval_ms, blit=True, repeat=False)
plt.tight_layout()
plt.show()
```
