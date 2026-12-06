#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
{
  if [[ $# != 3 ]]; then
    echo "Usage: bash scrpt/04-run-validation.sh INITIALIZED_SOURCE NEW_WORK_DIR NEW_EVIDENCE_DIR"
    exit 2
  fi
  echo '$ bash scrpt/validate_native.sh SOURCE WORK EVIDENCE'
  bash scrpt/validate_native.sh "$@"
  result=$?
  echo "exit status: $result"
  exit "$result"
} 2>&1 | tee res.txt
