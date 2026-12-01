"""Generate the paper's proof-roadmap and exact threshold-bracket figures.

The diagram summarizes the proof structure in paper/main-R3.tex. The interval
endpoints are copied from Theorem thm:certificate in that source; no sampled
or measured eigenvalues are plotted.
"""

from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


OUT = Path(__file__).resolve().parent

# Colorblind-safe colors from the Okabe-Ito palette.
BLUE = "#0072B2"
GREEN = "#009E73"
ORANGE = "#E69F00"
PURPLE = "#CC79A7"
INK = "#263238"
PALE_BLUE = "#DCEEF7"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
    }
)


def save_pair(fig, stem):
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.12)
    fig.savefig(OUT / f"{stem}.png", dpi=160, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


def proof_roadmap():
    fig, ax = plt.subplots(figsize=(8.75, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")

    ax.text(
        5,
        4.72,
        r"Specified model: $P$ varies independently of $k_{\rm TF}(D)$",
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold",
        color=INK,
    )

    boxes = [
        (0.25, BLUE, "Free-initialized\nnormal branch"),
        (2.70, GREEN, "Full signed\npairing operator"),
        (5.15, ORANGE, "Spectral comparison\nand tail control"),
        (7.60, PURPLE, "Uniform onset\nscale $t_{\\rm lin}/D^2\\to s_*$"),
    ]
    y, width, height = 2.35, 2.15, 1.25
    for x, color, label in boxes:
        box = FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0.04,rounding_size=0.12",
            linewidth=1.7,
            edgecolor=color,
            facecolor=color,
            alpha=0.13,
        )
        ax.add_patch(box)
        ax.text(
            x + width / 2,
            y + height / 2,
            label,
            ha="center",
            va="center",
            color=INK,
            fontsize=10,
            fontweight="medium",
        )

    for left, right in zip(boxes, boxes[1:]):
        ax.annotate(
            "",
            xy=(right[0] - 0.09, y + height / 2),
            xytext=(left[0] + width + 0.09, y + height / 2),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.5},
        )

    ax.text(
        5,
        1.15,
        "Proof roadmap only: no physical trajectory or material transition is asserted.",
        ha="center",
        va="center",
        fontsize=9,
        color=INK,
    )
    save_pair(fig, "spectral-flow")


def threshold_bracket():
    # Exact endpoints from Theorem thm:certificate in paper/main-R3.tex.
    lower = Fraction(131117, 2500000)
    upper = Fraction(131119, 2500000)
    pad = Fraction(1, 2500000)

    lo, hi = float(lower), float(upper)
    fig, ax = plt.subplots(figsize=(8.75, 2.65))
    ax.set_xlim(float(lower - pad), float(upper + pad))
    ax.set_ylim(-0.42, 0.54)
    ax.axvspan(lo, hi, color=PALE_BLUE, zorder=1)
    ax.hlines(0, lo, hi, color=BLUE, linewidth=6, zorder=3)
    ax.scatter([lo, hi], [0, 0], color=BLUE, s=35, zorder=4)
    ax.text(
        (lo + hi) / 2,
        0.22,
        r"$s_*\in(L,U)$",
        ha="center",
        va="center",
        color=INK,
        fontsize=12,
    )
    ax.set_xticks(
        [lo, hi],
        [r"$L=131117/2500000$", r"$U=131119/2500000$"],
    )
    ax.set_yticks([])
    ax.set_xlabel(r"Limiting spectral scale $s_*$")
    ax.grid(axis="x", color="#9AA7AD", linestyle=":", linewidth=0.8, alpha=0.65)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color("#75848B")
    ax.tick_params(axis="x", colors=INK, length=4)
    ax.text(
        0.02,
        0.94,
        "Exact-rational enclosure",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=10,
        fontweight="bold",
        color=INK,
    )
    save_pair(fig, "spectral-limit-bracket")


if __name__ == "__main__":
    proof_roadmap()
    threshold_bracket()
