# -*- coding: utf-8 -*-
"""Clean redesign of the two cluttered diagrams (Fig 4.1 architecture, Fig 4.2
process flow) — more whitespace, no overlapping arrows/labels, simple orthogonal
routing instead of crossing diagonals."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)

STYLE = {
    "io":       dict(fc="#EAD1DC", ec="#A64D79"),
    "process":  dict(fc="#DCE6F1", ec="#4472C4"),
    "decision": dict(fc="#FFF2CC", ec="#BF9000"),
    "startend": dict(fc="#E2EFDA", ec="#70AD47"),
}


def box(ax, cx, cy, text, kind="process", w=3.2, h=1.0, fs=11):
    s = STYLE[kind]
    if kind == "decision":
        pts = [(cx, cy + h*0.85), (cx + w*0.58, cy), (cx, cy - h*0.85), (cx - w*0.58, cy)]
        ax.add_patch(Polygon(pts, closed=True, fc=s["fc"], ec=s["ec"], lw=1.8, zorder=2))
    elif kind == "io":
        sk = 0.4
        pts = [(cx - w/2 + sk, cy + h/2), (cx + w/2 + sk, cy + h/2),
               (cx + w/2 - sk, cy - h/2), (cx - w/2 - sk, cy - h/2)]
        ax.add_patch(Polygon(pts, closed=True, fc=s["fc"], ec=s["ec"], lw=1.8, zorder=2))
    else:
        rs = "round,pad=0.02,rounding_size=0.32" if kind == "startend" else "round,pad=0.02,rounding_size=0.1"
        ax.add_patch(FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle=rs,
                                    fc=s["fc"], ec=s["ec"], lw=1.8, zorder=2))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=5, linespacing=1.35)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=15, lw=1.5, color="#404040", zorder=1))


def elbow(ax, x1, y1, x2, y2, via="v"):
    """Right-angle connector: via='v' goes vertical-then-horizontal from (x1,y1)."""
    if via == "v":
        ax.plot([x1, x1], [y1, y2], color="#404040", lw=1.5, zorder=1)
        arrow(ax, x1, y2, x2, y2)
    else:
        ax.plot([x1, x2], [y1, y1], color="#404040", lw=1.5, zorder=1)
        arrow(ax, x2, y1, x2, y2)


def label(ax, x, y, text, color="#7a1f1f"):
    ax.text(x, y, text, fontsize=9.5, color=color, ha="center", va="center",
            fontweight="bold", zorder=6,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))


# ═══════════════════════ FIGURE 4.2 — PROCESS FLOW (clean) ═══════════════════════
def process_flow():
    fig, ax = plt.subplots(figsize=(7.2, 12.2), dpi=200)
    W, H = 12, 20.4
    ax.set_xlim(0, W); ax.set_ylim(-0.3, H); ax.axis("off")

    cx = 4.6          # main spine x
    side_x = 9.6       # side-branch x (well clear of main spine)

    ax.text(cx, H - 0.6, "RapidTruth Process Flow", ha="center", fontsize=15, fontweight="bold")

    y = H - 1.6
    box(ax, cx, y, "User sends a message\n(text / image / PDF / URL)", "startend", w=4.4, h=1.1)

    y2 = y - 1.7
    arrow(ax, cx, y - 0.55, cx, y2 + 0.55)
    box(ax, cx, y2, "Evolution API delivers\nwebhook to FastAPI", "process", w=4.4, h=1.1)

    # Decision 1: duplicate?
    y3 = y2 - 2.0
    arrow(ax, cx, y2 - 0.55, cx, y3 + 0.85)
    box(ax, cx, y3, "Duplicate\nevent?", "decision", w=3.0, h=1.15, fs=11)
    # Yes -> side box (horizontal, clear of spine)
    elbow(ax, cx + 1.75*0.58, y3, side_x, y3, via="h")
    label(ax, cx + 2.0, y3 + 0.32, "Yes")
    box(ax, side_x, y3, "Ignore\n(reply once only)", "startend", w=3.4, h=1.0, fs=10.5)

    # Decision 2: media/url?
    y4 = y3 - 2.3
    arrow(ax, cx, y3 - 0.98, cx, y4 + 0.85)
    label(ax, cx + 0.55, (y3 - 0.98 + y4 + 0.85)/2, "No")
    box(ax, cx, y4, "Contains media\nor a URL?", "decision", w=3.2, h=1.15, fs=11)
    elbow(ax, cx + 1.86*0.58, y4, side_x, y4, via="h")
    label(ax, cx + 2.05, y4 + 0.32, "Yes")
    box(ax, side_x, y4, "Extract text\n(OCR / PyMuPDF /\ntrafilatura)", "process", w=3.4, h=1.35, fs=10.5)

    # Plain text ready
    y5 = y4 - 2.0
    arrow(ax, cx, y4 - 0.98, cx, y5 + 0.55)
    label(ax, cx + 0.55, (y4 - 0.98 + y5 + 0.55)/2, "No")
    box(ax, cx, y5, "Plain text ready\nfor analysis", "process", w=4.4, h=1.1)
    # side box -> down into plain text (vertical drop, then horizontal into box)
    ax.plot([side_x, side_x], [y4 - 0.68, y5], color="#404040", lw=1.5, zorder=1)
    arrow(ax, side_x, y5, cx + 2.2, y5)

    # Fork to 3 parallel modules (gapped so boxes don't touch)
    y6 = y5 - 2.2
    xs = [1.75, 4.6, 7.45]
    mods = [
        "BERT classifier\nTruth Score + verdict",
        "RAG evidence\nretrieval",
        "FAISS virality\ncheck",
    ]
    for x, m in zip(xs, mods):
        arrow(ax, cx, y5 - 0.55, x, y6 + 0.63)
        box(ax, x, y6, m, "process", w=2.7, h=1.25, fs=10)

    # Merge to compose reply
    y7 = y6 - 2.0
    for x in xs:
        arrow(ax, x, y6 - 0.63, cx, y7 + 0.55)
    box(ax, cx, y7, "Compose reply\n(verdict, score, evidence, alert)", "process", w=5.4, h=1.1, fs=10.5)

    y8 = y7 - 1.7
    arrow(ax, cx, y7 - 0.55, cx, y8 + 0.5)
    box(ax, cx, y8, "Send reply via WhatsApp", "io", w=4.6, h=1.0, fs=10.5)

    y9 = y8 - 1.6
    arrow(ax, cx, y8 - 0.5, cx, y9 + 0.45)
    box(ax, cx, y9, "End", "startend", w=1.8, h=0.85)

    # Legend (well clear of the End box, own row at the bottom)
    ly = y9 - 1.7
    ax.text(0.3, ly + 0.55, "Legend", fontsize=10, fontweight="bold")
    leg = [("startend", "Start/End"), ("io", "Input/Output"),
           ("process", "Process"), ("decision", "Decision")]
    for i, (k, name) in enumerate(leg):
        lx = 0.3 + i * 2.95
        box(ax, lx + 0.85, ly, name, k, w=1.55, h=0.5, fs=8.5)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_rapidtruth_flow.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote fig_rapidtruth_flow.png (clean)")


# ═══════════════════════ FIGURE 4.1 — ARCHITECTURE (clean) ═══════════════════════
def architecture():
    fig, ax = plt.subplots(figsize=(8.2, 6.6), dpi=200)
    ax.set_xlim(0, 14); ax.set_ylim(0, 12); ax.axis("off")

    def band(x, y, w, h, label_, fc):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                                    fc=fc, ec="#999999", lw=1.2, ls="--", zorder=0))
        ax.text(x + 0.25, y + h - 0.34, label_, fontsize=11, fontweight="bold", color="#444444", zorder=4)

    def mod(cx, cy, text, fc="#DCE6F1", ec="#4472C4", w=3.0, h=1.05, fs=10):
        ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h,
                     boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.8, zorder=2))
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=3, linespacing=1.3)

    def arr(x1, y1, x2, y2, two=False):
        style = "<|-|>" if two else "-|>"
        scale = 11 if two else 14
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                     mutation_scale=scale, lw=1.6, color="#404040", zorder=1,
                     connectionstyle="arc3,rad=0.0", shrinkA=4, shrinkB=4))

    # Bands
    band(0.4, 9.3, 13.2, 2.4, "INPUT LAYER", "#F2F7FF")
    band(0.4, 3.2, 13.2, 5.7, "PROCESSING LAYER (FastAPI Backend)", "#FBF6EC")
    band(0.4, 0.4, 13.2, 2.4, "OUTPUT LAYER", "#F1F8EE")

    # Input layer — side by side, single connector
    mod(3.6, 10.5, "WhatsApp User\n(text/image/PDF/URL)", "#E2EFDA", "#70AD47", w=3.8)
    mod(10.4, 10.5, "Evolution API\nWhatsApp Gateway", "#EAD1DC", "#A64D79", w=3.8)
    arr(5.5, 10.5, 8.5, 10.5, two=True)

    # Processing layer — orchestration bar, then 3 modules directly below in a row
    mod(7.0, 7.85, "FastAPI Orchestration  (webhook, dedup, async pipeline)",
        "#FFF2CC", "#BF9000", w=10.8, h=0.9, fs=9.5)
    arr(10.4, 9.95, 7.9, 8.32)   # gateway -> orchestration

    mx = [2.6, 7.0, 11.4]
    labels = ["Input Processing\n(OCR / PyMuPDF /\ntrafilatura)",
              "BERT Classifier\n(Truth Score +\nverdict)",
              "FAISS Virality\nTracker"]
    for x, lab in zip(mx, labels):
        arr(7.0, 7.4, x, 6.85)
        mod(x, 6.35, lab, w=3.3, h=1.4, fs=9)

    # RAG sits below BERT, PostgreSQL to its right (straight lines only)
    mod(7.0, 4.55, "RAG Evidence Retrieval", "#DCE6F1", "#4472C4", w=3.6, h=0.85, fs=9.5)
    arr(7.0, 5.65, 7.0, 4.98)
    mod(11.4, 4.55, "PostgreSQL\nVerified Facts", "#D9D2E9", "#674EA7", w=2.9, h=0.95, fs=9)
    arr(8.8, 4.55, 9.95, 4.55, two=True)

    # Output layer — one straight connector per module, no diagonals crossing boxes
    mod(7.0, 1.55, "Reply Formatter -> verdict, Truth Score, evidence, virality alert",
        "#E2EFDA", "#70AD47", w=10.8, h=0.95, fs=9.5)
    arr(2.6, 5.65, 2.6, 2.05)     # input processing -> output (straight vertical, clear column)
    arr(7.0, 4.1, 7.0, 2.05)      # RAG -> output (straight vertical)
    arr(11.4, 5.65, 11.4, 2.05)   # FAISS -> output (straight vertical)

    ax.text(7, 11.85, "RapidTruth System Architecture", ha="center", fontsize=14, fontweight="bold")

    fig.savefig(os.path.join(OUT, "fig_rapidtruth_arch.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote fig_rapidtruth_arch.png (clean)")


process_flow()
architecture()
print("done")
