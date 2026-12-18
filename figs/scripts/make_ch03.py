"""Figures for Chapter 3: the path of an order, and what a clearing house does (novation).
Run: python3 make_ch03.py.  Schematic diagrams, no market data."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # figs/
INK, ACC, WARN, RULE = "#14213D", "#0B6E4F", "#B3541E", "#C9C5B8"
ACC_L, WARN_L, PAPER = "#BFE0D3", "#EBCDB9", "#F6F4EE"
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9,
                     "text.color": INK, "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.05})

def box(ax, x, y, w, h, title, sub, fc=PAPER, ec=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", fc=fc, ec=ec, lw=1.0))
    ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=8.8, fontweight="bold")
    ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=7.3, color=INK)

def arrow(ax, x0, y0, x1, y1, color=INK, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=10,
                                 color=color, lw=1.1, linestyle=ls, shrinkA=0, shrinkB=0))

# ---------- Fig 3.1: the path of one order ----------
fig, ax = plt.subplots(figsize=(6.6, 2.1))
ax.set_xlim(0, 100); ax.set_ylim(10, 42); ax.axis("off")
W, H, Y = 14.4, 15, 20
xs = [0, 21.4, 42.8, 64.2, 85.6]
items = [("Your bot", "decides and\nsends an order", ACC_L, ACC),
         ("Broker", "the dockhand", PAPER, INK),
         ("Venue", "exchange or\nmarket maker", PAPER, INK),
         ("Clearing\nhouse", "the clerk between\nbuyer, seller", WARN_L, WARN),
         ("Depository", "warehouse ledger\nof owners", PAPER, INK)]
for x, (t, s, fc, ec) in zip(xs, items):
    box(ax, x, Y, W, H, t, s, fc, ec)
labels = ["order", "routed", "trade", "settle"]
for i in range(4):
    arrow(ax, xs[i] + W, Y + H * 0.5, xs[i + 1], Y + H * 0.5)
    ax.text((xs[i] + W + xs[i + 1]) / 2, Y + H * 0.5 + 2.4, labels[i], ha="center", fontsize=7.3)
# return path: confirmation
arrow(ax, xs[2] + W / 2, Y - 1, xs[0] + W / 2, Y - 1, color=ACC, ls="--")
ax.plot([xs[2] + W / 2] * 2, [Y, Y - 1], color=ACC, lw=1.1)
ax.text((xs[0] + xs[2] + W) / 2, Y - 4.2, "fill confirmation travels back", ha="center", fontsize=8, color=ACC)
# time brace
ax.annotate("", xy=(xs[2] + W, Y + H + 4), xytext=(xs[0], Y + H + 4),
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.text((xs[0] + xs[2] + W) / 2, Y + H + 6.3, "seconds or less: you see a price and a fill", ha="center", fontsize=8)
ax.annotate("", xy=(xs[4] + W, Y + H + 4), xytext=(xs[3], Y + H + 4),
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.text((xs[3] + xs[4] + W) / 2, Y + H + 6.3, "next business day (stocks)", ha="center", fontsize=8)
fig.savefig(os.path.join(HERE, "ch03_order_path.pdf")); plt.close(fig)

# ---------- Fig 3.2: novation, before and after ----------
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.7))
for ax in axes:
    ax.set_xlim(0, 50); ax.set_ylim(-6, 30); ax.axis("off")
ax = axes[0]
ax.text(25, 28, "Without a clearing house", ha="center", fontweight="bold", fontsize=9.5)
box(ax, 0, 10, 14, 9, "Buyer", "", ACC_L, ACC)
box(ax, 36, 10, 14, 9, "Seller", "", WARN_L, WARN)
arrow(ax, 14, 16, 36, 16, style="<|-|>")
ax.text(25, 18.5, "one promise", ha="center", fontsize=8)
ax.text(25, 1.0, "if either side fails,\nthe other is left holding the loss", ha="center", va="top", fontsize=8)
ax = axes[1]
ax.text(25, 28, "With a clearing house", ha="center", fontweight="bold", fontsize=9.5)
box(ax, 0, 10, 12, 9, "Buyer", "", ACC_L, ACC)
box(ax, 38, 10, 12, 9, "Seller", "", WARN_L, WARN)
box(ax, 17, 9, 16, 12, "Clearing\nhouse", "", PAPER, INK)
ax.texts[-2].set_position((25, 17))
arrow(ax, 12, 14.5, 17, 14.5, style="<|-|>"); arrow(ax, 33, 14.5, 38, 14.5, style="<|-|>")
ax.text(25, 1.0, "two promises, each to the clearing house:\nit is buyer to every seller\nand seller to every buyer", ha="center", va="top", fontsize=8)
fig.subplots_adjust(wspace=0.08)
fig.savefig(os.path.join(HERE, "ch03_novation.pdf")); plt.close(fig)
print("ok")
