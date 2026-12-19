"""Generate SIMULATED physiological data for a mini commute-stress study.

Design: 10 de-identified participants x 3 phases (baseline, stress, recovery),
15 samples per phase (one every 20 s = 5 min per phase).
Signals: heart rate (bpm), breathing rate (breaths/min), skin temp (C).
A few missing values and outliers are injected on purpose so the
quality-check step has something real to catch.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N_PART, N_SAMPLES, STEP_S = 10, 15, 20
PHASES = ["baseline", "stress", "recovery"]

# Assumed effect of the stressor relative to baseline (simulation assumptions)
HR_DELTA = {"baseline": 0, "stress": +11, "recovery": +3}
BR_DELTA = {"baseline": 0, "stress": +4, "recovery": +1}
ST_DELTA = {"baseline": 0, "stress": -0.6, "recovery": -0.2}

rows = []
for p in range(1, N_PART + 1):
    pid = f"P{p:02d}"
    hr0 = rng.normal(68, 6)       # personal resting HR
    br0 = rng.normal(14, 1.5)     # personal resting breathing rate
    st0 = rng.normal(33.5, 0.6)   # personal skin temp
    responsiveness = rng.uniform(0.6, 1.4)  # how strongly they react
    for phase in PHASES:
        for i in range(N_SAMPLES):
            rows.append({
                "participant_id": pid,
                "phase": phase,
                "t_seconds": i * STEP_S,
                "heart_rate_bpm": hr0 + HR_DELTA[phase] * responsiveness + rng.normal(0, 2.5),
                "breathing_rate_bpm": br0 + BR_DELTA[phase] * responsiveness + rng.normal(0, 0.8),
                "skin_temp_c": st0 + ST_DELTA[phase] * responsiveness + rng.normal(0, 0.15),
            })

df = pd.DataFrame(rows)

# Inject data-quality problems (~3% missing, a few implausible spikes)
n = len(df)
for col in ["heart_rate_bpm", "breathing_rate_bpm", "skin_temp_c"]:
    df.loc[rng.choice(n, int(0.03 * n), replace=False), col] = np.nan
df.loc[rng.choice(n, 3, replace=False), "heart_rate_bpm"] = [212.0, 14.0, 230.0]

df.round(2).to_csv("commute_stress_data.csv", index=False)
print(f"Wrote commute_stress_data.csv with {len(df)} rows")
