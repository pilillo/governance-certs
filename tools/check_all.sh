#!/usr/bin/env bash
# Rebuild and check every course: any folder two levels down with a course.json (e.g. ai-act/trainer).
# Usage: tools/check_all.sh [--fetch | --no-facts]
#   --fetch     download the official sources again first (missing ones are always downloaded)
#   --no-facts  skip the fact check (CI on every push, to spare the source servers)
# The smoke test needs jsdom: npm install --prefix /tmp/t jsdom marked@12.0.2 && export NODE_PATH=/tmp/t/node_modules
# After the build, the parts of the checks run at the same time.
set -uo pipefail
cd "$(dirname "$0")/.."
status=0
for c in */*/course.json; do
  d=$(dirname "$c"); echo "== $d"
  python3 tools/build.py "$d" --template tools/template.html || { status=1; continue; }
  pids=()
  if [ "${1:-}" != "--no-facts" ]; then python3 tools/check_facts.py "$d" ${1:-} & pids+=($!); fi
  if [ -n "${NODE_PATH:-}" ]; then
    for part in drills exams lessons; do node tools/smoke_test.js "$d" $part & pids+=($!); done
  else echo "  NODE_PATH is not set: smoke test skipped"; fi
  for p in "${pids[@]}"; do wait "$p" || status=1; done
done
[ $status = 0 ] && echo "All checks passed." || echo "Some checks FAILED."
exit $status
