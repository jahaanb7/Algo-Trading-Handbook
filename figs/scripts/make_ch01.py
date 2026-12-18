"""Figures for Chapter 1. Run: python3 figs/scripts/make_ch01.py   (writes PDFs into figs/).
Everything here is computed from the numbers stated in the chapter; seeds are fixed."""
import os, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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

# ---------- Fig 1: six buyers, six sellers, price 60 ----------
buyers = [90, 80, 70, 60, 50, 40]      # most each buyer will pay
sellers = [30, 40, 50, 60, 70, 80]     # least each seller will accept
P = 60
fig, ax = plt.subplots(figsize=(6.3, 3.3))
x = np.arange(1, 7)
for i in range(6):
    if buyers[i] >= P:
        ax.bar(x[i] - 0.2, buyers[i] - P, bottom=P, width=0.38, color=ACC_L, edgecolor=ACC, lw=0.8)
    if sellers[i] <= P:
        ax.bar(x[i] + 0.2, P - sellers[i], bottom=sellers[i], width=0.38, color=WARN_L, edgecolor=WARN, lw=0.8)
ax.step(x, buyers, where="mid", color=ACC, lw=1.6)
ax.plot(x, buyers, "o", color=ACC, ms=5, label="Buyers: most they will pay")
ax.step(x, sellers, where="mid", color=WARN, lw=1.6)
ax.plot(x, sellers, "o", color=WARN, ms=5, label="Sellers: least they will accept")
ax.axhline(P, color=INK, ls="--", lw=1)
ax.text(6.45, P + 2, "agreed price = 60", ha="right", fontsize=9)
ax.set_xlabel("Trade number (buyers sorted high to low, sellers low to high)")
ax.set_ylabel("Price ($ per share)")
ax.set_xlim(0.4, 6.6); ax.set_ylim(20, 100)
ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(1.0, 1.0), fontsize=9)
save(fig, "ch01_stairs.pdf")

# ---------- Fig 2: linear supply and demand, demand shifts ----------
Q = np.linspace(0, 80, 200)
fig, ax = plt.subplots(figsize=(6.3, 3.3))
ax.plot(Q, (100 - Q) / 2, color=ACC, lw=2, label=r"Demand before news: $Q=100-2P$")
ax.plot(Q, (130 - Q) / 2, color=ACC, lw=2, ls="--", label=r"Demand after good news: $Q=130-2P$")
ax.plot(Q, Q - 10, color=WARN, lw=2, label=r"Supply: $Q=10+P$")
for (q, p, t, tx, ty) in [(40, 30, "before news: (40, \\$30)", 44, 9), (50, 40, "after news: (50, \\$40)", 44, 58)]:
    ax.plot(q, p, "o", color=INK, ms=6)
    ax.annotate(t, (q, p), (tx, ty), fontsize=9, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8),
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"))
ax.annotate("", xy=(50, 40), xytext=(40, 30), arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
ax.set_xlabel("Quantity traded"); ax.set_ylabel("Price ($)")
ax.set_xlim(0, 80); ax.set_ylim(0, 88)
ax.legend(frameon=False, fontsize=9, loc="upper center", ncol=1)
save(fig, "ch01_shift.pdf")

# ---------- Fig 3: zero-intelligence double auction ----------
rng = np.random.default_rng(7)
vals = np.linspace(100, 10, 20)        # buyer values
costs = np.linspace(10, 100, 20)       # seller costs
PMIN, PMAX = 1, 110
def day():
    b, s = list(vals), list(costs)
    best_bid = None; best_ask = None   # (price, trader index)
    trades = []
    for _ in range(4000):
        if not b or not s: break
        if rng.random() < 0.5:         # a buyer speaks
            i = rng.integers(len(b)); bid = rng.uniform(PMIN, b[i])
            if best_ask is not None and bid >= best_ask[0]:
                trades.append((best_ask[0], b[i], s[best_ask[1]]))
                bi, si = i, best_ask[1]; b.pop(bi); s.pop(si)
                best_bid = best_ask = None
            elif best_bid is None or bid > best_bid[0]:
                best_bid = (bid, i)
        else:                          # a seller speaks
            j = rng.integers(len(s)); ask = rng.uniform(s[j], PMAX)
            if best_bid is not None and ask <= best_bid[0]:
                trades.append((best_bid[0], b[best_bid[1]], s[j]))
                bi, si = best_bid[1], j; b.pop(bi); s.pop(si)
                best_bid = best_ask = None
            elif best_ask is None or ask < best_ask[0]:
                best_ask = (ask, j)
        # quotes refer to list positions; clear them whenever the lists change shape
    return trades
all_prices, day_marks, surplus, n_trades = [], [], 0.0, 0
for d in range(8):
    t = day(); day_marks.append(len(all_prices)); all_prices += [p for p, _, _ in t]
    surplus += sum(v - c for _, v, c in t); n_trades += len(t)
# maximum possible surplus per day: trade every pair where value >= cost
max_s = sum(v - c for v, c in zip(sorted(vals, reverse=True), sorted(costs)) if v >= c) * 8
eq_price = 55.0
fig, ax = plt.subplots(figsize=(6.3, 3.0))
ax.plot(range(len(all_prices)), all_prices, "o-", color=INK, ms=3, lw=0.6)
ax.axhline(eq_price, color=ACC, lw=1.6)
for m in day_marks[1:]: ax.axvline(m - 0.5, color=RULE, lw=0.8)
ax.text(1, 103, "green line = equilibrium price, $55", ha="left", color=ACC, fontsize=9)
ax.set_xlabel("Trade number (vertical lines separate trading days)"); ax.set_ylabel("Price ($)")
ax.set_ylim(0, 110)
save(fig, "ch01_zero_intel.pdf")
json.dump({"mean_price": float(np.mean(all_prices)), "sd_price": float(np.std(all_prices)),
           "n_trades": n_trades, "efficiency": float(surplus / max_s),
           "first_day_sd": float(np.std(all_prices[:day_marks[1]])) if len(day_marks) > 1 else None},
          open(os.path.join(HERE, "ch01_zero_intel_stats.json"), "w"), indent=1)

# ---------- Fig 4: wisdom of crowds and correlated errors ----------
n = np.unique(np.logspace(0, 3, 120).astype(int)); sigma = 10
fig, ax = plt.subplots(figsize=(6.3, 3.2))
for rho, col, ls in [(0.0, ACC, "-"), (0.1, INK, "-"), (0.3, WARN, "-"), (0.5, WARN, "--")]:
    ax.plot(n, sigma * np.sqrt(rho + (1 - rho) / n), color=col, ls=ls, lw=1.8, label=rf"correlation $\rho={rho}$")
ax.set_xscale("log"); ax.set_xlabel("Number of traders averaged, n"); ax.set_ylabel("Typical error of the average ($)")
ax.set_ylim(0, 10.5); ax.legend(frameon=False, fontsize=9)
save(fig, "ch01_crowd.pdf")
print("ok")
