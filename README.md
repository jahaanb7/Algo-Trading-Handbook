# Algo Trading Handbook

A 249-page handbook on how markets, options and trading bots work, written as research for an options trading bot I may build later. This repo is the handbook only. There is no bot here.

It has eight parts and 43 chapters: how markets work, the math, options from zero, risk and sizing, strategy families, honest testing, case studies, and a bot design with a spec to give Claude Code. Four appendices cover a glossary, a formula sheet, further reading and notation.

Read it: [pdf/handbook-complete.pdf](pdf/handbook-complete.pdf). The one-page outline is [pdf/front-outline.pdf](pdf/front-outline.pdf).

The bot it plans for is paper trading only, defined-risk options on US-listed ETFs, one decision an hour. This is not financial advice. Some facts about brokers, fees and taxes could not be confirmed and are marked in the text, so check them before relying on them.

To rebuild the PDF you need XeLaTeX and BibTeX. Run `./build.sh` from the repo root. The figures come from `figs/scripts/make_figs.py` and use simulated data.

Licensed as in [LICENSE](LICENSE).
