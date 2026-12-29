# Stage 1: A 10¹² Optical Attenuator

Before single photons can be counted, the laser beam (≈ 3 × 10¹⁷ photons/s) has to be dimmed to ≈ 10⁵ photons/s, a factor of about 10¹² (optical density, OD ≈ 12). This stage builds a cheap attenuator from cardboard and two filters, calculates the attenuation of each level from theory, and measures each level experimentally.

📄 **Full write-up:** [`report/Stage_1_Attenuator_Report.pdf`](report/Stage_1_Attenuator_Report.pdf)

---

## The attenuator

Three levels, one after another:

1. **White card, tube and pinhole (OD ≈ 7).** The laser hits a matte white card head-on inside a black 20 × 20 × 20 cm box. The card scatters the light into a hemisphere (Lambertian scattering). A black tube at 45° looks at the bright spot, and a ~0.35 mm² pinhole 75.5 cm away accepts only about one ten-millionth of the light.
2. **Shade-11 welding filter (OD ≈ 4).**
3. **ND8 neutral-density filter (OD ≈ 0.9).** Used to fine-tune the final rate.

ODs add when stages are stacked, so the full chain is OD ≈ 12.

## How it was measured

- **Detector:** an L14G3 phototransistor used as a photodiode (only collector and base connected, no bias). The photocurrent is read as a voltage across a load on a Mastech MAS830L multimeter (200 mV range).
- **Circuit (a), bright light:** 102 Ω in parallel with the meter.
- **Circuit (b), weak light:** the meter alone is the load. Its input resistance was measured to be **0.82 ± 0.05 MΩ**, not the usual 10 MΩ.
- **Readings:** the flickering meter display was filmed and read every 0.5 s.
- **Card + pinhole level:** the signal at 75.5 cm is far below the meter's noise, so it was measured at 3, 5 and 7 cm and scaled with the inverse-square law.

## Results

| Level | Theoretical OD | Experimental OD |
|---|---|---|
| Card + tube + pinhole | 6.96 ± 0.15 | 7.6 ± 0.3 |
| Welding filter (shade 11) | 4.29 ± 0.2 | 3.87 ± 0.05 |
| ND8 filter | 0.90 | 0.90 (standard value) |
| **Full chain** | **12.15 ± 0.27** | **12.4 ± 0.3** |

The full-chain values agree within 0.6σ. Reasons for the differences in the individual levels are discussed in Section 6 of the report.

## Folder contents

| Folder | Contents |
|---|---|
| [`report/`](report/) | Full report (PDF) and its LaTeX source |
| [`analysis/`](analysis/) | `Stage1_OD_Analysis.ipynb`: reproduces every number in the report from the raw data. `make_figure2.py`: draws the setup schematic (`fig_setup.pdf/png`) |
| [`data/`](data/) | Raw meter readings: Excel workbook and CSV files (see below) |
| [`photos/`](photos/) | Photos of the apparatus, circuits, pinhole and measurement setups |
| [`videos/`](videos/) | Meter-display videos the readings were taken from (audio removed) |

### Data sets

All readings are in mV on the multimeter's 200 mV range, read every 0.5 s. Blank cells are frames where the display could not be read.

| File | Setup | Circuit |
|---|---|---|
| `data1.csv` | Direct laser beam (reference) | (a) 102 Ω ∥ meter |
| `data2.csv` | Through the welding filter | (b) meter only |
| `data3.csv` | Card + pinhole, L = 3 cm | (b) meter only |
| `data4.csv` | Card + pinhole, L = 5 cm | (b) meter only |
| `data5.csv` | Card + pinhole, L = 7 cm | (b) meter only |
| `summary.csv` | Means, standard deviations and counts for each data set | |
| `constants.csv` | R_load, R_meter, background, sampling interval | |

The same data are in `stage1_raw_experimental_data.xlsx`, one sheet per data set.

### Videos

| Video | Data set |
|---|---|
| `measurement_with_direct_laser.mp4` | Data 1 |
| `measurement_with_welding_lens.mp4` | Data 2 |
| `box_tube_OD_measurement_3cm.mp4` | Data 3 |
| `box_tube_OD_measurement_5cm.mp4` | Data 4 |
| `box_tube_OD_measurement_7cm.mp4` | Data 5 |

## Reproducing the analysis

```bash
pip install numpy matplotlib jupyter
jupyter notebook analysis/Stage1_OD_Analysis.ipynb
```

Run all cells. The notebook computes the theoretical ODs, the meter calibration, every experimental OD with its uncertainty, and the figures.

## Parts used

| Part | Use |
|---|---|
| 532 nm green laser pointer (labelled < 100 mW) | Light source |
| Cardboard, black paper, white chart paper | Source box, baffles, scattering card |
| ~60 cm black tube | Light path from card to pinhole |
| Shade-11 welding glass | Level 2 filter |
| 55 mm ND8 camera filter | Level 3 filter |
| L14G3 phototransistor | Light sensor (photovoltaic mode) |
| Mastech MAS830L multimeter | Read-out |
| 102 Ω and 9.6 kΩ resistors, 1.5 V cell, breadboard | Read-out and meter calibration circuits |
