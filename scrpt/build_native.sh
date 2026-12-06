#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == --help ]]; then
  echo "Usage: bash scrpt/build_native.sh SOURCE_DIR NEW_LOG_DIR"
  echo "Build in an initialized, disposable Linux x86-64 source copy."
  echo "Set SILO_MODE (default perf), SILO_DEBUG and SILO_INVARIANTS (0 or 1)."
  echo "Set SILO_OPTFLAGS to override the Makefile optimized flags."
  exit 0
fi
if [[ $# != 2 ]]; then
  echo "Usage: bash build_native.sh SOURCE_DIR NEW_LOG_DIR" >&2
  exit 2
fi

source_dir=$(cd "$1" && pwd -P)
mode=${SILO_MODE:-perf}
debug=${SILO_DEBUG:-0}
invariants=${SILO_INVARIANTS:-0}
case "$mode" in perf|backoff|factor-gc|factor-gc-nowriteinplace|factor-fake-compression|sandbox) ;; *) echo "Invalid SILO_MODE" >&2; exit 2 ;; esac
[[ $debug == 0 || $debug == 1 ]] && [[ $invariants == 0 || $invariants == 1 ]] || {
  echo "SILO_DEBUG and SILO_INVARIANTS must be 0 or 1" >&2
  exit 2
}
mkdir "$2"
log_dir=$(cd "$2" && pwd -P)
exec > >(tee "$log_dir/build.log") 2>&1
trap 'result=$?; echo "exit status: $result"; echo "$result" > "$log_dir/exit-status"' EXIT
set -x
[[ $(uname -s) == Linux && $(uname -m) == x86_64 ]]
cd "$source_dir"
[[ $(git -C masstree rev-parse HEAD) == 1150824e6a10a0384ba4bfed6b916ce62f96315f ]]
if compgen -G 'out-*' >/dev/null || [[ -e third-party/lz4/liblz4.so || -e masstree/config.h ]]; then
  echo "Build artifacts already exist. Use a fresh isolated source copy." >&2
  exit 1
fi
uname -a
git rev-parse HEAD
git status --short
git diff --binary HEAD > "$log_dir/source.diff"
c++ --version
make --version
sha256sum Makefile util.h > "$log_dir/source.sha256"
timeout -k 5s 600s make -j1 -C third-party/lz4 library
common=("MODE=$mode" MYSQL=0 BDB=0 USE_MALLOC_MODE=0 WORKER_CONTEXTS=1 "DEBUG=$debug" "CHECK_INVARIANTS=$invariants" EVENT_COUNTERS=0 MASSTREE=1)
if [[ ${SILO_OPTFLAGS+x} ]]; then common+=("OPTFLAGS=$SILO_OPTFLAGS"); fi
timeout -k 5s 600s make -j1 "${common[@]}" masstree/config.h
timeout -k 5s 1800s make -j2 "${common[@]}" dbtest tpcc_mixed_test silo_context_test test
out="out-$mode"
[[ $debug == 1 ]] && out+=.debug
[[ $invariants == 1 ]] && out+=.check
out+=.masstree.contexts
sha256sum "$out/benchmarks/dbtest" \
  "$out/replication/tests/tpcc_mixed_test" "$out/replication/tests/silo_context_test" \
  "$out/test" > "$log_dir/binaries.sha256"
