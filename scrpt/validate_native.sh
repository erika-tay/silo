#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == --help ]]; then
  echo "Usage: bash scrpt/validate_native.sh SOURCE_DIR NEW_WORK_DIR NEW_EVIDENCE_DIR"
  echo "SOURCE_DIR must have an initialized, clean pinned Masstree submodule."
  echo "Set SILO_ENVIRONMENT_LABEL and optionally SILO_OPTFLAGS for the run."
  exit 0
fi
if [[ $# != 3 ]]; then
  echo "Usage: bash validate_native.sh SOURCE_DIR NEW_WORK_DIR NEW_EVIDENCE_DIR" >&2
  exit 2
fi

source_dir=$(cd "$1" && pwd -P)
work_dir=$2
evidence_dir=$3
[[ $(uname -s) == Linux && $(uname -m) == x86_64 ]] || {
  echo "Linux x86-64 is required" >&2; exit 1;
}
[[ ! -e $work_dir && ! -e $evidence_dir ]] || {
  echo "Work and evidence paths must not already exist" >&2; exit 1;
}
[[ $(git -C "$source_dir/masstree" rev-parse HEAD) == 1150824e6a10a0384ba4bfed6b916ce62f96315f ]]
[[ -z $(git -C "$source_dir/masstree" status --porcelain) ]] || {
  echo "Masstree has local changes; preserve and resolve them before copying" >&2; exit 1;
}
untracked=$(git -C "$source_dir" ls-files --others --exclude-standard -- \
    '*.cc' '*.h' Makefile replication/tests replication/experiments \
    ':(exclude)replication/final/**' ':(exclude)**/__pycache__/**')
if [[ -n $untracked ]]; then
  echo "Untracked source, experiment, or test files would be omitted from the copy" >&2
  exit 1
fi
mkdir "$evidence_dir"
evidence_dir=$(cd "$evidence_dir" && pwd -P)
exec > >(tee "$evidence_dir/setup.log") 2>&1
trap 'result=$?; echo "exit status: $result"; echo "$result" > "$evidence_dir/setup-exit-status"' EXIT
set -x
git clone --no-hardlinks "$source_dir" "$work_dir"
work_dir=$(cd "$work_dir" && pwd -P)
git -C "$source_dir" diff --binary HEAD > "$evidence_dir/source.diff"
if [[ -s $evidence_dir/source.diff ]]; then
  git -C "$work_dir" apply "$evidence_dir/source.diff"
fi
git -C "$work_dir" -c protocol.file.allow=always \
  -c "submodule.masstree.url=$source_dir/masstree" submodule update --init masstree
cd "$work_dir"
bash replication/tests/validate_signal_backend.sh "$evidence_dir/results"
