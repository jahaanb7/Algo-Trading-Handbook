"""Figures for Chapter 2: order book, candle construction, hourly candle chart, gap vs stop order.
Run: python3 make_ch02.py.  Price paths are SIMULATED (fixed seeds) and labelled as such in the book."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # figs/
INK, ACC, WARN, RULE = "#14213D", "#0B6E4F", "#B3541E", "#C9C5B8"
ACC_L, WARN_L = "#BFE0D3", "#EBCDB9"
plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 10,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": RULE, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
})
def save(fig, name):
    fig.savefig(os.path.join(HERE, name)); plt.close(fig)

def candle(ax, x, o, h, l, c, w=0.6, lw=1.2):
    """One candlestick: thin wick from low to high, body from open to close."""
    up = c >= o
    col = ACC if up else WARN
    ax.plot([x, x], [l, h], color=col, lw=lw, solid_capstyle="butt", zorder=3)
    lo, hi = min(o, c), max(o, c)
    ax.add_patch(Rectangle((x - w / 2, lo), w, max(hi - lo, 1e-9), facecolor=ACC_L if up else WARN_L,
                           edgecolor=col, lw=lw, zorder=4))

# ---------- Fig 2.1: order book ladder, and a 500-share market buy ----------
asks = [(60.10, 200), (60.20, 300), (60.30, 400)]
bids = [(59.90, 300), (59.80, 500), (59.70, 400)]
fig, ax = plt.subplots(figsize=(6.3, 3.5))
ax.grid(axis="x")
ax.grid(axis="y", visible=False)
for p, s in asks:
    took = p in (60.10, 60.20)
    ax.barh(p, s, height=0.075, color=WARN if took else WARN_L, edgecolor=WARN, lw=0.8)
    ax.text(s + 12, p, f"{s} shares", va="center", fontsize=9)
for p, s in bids:
    ax.barh(p, -s, height=0.075, color=ACC_L, edgecolor=ACC, lw=0.8)
    ax.text(-s - 12, p, f"{s} shares", va="center", ha="right", fontsize=9)
ax.axvline(0, color=INK, lw=1)
ax.axhline(60.00, color=INK, ls="--", lw=0.9)
ax.text(-690, 60.012, "mid-price \\$60.00", fontsize=9)
ax.annotate("", xy=(-60, 59.90), xytext=(-60, 60.10), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(-75, 60.055, "spread \\$0.20", fontsize=9, va="center", ha="right")
ax.set_xlim(-700, 700); ax.set_ylim(59.62, 60.38)
ax.set_yticks([59.70, 59.80, 59.90, 60.10, 60.20, 60.30]); ax.set_yticklabels([f"{v:.2f}" for v in (59.70, 59.80, 59.90, 60.10, 60.20, 60.30)])
ax.set_xticks([-500, -250, 0, 250, 500]); ax.set_xticklabels(["500", "250", "0", "250", "500"])
ax.set_xlabel("Shares waiting at each price  (left: buyers' bids,  right: sellers' asks)")
ax.set_ylabel("Price ($)")
ax.text(690, 59.76, "dark orange = eaten by a\n500-share market buy", ha="right", va="center", fontsize=9, color=WARN)
save(fig, "ch02_book.pdf")

# ---------- Fig 2.2: ticks -> one candle ----------
rng = np.random.default_rng(11)
n = 28
steps = rng.normal(0, 0.18, n); steps[0] = 0
ticks = 50 + np.cumsum(steps)
o, h, l, c = ticks[0], ticks.max(), ticks.min(), ticks[-1]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.0), gridspec_kw={"width_ratios": [3, 1.5]}, sharey=True)
a1.plot(range(n), ticks, "o-", color=INK, ms=3.2, lw=0.7)
for x, y, lab, dy in [(0, o, "open", -0.13), (int(np.argmax(ticks)), h, "high", 0.05), (n - 1, c, "close = low", -0.14)]:
    a1.plot(x, y, "o", color=ACC if lab in ("open", "high") else WARN, ms=7, zorder=5)
    a1.text(x, y + dy, lab, ha="center", fontsize=9)
a1.set_ylim(49.15, 50.95); a1.set_xlim(-2, n + 1)
a1.set_xlabel("Individual trades during the hour, in order"); a1.set_ylabel("Price ($)")
candle(a2, 0, o, h, l, c, w=0.5, lw=1.5)
a2.set_xlim(-1.2, 1.1); a2.set_xticks([0]); a2.set_xticklabels(["one hourly\ncandle"]); a2.grid(axis="x", visible=False)
for y, t in [(h, f"high {h:.2f}"), (l, f"low {l:.2f}")]:
    a2.text(0.33, y, t, fontsize=8.5, va="center")
a2.text(0.33, o, f"open {o:.2f}", fontsize=8.5, va="center"); a2.text(-0.33, c, f"close {c:.2f}", fontsize=8.5, va="center", ha="right")
save(fig, "ch02_ticks_to_candle.pdf")

# ---------- Fig 2.3: simulated hourly candles with volume, 8 days ----------
rng = np.random.default_rng(5)
bars_per_day = 7                                      # 09:30-10:30 ... 15:30-16:00 (last is a half-hour bar)
days, price = 8, 60.0
O, H, L, C, V = [], [], [], [], []
for d in range(days):
    price *= np.exp(rng.normal(0, 0.004))             # overnight gap
    for b in range(bars_per_day):
        mins = 30 if b == bars_per_day - 1 else 60
        k = 20 if mins == 60 else 10
        path = price * np.exp(np.cumsum(rng.normal(0, 0.0016 if mins == 60 else 0.0011, k)))
        path = np.concatenate([[price], path])
        O.append(path[0]); H.append(path.max()); L.append(path.min()); C.append(path[-1])
        edge = 1.8 if b in (0, bars_per_day - 1) else 1.0           # busier at the open and close
        V.append(rng.gamma(6, 40) * edge * (mins / 60)); price = path[-1]
fig, (ax, av) = plt.subplots(2, 1, figsize=(6.3, 4.3), sharex=True, gridspec_kw={"height_ratios": [3.4, 1]})
for i in range(len(O)):
    candle(ax, i, O[i], H[i], L[i], C[i], w=0.62, lw=1.0)
    av.bar(i, V[i], width=0.62, color=ACC_L if C[i] >= O[i] else WARN_L, edgecolor=ACC if C[i] >= O[i] else WARN, lw=0.7)
for d in range(1, days):
    for a in (ax, av): a.axvline(d * bars_per_day - 0.5, color=INK, ls=":", lw=0.8)
ax.set_ylabel("Price ($)"); av.set_ylabel("Volume\n(thousand shares)")
av.set_xticks([d * bars_per_day + 3 for d in range(days)]); av.set_xticklabels([f"Day {d + 1}" for d in range(days)])
av.grid(axis="x", visible=False); ax.grid(axis="x", visible=False)
ax.set_xlim(-1, len(O));
ax.plot([], [], color=ACC, lw=6, alpha=.6, label="closed higher than it opened"); ax.plot([], [], color=WARN, lw=6, alpha=.6, label="closed lower than it opened")
ax.legend(frameon=False, loc="lower right", fontsize=9)
save(fig, "ch02_candles.pdf")

# ---------- Fig 2.4: a stop order and an overnight gap ----------
fig, ax = plt.subplots(figsize=(6.3, 3.2))
candle(ax, 0, 51.2, 52.0, 49.8, 50.0, w=0.45, lw=1.5)          # day 1: closes at 50
candle(ax, 1, 44.0, 45.1, 43.2, 44.4, w=0.45, lw=1.5)          # day 2: opens at 44 after bad news
ax.axhline(48, color=INK, ls="--", lw=1); ax.text(1.42, 48.25, "your stop price: \\$48.00", ha="right", fontsize=9)
ax.plot([0.25, 0.75], [50.0, 44.0], color=RULE, ls=":", lw=1.2)
ax.annotate("overnight bad news:\nno trades between\n\\$50 and \\$44", (0.5, 47.0), (0.55, 50.2), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.annotate("your stop sells here,\nnear \\$44, not at \\$48", (1, 44.0), (1.18, 46.0), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=WARN, lw=1))
ax.set_xlim(-0.5, 1.5); ax.set_ylim(42, 53)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Day 1", "Day 2"]); ax.set_ylabel("Price ($)"); ax.grid(axis="x", visible=False)
save(fig, "ch02_gap_stop.pdf")
print("ok", round(o, 2), round(h, 2), round(l, 2), round(c, 2))
