"""Quality checks + baseline vs stress vs recovery analysis."""
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIGNALS = {
    "heart_rate_bpm": (40, 180, "Heart rate (bpm)"),
    "breathing_rate_bpm": (6, 30, "Breathing rate (breaths/min)"),
    "skin_temp_c": (28, 37, "Skin temperature (°C)"),
}
PHASES = ["baseline", "stress", "recovery"]

df = pd.read_csv("commute_stress_data.csv")

# ---------- 1. Quality checks ----------
qc = []
for col, (lo, hi, _) in SIGNALS.items():
    missing = df[col].isna().sum()
    out = ((df[col] < lo) | (df[col] > hi)).sum()
    qc.append({"signal": col, "n": len(df), "missing": int(missing),
               "out_of_range": int(out), "valid_range": f"{lo}-{hi}"})
    df.loc[(df[col] < lo) | (df[col] > hi), col] = np.nan  # drop implausible values
qc = pd.DataFrame(qc)
qc.to_csv("quality_check_report.csv", index=False)
print("QUALITY CHECKS\n", qc.to_string(index=False), "\n")

# ---------- 2. Per-participant phase means (avoids pseudo-replication) ----------
pm = df.groupby(["participant_id", "phase"])[list(SIGNALS)].mean().reset_index()

# ---------- 3. Paired tests: stress vs baseline, recovery vs baseline ----------
res = []
for col, (_, _, label) in SIGNALS.items():
    wide = pm.pivot(index="participant_id", columns="phase", values=col)
    for ph in ["stress", "recovery"]:
        d = wide[ph] - wide["baseline"]
        t, p = stats.ttest_rel(wide[ph], wide["baseline"], nan_policy="omit")
        res.append({"signal": label, "comparison": f"{ph} - baseline",
                    "mean_change": round(d.mean(), 2), "sd": round(d.std(), 2),
                    "t": round(t, 2), "p_value": float(f"{p:.2g}"),
                    "cohens_dz": round(d.mean() / d.std(), 2)})
res = pd.DataFrame(res)
res.to_csv("results_summary.csv", index=False)
print("RESULTS (paired t-tests, n=10 participants)\n", res.to_string(index=False))

# ---------- 4. Plots ----------
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
colors = {"baseline": "#4C78A8", "stress": "#E45756", "recovery": "#54A24B"}
for ax, (col, (_, _, label)) in zip(axes, SIGNALS.items()):
    wide = pm.pivot(index="participant_id", columns="phase", values=col)[PHASES]
    for pid, row in wide.iterrows():
        ax.plot(PHASES, row.values, color="grey", alpha=0.35, lw=1)
    means = wide.mean()
    ax.plot(PHASES, means.values, color="black", lw=2.5, marker="o", label="Group mean")
    for ph in PHASES:
        ax.scatter([ph] * len(wide), wide[ph], color=colors[ph], s=22, zorder=3)
    ax.set_title(label)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(frameon=False)
fig.suptitle("Simulated commute-stress study: each grey line is one participant", y=1.02)
fig.tight_layout()
fig.savefig("phase_comparison.png", dpi=150, bbox_inches="tight")
print("\nSaved phase_comparison.png")
