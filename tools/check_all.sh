#!/usr/bin/env bash
# Rebuild and check every course: any folder two levels down with a course.json (e.g. ai-act/trainer).
# Usage: tools/check_all.sh [--fetch | --no-facts]
#   --fetch     download the official sources again first (missing ones are always downloaded)
#   --no-facts  skip the fact check (CI on every push, to spare the source servers)
# The smoke test needs jsdom: npm install --prefix /tmp/t jsdom marked@12.0.2 && export NODE_PATH=/tmp/t/node_modules
# The courses are checked side by side, and so are the parts of each check.
set -uo pipefail
cd "$(dirname "$0")/.."
course() {
  local d=$1 status=0 pids=()
  echo "== $d"
  python3 tools/build.py "$d" --template tools/template.html || return 1
  if [ "$2" != "--no-facts" ]; then python3 tools/check_facts.py "$d" $2 & pids+=($!); fi
  if [ -n "${NODE_PATH:-}" ]; then
    for part in drills exams lessons; do node tools/smoke_test.js "$d" $part & pids+=($!); done
  else echo "  NODE_PATH is not set: smoke test skipped"; fi
  for p in ${pids[@]+"${pids[@]}"}; do wait "$p" || status=1; done
  return $status
}
out=$(mktemp -d); trap 'rm -rf "$out"' EXIT
status=0; jobs=(); n=0
for c in */*/course.json; do
  n=$((n+1)); course "$(dirname "$c")" "${1:-}" >"$out/$n" 2>&1 & jobs+=($!)
  # at most two courses at once
  if [ ${#jobs[@]} -ge 2 ]; then wait "${jobs[0]}" || status=1; jobs=("${jobs[@]:1}"); fi
done
for j in ${jobs[@]+"${jobs[@]}"}; do wait "$j" || status=1; done
for i in $(seq 1 $n); do cat "$out/$i"; done
[ $status = 0 ] && echo "All checks passed." || echo "Some checks FAILED."
exit $status
