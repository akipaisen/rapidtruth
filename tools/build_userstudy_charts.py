# -*- coding: utf-8 -*-
"""Generate clean user-study charts from the real Google Form response counts."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
os.makedirs(OUT, exist_ok=True)

TEAL = "#0F766E"; BLUE = "#2563EB"; RED = "#B91C1C"; AMBER = "#D97706"
GREEN = "#15803D"; PURPLE = "#7E22CE"; INK = "#14201E"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.edgecolor": "#888", "axes.linewidth": 0.8})

MSGS = ["Msg 1", "Msg 2", "Msg 3", "Msg 4", "Msg 5", "Msg 6"]

def barlabels(ax, bars):
    for b in bars:
        h = b.get_height()
        if h > 0:
            ax.text(b.get_x()+b.get_width()/2, h+0.08, str(int(h)),
                    ha="center", va="bottom", fontsize=8)

# ---- Fig 5.1 Demographics (two pies) ----
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.2))
ax[0].pie([5,2,2,1], labels=["18–24","25–34","35–44","45+"], autopct="%d%%",
          colors=[BLUE,RED,AMBER,GREEN], startangle=90, textprops={"fontsize":9})
ax[0].set_title("Age range", fontsize=11, color=INK)
ax[1].pie([5,3,2], labels=["Malay","English","Both"], autopct="%d%%",
          colors=[BLUE,RED,AMBER], startangle=90, textprops={"fontsize":9})
ax[1].set_title("Main WhatsApp language", fontsize=11, color=INK)
fig.tight_layout(); fig.savefig(f"{OUT}/us_fig1_demographics.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# ---- Fig 5.2 Pre-check guesses ----
guess = {"True":[4,1,1,0,2,2], "False":[3,7,5,5,3,2], "Not sure":[3,2,4,5,5,6]}
x = np.arange(6); w = 0.26
fig, ax = plt.subplots(figsize=(7.2, 3.4))
b1=ax.bar(x-w, guess["True"], w, label="True", color=BLUE)
b2=ax.bar(x, guess["False"], w, label="False", color=RED)
b3=ax.bar(x+w, guess["Not sure"], w, label="Not sure", color=AMBER)
for b in (b1,b2,b3): barlabels(ax,b)
ax.set_xticks(x); ax.set_xticklabels(MSGS); ax.set_ylabel("Participants"); ax.set_ylim(0,8)
ax.legend(ncol=3, fontsize=9, frameon=False); ax.set_title("Participants' own judgement before using the bot", fontsize=11, color=INK)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/us_fig2_guess.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# ---- Fig 5.3 Bot verdicts ----
bot = {"Real":[7,6,3,2,2,4], "Fake":[3,4,7,7,8,6], "Uncertain":[0,0,0,1,0,0]}
fig, ax = plt.subplots(figsize=(7.2, 3.4))
b1=ax.bar(x-w, bot["Real"], w, label="Real", color=BLUE)
b2=ax.bar(x, bot["Fake"], w, label="Fake", color=RED)
b3=ax.bar(x+w, bot["Uncertain"], w, label="Uncertain", color=AMBER)
for b in (b1,b2,b3): barlabels(ax,b)
ax.set_xticks(x); ax.set_xticklabels(MSGS); ax.set_ylabel("Participants"); ax.set_ylim(0,9)
ax.legend(ncol=3, fontsize=9, frameon=False); ax.set_title("Verdict returned by the bot (as recorded by participants)", fontsize=11, color=INK)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/us_fig3_botsaid.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# ---- Fig 5.4 Share intention ----
share = {"Yes":[8,10,8,7,8,8], "No":[2,0,2,3,2,2]}
w2 = 0.35
fig, ax = plt.subplots(figsize=(7.2, 3.2))
b1=ax.bar(x-w2/2, share["Yes"], w2, label="Yes", color=BLUE)
b2=ax.bar(x+w2/2, share["No"], w2, label="No", color=RED)
for b in (b1,b2): barlabels(ax,b)
ax.set_xticks(x); ax.set_xticklabels(MSGS); ax.set_ylabel("Participants"); ax.set_ylim(0,11)
ax.legend(ncol=2, fontsize=9, frameon=False); ax.set_title("Would you share the message after checking?", fontsize=11, color=INK)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/us_fig4_share.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# ---- Fig 5.5 Likert construct means ----
constructs = ["Overall\nsatisfaction","UI / UX","Accuracy","Trust","Evidence","Ease of use"]
means = [4.50, 4.30, 4.25, 4.20, 4.20, 4.20]
fig, ax = plt.subplots(figsize=(7.2, 3.4))
bars = ax.barh(constructs, means, color=TEAL)
for b,m in zip(bars,means):
    ax.text(m+0.03, b.get_y()+b.get_height()/2, f"{m:.2f}", va="center", fontsize=9, color=INK)
ax.set_xlim(0,5); ax.set_xlabel("Mean rating (1 = Strongly Disagree … 5 = Strongly Agree)")
ax.set_title("Mean participant ratings by construct (n = 10)", fontsize=11, color=INK)
ax.axvline(3, color="#bbb", ls="--", lw=0.8)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.invert_yaxis()
fig.tight_layout(); fig.savefig(f"{OUT}/us_fig5_likert.png", dpi=150, bbox_inches="tight"); plt.close(fig)

print("charts written to", OUT)
