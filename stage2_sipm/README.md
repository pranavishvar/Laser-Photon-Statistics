# Stage 2: Photon Counting with a SiPM (in progress)

With the attenuator from [Stage 1](../stage1_attenuator/) delivering ≈ 10⁵ photons/s, Stage 2 replaces the phototransistor with a silicon photomultiplier (SiPM) that detects single photons, counts them in fixed time windows, and measures the photon statistics.

## Planned detection chain

```
photons ──► SiPM ──► 2-stage amplifier ──► comparator ──► Pico 2 ──► Pi 5
           (~37 V bias)                    (threshold)   (counting)  (histogram, mean, variance, Mandel Q)
```

| Block | Part |
|---|---|
| Detector | Broadcom AFBR-S4N22P014M SiPM |
| Bias | ~37 V from an XL6009 boost converter, with RC filtering |
| Amplifier | Two-stage OPA2354 |
| Discriminator | TLV3501 comparator with adjustable threshold |
| Counter | Raspberry Pi Pico 2 (counts comparator edges in fixed time windows) |
| Analysis | Raspberry Pi 5 |

## Simulations

The [`simulations/`](simulations/) folder holds LTspice models of the chain, built up step by step:

| File | What it simulates |
|---|---|
| `CP_SiPM_1.asc` | SiPM equivalent circuit |
| `CP_SiPM_2_bias.asc` | SiPM with its bias network |
| `CP_SiPM_3_amplifier.asc` | Single-stage amplifier |
| `CP_SiPM_4_two_stage_amplifier.asc` | Two-stage amplifier |
| `CP_SiPM_5_comparator.asc` | Amplifier + comparator (digital pulse output) |
| `CP_SiPM_6_simulating_random_photons.asc` | Full chain driven by randomly arriving photons |
| `simulating_photon_arrival.py` | Generates random (Poisson) photon arrival times |
| `photons.pwl`, `photons_list.txt` | Generated photon pulse train used as the input of simulation 6 |

Open the `.asc` files in [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html). Simulation 6 expects `photons.pwl` in the same folder.

## Planned measurements

1. **Dark counts:** laser off, box closed, to find the background rate.
2. **Linearity check:** count rate with the ND filters added and removed.
3. **Laser light:** count statistics should be Poisson, Q ≈ 0.
4. **Thermal-like light:** the beam scrambled by a rotating ground glass should give bunched, super-Poisson counts, Q > 0.

## Status

- [x] LTspice simulations of the detection chain
- [ ] SiPM board build
- [ ] Pico 2 counting firmware
- [ ] Pi 5 analysis script
- [ ] Measurements and report
