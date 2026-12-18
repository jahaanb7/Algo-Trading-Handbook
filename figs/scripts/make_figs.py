"""All figure code for the handbook (one file). Run: python3 make_figs.py   (data in figures are SIMULATED or illustrative and labelled so in the book)

Chapter 5 figure: what is left of a $1,000 trading gain under three tax treatments.
HYPOTHETICAL marginal tax rate of 30% (not the user's). Run: python3 make_ch05.py"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INK, ACC, WARN, RULE = "#14213D", "#0B6E4F", "#B3541E", "#C9C5B8"
ACC_L, WARN_L = "#BFE0D3", "#EBCDB9"
plt.rcParams.update({"font.family": "STIXGeneral", "font.size": 10, "text.color": INK,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": RULE,
    "grid.linewidth": 0.5, "axes.axisbelow": True, "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05})
rate, gain = 0.30, 1000.0
cases = [("Gain inside a TFSA\n(treated as investing)", 0.0),
         ("Capital gain,\ntaxable account", gain * 0.5 * rate),
         ("Business income\n(taxable account or TFSA)", gain * rate)]
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.grid(axis="x", visible=False)
for i, (name, tax) in enumerate(cases):
    keep = gain - tax
    ax.bar(i, keep, color=ACC_L, edgecolor=ACC, lw=1, width=0.55)
    ax.bar(i, tax, bottom=keep, color=WARN_L, edgecolor=WARN, lw=1, width=0.55)
    ax.text(i, keep / 2, f"keep\n\\${keep:,.0f}", ha="center", va="center", fontsize=9)
    if tax > 0:
        ax.text(i, keep + tax / 2, f"tax \\${tax:,.0f}", ha="center", va="center", fontsize=9)
ax.set_xticks(range(3)); ax.set_xticklabels([c[0] for c in cases], fontsize=9)
ax.set_ylabel("dollars of a \\$1,000 gain"); ax.set_ylim(0, 1080)
fig.savefig(os.path.join(HERE, "ch05_tax.pdf")); plt.close(fig)

# ======================= Part II figures (Chapters 6-11), SIMULATED data =======================
import numpy as np
from scipy import stats
plt.rcParams.update({"mathtext.fontset": "stix"})
def save(fig, n): fig.savefig(os.path.join(HERE, n)); plt.close(fig)

# ---- Ch 6: simple vs log return, and the +50% / -50% trap ----
R = np.linspace(-0.5, 1.0, 300)
fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.8), gridspec_kw={"width_ratios": [1.15, 1]})
a.plot(R * 100, R * 100, color=RULE, lw=1.5, ls="--", label="log return = simple return")
a.plot(R * 100, np.log1p(R) * 100, color=ACC, lw=2, label=r"log return $\ln(1+R)$")
a.set_xlabel("simple return R (%)"); a.set_ylabel("log return (%)"); a.legend(frameon=False, fontsize=8.5, loc="upper left")
a.annotate("close to each other\nnear zero", xy=(0, 0), xytext=(18, -32), fontsize=8.5, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
steps = ["start", "+50%", "-50%"]; vals = [100, 150, 75]
cols = [ACC_L, ACC_L, WARN_L]; edges = [ACC, ACC, WARN]
b.grid(axis="x", visible=False)
for i, (v, c, e) in enumerate(zip(vals, cols, edges)):
    b.bar(i, v, color=c, edgecolor=e, lw=1, width=0.6); b.text(i, v + 4, f"\\${v}", ha="center", fontsize=9)
b.set_xticks(range(3)); b.set_xticklabels(steps); b.set_ylim(0, 175); b.set_ylabel("value of \\$100 (\\$)")
fig.subplots_adjust(wspace=0.32); save(fig, "ch06_returns.pdf")

# ---- Ch 7: normal vs fat-tailed ----
rng = np.random.default_rng(3)
df = 3
x = np.linspace(-8, 8, 800)
t_sc = 1 / np.sqrt(df / (df - 2))               # unit-variance Student t
fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.8))
a.plot(x, stats.norm.pdf(x), color=ACC, lw=2, label="normal")
a.plot(x, stats.t.pdf(x / t_sc, df) / t_sc, color=WARN, lw=2, label=r"fat-tailed (Student $t$, 3 d.f.)")
a.set_xlim(-6, 6); a.set_xlabel("standardized return (in standard deviations)"); a.set_ylabel("density"); a.legend(frameon=False, fontsize=8.5, loc="upper left")
a.set_title("The whole curve", fontsize=10, fontweight="bold")
b.semilogy(x[x > 2], 2 * stats.norm.sf(x[x > 2]) , color=ACC, lw=2)
b.semilogy(x[x > 2], 2 * stats.t.sf(x[x > 2] / t_sc, df), color=WARN, lw=2)
b.set_xlim(2, 8); b.set_xlabel("size of move, k standard deviations"); b.set_ylabel("chance of a move beyond \u00b1k")
b.set_title("The tails, log scale", fontsize=10, fontweight="bold")
b.text(5.1, 2 * stats.norm.sf(5) * 3.2, "normal", color=ACC, fontsize=9); b.text(5.9, 2 * stats.t.sf(5.9 / t_sc, df) * 3, "fat-tailed", color=WARN, fontsize=9)
fig.subplots_adjust(wspace=0.38); save(fig, "ch07_tails.pdf")

# ---- Ch 8: best of N random strategies ----
rng = np.random.default_rng(8)
years, days = 5, 252 * 5
Ns = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
best = []
for N in Ns:
    m = []
    for _ in range(300):
        r = rng.normal(0, 0.01, (N, days))
        sr = r.mean(1) / r.std(1) * np.sqrt(252)
        m.append(sr.max())
    best.append(np.percentile(m, [10, 50, 90]))
best = np.array(best)
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.fill_between(Ns, best[:, 0], best[:, 2], color=WARN_L, alpha=0.9, label="middle 80% of outcomes")
ax.plot(Ns, best[:, 1], color=WARN, lw=2, marker="o", ms=4, label="typical best strategy")
ax.axhline(0, color=INK, lw=0.8)
ax.set_xscale("log"); ax.set_xlabel("number of strategies tried (all of them pure noise)"); ax.set_ylabel("best annualized Sharpe ratio\nover 5 simulated years")
ax.legend(frameon=False, fontsize=8.5, loc="upper left"); save(fig, "ch08_bestofn.pdf")

# ---- Ch 9: volatility clustering (GARCH(1,1) simulation) ----
rng = np.random.default_rng(9)
n, om, al, be = 1500, 2e-6, 0.10, 0.88
r = np.zeros(n); s2 = np.zeros(n); s2[0] = om / (1 - al - be)
for t in range(1, n):
    s2[t] = om + al * r[t - 1] ** 2 + be * s2[t - 1]
    r[t] = np.sqrt(s2[t]) * rng.standard_normal()
def acf(x, L):
    x = x - x.mean(); d = (x * x).sum(); return np.array([(x[:-k] * x[k:]).sum() / d for k in range(1, L + 1)])
fig = plt.figure(figsize=(6.6, 3.9))
g = fig.add_gridspec(2, 2, height_ratios=[1.1, 1], hspace=0.55, wspace=0.28)
a = fig.add_subplot(g[0, :]); a.plot(r * 100, color=INK, lw=0.5); a.set_ylabel("daily return (%)"); a.set_xlabel("day")
a.set_title("Simulated returns: calm stretches and stormy stretches", fontsize=10, fontweight="bold")
L = 30
for j, (series, name, col) in enumerate([(r, "returns", ACC), (r ** 2, "squared returns (size of moves)", WARN)]):
    ax = fig.add_subplot(g[1, j]); ac = acf(series, L)
    ax.bar(range(1, L + 1), ac, color=col, width=0.7)
    ci = 1.96 / np.sqrt(n); ax.axhline(ci, color=INK, ls="--", lw=0.8); ax.axhline(-ci, color=INK, ls="--", lw=0.8)
    ax.set_ylim(-0.1, 0.4); ax.set_xlabel("lag (days)"); ax.set_ylabel("autocorrelation"); ax.set_title(name, fontsize=9.5, fontweight="bold")
save(fig, "ch09_clusters.pdf")

# ---- Ch 10: geometric Brownian motion fan ----
rng = np.random.default_rng(10)
mu, sg, T, nst, npath = 0.10, 0.20, 5.0, 252 * 5, 4000
dt = T / nst
Z = rng.standard_normal((npath, nst))
logS = np.cumsum((mu - 0.5 * sg ** 2) * dt + sg * np.sqrt(dt) * Z, axis=1)
S = 100 * np.exp(np.hstack([np.zeros((npath, 1)), logS])); tt = np.linspace(0, T, nst + 1)
fig, ax = plt.subplots(figsize=(6.3, 3.1))
for k in range(25): ax.plot(tt, S[k], color=INK, lw=0.5, alpha=0.45)
q = np.percentile(S, [10, 50, 90], axis=0)
ax.fill_between(tt, q[0], q[2], color=ACC_L, alpha=0.55, zorder=0)
ax.plot(tt, q[1], color=ACC, lw=2, label="median path (grows at $\\mu-\\sigma^2/2=8\\%$)")
ax.plot(tt, 100 * np.exp(mu * tt), color=WARN, lw=2, ls="--", label="average (grows at $\\mu=10\\%$)")
ax.set_xlabel("years"); ax.set_ylabel("price (\\$), starts at 100"); ax.legend(frameon=False, fontsize=8.5, loc="upper left")
save(fig, "ch10_gbm.pdf")

# ---- Ch 11: gradient descent on a bowl ----
A = np.array([[3.0, 1.0], [1.0, 1.0]]); bvec = np.array([0.0, 0.0])
f = lambda p: 0.5 * p @ A @ p
g_ = lambda p: A @ p
fig, ax = plt.subplots(figsize=(4.6, 3.3))
xs, ys = np.meshgrid(np.linspace(-2.2, 2.2, 200), np.linspace(-2.2, 2.2, 200))
Zf = 0.5 * (A[0, 0] * xs ** 2 + 2 * A[0, 1] * xs * ys + A[1, 1] * ys ** 2)
ax.contour(xs, ys, Zf, levels=[0.3, 0.8, 1.6, 2.8, 4.2], colors=[RULE] * 5, linewidths=1)
for lr, col, name in [(0.12, ACC, "step size 0.12"), (0.50, WARN, "step size 0.50 (zigzags)")]:
    p = np.array([-1.9, 1.6]); path = [p.copy()]
    for _ in range(14):
        p = p - lr * g_(p); path.append(p.copy())
    path = np.array(path); ax.plot(path[:, 0], path[:, 1], "-o", color=col, ms=3, lw=1.3, label=name)
ax.plot(0, 0, "*", color=INK, ms=11, zorder=5); ax.text(0.12, -0.28, "minimum", fontsize=8.5)
ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.3, 2.3); ax.set_aspect("equal"); ax.set_xlabel("parameter 1"); ax.set_ylabel("parameter 2")
ax.legend(frameon=True, facecolor="white", edgecolor=RULE, fontsize=8, loc="lower right"); save(fig, "ch11_descent.pdf")
print("ok")

# ======================= Part III figures (Chapters 12-20) =======================
from math import erf, sqrt, exp, log, pi
from scipy.stats import norm
def bsp(S, K, T, r, s, cp="c"):
    S = np.asarray(S, float); d1 = (np.log(S / K) + (r + s * s / 2) * T) / (s * np.sqrt(T)); d2 = d1 - s * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2) if cp == "c" else K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
def greeks(S, K, T, r, s):
    S = np.asarray(S, float); d1 = (np.log(S / K) + (r + s * s / 2) * T) / (s * np.sqrt(T)); d2 = d1 - s * np.sqrt(T)
    return dict(delta=norm.cdf(d1), gamma=norm.pdf(d1) / (S * s * np.sqrt(T)), vega=S * norm.pdf(d1) * np.sqrt(T) / 100,
                theta=(-S * norm.pdf(d1) * s / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365)
def zero_line(ax): ax.axhline(0, color=INK, lw=0.8)
def pl_panel(ax, S, pl, title, color=ACC):
    ax.plot(S, pl, color=color, lw=2); zero_line(ax)
    ax.fill_between(S, pl, 0, where=pl >= 0, color=ACC_L, alpha=0.8); ax.fill_between(S, pl, 0, where=pl < 0, color=WARN_L, alpha=0.9)
    ax.set_title(title, fontsize=9.5, fontweight="bold"); ax.set_xlabel("price at expiry (\\$)")
S = np.linspace(70, 130, 300)

# ---- Ch 13: four basic payoffs ----
fig, axs = plt.subplots(2, 2, figsize=(6.6, 4.6), sharex=True)
K, prem = 100, 4.0
pl_panel(axs[0, 0], S, np.maximum(S - K, 0) - prem, "Buy a call (strike 100, cost \\$4)")
pl_panel(axs[0, 1], S, np.maximum(K - S, 0) - prem, "Buy a put (strike 100, cost \\$4)")
pl_panel(axs[1, 0], S, prem - np.maximum(S - K, 0), "Sell a call (strike 100, receive \\$4)")
pl_panel(axs[1, 1], S, prem - np.maximum(K - S, 0), "Sell a put (strike 100, receive \\$4)")
for a in axs[:, 0]: a.set_ylabel("profit per share (\\$)")
for a in axs.flat: a.set_ylim(-28, 28); a.axvline(K, color=RULE, lw=0.8, ls="--")
for a in axs[0]: a.set_xlabel("")
axs[0, 0].annotate("breakeven 104", (104, 0), (106, -22), fontsize=8, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
axs[0, 1].annotate("breakeven 96", (96, 0), (79, -22), fontsize=8, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
axs[1, 0].annotate("breakeven 104", (104, 0), (107, 15), fontsize=8, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
axs[1, 1].annotate("breakeven 96", (96, 0), (72, 15), fontsize=8, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
fig.subplots_adjust(hspace=0.35, wspace=0.12); save(fig, "ch13_payoffs.pdf")

# ---- Ch 14: one-step tree + option value vs spot ----
fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"width_ratios": [1, 1.15]})
a.axis("off"); a.set_xlim(0, 10); a.set_ylim(0, 10)
for (x, y, t, c) in [(1.2, 5, "\\$100\nnow", ACC_L), (7.6, 8, "\\$110\ncall = \\$10", ACC_L), (7.6, 2, "\\$90\ncall = \\$0", WARN_L)]:
    a.add_patch(plt.Rectangle((x - 1.1, y - 1.0), 2.2 if x < 5 else 2.6, 2.0, fc=c, ec=INK, lw=1)); a.text(x + (0 if x < 5 else 0.2), y, t, ha="center", va="center", fontsize=8.5)
a.annotate("", (6.4, 7.6), (2.4, 5.5), arrowprops=dict(arrowstyle="-|>", color=INK)); a.annotate("", (6.4, 2.4), (2.4, 4.5), arrowprops=dict(arrowstyle="-|>", color=INK))
a.text(3.2, 7.6, "up (prob. q)", fontsize=8, ha="center"); a.text(3.2, 2.2, "down (prob. 1 \u2212 q)", fontsize=8, ha="center")
a.set_title("One step (strike 100)", fontsize=9.5, fontweight="bold")
Sx = np.linspace(60, 140, 300)
for T, col, lab in [(0.02, WARN, "2 weeks left"), (0.25, ACC, "3 months left"), (1.0, INK, "1 year left")]:
    b.plot(Sx, bsp(Sx, 100, T, 0.04, 0.2), color=col, lw=1.8, label=lab)
b.plot(Sx, np.maximum(Sx - 100, 0), color=RULE, lw=2, ls="--", label="value at expiry")
b.set_xlabel("stock price (\\$)"); b.set_ylabel("call value (\\$)"); b.legend(frameon=False, fontsize=8, loc="upper left"); b.set_ylim(-1, 42)
b.set_title("Black\u2013Scholes call value (20% vol.)", fontsize=9.5, fontweight="bold")
fig.subplots_adjust(wspace=0.22); save(fig, "ch14_pricing.pdf")

# ---- Ch 15: the Greeks ----
Sg = np.linspace(75, 125, 300)
fig, axs = plt.subplots(2, 2, figsize=(6.6, 4.4), sharex=True)
for T, col, lab in [(0.5, INK, "6 months"), (0.08, ACC, "1 month"), (0.02, WARN, "1 week")]:
    g = greeks(Sg, 100, T, 0.04, 0.2)
    axs[0, 0].plot(Sg, g["delta"], color=col, lw=1.8, label=lab); axs[0, 1].plot(Sg, g["gamma"], color=col, lw=1.8)
    axs[1, 0].plot(Sg, g["theta"], color=col, lw=1.8); axs[1, 1].plot(Sg, g["vega"], color=col, lw=1.8)
for a, t, y in zip(axs.flat, ["Delta", "Gamma", "Theta (per day)", "Vega (per 1 vol. point)"], ["\\$ per \\$1 move", "change in delta per \\$1", "\\$ per day", "\\$ per 1% vol."]):
    a.set_title(t, fontsize=9.5, fontweight="bold"); a.set_ylabel(y, fontsize=8.5); a.axvline(100, color=RULE, lw=0.8, ls="--")
axs[0, 0].legend(frameon=False, fontsize=8, loc="upper left", title="time to expiry", title_fontsize=8)
axs[1, 0].set_xlabel("stock price (\\$)"); axs[1, 1].set_xlabel("stock price (\\$)")
fig.subplots_adjust(hspace=0.35, wspace=0.34); save(fig, "ch15_greeks.pdf")

# ---- Ch 16: skew and term structure (ILLUSTRATIVE shapes) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.8))
k = np.linspace(80, 120, 100)
a.plot(k, 20 - 0.28 * (k - 100) + 0.012 * (k - 100) ** 2, color=WARN, lw=2, label="stock index (skew)")
a.plot(k, 30 + 0.0 * (k - 100) + 0.018 * (k - 100) ** 2, color=ACC, lw=2, label="single stock (smile)")
a.axhline(20, color=INK, ls="--", lw=0.9); a.text(120, 15.2, "dashed: the flat 20% that\nBlack\u2013Scholes assumes", fontsize=7.8, color=INK, ha="right"); a.set_ylim(13, 46)
a.set_xlabel("strike as % of today's price"); a.set_ylabel("implied volatility (%)"); a.legend(frameon=False, fontsize=8, loc="upper center", ncol=1)
a.set_title("Across strikes", fontsize=9.5, fontweight="bold")
T = np.array([1, 2, 3, 6, 9, 12, 18, 24])
b.plot(T, 15 + 5 * (1 - np.exp(-T / 8)), color=ACC, lw=2, marker="o", ms=3.5, label="calm market: rising")
b.plot(T, 18 + 22 * np.exp(-T / 2.0) , color=WARN, lw=2, marker="o", ms=3.5, label="stressed market: falling")
b.set_xlabel("months to expiry"); b.set_ylabel("implied volatility (%)"); b.legend(frameon=False, fontsize=8, loc="upper right")
b.set_title("Across expiries", fontsize=9.5, fontweight="bold")
fig.subplots_adjust(wspace=0.3); save(fig, "ch16_smile.pdf")

# ---- Ch 17: defined-risk strategies ----
fig, axs = plt.subplots(2, 3, figsize=(6.8, 4.4), sharex=True)
C = lambda K: np.maximum(S - K, 0); P = lambda K: np.maximum(K - S, 0)
specs = [("Long call\n(buy 100 call, pay 4.5)", C(100) - 4.5),
         ("Bull call spread\n(buy 100c, sell 110c, pay 3.4)", C(100) - C(110) - 3.4),
         ("Bull put spread\n(sell 95p, buy 90p, get 1.0)", 1.0 - (P(95) - P(90))),
         ("Iron condor\n(sell 95p/105c, buy 90p/110c, get 2.3)", 2.3 - (P(95) - P(90)) - (C(105) - C(110))),
         ("Covered call\n(own stock at 100, sell 105c, get 2.4)", (S - 100) + 2.4 - C(105)),
         ("Cash-secured put\n(sell 95p, get 1.6)", 1.6 - P(95))]
for a, (t, pl) in zip(axs.flat, specs):
    pl_panel(a, S, pl, t); a.title.set_fontsize(8.2); a.set_xlabel(""); a.set_ylim(-32, 32)
for a in axs[:, 0]: a.set_ylabel("profit per share (\\$)")
for a in axs[1]: a.set_xlabel("price at expiry (\\$)")
fig.subplots_adjust(hspace=0.5, wspace=0.28); save(fig, "ch17_strategies.pdf")

# ---- Ch 18: undefined-risk strategies ----
fig, axs = plt.subplots(2, 2, figsize=(6.6, 4.6), sharex=True)
specs = [("Naked call (sell 105c, get 2.4)", 2.4 - C(105)), ("Naked put (sell 95p, get 1.6)", 1.6 - P(95)),
         ("Short straddle (sell 100c + 100p, get 8.0)", 8.0 - C(100) - P(100)),
         ("Ratio spread (buy 1 100c, sell 2 110c; pay 2.2)", C(100) - 2 * C(110) - 2.2)]
for a, (t, pl) in zip(axs.flat, specs):
    pl_panel(a, S, pl, t); a.title.set_fontsize(8.6); a.set_ylim(-45, 20)
for a in axs[0]: a.set_xlabel("")
for a in axs[:, 0]: a.set_ylabel("profit per share (\\$)")
fig.subplots_adjust(hspace=0.35, wspace=0.14); save(fig, "ch18_undefined.pdf")

# ---- Ch 19: early exercise of an American put (CRR binomial) ----
def crr_put(S0, K, T, r, s, n=400, american=True):
    dt = T / n; u = exp(s * sqrt(dt)); d = 1 / u; p = (exp(r * dt) - d) / (u - d); disc = exp(-r * dt)
    j = np.arange(n + 1); ST = S0 * u ** (n - j) * d ** j; V = np.maximum(K - ST, 0)
    for i in range(n - 1, -1, -1):
        j = np.arange(i + 1); Si = S0 * u ** (i - j) * d ** j
        V = disc * (p * V[:-1] + (1 - p) * V[1:])
        if american: V = np.maximum(V, K - Si)
    return V[0]
Sp = np.linspace(50, 130, 41)
am = np.array([crr_put(x, 100, 1.0, 0.05, 0.25) for x in Sp]); eu = np.array([crr_put(x, 100, 1.0, 0.05, 0.25, american=False) for x in Sp])
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.plot(Sp, np.maximum(100 - Sp, 0), color=RULE, lw=2, ls="--", label="exercise now (intrinsic value)")
ax.plot(Sp, eu, color=ACC, lw=2, label="European put (cannot exercise early)"); ax.plot(Sp, am, color=WARN, lw=2, label="American put (can exercise early)")
ax.set_xlabel("stock price (\\$)"); ax.set_ylabel("put value (\\$)"); ax.legend(frameon=False, fontsize=8.5, loc="upper right")
ax.set_xlim(50, 130); ax.set_ylim(0, 52); save(fig, "ch19_early.pdf")

# ---- Ch 20: selling a 1-month at-the-money straddle (SIMULATED, assumptions chosen to illustrate) ----
rng = np.random.default_rng(20)
n = 20000; S0 = 100; T = 1 / 12
sig_real = 0.16; df = 4
tz = rng.standard_t(df, n) / np.sqrt(df / (df - 2))
ST = S0 * np.exp(-0.5 * sig_real ** 2 * T + sig_real * np.sqrt(T) * tz)
prem_straddle = bsp(S0, S0, T, 0.0, 0.20, "c") + bsp(S0, S0, T, 0.0, 0.20, "p")
plv = prem_straddle - np.abs(ST - S0)
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.hist(plv, bins=np.linspace(-14, 6, 81), color=ACC_L, edgecolor=ACC, lw=0.4)
ax.axvline(plv.mean(), color=INK, lw=1.5); ax.axvline(0, color=RULE, lw=1, ls="--")
ax.text(plv.mean() - 0.25, ax.get_ylim()[1] * 0.80, f"average +\\${plv.mean():.2f}", fontsize=8.5, ha="right")
ax.set_xlabel("profit per share on one month's sold straddle (\\$)"); ax.set_ylabel("number of months (of 20,000)")
ax.text(-13.7, ax.get_ylim()[1] * 0.55, f"worst 1%:\n\\${np.percentile(plv, 1):.1f} or worse", fontsize=8.5, color=WARN)
save(fig, "ch20_sellvol.pdf")
print("part III ok; sold-straddle premium", round(float(prem_straddle), 2), "mean", round(float(plv.mean()), 2), "win rate", round(float((plv > 0).mean()), 3), "p1", round(float(np.percentile(plv, 1)), 2))

# ======================= Part IV figures (Chapters 21-24), SIMULATED / illustrative =======================
# ---- Ch 21: Kelly growth curve and simulated paths (p=0.55 win, even-money bets) ----
p_, b_ = 0.55, 1.0
fs = np.linspace(0, 0.30, 301)
g = p_ * np.log(1 + b_ * fs) + (1 - p_) * np.log(1 - fs)
fk = (b_ * p_ - (1 - p_)) / b_
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.38})
a1.plot(fs * 100, g * 100, color=ACC, lw=2); a1.axhline(0, color=INK, lw=0.8)
a1.axvline(fk * 100, color=RULE, ls="--", lw=1)
a1.annotate("full Kelly: 10%", xy=(10, 0.50), xytext=(14.5, 0.55), fontsize=8.5, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
a1.text(20.6, 0.10, "double Kelly:\nno growth", fontsize=8.5, color=WARN)
a1.set_xlabel("fraction of account bet each time (%)"); a1.set_ylabel("average growth per bet (%)")
a1.set_ylim(-0.25, 0.60); a1.set_xlim(0, 30)
rng = np.random.default_rng(21)
nb = 300
for f, col, lab in [(0.05, ACC, "half Kelly (5%)"), (0.10, INK, "full Kelly (10%)"), (0.20, WARN, "double Kelly (20%)")]:
    for k in range(5):
        w = rng.random(nb) < p_
        path = np.concatenate([[1.0], np.cumprod(np.where(w, 1 + f, 1 - f))])
        a2.plot(path, color=col, lw=0.9, alpha=0.8, label=lab if k == 0 else None)
a2.set_yscale("log"); a2.set_xlabel("number of bets"); a2.set_ylabel("account (start = 1, log scale)")
a2.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=1, fontsize=7.5, loc="lower left")
save(fig, "ch21_kelly.pdf")
fh = np.log(1.1) * p_ + np.log(0.9) * (1 - p_)
print("kelly g(10%)", round(float(fh), 5), "g(20%)", round(float(p_ * np.log(1.2) + (1 - p_) * np.log(0.8)), 6), "g(5%)", round(float(p_ * np.log(1.05) + (1 - p_) * np.log(0.95)), 5))

# ---- Ch 22: two-asset diversification, volatility of a 50/50 mix against correlation ----
s1 = s2 = 0.20
rhos = np.linspace(-1, 1, 201)
mix = np.sqrt(0.25 * s1 ** 2 + 0.25 * s2 ** 2 + 2 * 0.25 * rhos * s1 * s2)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"wspace": 0.34})
a1.plot(rhos, mix * 100, color=ACC, lw=2); a1.set_ylim(0, 22)
for r_, dy in [(0.0, 1.5), (0.5, 1.5), (1.0, 1.5)]:
    v = np.sqrt(0.5 * s1 ** 2 + 0.5 * r_ * s1 * s2 + 0 * 1) * 100 if False else np.sqrt(0.25 * s1 ** 2 + 0.25 * s2 ** 2 + 0.5 * r_ * s1 * s2) * 100
    a1.plot([r_], [v], "o", color=WARN, ms=5)
    a1.text(r_ - 0.05 if r_ == 1.0 else r_, v + dy, f"{v:.1f}%", fontsize=8.5, ha="right" if r_ == 1.0 else "center")
a1.set_xlabel("correlation between the two"); a1.set_ylabel("volatility of a 50/50 mix (%)")
# frontier: expected return mu1=6%, mu2=9%, sigma 15%/25%, three correlations
mu1, mu2, v1, v2 = 0.06, 0.09, 0.15, 0.25
w = np.linspace(0, 1, 201)
for r_, col, lab in [(1.0, WARN, "correlation 1.0"), (0.3, INK, "correlation 0.3"), (-0.3, ACC, "correlation \u22120.3")]:
    sd = np.sqrt(w ** 2 * v1 ** 2 + (1 - w) ** 2 * v2 ** 2 + 2 * w * (1 - w) * r_ * v1 * v2)
    a2.plot(sd * 100, (w * mu1 + (1 - w) * mu2) * 100, color=col, lw=1.8, label=lab)
a2.plot([v1 * 100, v2 * 100], [mu1 * 100, mu2 * 100], "o", color=INK, ms=4)
a2.text(v1 * 100 - 0.4, mu1 * 100 - 0.28, "asset A", fontsize=8.5, ha="right"); a2.text(v2 * 100 + 0.4, mu2 * 100, "asset B", fontsize=8.5)
a2.set_xlabel("volatility of the mix (%)"); a2.set_ylabel("expected return of the mix (%)")
a2.set_xlim(8, 29); a2.set_ylim(5, 10); a2.legend(frameon=False, fontsize=8, loc="lower right")
save(fig, "ch22_diversify.pdf")
print("mix vol rho0", round(float(np.sqrt(0.5) * 0.2 * 100), 2), "rho.5", round(float(np.sqrt(0.75) * 0.2 * 100), 2))

# ---- Ch 23: drawdown of a simulated equity curve; loss histogram with VaR and ES ----
rng = np.random.default_rng(23)
dfr = 4; sd_d = 0.01
r = rng.standard_t(dfr, 6000) / np.sqrt(dfr / (dfr - 2)) * sd_d
eq = np.concatenate([[1.0], np.cumprod(1 + r[:750] + 0.0004)])
peak = np.maximum.accumulate(eq); dd = eq / peak - 1
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"wspace": 0.34})
a1.plot(eq, color=ACC, lw=1.2); a1.plot(peak, color=RULE, lw=1, ls="--")
i_tr = int(np.argmin(dd)); i_pk = int(np.argmax(eq[:i_tr + 1]))
a1.plot([i_pk, i_tr], [eq[i_pk], eq[i_tr]], "o", color=WARN, ms=4.5)
a1.text(i_tr + 15, eq[i_tr] - 0.02, f"max drawdown {dd[i_tr]*100:.1f}%", fontsize=8.5, color=WARN, va="top")
a1.set_xlabel("trading day"); a1.set_ylabel("account (start = 1)")
a1.set_ylim(min(eq) - 0.12, max(eq) + 0.06)
loss = -r * 100
v95 = np.percentile(loss, 95); es95 = loss[loss >= v95].mean()
a2.hist(loss, bins=np.linspace(-5, 5, 81), color=ACC_L, edgecolor=ACC, lw=0.3)
a2.axvline(v95, color=INK, lw=1.4); a2.axvline(es95, color=WARN, lw=1.4)
yt = a2.get_ylim()[1]
a2.annotate(f"VaR 95%: {v95:.2f}%", xy=(v95, yt * 0.55), xytext=(3.0, yt * 0.80), fontsize=8.5, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
a2.annotate(f"ES 95%: {es95:.2f}%", xy=(es95, yt * 0.30), xytext=(3.3, yt * 0.45), fontsize=8.5, color=WARN, va="center", arrowprops=dict(arrowstyle="-", color=WARN, lw=0.7))
a2.set_xlabel("one day's loss (% of account)"); a2.set_ylabel("days (of 6,000)")
save(fig, "ch23_risk.pdf")
print("ch23 maxdd", round(float(dd.min()), 4), "pk", i_pk, "tr", i_tr, "VaR95", round(float(v95), 3), "ES95", round(float(es95), 3))

# ---- Ch 24: chance of hitting a 50% drawdown within 500 trades, by fraction risked ----
rng = np.random.default_rng(24)
fr = np.array([0.01, 0.02, 0.03, 0.05, 0.10, 0.20])
nacc, ntr = 4000, 500
hit = []
for f in fr:
    w = rng.random((nacc, ntr)) < 0.55
    path = np.cumprod(np.where(w, 1 + f, 1 - f), axis=1)
    pk = np.maximum.accumulate(np.concatenate([np.ones((nacc, 1)), path], axis=1), axis=1)[:, 1:]
    hit.append(float(((path / pk) <= 0.5).any(axis=1).mean()))
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.bar(range(len(fr)), np.array(hit) * 100, color=ACC_L, edgecolor=ACC, lw=1, width=0.6)
for i, h in enumerate(hit):
    ax.text(i, h * 100 + 2, f"{h*100:.0f}%", ha="center", fontsize=8.5)
ax.set_xticks(range(len(fr))); ax.set_xticklabels([f"{int(f*100)}%" for f in fr])
ax.set_xlabel("fraction of account bet each time (full Kelly is 10%)"); ax.set_ylabel("accounts hitting a 50% drawdown (%)")
ax.set_ylim(0, 105); ax.grid(axis="x", visible=False)
save(fig, "ch24_ruin.pdf")
print("ch24 hit", [round(h, 3) for h in hit])

# ======================= Part V figures (Chapters 25-32), SIMULATED =======================
from matplotlib.patches import Rectangle
def candles(ax, o, h, l, c, w=0.6):
    for i in range(len(o)):
        up = c[i] >= o[i]; col = ACC if up else WARN
        ax.plot([i, i], [l[i], h[i]], color=col, lw=0.8, zorder=2)
        ax.add_patch(Rectangle((i - w / 2, min(o[i], c[i])), w, max(abs(c[i] - o[i]), 0.02), facecolor=col, edgecolor=col, zorder=3))
# ---- Ch 25: moving-average trend rule on simulated candles ----
rng = np.random.default_rng(25)
n = 160
drift = np.concatenate([np.full(50, 0.0), np.full(55, 0.0035), np.full(55, -0.0030)])
ret = drift + 0.011 * rng.standard_normal(n)
close = 100 * np.exp(np.cumsum(ret)); open_ = np.concatenate([[100.0], close[:-1]]) * np.exp(0.002 * rng.standard_normal(n))
high = np.maximum(open_, close) * (1 + np.abs(0.004 * rng.standard_normal(n))); low = np.minimum(open_, close) * (1 - np.abs(0.004 * rng.standard_normal(n)))
def sma(x, k): return np.array([np.nan] * (k - 1) + [x[i - k + 1:i + 1].mean() for i in range(k - 1, len(x))])
fast, slow = sma(close, 10), sma(close, 30)
pos = np.where(fast > slow, 1, 0); pos[np.isnan(slow)] = 0
fig, ax = plt.subplots(figsize=(6.6, 3.1))
for i in range(1, n):
    if pos[i - 1] == 1: ax.axvspan(i - 0.5, i + 0.5, color=ACC_L, alpha=0.45, lw=0)
candles(ax, open_, high, low, close)
ax.plot(fast, color=INK, lw=1.3, label="10-day average"); ax.plot(slow, color=WARN, lw=1.3, ls="--", label="30-day average")
ax.set_xlim(-1, n); ax.set_xlabel("trading day"); ax.set_ylabel("price (\\$)"); ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=1, fontsize=8.5, loc="upper left")
save(fig, "ch25_trend.pdf")
sr = np.where(pos[:-1] == 1, np.diff(np.log(close)), 0.0)
print("ch25 flips", int((np.diff(pos) != 0).sum()), "strategy log ret", round(float(sr.sum()), 4), "buyhold", round(float(np.log(close[-1] / close[29])), 4))

# ---- Ch 26: mean-reverting series (Ornstein-Uhlenbeck) with z-score entry/exit ----
rng = np.random.default_rng(26)
theta, sig, m = 0.10, 1.0, 0.0
phi = np.exp(-theta); sd_eps = sig * np.sqrt((1 - phi ** 2) / (2 * theta))
x = np.zeros(200)
for t in range(1, 200): x[t] = phi * x[t - 1] + sd_eps * rng.standard_normal()
sdx = sig / np.sqrt(2 * theta)
z = x / sdx
fig, ax = plt.subplots(figsize=(6.6, 2.9))
ax.plot(z, color=INK, lw=1.2)
for lv, col in [(2, WARN), (-2, WARN), (0, RULE)]: ax.axhline(lv, color=col, lw=1, ls="--")
st = 0; ent = []
for t in range(1, 200):
    if st == 0 and z[t] > 2: st = -1; ent.append((t, z[t], "short"))
    elif st == 0 and z[t] < -2: st = 1; ent.append((t, z[t], "long"))
    elif st != 0 and ((st == 1 and z[t] >= 0) or (st == -1 and z[t] <= 0)): st = 0
for t, v, k in ent: ax.plot(t, v, "v" if k == "short" else "^", color=WARN if k == "short" else ACC, ms=7)
ax.text(199, 2.15, "sell above +2", fontsize=8.5, color=WARN, ha="right"); ax.text(199, -2.45, "buy below \u22122", fontsize=8.5, color=WARN, ha="right")
ax.set_xlabel("trading day"); ax.set_ylabel("standardized distance from the mean (z)"); ax.set_ylim(-3.2, 3.2)
save(fig, "ch26_meanrev.pdf")
print("ch26 half-life", round(float(np.log(2) / theta), 2), "entries", len(ent))

# ---- Ch 27: two cointegrated prices and their spread ----
rng = np.random.default_rng(27)
nn = 250
common = np.cumsum(0.01 * rng.standard_normal(nn))
u = np.zeros(nn)
for t in range(1, nn): u[t] = 0.90 * u[t - 1] + 0.012 * rng.standard_normal()
pa = 50 * np.exp(common + 0.5 * u); pb = 40 * np.exp(common - 0.5 * u)
spread = np.log(pa) - np.log(pb); zs = (spread - spread.mean()) / spread.std()
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.8), gridspec_kw={"wspace": 0.32})
a1.plot(pa / pa[0] * 100, color=INK, lw=1.2, label="stock A"); a1.plot(pb / pb[0] * 100, color=ACC, lw=1.2, label="stock B")
a1.set_xlabel("trading day"); a1.set_ylabel("price (start = 100)"); a1.legend(frameon=False, fontsize=8.5, loc="upper left")
a2.plot(zs, color=WARN, lw=1.1); a2.axhline(0, color=RULE, lw=1, ls="--")
for lv in (2, -2): a2.axhline(lv, color=INK, lw=0.8, ls=":")
a2.set_xlabel("trading day"); a2.set_ylabel("spread, in standard deviations")
save(fig, "ch27_pairs.pdf")
print("ch27 corr of returns", round(float(np.corrcoef(np.diff(np.log(pa)), np.diff(np.log(pb)))[0, 1]), 3))

# ---- Ch 30: training and testing error against model complexity ----
rng = np.random.default_rng(30)
xs = np.sort(rng.uniform(-1, 1, 40)); f_true = lambda t: 0.6 * t - 0.5 * t ** 3
ys = f_true(xs) + 0.25 * rng.standard_normal(40)
xt = np.sort(rng.uniform(-1, 1, 400)); yt_ = f_true(xt) + 0.25 * rng.standard_normal(400)
degs = np.arange(1, 16); tr_e, te_e = [], []
for d_ in degs:
    cf = np.polyfit(xs, ys, d_)
    tr_e.append(np.mean((np.polyval(cf, xs) - ys) ** 2)); te_e.append(np.mean((np.polyval(cf, xt) - yt_) ** 2))
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.plot(degs, tr_e, color=ACC, lw=2, label="error on the data it learned from"); ax.plot(degs, te_e, color=WARN, lw=2, label="error on fresh data")
ax.set_yscale("log"); ax.set_xlabel("model complexity (polynomial degree)"); ax.set_ylabel("average squared error (log scale)")
ax.legend(frameon=False, fontsize=8.5, loc="upper center")
save(fig, "ch30_overfit.pdf")
print("ch30 best test degree", int(degs[int(np.argmin(te_e))]), "train@15", round(float(tr_e[-1]), 4), "test@15", round(float(te_e[-1]), 3), "test@3", round(float(te_e[2]), 4))

# ======================= Part VI figures (Chapters 33-37), SIMULATED / illustrative =======================
# ---- Ch 35: expected best Sharpe ratio among N strategies with zero true skill (3 years of data each) ----
EG = 0.5772156649
def emax_sr(N, sg): return sg * ((1 - EG) * norm.ppf(1 - 1 / N) + EG * norm.ppf(1 - 1 / (N * np.e)))
sg3 = 1 / np.sqrt(3)
Ns = np.unique(np.round(np.logspace(0.3, 3, 40)).astype(int))
rng = np.random.default_rng(35)
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.plot(Ns, [emax_sr(N, sg3) for N in Ns], color=ACC, lw=2, label="formula (Bailey and L\u00f3pez de Prado)")
for N in (10, 100, 1000):
    ax.plot(N, rng.standard_normal((3000, N)).max(axis=1).mean() * sg3, "o", color=WARN, ms=6, label="simulation" if N == 10 else None)
    ax.text(N * 1.12, emax_sr(N, sg3) - 0.10, f"{emax_sr(N, sg3):.2f}", fontsize=8.5)
ax.set_xscale("log"); ax.set_xlabel("number of strategies tried (all with zero true skill)"); ax.set_ylabel("best annualized Sharpe ratio found")
ax.set_ylim(0, 2.3); ax.legend(frameon=False, fontsize=8.5, loc="upper left")
save(fig, "ch35_trials.pdf")

# ---- Ch36: what costs do to a credit spread (95/90 bull put spread, mid credit $1.02, width $5) ----
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.42})
steps = [("credit at\nmid-prices", 1.02), ("entry\nspreads", -0.10), ("entry\ncommissions", -0.013), ("credit\nkept", None)]
run = 0
for i, (nm, v) in enumerate(steps):
    if v is None:
        a1.bar(i, run, color=ACC_L, edgecolor=ACC, lw=1, width=0.6); a1.text(i, run + 0.03, f"{run:.2f}", ha="center", fontsize=8.5)
    elif v > 0:
        a1.bar(i, v, color=ACC_L, edgecolor=ACC, lw=1, width=0.6); run += v; a1.text(i, v + 0.03, f"{v:.2f}", ha="center", fontsize=8.5)
    else:
        a1.bar(i, -v, bottom=run + v, color=WARN_L, edgecolor=WARN, lw=1, width=0.6); a1.text(i, run + 0.06, ("\u22120.10" if abs(v) > 0.05 else "\u22120.013"), ha="center", fontsize=8.5); run += v
a1.set_xticks(range(4)); a1.set_xticklabels([s[0] for s in steps], fontsize=8); a1.set_ylabel("dollars per share"); a1.set_ylim(0, 1.25); a1.grid(axis="x", visible=False)
hs = np.linspace(0, 0.15, 61)
pstar = (1 - (1.02 - 2 * hs - 0.013) / 5) * 100
a2.plot(hs * 2 * 100, pstar, color=WARN, lw=2)
a2.axhline(71, color=INK, lw=1, ls="--"); a2.text(29.5, 72.4, "Black\u2013Scholes chance of winning: 71%", fontsize=8.0, ha="right")
a2.axhline(79.6, color=RULE, lw=1, ls="--"); a2.text(29.5, 77.6, "break-even at mid-prices: 79.6%", fontsize=8.0, ha="right")
a2.set_xlabel("quoted spread per option leg (cents)"); a2.set_ylabel("win rate needed to break even (%)")
a2.set_ylim(68, 90); a2.set_xlim(0, 30)
save(fig, "ch36_costs.pdf")

# ---- Ch37: walk-forward schematic ----
fig, ax = plt.subplots(figsize=(6.6, 2.6))
ax.grid(False); ax.spines["left"].set_visible(False); ax.set_yticks([])
for k in range(4):
    y = 3 - k
    ax.add_patch(Rectangle((k * 1.0, y - 0.32), 3.0, 0.64, facecolor=ACC_L, edgecolor=ACC, lw=1))
    ax.add_patch(Rectangle((3.0 + k * 1.0, y - 0.32), 1.0, 0.64, facecolor=WARN_L, edgecolor=WARN, lw=1))
    ax.text(k * 1.0 + 1.5, y, "fit the model", ha="center", va="center", fontsize=8.5)
    ax.text(3.5 + k * 1.0, y, "test", ha="center", va="center", fontsize=8.5)
    ax.text(-0.15, y, f"round {k+1}", ha="right", va="center", fontsize=8.5)
ax.add_patch(Rectangle((7.0, -0.32), 1.0, 4.0 - 0.32 + 0.32 - 0.0, facecolor="none", edgecolor=INK, lw=1.2, ls="--"))
ax.text(7.5, 3.75, "final holdout,\nused once", ha="center", va="bottom", fontsize=8.5)
ax.set_xlim(-1.4, 8.3); ax.set_ylim(-0.6, 4.7); ax.set_xlabel("time \u2192"); ax.set_xticks([])
save(fig, "ch37_walkforward.pdf")
print("part VI figs ok", round(float(emax_sr(100, sg3)), 3))

# ======================= Part VIII figure (Chapter 39): architecture diagram =======================
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig, ax = plt.subplots(figsize=(6.8, 3.6)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 56)
def box(x, y, w, h, txt, fc=ACC_L, ec=ACC):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2", facecolor=fc, edgecolor=ec, lw=1.1))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.3)
def arr(x1, y1, x2, y2, col=INK):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9, color=col, lw=1))
box(1, 38, 17, 9, "Scheduler\n(once an hour)"); box(24, 38, 17, 9, "Data\ncollector")
box(47, 38, 17, 9, "Signals\n(rules)"); box(70, 38, 17, 9, "Risk layer\n(hard limits)")
box(70, 22, 17, 9, "Execution\n(combo orders)"); box(47, 22, 17, 9, "Broker\n(paper account)")
box(24, 22, 17, 9, "Reconciler\n(books vs broker)"); box(1, 22, 17, 9, "Logger and\nsnapshot store")
arr(18.4, 42.5, 23.6, 42.5); arr(41.4, 42.5, 46.6, 42.5); arr(64.4, 42.5, 69.6, 42.5)
arr(78.5, 37.6, 78.5, 31.4); arr(69.6, 26.5, 64.4, 26.5); arr(46.6, 26.5, 41.4, 26.5); arr(23.6, 26.5, 18.4, 26.5)
box(1, 4, 62, 9, "Kill switch and monitor\n(separate process; reads the broker's records; stops by default)", fc=WARN_L, ec=WARN)
box(68, 4, 31, 9, "Daily summary\nreport", fc="#FFFFFF", ec=INK)
ax.plot([55, 55], [13.3, 21.6], color=WARN, lw=1, ls="--"); ax.plot([9.5, 9.5], [13.3, 21.6], color=WARN, lw=1, ls="--")
ax.text(32, 17.5, "stops everything if a rule trips", fontsize=7.8, color=WARN, ha="center", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1))
fig.savefig(os.path.join(HERE, "ch39_architecture.pdf")); plt.close(fig)
