import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.animation import FuncAnimation
import time 
from scipy.integrate import cumulative_trapezoid
from scipy.signal import butter, filtfilt

# --- Configuration ---
FILE_NAME = "CrashData.csv"
SAMPLING_RATE_HZ = 3200.0
PLAYBACK_SPEED = 1.0  
IMPACT_THRESHOLD_G = 15.0 

# Biomechanical Reference Constants (Measured May 20, 2026)
INITIAL_CHEST_DEPTH_MM = 182.0  # Measurement 1: Total outer depth
MAX_CRUSH_DISTANCE_MM = 109.0   # Measurement 2: Internal clearance space

print(f"Loading crash data from {FILE_NAME}...")

try:
    # 1. Read and Clean Data
    df = pd.read_csv(FILE_NAME)
    df['Time_ms'] = df['SampleNumber'] * (1000.0 / SAMPLING_RATE_HZ)
    
    # Clamp to hardware limits
    df['X_g'] = df['X_g'].clip(-200, 200)
    df['Y_g'] = df['Y_g'].clip(-200, 200)
    df['Z_g'] = df['Z_g'].clip(-200, 200)

    # Smooth the lines
    SMOOTHING_WINDOW = 15 
    df['X_g'] = df['X_g'].rolling(window=SMOOTHING_WINDOW, min_periods=1).mean()
    df['Y_g'] = df['Y_g'].rolling(window=SMOOTHING_WINDOW, min_periods=1).mean()
    df['Z_g'] = df['Z_g'].rolling(window=SMOOTHING_WINDOW, min_periods=1).mean()

    # ==========================================
    # --- INTELLIGENT TELEMETRY MATH ---
    # ==========================================
    df['Total_G'] = np.sqrt(df['X_g']**2 + df['Y_g']**2 + df['Z_g']**2)
    peak_total_g = df['Total_G'].max()
    peak_time_ms = df.loc[df['Total_G'].idxmax(), 'Time_ms']
    
    peak_x = df['X_g'].abs().max()
    peak_y = df['Y_g'].abs().max()
    peak_z = df['Z_g'].abs().max()

    impact_zone = df[df['Total_G'] > IMPACT_THRESHOLD_G]
    impact_duration = (impact_zone['Time_ms'].iloc[-1] - impact_zone['Time_ms'].iloc[0]) if not impact_zone.empty else 0.0

    axes_dict = {'X (Lateral — Left/Right)': peak_x, 'Y (Vertical — Toward Head)': peak_y, 'Z (Anterior-Posterior — Chest Out)': peak_z}
    primary_axis = max(axes_dict, key=axes_dict.get)

    # Double integrate the Z-axis acceleration to track chest deflection
    dt = 1.0 / SAMPLING_RATE_HZ
    a_z_raw = df['Z_g'].values * 9.81  # Convert to m/s^2

    # Highpass filter (32 Hz) to eliminate gravity offset and integration drift
    nyq = 0.5 * SAMPLING_RATE_HZ
    b, a = butter(2, 32.0 / nyq, btype='high')
    a_z_filt = filtfilt(b, a, a_z_raw)

    # Perform double integration using cumulative sum
    v_t = np.cumsum(a_z_filt) * dt
    d_t_m = np.cumsum(v_t) * dt
    d_t_mm = d_t_m * 1000.0  # Convert to mm

    # Viscous Criterion (VC = Velocity * (Deflection / Initial Chest Depth))
    C_t = d_t_mm / INITIAL_CHEST_DEPTH_MM
    VC_arr = v_t * C_t
    
    # Store in DataFrame
    df['Deflection_mm'] = d_t_mm
    df['VC_mps'] = VC_arr
    
    D_max = np.max(np.abs(d_t_mm))
    VC_max = np.max(np.abs(VC_arr))

    print(f"Calculated Peak Chest Deflection: {D_max:.2f} mm")
    print(f"Calculated Peak Viscous Criterion: {VC_max:.2f} m/s")

    # ==========================================
    # --- BUILD THE GUI LAYOUT ---
    # ==========================================
    fig = plt.figure(figsize=(15, 10))
    fig.canvas.manager.set_window_title('BTAI Crash Telemetry Dashboard')
    
    # Create a layout grid: 1 row for the Dashboard, 2 rows for the Graphs
    gs = gridspec.GridSpec(3, 1, height_ratios=[1.2, 1.5, 1.5], hspace=0.35)

    # --- TOP PANEL: The Intelligent Dashboard ---
    ax_dash = fig.add_subplot(gs[0])
    ax_dash.axis('off') # Hide standard axes lines

    # Draw a stylish light-grey background box
    rect = plt.Rectangle((0, 0), 1, 1, transform=ax_dash.transAxes, facecolor='#f8f9fa', edgecolor='#cbd5e1', linewidth=2)
    ax_dash.add_patch(rect)

    # Column 1: Core Stats
    ax_dash.text(0.015, 0.75, "🤖 BTAI INTELLIGENT REPORT", fontsize=10, fontweight='bold', color='#0f172a')
    ax_dash.text(0.015, 0.48, f"⏱️ Impact Time:  {peak_time_ms:.2f} ms", fontsize=9)
    ax_dash.text(0.015, 0.26, f"💥 Peak Force:  {peak_total_g:.2f} g", fontsize=10.5, fontweight='bold', color='#ef4444')
    ax_dash.text(0.015, 0.06, f"⏳ Duration:      {impact_duration:.2f} ms", fontsize=9)

    # Visual Separator Line 1
    ax_dash.plot([0.20, 0.20], [0.1, 0.9], transform=ax_dash.transAxes, color='#cbd5e1', lw=1)

    # Column 2: Axis Distribution
    ax_dash.text(0.215, 0.75, "AXIS DISTRIBUTION", fontsize=10, fontweight='bold', color='#64748b')
    ax_dash.text(0.215, 0.48, f"X-Axis Peak: {peak_x:.2f} g", fontsize=9)
    ax_dash.text(0.215, 0.28, f"Y-Axis Peak: {peak_y:.2f} g", fontsize=9)
    ax_dash.text(0.215, 0.08, f"Z-Axis Peak: {peak_z:.2f} g", fontsize=9)

    # Visual Separator Line 2
    ax_dash.plot([0.40, 0.40], [0.1, 0.9], transform=ax_dash.transAxes, color='#cbd5e1', lw=1)

    # Column 3: AI Structural Insight
    ax_dash.text(0.415, 0.75, "STRUCTURAL INSIGHT", fontsize=10, fontweight='bold', color='#64748b')
    ax_dash.text(0.415, 0.52, "Primary Vector:", fontsize=9, color='#64748b')
    ax_dash.text(0.415, 0.38, primary_axis, fontsize=9, fontweight='bold', color='#0f172a')

    # Dynamic Warning Text based on the G-Forces
    if peak_total_g > 100:
        status_text = "⚠️ CRITICAL FAILURE\nSevere biomimetic yielding expected."
        status_color = "#dc2626"
    elif peak_total_g > 50:
        status_text = "⚠️ MAJOR IMPACT\nHigh risk of structural deformation."
        status_color = "#f59e0b"
    else:
        status_text = "✅ MODERATE IMPACT\nWithin standard testing limits."
        status_color = "#10b981"

    ax_dash.text(0.415, 0.08, status_text, fontsize=9, color=status_color, fontweight='bold', va='bottom')

    # Visual Separator Line 3
    ax_dash.plot([0.60, 0.60], [0.1, 0.9], transform=ax_dash.transAxes, color='#cbd5e1', lw=1)

    # Column 4: Skeleton Biofidelity Validation (Deflection)
    ax_dash.text(0.615, 0.75, "SKELETON VALIDATION", fontsize=10, fontweight='bold', color='#64748b')
    ax_dash.text(0.615, 0.52, "Peak Chest Deflection:", fontsize=9, color='#64748b')
    ax_dash.text(0.615, 0.38, f"D_max: {D_max:.2f} mm", fontsize=10.5, fontweight='bold', color='#0f172a')

    # Conditional check for Biofidelity range [35.0, 45.0] mm
    if 35.0 <= D_max <= 45.0:
        bio_text = "✅ SKELETON\nBIOFIDELITY VALID"
        bio_color = "#10b981"
    else:
        bio_text = "⚠️ SKELETAL\nSTIFFNESS MISMATCH"
        bio_color = "#dc2626"

    ax_dash.text(0.615, 0.08, bio_text, fontsize=9.5, color=bio_color, fontweight='bold', va='bottom')

    # Visual Separator Line 4
    ax_dash.plot([0.80, 0.80], [0.1, 0.9], transform=ax_dash.transAxes, color='#cbd5e1', lw=1)

    # Column 5: Soft Tissue Biofidelity Validation (VC)
    ax_dash.text(0.815, 0.75, "SOFT TISSUE VALIDATION", fontsize=10, fontweight='bold', color='#64748b')
    ax_dash.text(0.815, 0.52, "Viscous Criterion (VC):", fontsize=9, color='#64748b')
    ax_dash.text(0.815, 0.38, f"VC_max: {VC_max:.2f} m/s", fontsize=10.5, fontweight='bold', color='#0f172a')

    # Conditional check for Soft Tissue safety limit (VC_max <= 1.0 m/s)
    if VC_max <= 1.0:
        vc_status_text = "✅ SOFT TISSUE\nBIOFIDELITY VALID"
        vc_status_color = "#10b981"
    else:
        vc_status_text = "🚨 HIGH RISK OF SOFT\nTISSUE/AORTIC RUPTURE"
        vc_status_color = "#dc2626"

    ax_dash.text(0.815, 0.08, vc_status_text, fontsize=9.5, color=vc_status_color, fontweight='bold', va='bottom')

    # ==========================================
    # --- BOTTOM PANELS: High-Speed Graphs ---
    # ==========================================
    time_arr = df['Time_ms'].values

    # Create the 2 plots directly below the dashboard
    axDefl = fig.add_subplot(gs[1])
    axVC = fig.add_subplot(gs[2], sharex=axDefl)

    lineDefl, = axDefl.plot([], [], color='#007aff', linewidth=1.5, label='Chest Deflection')
    lineVC, = axVC.plot([], [], color='#af52de', linewidth=1.5, label='Viscous Criterion')

    # Add reference threshold lines
    axDefl.axhline(50.0, color='#ff3b30', linestyle='--', linewidth=1.2, label='Injury Threshold (50 mm)')
    axVC.axhline(1.0, color='#ff3b30', linestyle='--', linewidth=1.2, label='Safety Limit (1.0 m/s)')

    # Pre-Calculated Auto-Scaling
    def get_padded_limits(data_array):
        vmin, vmax = np.nanmin(data_array), np.nanmax(data_array)
        padding = (vmax - vmin) * 0.1
        if padding == 0: padding = 1.0 
        return vmin - padding, vmax + padding

    axDefl.set_ylim(get_padded_limits(d_t_mm))
    axVC.set_ylim(get_padded_limits(VC_arr))

    time_max = time_arr[-1]
    axDefl.set_xlim(0, time_max)
    axDefl.set_ylabel('Deflection (mm)', fontweight='bold')
    axDefl.grid(True, linestyle='--', alpha=0.7)
    axDefl.legend(loc='upper right', fontsize=8.5)

    axVC.set_xlim(0, time_max)
    axVC.set_ylabel('VC (m/s)', fontweight='bold')
    axVC.grid(True, linestyle='--', alpha=0.7)
    axVC.legend(loc='upper right', fontsize=8.5)

    axVC.set_xlabel('Time (Milliseconds)', fontweight='bold')

    # --- Animation Logic ---
    FPS = 30.0 
    frame_interval_ms = int(1000 / FPS)
    start_time = None
    total_samples = len(time_arr)

    def update_graph(frame):
        global start_time
        if start_time is None:
            start_time = time.time()

        elapsed_real_time = time.time() - start_time
        end_idx = int((elapsed_real_time * PLAYBACK_SPEED) * SAMPLING_RATE_HZ)

        if end_idx >= total_samples:
            end_idx = total_samples
            ani.event_source.stop()

        lineDefl.set_data(time_arr[:end_idx], d_t_mm[:end_idx])
        lineVC.set_data(time_arr[:end_idx], VC_arr[:end_idx])

        return lineDefl, lineVC

    ani = FuncAnimation(
        fig, 
        update_graph, 
        interval=frame_interval_ms, 
        blit=True, 
        repeat=False 
    )

    # Ensure everything fits perfectly without getting squashed
    plt.tight_layout()
    plt.subplots_adjust(top=0.95, bottom=0.08)
    plt.show()

except FileNotFoundError:
    print(f"ERROR: Could not find '{FILE_NAME}'. Make sure it is in the same folder as this script.")
except Exception as e:
    print(f"An error occurred: {e}")