#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
{
  cd replication/final || exit 1
  status=0
  for command in "pdflatex -interaction=nonstopmode -halt-on-error project_final.tex" "bibtex project_final" "pdflatex -interaction=nonstopmode -halt-on-error project_final.tex" "pdflatex -interaction=nonstopmode -halt-on-error project_final.tex"; do
    echo "$ $command"
    $command
    result=$?
    echo "exit status: $result"
    if [ "$result" -ne 0 ]; then status=1; break; fi
  done
  exit "$status"
} 2>&1 | tee res.txt
