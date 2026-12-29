# make_photons.py - random photon pulses for LTspice
import random, math

RATE  = 2e6        # average photon rate (per second)
T_END = 10e-6      # simulation length (seconds)
Q     = 0.3e-12    # charge per fired cell (coulombs)
TAU_R, TAU_F = 1e-9, 55e-9   # pulse rise and decay times
P_XT  = 0.20       # crosstalk probability
DT    = 0.5e-9     # time step of the output file
random.seed(1)     # change this number to get a different random set

# 1. random arrival times (gaps follow an exponential distribution = Poisson light)
events = []
t = 0.5e-6
while True:
    t += random.expovariate(RATE)
    if t > T_END - 0.5e-6:
        break
    n = 1
    while random.random() < P_XT:   # crosstalk: extra cells fire together
        n += 1
    events.append((t, n))

# 2. total SiPM current at every time step (overlapping pulses add up)
k = Q / (TAU_F - TAU_R)
with open("photons.pwl", "w") as f:
    for i in range(int(T_END / DT) + 1):
        tt = i * DT
        I = 0.0
        for t0, n in events:
            d = tt - t0
            if 0 < d < 20 * TAU_F:
                I += n * k * (math.exp(-d / TAU_F) - math.exp(-d / TAU_R))
        f.write(f"{tt:.4e} {I:.4e}\n")

# 3. a readable list for you
with open("photons_list.txt", "w") as f:
    prev = None
    for t0, n in events:
        gap = "" if prev is None else f"  (gap {1e9*(t0-prev):6.0f} ns)"
        f.write(f"{t0*1e9:8.0f} ns   {n} cell(s){gap}\n")
        prev = t0

print(len(events), "photons written")