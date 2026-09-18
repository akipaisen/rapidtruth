# -*- coding: utf-8 -*-
"""Generate the RapidTruth 3-layer system architecture diagram."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)

fig, ax = plt.subplots(figsize=(7.5, 6), dpi=200)
ax.set_xlim(0, 14); ax.set_ylim(0, 12); ax.axis("off")


def band(x, y, w, h, label, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=fc, ec="#888888", lw=1.3, ls="--"))
    ax.text(x+0.2, y+h-0.35, label, fontsize=10, fontweight="bold", color="#444444",
            ha="left", va="center")


def mod(cx, cy, text, fc="#DCE6F1", ec="#4472C4", w=3.0, h=1.1, fs=9):
    ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.6))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs)


def arr(x1, y1, x2, y2, two=False):
    style = "<|-|>" if two else "-|>"
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                 mutation_scale=15, lw=1.5, color="#404040"))


# Bands
band(0.4, 9.4, 13.2, 2.3, "INPUT LAYER", "#F2F7FF")
band(0.4, 3.4, 13.2, 5.6, "PROCESSING LAYER  (FastAPI Backend)", "#FBF6EC")
band(0.4, 0.5, 13.2, 2.3, "OUTPUT LAYER", "#F1F8EE")

# Input layer
mod(3.5, 10.5, "WhatsApp User\n(text/image/PDF/URL)", "#E2EFDA", "#70AD47", w=3.6)
mod(10.5, 10.5, "Evolution API\nWhatsApp Gateway", "#EAD1DC", "#A64D79", w=3.6)
arr(5.3, 10.5, 8.7, 10.5, two=True)

# Processing layer modules
mod(7.0, 7.9, "FastAPI Orchestration  (webhook, dedup, async pipeline)",
    "#FFF2CC", "#BF9000", w=10.5, h=1.0, fs=9)
mod(2.6, 6.0, "Input Processing\nOCR / PyMuPDF /\ntrafilatura", w=3.1, h=1.5, fs=8.5)
mod(6.2, 6.0, "BERT Classifier\nTruth Score +\nverdict", w=3.1, h=1.5, fs=8.5)
mod(9.8, 6.0, "FAISS Virality\nTracker", w=3.1, h=1.3, fs=8.5)
mod(6.2, 4.2, "RAG Evidence Retrieval", "#DCE6F1", "#4472C4", w=4.2, h=0.95, fs=9)
mod(11.4, 4.2, "PostgreSQL\nVerified Facts", "#D9D2E9", "#674EA7", w=2.8, h=1.0, fs=8.5)

# arrows within processing
for x in (2.6, 6.2, 9.8):
    arr(7.0, 7.4, x, 6.8)
arr(6.2, 5.25, 6.2, 4.7)
arr(7.6, 4.2, 10.0, 4.2, two=True)

# input -> processing
arr(10.5, 9.95, 7.0, 8.45)
# processing -> output
mod(7.0, 1.6, "Reply Formatter  ->  verdict, Truth Score, evidence, virality alert",
    "#E2EFDA", "#70AD47", w=10.5, h=1.0, fs=9)
arr(4.0, 5.25, 5.0, 2.15)
arr(9.8, 5.35, 9.0, 2.15)
arr(6.2, 3.45, 6.6, 2.15)

ax.text(7, 11.95, "RapidTruth System Architecture", ha="center", va="center",
        fontsize=13, fontweight="bold")

fig.savefig(os.path.join(OUT, "fig_rapidtruth_arch.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
print("wrote fig_rapidtruth_arch.png")
