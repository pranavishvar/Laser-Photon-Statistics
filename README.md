# Photon Statistics of Laser Light with a Silicon Photomultiplier

A low-cost, home-built experiment to count individual photons from a laser pointer and measure their statistics. Built by an undergraduate on a budget of about ₹10,000.

**Author:** Pranavishvar Hariprakash (Engineering Physics)

---

## The idea

Light is made of photons, and a beam delivers them at random moments. If you count how many photons arrive in many equal time windows, the counts vary from window to window, and *how* they vary tells you what kind of light you have:

- **Laser (coherent) light** gives **Poisson** statistics: the variance of the counts equals the mean.
- **Thermal-like light** (for example, a laser scrambled by a rotating ground glass) gives **super-Poisson** statistics: the photons tend to arrive in bunches, and the variance is larger than the mean.

This is summarised by the Mandel parameter

$$Q = \frac{\mathrm{Var}(n) - \langle n \rangle}{\langle n \rangle},$$

which is $Q = 0$ for Poisson light and $Q > 0$ for bunched light.

The catch: a laser pointer emits about $10^{17}$ photons per second, but a single-photon detector (SiPM) is useful only up to about $10^{5}$–$10^{6}$ per second. So the light must first be dimmed by about **twelve orders of magnitude**, and that dimming must be *known*.

## Project plan

| Stage | Goal | Status |
|---|---|---|
| **1. Attenuator** | Build a cheap optical attenuator with OD ≈ 12, then calculate and measure the attenuation of each level | ✅ Done |
| **2. Photon counting** | SiPM + bias + amplifier + comparator + Raspberry Pi Pico 2 counter + Raspberry Pi 5 analysis; measure count statistics and Mandel Q | 🔧 In progress |

```
532 nm laser ──► [ Stage 1: attenuator, OD ≈ 12 ] ──► SiPM ──► amplifier ──► comparator ──► Pico 2 ──► Pi 5
 ~3×10¹⁷ photons/s                                ~10⁵ photons/s                          counts     histogram, Q
```

## Stage 1 result

The attenuator is a cardboard source box (white card + 75.5 cm black tube + pinhole), a shade-11 welding filter and an ND8 filter. Each level was measured with an L14G3 phototransistor and a handheld multimeter.

| Level | Theoretical OD | Experimental OD |
|---|---|---|
| Card + tube + pinhole | 6.96 ± 0.15 | 7.6 ± 0.3 |
| Welding filter (shade 11) | 4.29 ± 0.2 | 3.87 ± 0.05 |
| ND8 filter | 0.90 | 0.90 (standard value) |
| **Full chain** | **12.15 ± 0.27** | **12.4 ± 0.3** |

The two agree within 0.6σ. At the labelled maximum laser power (100 mW), roughly $10^{5}$ photons per second reach the detector: the right level for a SiPM.

➡️ Details, data and analysis: [`stage1_attenuator/`](stage1_attenuator/)

## Repository layout

```
├── stage1_attenuator/     attenuator design, measurements, report, data, analysis notebook
└── stage2_sipm/           SiPM detection electronics (LTspice simulations so far)
```

## Safety

The laser is labelled up to 100 mW (Class 3B range), enough to damage the eye instantly. In this project the beam is fully enclosed in the source box, alignment is done with a torch, never the laser, and the laser is switched on only with the lid closed. **Do not look into the beam or its reflections.**

## License

- Code (`.py`, `.ipynb`, `.asc`): [MIT License](LICENSE)
- Report, photos, videos and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them with credit.

## Citation

If you use this work, please cite:

> P. Hariprakash, *Measuring the Photon Statistics of Laser Light with a Silicon Photomultiplier. Stage 1: building and characterising a 10¹² optical attenuator* (2026). GitHub repository.
