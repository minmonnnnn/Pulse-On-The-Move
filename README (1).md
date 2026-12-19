# Mini Commute Stress Study

A small project that checks whether a simple analysis pipeline can tell a calm period from a stressful one using breathing rate, heart rate and skin temperature. It is a scaled-down version of a larger commute stress investigation. The data is simulated.

## Background

Everyday commuting can raise stress, and stress shows up in the body. Breathing rate, heart rate and skin temperature are three signals that wearables or radar can pick up. This project tests the analysis side of that idea on a small dataset.

## Method

The dataset covers 10 de-identified participants (P01 to P10), each recorded in three 5-minute phases: baseline, stress and recovery. One sample was taken every 20 seconds, giving 15 samples per phase and 450 rows in total. In a real version, the stress phase would use a stand-in for commute stress, such as timed mental arithmetic or recorded traffic noise.

Before analysis, each signal was checked against a plausible range (heart rate 40 to 180 bpm, breathing 6 to 30 breaths per minute, skin temperature 28 to 37 C). Each signal had 13 missing values. Three heart rate readings (212, 14 and 230 bpm) fell outside the range and were removed. Each participant's samples were then averaged within each phase, so repeated samples from one person were not counted as independent. Stress and recovery were each compared with baseline using paired t-tests.

## Findings

Compared with baseline, the stress phase showed higher heart rate (+10.9 bpm), higher breathing rate (+4.0 breaths per minute) and lower skin temperature (-0.6 C). All three differences were statistically significant (p < 0.001). During recovery the signals moved back toward baseline but had not fully returned: heart rate was still 2.6 bpm higher and breathing rate 1.0 breath per minute higher. Every participant's line moves in the same direction, though the size of the change differs between people.

![Phase comparison](phase_comparison.png)

Full numbers are in `results_summary.csv`.

## Limitations

The data is simulated and the stress effects were built in on purpose, so these results show that the pipeline works but say nothing about real people. A real study would also have to deal with several things this one does not:

- Motion, which disturbs wearable readings.
- Differences in fitness and caffeine intake.
- Skin temperature drifting with room temperature.
- A lab task that may not feel like a real commute.

Ten participants is too few to generalise from, and the analysis looks only at group averages, not whether stress can be detected for one person in real time.

## Next steps

Replace the simulated file with real recordings from a wearable or radar sensor and rerun the same script. Then add a longer baseline, log the setting and time of day, and test whether the signals can flag stress for an individual rather than only on average.

## Files

| File | Description |
|---|---|
| `generate_data.py` | Creates the simulated dataset |
| `analyse.py` | Quality checks, paired t-tests and plot |
| `commute_stress_data.csv` | Simulated dataset |
| `data_dictionary.md` | Column definitions, units and quality-check rules |
| `quality_check_report.csv` | Missing and out-of-range counts per signal |
| `results_summary.csv` | Test results for stress and recovery versus baseline |
| `phase_comparison.png` | Plot of the three signals across phases |

## How to run

```bash
pip install -r requirements.txt
python generate_data.py   # optional, regenerates the dataset
python analyse.py
```

Run both scripts from the project folder, since `analyse.py` reads `commute_stress_data.csv` from the current directory.
