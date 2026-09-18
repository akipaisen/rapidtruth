# -*- coding: utf-8 -*-
"""Deployment diagram for RapidTruth (Cloud API architecture)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
OUT=r"C:\Users\Admin\Documents\RapidTruth\diagrams\deployment.png"
TEAL="#0F766E"; INK="#14201E"; LIGHT="#E8F2F0"; WHITE="#FFFFFF"

fig,ax=plt.subplots(figsize=(9,4.2)); ax.set_xlim(0,100); ax.set_ylim(0,52); ax.axis("off")

def box(x,y,w,h,text,fc=WHITE,ec=TEAL,fs=10,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.4,rounding_size=1.5",
        fc=fc,ec=ec,lw=1.6))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,color=INK,
        fontweight="bold" if bold else "normal",wrap=True)
def arrow(x1,y1,x2,y2,style="-",color=TEAL):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=16,
        lw=1.6,color=color,linestyle=style,shrinkA=2,shrinkB=2))

# nodes
box(2,22,17,10,"User's\nWhatsApp",LIGHT,TEAL,10,True)
box(24,22,20,10,"Meta WhatsApp\nBusiness Cloud API",WHITE,TEAL,9)
box(49,22,17,10,"Cloudflare\nTunnel\n(public URL)",WHITE,TEAL,9)
# backend container
ax.add_patch(FancyBboxPatch((70,6),28,40,boxstyle="round,pad=0.4,rounding_size=1.5",
    fc="#F5F8F7",ec=INK,lw=1.4,linestyle="--"))
ax.text(84,43,"FastAPI Backend (Docker)",ha="center",va="center",fontsize=9,fontweight="bold",color=INK)
box(72.5,31,23,8,"BERT Classifier\n(Truth Score / verdict)",WHITE,TEAL,8)
box(72.5,20,23,8,"RAG + PostgreSQL\n(verified facts)",WHITE,TEAL,8)
box(72.5,9,23,8,"FAISS\n(virality check)",WHITE,TEAL,8)

# forward arrows
arrow(19,27,24,27); arrow(44,27,49,27); arrow(66,27,72.5,27)
# return arrow (dashed) back to user
arrow(70,12,10.5,22,style=(0,(4,3)),color="#B45309")
ax.text(40,10,"reply: verdict + Truth Score + evidence",ha="center",fontsize=8,
        color="#B45309",style="italic")

fig.tight_layout()
fig.savefig(OUT,dpi=150,bbox_inches="tight"); print("saved",OUT)
