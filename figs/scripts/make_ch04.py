"""Figures for Chapter 4: a 2-for-1 split (unadjusted vs adjusted candles) and an ex-dividend gap.
Run: python3 make_ch04.py.  Price paths are SIMULATED (fixed seeds) and labelled as such in the book."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INK, ACC, WARN, RULE = "#14213D", "#0B6E4F", "#B3541E", "#C9C5B8"
ACC_L, WARN_L = "#BFE0D3", "#EBCDB9"
plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 10,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": RULE, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
})

def candle(ax, x, o, h, l, c, w=0.6, lw=1.2):
    up = c >= o
    col = ACC if up else WARN
    ax.plot([x, x], [l, h], color=col, lw=lw, solid_capstyle="butt", zorder=3)
    lo, hi = min(o, c), max(o, c)
    ax.add_patch(Rectangle((x - w / 2, lo), w, max(hi - lo, 1e-9), facecolor=ACC_L if up else WARN_L,
                           edgecolor=col, lw=lw, zorder=4))

def bars(n, start, vol, seed, jumps=None):
    """Simulated daily OHLC. jumps = {day_index: dollar change applied to the open}."""
    rng = np.random.default_rng(seed)
    out, prev = [], start
    for i in range(n):
        o = prev + (jumps or {}).get(i, 0.0)
        c = o * np.exp(rng.normal(0, vol))
        h = max(o, c) * (1 + abs(rng.normal(0, vol / 2)))
        l = min(o, c) * (1 - abs(rng.normal(0, vol / 2)))
        out.append([o, h, l, c]); prev = c
    return np.array(out)

# ---------- Fig 4.1: 2-for-1 split ----------
raw = bars(24, 200.0, 0.012, 7)
split_day = 12
unadj = raw.copy()
unadj[split_day:] = raw[split_day:] / 2.0          # shares trade at half price from split day onward
# make the split day open continuous in *value*: open = half of the previous close
unadj[split_day, 0] = raw[split_day - 1, 3] / 2.0
adj = unadj.copy(); adj[:split_day] = unadj[:split_day] / 2.0  # adjust the past to today's share count
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.9), sharex=True)
for ax, data, title in ((axes[0], unadj, "Raw prices"), (axes[1], adj, "Split-adjusted prices")):
    for i, (o, h, l, c) in enumerate(data):
        candle(ax, i, o, h, l, c, w=0.62, lw=1.0)
    ax.axvline(split_day - 0.5, color=INK, ls="--", lw=0.9)
    ax.set_title(title, fontsize=10, fontweight="bold", color=INK)
    ax.set_xlabel("trading day"); ax.margins(x=0.03)
axes[0].set_ylabel("price per share (\\$)")
axes[0].annotate("2-for-1 split:\nlooks like a 50% crash", xy=(split_day - 0.5, unadj[split_day - 1, 3] * 0.75),
                 xytext=(0.04, 0.12), textcoords="axes fraction", fontsize=8, ha="left")
fig.subplots_adjust(wspace=0.22)
fig.savefig(os.path.join(HERE, "ch04_split.pdf")); plt.close(fig)

# ---------- Fig 4.2: ex-dividend date ----------
div, exd = 1.00, 6
b = bars(12, 100.0, 0.006, 11, jumps={exd: -div})
fig, ax = plt.subplots(figsize=(6.3, 2.8))
for i, (o, h, l, c) in enumerate(b):
    candle(ax, i, o, h, l, c)
ax.axvline(exd - 0.5, color=INK, ls="--", lw=0.9)
ax.annotate("", xy=(exd - 0.5, b[exd, 0]), xytext=(exd - 0.5, b[exd - 1, 3]),
            arrowprops=dict(arrowstyle="<->", color=WARN, lw=1.3))
ax.text(exd - 0.2, (b[exd, 0] + b[exd - 1, 3]) / 2 + 0.55,
        "dividend of \\$1.00 goes to\nthose who owned it before\nthis day; price opens lower",
        fontsize=8.5, va="bottom", ha="left")
ax.text(exd - 0.68, b[:, 2].min() + 0.5, "ex-dividend date", fontsize=8.5, ha="center", va="bottom", style="italic", rotation=90)
ax.set_xlabel("trading day"); ax.set_ylabel("price per share (\\$)"); ax.margins(x=0.03)
fig.savefig(os.path.join(HERE, "ch04_exdiv.pdf")); plt.close(fig)
print("ok")
