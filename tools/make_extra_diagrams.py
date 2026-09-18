# -*- coding: utf-8 -*-
"""Extra diagrams required by FAIX Type II guide:
Gantt chart, current-system process, use-case diagram, ERD/data model."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Circle, Polygon, Rectangle

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)


# ─────────────────────── 1. GANTT CHART ───────────────────────
def gantt():
    acts = [
        # (label, start_week, duration, semester)  weeks 1-14 = PSM1, 15-28 = PSM2
        ("Title proposal & planning", 1, 2, 1),
        ("Literature review", 2, 5, 1),
        ("Requirement analysis", 5, 3, 1),
        ("System & AI design", 7, 4, 1),
        ("PSM I report writing", 9, 4, 1),
        ("PSM I presentation", 13, 1, 1),
        ("Sprint 1: WhatsApp integration", 15, 2, 2),
        ("Sprint 2: BERT fine-tuning", 17, 3, 2),
        ("Sprint 3: RAG + FAISS", 19, 2, 2),
        ("Sprint 4: Multimodal input", 21, 2, 2),
        ("Testing & evaluation", 22, 3, 2),
        ("PSM II report writing", 23, 4, 2),
        ("PSM II presentation", 27, 1, 2),
    ]
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=170)
    for i, (label, start, dur, sem) in enumerate(acts):
        y = len(acts) - i
        color = "#4472C4" if sem == 1 else "#70AD47"
        ax.broken_barh([(start, dur)], (y-0.35, 0.7), facecolors=color, edgecolor="black", lw=0.6)
        ax.text(0.5, y, label, ha="right", va="center", fontsize=8.5)
    ax.axvline(14.5, color="#BF9000", ls="--", lw=1.4)
    ax.text(7.5, len(acts)+0.8, "PSM I", ha="center", fontsize=11, fontweight="bold", color="#4472C4")
    ax.text(21.5, len(acts)+0.8, "PSM II", ha="center", fontsize=11, fontweight="bold", color="#70AD47")
    ax.set_xlim(-9, 29); ax.set_ylim(0, len(acts)+1.6)
    ax.set_xlabel("Week", fontsize=9)
    ax.set_yticks([]); ax.set_xticks(range(0, 29, 2))
    ax.tick_params(labelsize=8)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.set_title("RapidTruth Project Schedule (Gantt Chart)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_gantt.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig); print("wrote fig_gantt.png")


# ─────────────────── 2. CURRENT SYSTEM PROCESS ───────────────────
def current_system():
    fig, ax = plt.subplots(figsize=(6.5, 7.2), dpi=180)
    ax.set_xlim(0, 10); ax.set_ylim(0, 14); ax.axis("off")

    def b(cx, cy, t, kind="process", w=4.2, h=1.1, fs=9):
        styles = {"process": ("#DCE6F1", "#4472C4"), "decision": ("#FFF2CC", "#BF9000"),
                  "startend": ("#E2EFDA", "#70AD47"), "bad": ("#F4CCCC", "#CC0000")}
        fc, ec = styles[kind]
        if kind == "decision":
            ax.add_patch(Polygon([(cx, cy+h*0.9), (cx+w*0.6, cy), (cx, cy-h*0.9), (cx-w*0.6, cy)],
                         closed=True, fc=fc, ec=ec, lw=1.6))
        else:
            st = "round,pad=0.02,rounding_size=0.35" if kind == "startend" else "round,pad=0.02,rounding_size=0.12"
            ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h, boxstyle=st, fc=fc, ec=ec, lw=1.6))
        ax.text(cx, cy, t, ha="center", va="center", fontsize=fs)

    def a(x1, y1, x2, y2, lbl=None):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=15, lw=1.3, color="#404040"))
        if lbl:
            ax.text((x1+x2)/2+0.3, (y1+y2)/2, lbl, fontsize=8.5, color="#7a1f1f")

    b(5, 13.2, "User receives a suspicious\nhealth message on WhatsApp", "startend")
    a(5, 12.65, 5, 11.9+0.55)
    b(5, 11.6, "User is unsure whether\nthe claim is true", "process")
    a(5, 11.05, 5, 9.9+0.9)
    b(5, 9.5, "Does the user\nverify it?", "decision", w=3.2)
    b(2.2, 7.4, "Ignores it\n(may still believe it)", "bad", w=3.0, h=1.1, fs=8.5)
    b(7.8, 7.4, "Forwards it to others\n(misinfo spreads)", "bad", w=3.0, h=1.1, fs=8.5)
    a(5, 8.6, 2.2, 8.0, "No")
    a(5, 8.6, 7.8, 8.0, "Forward")
    a(5, 8.6, 5, 6.6+0.55, "Search")
    b(5, 6.3, "Manually searches Google or\nsebenarnya.my portal", "process")
    a(5, 5.75, 5, 4.6+0.9)
    b(5, 4.2, "Inconsistent, slow, or no\nMalay health-specific answer", "decision", w=4.4, h=1.0, fs=8.5)
    a(5, 3.3, 5, 2.2+0.55)
    b(5, 1.9, "Health misinformation persists\nand continues to circulate", "bad", w=4.6)
    ax.text(5, 13.85, "Current Manual Verification Process", ha="center", fontsize=12, fontweight="bold")
    fig.savefig(os.path.join(OUT, "fig_current_system.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig); print("wrote fig_current_system.png")


# ─────────────────────── 3. USE CASE DIAGRAM ───────────────────────
def usecase():
    fig, ax = plt.subplots(figsize=(8.5, 6.5), dpi=180)
    ax.set_xlim(0, 14); ax.set_ylim(0, 11); ax.axis("off")

    def actor(x, y, name):
        ax.add_patch(Circle((x, y+1.1), 0.32, fill=False, lw=1.8))         # head
        ax.plot([x, x], [y+0.78, y-0.1], "k-", lw=1.8)                      # body
        ax.plot([x-0.45, x+0.45], [y+0.55, y+0.55], "k-", lw=1.8)          # arms
        ax.plot([x, x-0.4], [y-0.1, y-0.7], "k-", lw=1.8)                   # leg
        ax.plot([x, x+0.4], [y-0.1, y-0.7], "k-", lw=1.8)                   # leg
        ax.text(x, y-1.1, name, ha="center", fontsize=9.5, fontweight="bold")

    def uc(cx, cy, t):
        ax.add_patch(Ellipse((cx, cy), 3.5, 1.05, fc="#DCE6F1", ec="#4472C4", lw=1.5))
        ax.text(cx, cy, t, ha="center", va="center", fontsize=8.7)

    # system boundary
    ax.add_patch(Rectangle((4.3, 0.6), 7.2, 9.8, fill=False, ec="#888888", lw=1.6))
    ax.text(7.9, 10.05, "RapidTruth System", ha="center", fontsize=10, fontweight="bold", color="#555")

    actor(1.6, 5.0, "WhatsApp\nUser")
    actor(12.7, 5.0, "Administrator")

    cases = [
        (7.9, 9.0, "Submit text / image /\nPDF / URL claim"),
        (7.9, 7.6, "Receive verdict &\nTruth Score"),
        (7.9, 6.2, "View evidence\njustification"),
        (7.9, 4.8, "Receive virality alert"),
        (7.9, 3.4, "Process via BERT / RAG /\nFAISS pipeline"),
        (7.9, 2.0, "Manage verified-\nfacts database"),
    ]
    for cx, cy, t in cases:
        uc(cx, cy, t)

    for cx, cy, _ in cases[:5]:
        ax.add_patch(FancyArrowPatch((2.3, 5.0), (cx-1.75, cy), arrowstyle="-",
                     lw=1.1, color="#404040", connectionstyle="arc3,rad=0.02"))
    # admin -> manage db
    ax.add_patch(FancyArrowPatch((12.0, 5.0), (cases[5][0]+1.75, cases[5][1]),
                 arrowstyle="-", lw=1.1, color="#404040"))
    ax.set_title("RapidTruth Use Case Diagram", fontsize=12, fontweight="bold")
    fig.savefig(os.path.join(OUT, "fig_usecase.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig); print("wrote fig_usecase.png")


# ─────────────────────── 4. ERD / DATA MODEL ───────────────────────
def erd():
    fig, ax = plt.subplots(figsize=(8.5, 5.5), dpi=180)
    ax.set_xlim(0, 14); ax.set_ylim(0, 10); ax.axis("off")

    def entity(x, y, title, rows):
        w = 4.6
        rh = 0.62
        h = rh*(len(rows)+1)
        # title bar
        ax.add_patch(Rectangle((x, y), w, rh, fc="#4472C4", ec="black", lw=1.2))
        ax.text(x+w/2, y+rh/2, title, ha="center", va="center", fontsize=10,
                fontweight="bold", color="white")
        # attribute rows
        for i, (attr, key) in enumerate(rows):
            ry = y - (i+1)*rh
            ax.add_patch(Rectangle((x, ry), w, rh, fc="#F7F9FC", ec="black", lw=0.8))
            label = attr
            if key:
                label = key + "  " + attr
            ax.text(x+0.2, ry+rh/2, label, ha="left", va="center", fontsize=8.6,
                    fontweight="bold" if key else "normal")
        return x, y, w, h

    entity(0.8, 8.6, "verified_facts", [
        ("id", "PK"), ("content", ""), ("source", ""),
        ("category", ""), ("language", ""), ("created_at", ""),
    ])
    entity(8.4, 8.6, "message_log", [
        ("id", "PK"), ("sender", ""), ("message_text", ""), ("truth_score", ""),
        ("label", ""), ("is_viral", ""), ("viral_count", ""), ("processed_at", ""),
    ])
    ax.text(7.0, 0.6, "Note: the two tables are independent (no foreign key); message_log records\n"
            "processed messages, verified_facts supplies RAG evidence.",
            ha="center", fontsize=8.2, style="italic", color="#555")
    ax.set_title("RapidTruth Data Model (Entity Tables)", fontsize=12, fontweight="bold")
    fig.savefig(os.path.join(OUT, "fig_erd.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig); print("wrote fig_erd.png")


gantt(); current_system(); usecase(); erd()
print("done")
