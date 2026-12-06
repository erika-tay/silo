#!/usr/bin/env bash
set -uo pipefail

cd "$(dirname "$0")/../../.." || exit 1

{
  status=0
  echo '$ python3 state verification'
  python3 -c 'import json; p=json.load(open("replication/final/STATE.json")); s=p["steps"]; ids=[x["id"] for x in s]; assert len(ids)==35 and len(set(ids))==35 and all(d in ids for x in s for d in x["dependencies"]); print("state and dependencies OK")'
  result=$?
  echo "exit status: $result"
  if [ "$result" -ne 0 ]; then status=1; fi

  echo '$ git status --short'
  git status --short
  result=$?
  echo "exit status: $result"
  if [ "$result" -ne 0 ]; then status=1; fi
  exit "$status"
} 2>&1 | tee res.txt
