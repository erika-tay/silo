#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
{
  echo '$ bash -n replication/tests/validate_signal_backend.sh'
  bash -n replication/tests/validate_signal_backend.sh
  result=$?
  echo "exit status: $result"
  exit "$result"
} 2>&1 | tee res.txt
