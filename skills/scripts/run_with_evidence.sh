#!/usr/bin/env bash
# Run a command and keep the evidence of the run in one folder (shared-rules.md §2).
#
# Usage:
#   run_with_evidence.sh <evidence dir> --run-by <agent|human> [--info "key=value"]... \
#       [--version-cmd "<command>"]... -- <command> [args...]
#
#   <evidence dir>   created if missing; it must be empty, so a rerun never overwrites a run
#   --run-by         who started the run (required)
#   --info           extra facts to record, e.g. --info "base URL=http://localhost:3000" --info "system commit=abc123"
#   --version-cmd    a command whose output is recorded as a tool version, e.g. --version-cmd "npx newman --version"
#
# Writes into <evidence dir>:
#   command.txt      the exact command (shell-quoted) and the working directory
#   environment.txt  start and end time with time zone, hostname, OS user, OS, the --info facts, tool versions
#   console.log      everything the command printed (stdout and stderr), unedited
#   exit_code.txt    the command's exit code
#   README.md        the index of the run: who, when, command, exit code, every file in the folder
# The command's own reports (JSON, HTML …) should be written into the same folder by the command's options.
# The script exits with the command's exit code. It never changes the files the command wrote.
set -u

if [ $# -lt 1 ]; then sed -n '2,22p' "$0"; exit 2; fi
out=$1; shift
run_by=""; infos=(); versions=()
while [ $# -gt 0 ] && [ "$1" != "--" ]; do
  case "$1" in
    --run-by) run_by=$2; shift 2 ;;
    --info) infos+=("$2"); shift 2 ;;
    --version-cmd) versions+=("$2"); shift 2 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done
[ "${1:-}" = "--" ] || { echo "missing -- before the command" >&2; exit 2; }
shift
[ $# -gt 0 ] || { echo "missing the command" >&2; exit 2; }
case "$run_by" in agent|human) ;; *) echo "--run-by must be agent or human" >&2; exit 2 ;; esac
if [ -e "$out" ] && [ -n "$(ls -A "$out" 2>/dev/null)" ]; then
  echo "evidence dir is not empty: $out (a rerun gets a new folder)" >&2; exit 2
fi
mkdir -p "$out"

{ printf '%q ' "$@"; echo; echo "working directory: $(pwd)"; } > "$out/command.txt"

started=$(date --iso-8601=seconds)
{
  echo "started: $started"
  echo "hostname: $(hostname)"
  echo "OS user: $(id -un)"
  echo "OS: $(uname -srm)"
  echo "run by: $run_by"
  for i in "${infos[@]+"${infos[@]}"}"; do echo "$i"; done
  for v in "${versions[@]+"${versions[@]}"}"; do echo "version ($v): $(bash -c "$v" 2>&1 | head -1)"; done
} > "$out/environment.txt"

"$@" 2>&1 | tee "$out/console.log"
code=${PIPESTATUS[0]}
echo "$code" > "$out/exit_code.txt"
ended=$(date --iso-8601=seconds)
echo "ended: $ended" >> "$out/environment.txt"

{
  echo "# Run evidence: $(basename "$out")"
  echo
  echo "| Item | Value |"
  echo "| --- | --- |"
  echo "| Run by | $run_by |"
  echo "| Started / ended | $started / $ended |"
  echo "| Hostname | $(hostname) |"
  echo "| Command | see [command.txt](command.txt) |"
  echo "| Exit code | $code |"
  echo
  echo "## Files"
  echo
  echo "| File | Size (bytes) |"
  echo "| --- | ---: |"
  for f in $(cd "$out" && ls -A | sort); do
    [ "$f" = "README.md" ] && continue
    echo "| [$f]($f) | $(stat -c %s "$out/$f") |"
  done
  echo
  echo "## Results"
  echo
  echo "Not added yet. The agent adds it from the tool's report: counts with the file they come from,"
  echo "failures first with their console.log line, items not run, anything not verified."
} > "$out/README.md"

exit "$code"
