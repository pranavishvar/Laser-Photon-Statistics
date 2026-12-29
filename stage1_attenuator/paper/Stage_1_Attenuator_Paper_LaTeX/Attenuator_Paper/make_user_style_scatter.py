"""Inverse-square plot in the same style as the notebook image used in the paper,
without the 7 cm upper-limit marker."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from stage1_raw_data import *
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": 0.3})
clean = lambda x: np.array([v for v in x if v is not None], float)
rho, theta, a_pin, L0 = 0.8, np.radians(45), 0.35, 755.0
f_lambert = lambda Lmm: rho*np.cos(theta)*a_pin/(np.pi*Lmm**2)
R_eff = R_load*R_meter/(R_load+R_meter)
I_A = clean(data1[:20]).mean()*1e-3/R_eff
pts = [(L, (clean(d).mean()-V_bg)*1e-3/R_meter/I_A) for L, d in [(3, data3), (5, data4)]]
Ls = np.logspace(np.log10(2), 2, 100)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.loglog(Ls, f_lambert(Ls*10), "k-", label=f"theoretical, a = {a_pin:.2f} mm²")
ax.errorbar([p[0] for p in pts], [p[1] for p in pts], yerr=[0.35*p[1] for p in pts], fmt="o",
            color="tab:orange", label="experimental (Data 3, 4)")
for k, (L, f) in enumerate(pts):
    ax.loglog([L, L0/10], [f, f*(L*10/L0)**2], "--", color="tab:orange", alpha=0.7,
              label="1/L² extrapolation to L0" if k == 0 else None)
ax.axvline(L0/10, ls=":", color="gray"); ax.text(L0/10*0.93, 3e-6, "L0 = 75.5 cm", rotation=90, ha="right")
ax.set_xlabel("L [cm]"); ax.set_ylabel("transmitted fraction f"); ax.legend(fontsize=8)
plt.tight_layout(); fig.savefig("figs/user_scatter.png", dpi=300)
