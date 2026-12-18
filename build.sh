#!/bin/bash
# Builds the ONE combined handbook from every chapter file that exists:  ./build.sh   ->  pdf/handbook-complete.pdf
# Scratch files go in build/ and are deleted afterwards. No logs are kept.
#   ./build.sh front   rebuilds the 3-page outline instead (pdf/front-outline.pdf)
set -euo pipefail
cd "$(dirname "$0")"
export TEXINPUTS="./tex//:"; export BIBINPUTS="../tex:"
rm -rf build; mkdir -p build pdf; trap 'rm -rf build' EXIT
CLS='\documentclass[10.5pt,a4paper,open=any]{scrbook}'
tex() { xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$1" >/dev/null || { echo "LaTeX failed (log: build/$(basename "$1" .tex).log)"; trap - EXIT; exit 1; }; }
if [ "${1:-}" = front ]; then tex tex/front.tex; tex tex/front.tex; cp build/front.pdf pdf/front-outline.pdf; exit; fi
parts=("How Markets Work:1:5" "The Math Toolkit:6:11" "Options from Zero:12:20" "Risk and Sizing:21:24" "Strategy Families:25:32" "Testing Honestly:33:37" "History and Case Studies:38:38" "Designing Your Bot:39:43")
{ echo "$CLS"; echo '\input{preamble}'; echo '\begin{document}'; echo '\input{titlepage}'; echo '\tableofcontents'
  for p in "${parts[@]}"; do IFS=: read t a b <<<"$p"; have=""
    for c in $(seq "$a" "$b"); do f=$(printf "tex/chapters/ch%02d.tex" "$c"); [ -f "$f" ] && have="$have $c"; done
    [ -z "$have" ] && continue; echo "\\part{$t}"; for c in $have; do printf '\\input{chapters/ch%02d}\n' "$c"; done; done
  if ls tex/chapters/app*.tex >/dev/null 2>&1; then echo '\appendix'; for f in tex/chapters/app*.tex; do echo "\\input{chapters/$(basename "$f" .tex)}"; done; fi
  echo '\bibliographystyle{plain}'; echo '\bibliography{refs}'; echo '\end{document}'; } > build/handbook-complete.tex
tex build/handbook-complete.tex; (cd build && bibtex handbook-complete >/dev/null 2>&1 || true); tex build/handbook-complete.tex; tex build/handbook-complete.tex
if grep -q "Undefined\|undefined" build/handbook-complete.log; then echo "WARNING: undefined references or citations:"; grep -i "undefined" build/handbook-complete.log | head; fi
cp build/handbook-complete.pdf pdf/handbook-complete.pdf
echo "pdf/handbook-complete.pdf  ($(pdfinfo pdf/handbook-complete.pdf | awk '/Pages/{print $2}') pages)"
