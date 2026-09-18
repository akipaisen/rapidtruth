# -*- coding: utf-8 -*-
"""Generate flowchart PNGs for RapidTruth and the four existing systems."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)

STYLE = {
    "io":       dict(fc="#EAD1DC", ec="#A64D79"),   # parallelogram - input/output
    "process":  dict(fc="#DCE6F1", ec="#4472C4"),   # rectangle - process
    "decision": dict(fc="#FFF2CC", ec="#BF9000"),   # diamond - decision
    "startend": dict(fc="#E2EFDA", ec="#70AD47"),   # rounded - start/end
}


def box(ax, cx, cy, text, kind="process", w=3.2, h=1.1, fs=9.5):
    s = STYLE[kind]
    if kind == "decision":
        pts = [(cx, cy + h*0.85), (cx + w*0.62, cy), (cx, cy - h*0.85), (cx - w*0.62, cy)]
        ax.add_patch(Polygon(pts, closed=True, fc=s["fc"], ec=s["ec"], lw=1.6))
    elif kind == "io":
        sk = 0.45
        pts = [(cx - w/2 + sk, cy + h/2), (cx + w/2 + sk, cy + h/2),
               (cx + w/2 - sk, cy - h/2), (cx - w/2 - sk, cy - h/2)]
        ax.add_patch(Polygon(pts, closed=True, fc=s["fc"], ec=s["ec"], lw=1.6))
    else:
        style = "round,pad=0.02,rounding_size=0.35" if kind == "startend" else "round,pad=0.02,rounding_size=0.12"
        ax.add_patch(FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle=style,
                                    fc=s["fc"], ec=s["ec"], lw=1.6))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=5, wrap=True)


def arrow(ax, x1, y1, x2, y2, label=None):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=16, lw=1.4, color="#404040"))
    if label:
        ax.text((x1+x2)/2 + 0.35, (y1+y2)/2, label, fontsize=8.5,
                color="#7a1f1f", ha="left", va="center")


def canvas(w=10, h=14):
    fig, ax = plt.subplots(figsize=(w/2.0, h/2.0), dpi=200)
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def linear(filename, title, steps):
    """steps: list of (text, kind). Drawn top-to-bottom, connected."""
    n = len(steps)
    h = 1.1; gap = 0.85
    H = n*(h+gap) + 1.4
    fig, ax = canvas(10, H)
    cx = 5
    ys = [H - 1.0 - i*(h+gap) for i in range(n)]
    for i, (text, kind) in enumerate(steps):
        box(ax, cx, ys[i], text, kind)
        if i > 0:
            arrow(ax, cx, ys[i-1]-h/2, cx, ys[i]+h/2)
    ax.text(cx, H-0.3, title, ha="center", va="center", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, filename), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", filename)


# ─── EXISTING SYSTEMS ──────────────────────────────────────────────
linear("fig_sebenarnya_flow.png", "Sebenarnya.my Workflow", [
    ("User encounters suspicious\ncontent online", "startend"),
    ("User manually visits the\nsebenarnya.my web portal", "io"),
    ("Searches a keyword in the\nverified-content database", "process"),
    ("Match found?", "decision"),
    ("Views official government\nclarification (if any)", "io"),
])

linear("fig_aifa_flow.png", "AIFA Chatbot Workflow", [
    ("User forwards a message to\nthe AIFA WhatsApp number", "startend"),
    ("AIFA chatbot receives the\ntext message", "io"),
    ("Matches text against the\nMCMC fact-check database", "process"),
    ("Returns a general\nfact-check response", "io"),
])

linear("fig_beritadebunked_flow.png", "BeritaDebunked Workflow", [
    ("User browses a news page in\na web browser", "startend"),
    ("Browser extension scans the\npage content", "process"),
    ("AI model classifies the\ncontent as real or fake", "process"),
    ("Displays an inline\ncredibility label", "io"),
])

linear("fig_mycheck_flow.png", "MyCheck Malaysia Workflow", [
    ("Suspicious claim received\nor identified", "startend"),
    ("Bernama journalists\nmanually investigate", "process"),
    ("Human editorial\nverification process", "process"),
    ("Publishes fact-check\narticle on the website", "io"),
])


# ─── RAPIDTRUTH (custom layout with parallel modules) ──────────────
def rapidtruth():
    fig, ax = canvas(13, 17)
    W = 13
    cx = W/2
    h = 1.1
    box(ax, cx, 16.0, "User sends a message\n(text / image / PDF / URL)", "startend", w=4.2)
    arrow(ax, cx, 16.0-h/2, cx, 14.9+h/2)
    box(ax, cx, 14.9, "Evolution API delivers the\nwebhook to the FastAPI backend", "process", w=4.6)
    arrow(ax, cx, 14.9-h/2, cx, 13.7+0.95)

    # duplicate decision
    box(ax, cx, 13.4, "Duplicate\nevent?", "decision", w=2.6, h=1.0)
    box(ax, 11.0, 13.4, "Ignore\n(reply once only)", "startend", w=2.6, h=0.95, fs=9)
    arrow(ax, cx+1.6, 13.4, 11.0-1.3, 13.4, "Yes")
    arrow(ax, cx, 13.4-0.95, cx, 12.1+0.95, "No")

    # media decision
    box(ax, cx, 11.8, "Contains media\nor a URL?", "decision", w=2.8, h=1.0)
    box(ax, 11.0, 11.8, "Extract text\n(OCR / PyMuPDF /\ntrafilatura)", "process", w=2.8, h=1.25, fs=8.8)
    arrow(ax, cx+1.7, 11.8, 11.0-1.4, 11.8, "Yes")
    arrow(ax, 11.0, 11.8-0.65, 11.0, 10.2, )
    arrow(ax, 11.0, 10.2, cx+1.6, 10.0)
    arrow(ax, cx, 11.8-0.95, cx, 10.0+h/2, "No")

    box(ax, cx, 10.0, "Plain text ready for analysis", "process", w=4.6)

    # fork to three parallel modules
    py = 8.0
    xs = [2.7, 6.5, 10.3]
    labels = [
        "BERT classifier\nTruth Score + verdict\n(REAL/FAKE/UNCERTAIN)",
        "RAG evidence\nretrieval\n(PostgreSQL facts)",
        "FAISS virality\ncheck\n(similarity match)",
    ]
    for x, lab in zip(xs, labels):
        box(ax, x, py, lab, "process", w=3.4, h=1.5, fs=8.8)
        arrow(ax, cx, 10.0-h/2, x, py+0.75)      # fork
        arrow(ax, x, py-0.75, cx, 5.8+0.6)        # merge

    box(ax, cx, 5.6, "Compose reply\n(verdict, Truth Score, evidence, virality alert)", "process", w=6.0)
    arrow(ax, cx, 5.6-h/2, cx, 4.2+h/2)
    box(ax, cx, 4.2, "Send reply to the user via WhatsApp", "io", w=5.2)
    arrow(ax, cx, 4.2-h/2, cx, 3.0+0.55)
    box(ax, cx, 3.0, "End", "startend", w=2.0, h=0.9)

    ax.text(cx, 16.8, "RapidTruth System Process Flow", ha="center", va="center",
            fontsize=13, fontweight="bold")

    # legend
    lx = 0.6
    ax.text(lx, 1.3, "Legend:", fontsize=8.5, fontweight="bold")
    leg = [("startend", "Start/End"), ("io", "Input/Output"),
           ("process", "Process"), ("decision", "Decision")]
    for i, (k, name) in enumerate(leg):
        box(ax, lx+1.3+i*3.0, 0.7, name, k, w=1.7, h=0.6, fs=8)

    fig.savefig(os.path.join(OUT, "fig_rapidtruth_flow.png"),
                bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote fig_rapidtruth_flow.png")


rapidtruth()
print("All diagrams saved to:", OUT)
