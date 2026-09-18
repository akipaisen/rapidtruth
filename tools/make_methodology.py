# -*- coding: utf-8 -*-
"""Generate the Agile methodology phases diagram (circular/iterative)."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)

fig, ax = plt.subplots(figsize=(7, 6.2), dpi=200)
ax.set_xlim(-5.6, 5.6); ax.set_ylim(-5.4, 5.6); ax.axis("off")

phases = ["1. Planning", "2. Requirement\nAnalysis", "3. Design",
          "4. Implementation", "5. Testing &\nEvaluation"]
colors = ["#E2EFDA", "#DCE6F1", "#FFF2CC", "#EAD1DC", "#D9D2E9"]
edges  = ["#70AD47", "#4472C4", "#BF9000", "#A64D79", "#674EA7"]

R = 3.6
angles = [90 - i*72 for i in range(5)]
pos = [(R*math.cos(math.radians(a)), R*math.sin(math.radians(a))) for a in angles]

# Phase boxes
bw, bh = 2.5, 1.2
for (x, y), label, fc, ec in zip(pos, phases, colors, edges):
    ax.add_patch(FancyBboxPatch((x-bw/2, y-bh/2), bw, bh,
                 boxstyle="round,pad=0.02,rounding_size=0.18", fc=fc, ec=ec, lw=2))
    ax.text(x, y, label, ha="center", va="center", fontsize=9.5, fontweight="bold")

# Clockwise arrows between consecutive phases
for i in range(5):
    x1, y1 = pos[i]
    x2, y2 = pos[(i+1) % 5]
    dashed = (i == 4)  # last arrow (Testing -> Planning) shows iteration
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                 connectionstyle="arc3,rad=-0.28", arrowstyle="-|>",
                 mutation_scale=18, lw=1.8,
                 color="#7a1f1f" if dashed else "#404040",
                 linestyle="--" if dashed else "-",
                 shrinkA=26, shrinkB=26))

# Center hub
ax.add_patch(Circle((0, 0), 1.55, fc="#F7F7F7", ec="#999999", lw=1.5))
ax.text(0, 0, "Agile\nIterative\nDevelopment", ha="center", va="center",
        fontsize=10, fontweight="bold", color="#333333")

# Iteration label
ax.text(0, -5.1, "Dashed arrow = iterative feedback across Agile sprints",
        ha="center", va="center", fontsize=8.5, color="#7a1f1f", style="italic")
ax.text(0, 5.35, "RapidTruth Agile Development Methodology",
        ha="center", va="center", fontsize=13, fontweight="bold")

fig.savefig(os.path.join(OUT, "fig_methodology.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
print("wrote fig_methodology.png")
