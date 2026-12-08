#!/usr/bin/env bash
# Run one command against a freshly started EShop backend, one session at a time.
#
# Usage (from anywhere):
#   scripts/with_backend.sh -- <command> [args...]
#   e.g. scripts/with_backend.sh -- skills/scripts/run_with_evidence.sh evidence/runs/<run> --run-by agent ... -- npx newman run ...
#
# Why: the backend has one port (3000) and one database, and every start re-seeds the data. Two sessions that
# start, run against or stop the backend at the same time would break each other's runs. This script:
#   1. waits for an exclusive lock (flock on $ESHOP_LOCK, default /tmp/eshop-backend-hw06.lock);
#   2. refuses to run if something already answers on port 3000 (a backend this script did not start: stop it first);
#   3. starts eshop-sut/backend with `node server.js` (log in $BACKEND_LOG, default /dev/null) and waits for GET /api/products;
#   4. runs the command from the repository root;
#   5. stops only the backend it started (kill of its PID, also on Ctrl+C), then releases the lock.
# Exit code: the command's, or 2 (usage), 3 (port in use), 4 (backend did not start).
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
LOCK=${ESHOP_LOCK:-/tmp/eshop-backend-hw06.lock}
URL=http://localhost:3000/api/products

[ "${1:-}" = "--" ] && shift
[ $# -gt 0 ] || { echo "usage: $0 -- <command> [args...]" >&2; exit 2; }

exec 9>"$LOCK"
if ! flock -n 9; then
  echo "with_backend: another session holds the backend lock ($LOCK); waiting..." >&2
  flock 9
fi
echo "with_backend: lock taken at $(date '+%H:%M:%S')" >&2

if curl -s -o /dev/null --max-time 2 "$URL"; then
  echo "with_backend: port 3000 already answers: a backend this script did not start is running. Stop it first (its own terminal, or kill <its PID>); never pkill." >&2
  exit 3
fi

cd "$ROOT/eshop-sut/backend" || exit 4
node server.js > "${BACKEND_LOG:-/dev/null}" 2>&1 &
BPID=$!
trap 'kill $BPID 2>/dev/null; wait $BPID 2>/dev/null' EXIT
cd "$ROOT" || exit 4

for _ in $(seq 1 30); do
  curl -s -o /dev/null --max-time 2 "$URL" && break
  sleep 1
done
if ! curl -s -o /dev/null --max-time 2 "$URL"; then
  echo "with_backend: the backend did not answer within 30 s" >&2
  exit 4
fi
echo "with_backend: backend PID $BPID started (fresh seed); running the command" >&2

"$@"
RC=$?
echo "with_backend: command ended with exit code $RC; stopping backend PID $BPID" >&2
exit $RC
