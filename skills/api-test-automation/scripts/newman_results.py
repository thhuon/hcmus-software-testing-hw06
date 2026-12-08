#!/usr/bin/env python3
"""Turn a Newman JSON report into a per-test-case results table (Markdown).

Usage:
  python3 newman_results.py <newman report.json> [--id-pattern REGEX] [--id-from request|assertion]
                            [--console console.log]

Run Newman with the json reporter first, e.g.
  newman run <collection> -e <environment> -r cli,json,htmlextra \
    --reporter-json-export reports/<run>.json --reporter-htmlextra-export reports/<run>.html

The test case ID is taken from the request name with --id-pattern (first group). The default matches
names such as "A-001 …", "A-H01 …", "TC-12 …". Several requests with the same ID (a read-back,
data-file iterations) are one case. Requests whose name has no ID (setup, login) are counted apart.

Newman does not resolve variables in request names, so a data-driven request whose rows are different
cases cannot carry the row's ID in its name. Put the ID in the assertion name instead, e.g.
  pm.test(`${pm.iterationData.get("caseId")} status`, () => ...)
and run with --id-from assertion: every assertion then counts for the ID found in its own name.

Result of one request:
  Fail          an assertion failed, the request itself failed (connection refused, timeout),
                or a script threw an error outside pm.test
  Pass          at least one assertion and none failed
  No assertions the request ran but checked nothing: not a test, fix the request
A case fails when any of its requests fails. The report is only read; nothing is changed.

--console <file>  the saved CLI output of the same run (console.log of the evidence folder): adds a
                  "Console line" column with the line where each case's first request starts, so a
                  reader can jump to the raw output of that case.
"""
import argparse
import json
import re
import sys
from collections import OrderedDict
from datetime import datetime


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("--id-pattern", default=r"^\s*([A-Za-z]+-[A-Za-z]*\d+)\b")
    ap.add_argument("--id-from", choices=["request", "assertion"], default="request")
    ap.add_argument("--console", help="CLI output of the same run, for the Console line column")
    a = ap.parse_args()
    pattern = re.compile(a.id_pattern)

    d = json.load(open(a.report, encoding="utf-8"))
    run = d["run"]

    # script errors outside pm.test are only in run.failures; match them by iteration and position
    script_errors = {}
    for f in run.get("failures", []):
        at = f.get("at", "")
        cur = f.get("cursor", {})
        if "script" in at:
            key = (cur.get("iteration"), cur.get("position"))
            script_errors.setdefault(key, f"{at}: {f['error'].get('message', '')}")

    cases, helpers = OrderedDict(), []
    for e in run["executions"]:
        name = e["item"]["name"]
        cur = e.get("cursor", {})
        resp = e.get("response") or {}
        asserts = [x for x in e.get("assertions", []) if not x.get("skipped")]
        failed = [x for x in asserts if x.get("error")]
        req_err = e.get("requestError")
        script_err = script_errors.get((cur.get("iteration"), cur.get("position")))
        first = None
        if req_err:
            first = "request error: " + (req_err.get("message") or req_err.get("code") or "unknown")
        elif failed:
            first = f"{failed[0]['assertion']}: {failed[0]['error'].get('message', '')}"
        elif script_err:
            first = script_err
        result = "Fail" if (req_err or failed or script_err) else "Pass" if asserts else "No assertions"
        ex = {"name": name, "iteration": cur.get("iteration", 0), "code": resp.get("code", "–"),
              "total": len(asserts), "failed": len(failed), "result": result, "first": first}
        if a.id_from == "request":
            m = pattern.search(name)
            (cases.setdefault(m.group(1), []) if m else helpers).append(ex)
            continue
        groups = OrderedDict()
        for x in asserts:
            m = pattern.search(x["assertion"])
            if m:
                groups.setdefault(m.group(1), []).append(x)
        if not groups:
            helpers.append(ex)
        for cid, xs in groups.items():
            bad = [x for x in xs if x.get("error")]
            f = first if (req_err or script_err) else (
                f"{bad[0]['assertion']}: {bad[0]['error'].get('message', '')}" if bad else None)
            cases.setdefault(cid, []).append({**ex, "total": len(xs), "failed": len(bad), "first": f,
                                              "result": "Fail" if (req_err or script_err or bad) else "Pass"})

    stats, timings = run["stats"], run.get("timings", {})
    started = timings.get("started")
    when = datetime.fromtimestamp(started / 1000).astimezone().isoformat(timespec="seconds") if started else "?"
    print(f"Run of `{d['collection']['info']['name']}` started {when}: "
          f"{stats['iterations']['total']} iteration(s), {stats['requests']['total']} request(s), "
          f"{stats['assertions']['total']} assertion(s), {stats['assertions']['failed']} failed.\n")

    console = open(a.console, encoding="utf-8", errors="replace").read().splitlines() if a.console else None

    def console_line(names, cid):
        # --id-from assertion: the requests of a data-driven folder share their names across iterations, so the
        # case starts at the first assertion line that names its ID ("✓  A-029 …", "✗ …" or a numbered failure)
        if a.id_from == "assertion":
            mark = re.compile(r"^\s*(✓|✗|\d+\.)\s+" + re.escape(cid) + r"(\s|$)")
            for i, line in enumerate(console):
                if mark.match(line):
                    return str(i + 1)
            return "not found"
        # the cli reporter starts each request with "→ <request name>" at the top level of the collection
        # and with "↳ <request name>" for a request inside a folder
        for n in names:
            for i, line in enumerate(console):
                if line.strip().lstrip("→↳").strip() == n:
                    return str(i + 1)
        return "not found"

    extra = " Console line |" if console else ""
    print("| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure |" + extra)
    print("| --- | --- | --- | ---: | --- | --- |" + (" ---: |" if console else ""))
    tally = {"Pass": 0, "Fail": 0, "No assertions": 0}
    for cid, exs in cases.items():
        results = {x["result"] for x in exs}
        res = "Fail" if "Fail" in results else "Pass" if "Pass" in results else "No assertions"
        tally[res] += 1
        names = OrderedDict((x["name"], None) for x in exs)
        codes = OrderedDict((str(x["code"]), None) for x in exs)
        iters = len({x["iteration"] for x in exs})
        req = "<br>".join(cell(n) for n in names) + (f" ({iters} iterations)" if iters > 1 else "")
        first = next((x["first"] for x in exs if x["first"]), "")
        print(f"| {cid} | {req} | {', '.join(codes)} | {sum(x['failed'] for x in exs)} / "
              f"{sum(x['total'] for x in exs)} | {res} | {cell(first)} |"
              + (f" {console_line(list(names), cid)} |" if console else ""))

    print(f"\nCases: {len(cases)} executed, {tally['Pass']} passed, {tally['Fail']} failed, "
          f"{tally['No assertions']} without assertions.")
    bad = [x for x in helpers if x["result"] == "Fail"]
    print(f"Requests without a case ID (setup, helpers): {len(helpers)}, {len(bad)} failed.")
    for x in bad:
        print(f"- {cell(x['name'])}: {cell(x['first'])}")
    if not cases:
        print("No request name matched --id-pattern.", file=sys.stderr)


if __name__ == "__main__":
    main()
