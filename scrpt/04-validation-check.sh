#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
{
  status=0
  for command in "bash -n scrpt/validate_native.sh" "bash scrpt/validate_native.sh --help"; do
    echo "$ $command"
    $command
    result=$?
    echo "exit status: $result"
    if [ "$result" -ne 0 ]; then status=1; fi
  done
  exit "$status"
} 2>&1 | tee res.txt
