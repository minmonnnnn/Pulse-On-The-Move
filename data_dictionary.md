# Data Dictionary: commute_stress_data.csv

**Note:** all data is SIMULATED. No real participants were measured.

| Column | Type | Unit | Description |
|---|---|---|---|
| participant_id | string | - | De-identified ID (P01-P10) |
| phase | category | - | `baseline` (calm), `stress` (stressor task), `recovery` (calm again) |
| t_seconds | int | s | Seconds since the start of the phase (one sample every 20 s) |
| heart_rate_bpm | float | beats/min | Heart rate. Valid range 40-180 |
| breathing_rate_bpm | float | breaths/min | Breathing rate. Valid range 6-30 |
| skin_temp_c | float | °C | Skin temperature. Valid range 28-37 |

## Collection log
- Design: 10 participants x 3 phases x 15 samples (5 min per phase)
- Stressor (proxy for commute stress): timed mental arithmetic / loud traffic audio
- Missing values and implausible spikes were injected on purpose (about 3% missing, 3 HR spikes)

## Quality-check rules
- Values outside the valid range are set to missing, then excluded
- Analysis uses per-participant phase means, so samples aren't treated as independent
