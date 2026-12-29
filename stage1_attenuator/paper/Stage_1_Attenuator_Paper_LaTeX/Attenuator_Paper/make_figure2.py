"""Figure 2 of the Stage 1 report: top view of the attenuation chain
with the three attenuation levels highlighted.

Run:  python make_figure2.py      -> fig_setup.pdf and fig_setup.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc, FancyArrowPatch
from matplotlib.transforms import Affine2D

# colours used throughout the report
GREEN, GREEN_D = "#0F8A3C", "#0B5E2A"
ORANGE, BLUE = "#E07B12", "#2F66B3"
INK, MUTED = "#1F2A2E", "#5C6B66"
BEAM = "#1FA34A"


def badge(ax, x, y, n, color, transform=None, size=7.5):
    """Numbered circular badge (1, 2, 3) marking an attenuation level."""
    ax.text(x, y, str(n), ha="center", va="center", color="white", fontsize=size,
            fontweight="bold", transform=transform or ax.transData, zorder=20,
            bbox=dict(boxstyle="circle,pad=0.25", fc=color, ec="white", lw=0.8))


def make_figure2(filename="fig_setup"):
    fig, ax = plt.subplots(figsize=(8.2, 5.7))
    ax.set_aspect("equal")
    ax.axis("off")

    # frame rotated by 45 deg about the laser spot (for tube + detector box)
    spot = (0.14, 0.0)
    rot_aff = Affine2D().rotate_deg(45).translate(*spot)
    rot = rot_aff + ax.transData
    R = lambda x, y: tuple(rot_aff.transform((x, y)))   # rotated-frame point -> data coords

    # ---------- Level 1 highlight (background) ----------
    ax.add_patch(Rectangle((-0.35, -2.55), 5.1, 5.1, fc=GREEN, alpha=0.13, ec="none", zorder=0))
    ax.add_patch(Rectangle((2.55, -0.6), 7.2, 1.2, fc=GREEN, alpha=0.13, ec="none", transform=rot, zorder=0))

    # ---------- source box ----------
    box = Rectangle((0, -2.2), 4.4, 4.4, fc="#F0F0F0", ec="black", lw=2, zorder=1)
    ax.add_patch(box)
    ax.text(2.2, -2.45, r"source box ($20\times20\times20$ cm)", ha="center", va="top", fontsize=9)

    # white card
    ax.add_patch(Rectangle((0, -1.3), 0.14, 2.6, fc="white", ec="black", lw=1.2, zorder=3))
    ax.text(-0.45, -1.0, "white card\n" + r"($\rho\approx0.8$)", ha="right", va="center", fontsize=9)

    # hemispherical scattered wavefronts (clipped to the box)
    clip = Rectangle((0.14, -2.2), 4.26, 4.4, transform=ax.transData)
    for r, a in zip([0.45, 0.9, 1.35, 1.8, 2.25, 2.7, 3.15], [0.95, 0.8, 0.65, 0.5, 0.38, 0.27, 0.18]):
        arc = Arc(spot, 2 * r, 2 * r, theta1=-90, theta2=90, color=BEAM, lw=1.3, alpha=a, zorder=2)
        ax.add_patch(arc)
        arc.set_clip_path(clip)

    # Lambertian lobe J ~ cos(theta): a circle touching the card at the spot
    ax.add_patch(Circle((1.04, 0), 0.9, fill=False, ls="--", lw=1.3, ec=GREEN_D, zorder=4))
    ax.text(3.25, -1.55, "Lambertian lobe\n" + r"$J\propto\cos\theta$", ha="center", va="center",
            fontsize=8, color=GREEN_D, zorder=5,
            bbox=dict(fc="white", ec="none", pad=1))

    # laser and beam
    ax.add_patch(Rectangle((5.6, -0.18), 1.7, 0.36, fc="#3a3a3a", ec="black", zorder=3))
    ax.text(6.45, -0.3, "laser, 532 nm", ha="center", va="top", fontsize=9)
    ax.add_patch(FancyArrowPatch((5.6, 0), (0.17, 0), arrowstyle="-|>", mutation_scale=14,
                                 color=BEAM, lw=2.2, zorder=6))
    ax.add_patch(Circle(spot, 0.09, color=BEAM, zorder=7))
    ax.annotate("1 cm hole", xy=(4.4, 0.05), xytext=(5.0, 0.9), fontsize=8, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", lw=0.8, color="black"))

    # card normal and angle theta
    ax.plot([0.14, 1.9], [0, 0], ls=":", color="black", lw=1, zorder=5)
    ax.add_patch(Arc(spot, 2.82, 2.82, theta1=0, theta2=45, lw=1, color="black", zorder=5))
    ax.text(2.45, 0.75, r"$\theta=45^\circ$", ha="center", va="center", fontsize=10, zorder=8,
            bbox=dict(fc="white", ec="none", pad=1))

    # ---------- tube, pinhole and detector box (rotated frame) ----------
    ax.add_patch(Rectangle((2.75, -0.32), 6.55, 0.64, fc="#BFBFBF", ec="black", lw=1.5, transform=rot, zorder=3))
    for x in [4.3, 5.6, 6.9, 8.1]:  # baffles
        for y0, y1 in [(-0.32, -0.15), (0.32, 0.15)]:
            ax.plot([x, x], [y0, y1], color="black", lw=1.5, transform=rot, zorder=4)
    ax.plot([0, 9.55], [0, 0], ls="--", color=BEAM, lw=1, transform=rot, zorder=4)
    ax.add_patch(Rectangle((9.3, -0.9), 2.3, 1.8, fc="#F0F0F0", ec="black", lw=2, transform=rot, zorder=3))
    for y0, y1 in [(-0.32, -0.06), (0.06, 0.32)]:  # pinhole slit (level 1)
        ax.plot([9.55, 9.55], [y0, y1], color=GREEN, lw=3.2, transform=rot, zorder=6)
    ax.add_patch(Rectangle((10.05, -0.45), 0.2, 0.9, fc=ORANGE, ec="none", transform=rot, zorder=5))  # welding filter
    ax.add_patch(Rectangle((10.55, -0.45), 0.17, 0.9, fc=BLUE, ec="none", transform=rot, zorder=5))   # ND8
    ax.add_patch(Rectangle((11.05, -0.25), 0.25, 0.5, fc="black", ec="none", transform=rot, zorder=5))  # detector

    ax.text(6.0, -0.95, "tube, 60 cm, 4 baffles", rotation=45, ha="center", va="center",
            fontsize=9, transform=rot, rotation_mode="anchor")
    ax.add_patch(FancyArrowPatch(R(0, 1.35), R(9.55, 1.35), arrowstyle="<->", mutation_scale=10,
                                 lw=1, color="black", shrinkA=0, shrinkB=0))
    ax.text(4.8, 1.55, r"$L = 75.5$ cm (spot to pinhole)", rotation=45, ha="center", va="bottom",
            fontsize=9, transform=rot, rotation_mode="anchor")

    # leaders and badges
    def leader(p0, p1, color):
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=1.4, transform=rot, zorder=6)
    badge(ax, 5.0, 0.0, 1, GREEN, transform=rot)
    leader((9.55, -0.32), (8.95, -1.3), GREEN); badge(ax, 8.95, -1.5, 1, GREEN, transform=rot)
    leader((10.15, -0.45), (9.95, -1.3), ORANGE); badge(ax, 9.95, -1.5, 2, ORANGE, transform=rot)
    leader((10.63, -0.45), (11.05, -1.3), BLUE);  badge(ax, 11.05, -1.5, 3, BLUE, transform=rot)
    leader((11.18, 0.25), (11.35, 1.05), "black")
    ax.text(11.4, 1.1, "detector", rotation=45, fontsize=8, transform=rot, rotation_mode="anchor")
    badge(ax, 0.35, 1.85, 1, GREEN)

    # ---------- legend ----------
    lx, ly = 7.75, 3.4
    ax.add_patch(Rectangle((lx - 0.25, ly - 3.05), 5.6, 3.35, fc="white", ec="#BBBBBB", lw=0.8, zorder=9))
    rows = [(1, GREEN, "Level 1: white card + tube + pinhole", "scattering, OD ≈ 7"),
            (2, ORANGE, "Level 2: welding filter (shade 11)", "absorption, OD ≈ 4"),
            (3, BLUE, "Level 3: ND8 filter", "absorption, OD ≈ 1")]
    for i, (n, col, t1, t2) in enumerate(rows):
        y = ly - 0.85 * i
        badge(ax, lx + 0.1, y, n, col)
        ax.text(lx + 0.45, y + 0.05, t1, fontsize=8, fontweight="bold", va="center", zorder=10)
        ax.text(lx + 0.45, y - 0.32, t2, fontsize=8, va="center", zorder=10)
    ax.text(lx + 0.45, ly - 2.65, "Total: OD ≈ 12", fontsize=8.5, fontweight="bold", va="center", zorder=10)

    ax.set_xlim(-2.3, 13.7)
    ax.set_ylim(-3.1, 8.9)
    fig.tight_layout()
    fig.savefig(filename + ".pdf", bbox_inches="tight")
    fig.savefig(filename + ".png", dpi=200, bbox_inches="tight")
    return fig


if __name__ == "__main__":
    make_figure2()
    plt.show()
