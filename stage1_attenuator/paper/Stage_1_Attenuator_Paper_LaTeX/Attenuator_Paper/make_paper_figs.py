"""Column-width figures for the paper version (serif fonts)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from stage1_raw_data import *

plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8,
                     "axes.linewidth": 0.6, "xtick.direction": "in", "ytick.direction": "in",
                     "xtick.top": True, "ytick.right": True, "legend.frameon": False,
                     "savefig.bbox": "tight", "savefig.pad_inches": 0.02})
clean = lambda x: np.array([v for v in x if v is not None], float)

# ---- time series (single column) ----
fig, ax = plt.subplots(2, 1, figsize=(3.37, 3.1), sharex=True)
for a, d, lab in [(ax[0], data1, "(a) reference beam, $R_L=102\\,\\Omega$"),
                  (ax[1], data2, "(b) welding filter, $R_m=0.82\\,$M$\\Omega$")]:
    t = np.arange(len(d))*dt
    a.plot(t, [np.nan if v is None else v for v in d], "o", ms=1.8, color="k")
    a.axvspan(0, 10, color="0.85", lw=0)
    a.set_ylabel("$V$ (mV)"); a.set_title(lab, fontsize=8, loc="left", pad=2)
    a.set_xlim(-1, 66)
ax[0].set_ylim(3.2, 4.2); ax[1].set_ylim(1.8, 5.4)
ax[1].set_xlabel("time after switch-on (s)")
fig.subplots_adjust(hspace=0.32)
fig.savefig("figs/paper_timeseries.pdf")

# ---- inverse-square plot (single column) ----
rho, theta, a_pin, L0 = 0.8, np.radians(45), 0.35, 755.0
f_lam = lambda Lmm: rho*np.cos(theta)*a_pin/(np.pi*Lmm**2)
R_eff = R_load*R_meter/(R_load+R_meter)
I_A = clean(data1)[:20].mean()*1e-3/R_eff if False else np.mean(clean(data1[:20]))*1e-3/R_eff
pts = []
for L, d in [(3, data3), (5, data4)]:
    f = (clean(d).mean()-V_bg)*1e-3/R_meter/I_A
    pts.append((L, f))
Ls = np.logspace(np.log10(2), 2, 100)
fig, ax = plt.subplots(figsize=(3.37, 2.5))
ax.loglog(Ls, f_lam(Ls*10), "k-", lw=1, label="Lambertian model, Eq. (2)")
for k, (L, f) in enumerate(pts):
    ax.errorbar(L, f, yerr=0.35*f, fmt="o", ms=3.5, color="k", mfc="white", capsize=2, lw=0.8,
                label="measured" if k == 0 else None)
    ax.loglog([L, L0/10], [f, f*(L*10/L0)**2], "k--", lw=0.7, label="$1/L^2$ extrapolation" if k == 0 else None)
    ax.plot(L0/10, f*(L*10/L0)**2, "s", ms=3, color="k")
ax.annotate("", xy=(7, 5e-7), xytext=(7, 1.6e-6), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k"))
ax.plot([7], [1.6e-6], "_", ms=8, mew=1, color="k")
ax.axvline(L0/10, ls=":", color="0.5", lw=0.8)
ax.text(L0/10*0.9, 2e-5, "$L_0=75.5$ cm", rotation=90, ha="right", va="center")
ax.set_xlim(2, 100); ax.set_ylim(5e-9, 3e-4)
ax.set_xlabel("distance from scattering spot $L$ (cm)"); ax.set_ylabel("transmitted fraction $f$")
ax.legend(loc="lower left", fontsize=7)
fig.savefig("figs/paper_scatter.pdf")
print("I_A", I_A, pts)
