#!/usr/bin/env python3
"""Self-verification of the test cases of one API, before the human reviews them.

Usage:
  python3 check_cases.py <api folder> --spec <specification.md> [--spec <file>]... [--generated-only]

Reads the cases the same way as build_test_cases_xlsx.py (generation + audit corrections + extension; dropped
cases are skipped). --generated-only checks the generation file as generated, without the audit corrections.
--spec: the specification file(s) the project names as the source of truth for endpoints, fields and statuses.

ERRORS (fix before asking for a review; exit code 1):
  - a required cell is empty (every column of the fixed case format except Flag)
  - the Endpoint is not written in the specification exactly as "METHOD /path"
  - Category, Technique, Auth or Expected status is not one of the allowed values
  - a line of Expected assertions does not follow one of the assertion forms
  - Flag is not empty and does not start with [ASSUMPTION], [NEEDS_CONFIRMATION] or [BLOCKED]
  - an exact status code that the endpoint's section of the specification does not state, without a marker in Flag
  - Source has no citation (a source code in brackets such as [SPEC], or a requirement ID such as FR-03)
  - an endpoint has no case and no checklist row for one of the four coverage categories
  - a checklist row names a case ID that does not exist, or that belongs to another endpoint or category
WARNINGS (read each one; fix it or say why it is right):
  - two cases with the same endpoint, auth, request data and preconditions
  - a body field that the endpoint's section of the specification does not mention
  - a state-changing happy path without a read-back
Then it lists every open marker ([BLOCKED] first) and the coverage matrix, endpoint × category.
"""
import argparse
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_test_cases_xlsx as wb  # noqa: E402

CATEGORIES = ["Happy path", "Validation & bad input", "AuthN / AuthZ", "State & data errors"]
TECHNIQUES = ["Domain partition", "Boundary value", "State transition", "Security", "Schema", "Error handling"]
AUTH = re.compile(r"^(none|[\w' -]+ token)$", re.I)
STATUS = re.compile(r"^([1-5]\d\d|[1-5]xx)$")
MARKERS = ("[ASSUMPTION]", "[NEEDS_CONFIRMATION]", "[BLOCKED]")
CHECK = r"(body\.\S+ (==|matches) .+|body\.\S+ (exists|absent)|body is (array|object|empty)|header \S+ == .+" \
        r"|schema: .+|no internal detail)"
ASSERTION = re.compile(rf"^({CHECK}|read-back: (GET|POST|PUT|PATCH|DELETE) /\S* → {CHECK})$")
CITATION = re.compile(r"\[[A-Z][A-Z0-9-]*\]|\b[A-Z]{2,}-\d+\b")
METHOD_PATH = re.compile(r"\b(GET|POST|PUT|PATCH|DELETE)\s+(/[^\s`*)\]]*)")
REQUIRED = ["Endpoint", "Category", "Technique", "Target", "Preconditions", "Auth", "Request data",
            "Expected status", "Expected assertions", "Source"]


def esc(text):
    return text.replace("|", "\\|").replace("\n", " ")


def spec_sections(paths):
    """endpoint "METHOD /path" -> text of the specification section (heading to next heading) it appears in."""
    found = {}
    for p in paths:
        text = open(p, encoding="utf-8").read()
        parts = re.split(r"(?m)^(?=#{1,6} )", text)
        for part in parts:
            for m in METHOD_PATH.finditer(part):
                found.setdefault(f"{m.group(1)} {m.group(2)}", []).append(part)
    return {k: "\n".join(v) for k, v in found.items()}


def generated_only(folder):
    gen = wb.one_file(folder, "generation", True)
    cases = []
    for header, rows in wb.case_tables(gen):
        for d in wb.rows_as_dicts(header, rows):
            cid = d[header[0]].strip()
            if cid:
                cases.append({"ID": cid, "Origin": "AI", "Status": "Final", **wb.to_case(d, header)})
    return cases


def body_keys(request_data):
    m = re.search(r"body:\s*(\{.*\}|\[.*\])\s*$", request_data, re.S)
    if not m:
        return []
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        return None
    keys = []

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                keys.append(k)
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(data)
    return keys


def checklist_rows(folder):
    text = wb.one_file(folder, "generation", True)
    rows = []
    for header, body in wb.tables(text):
        if wb.find_col(header, "checklist item") is None:
            continue
        ie, ic, icases = wb.find_col(header, "endpoint"), wb.find_col(header, "category"), wb.find_col(header, "cases")
        ina = wb.find_col(header, "not applicable")
        for r in body:
            r = r + [""] * (len(header) - len(r))
            rows.append({"endpoint": r[ie].strip("` "), "category": r[ic].strip(),
                         "cases": re.findall(r"[A-Za-z]+-[A-Za-z]*\d+", r[icases]) if icases is not None else [],
                         "na": r[ina].strip() if ina is not None else ""})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--spec", action="append", required=True)
    ap.add_argument("--generated-only", action="store_true")
    a = ap.parse_args()

    try:
        cases = generated_only(a.folder) if a.generated_only else wb.load_api(a.folder)
    except wb.BuildError as e:
        sys.exit(f"error: {e}")
    cases = [c for c in cases if c.get("Status") != "Dropped"]
    sections = spec_sections(a.spec)
    errors, warnings = [], []

    for c in cases:
        cid = c["ID"]
        for col in REQUIRED:
            if not c.get(col, "").strip():
                errors.append((cid, f"{col} is empty"))
        ep = re.sub(r"\s+", " ", c.get("Endpoint", "").strip("` "))
        if ep and ep not in sections:
            errors.append((cid, f"Endpoint `{ep}` is not in the specification as written"))
        if c.get("Category") and c["Category"] not in CATEGORIES:
            errors.append((cid, f"Category `{c['Category']}` is not one of: {', '.join(CATEGORIES)}"))
        if c.get("Technique") and c["Technique"] not in TECHNIQUES:
            errors.append((cid, f"Technique `{c['Technique']}` is not one of: {', '.join(TECHNIQUES)}"))
        if c.get("Auth") and not AUTH.match(c["Auth"].strip()):
            errors.append((cid, f"Auth `{c['Auth']}` is not `none` or `<who> token`"))
        status = c.get("Expected status", "").strip()
        if status and not STATUS.match(status):
            errors.append((cid, f"Expected status `{status}` is not a code or a class such as 4xx"))
        for line in [x.strip() for x in c.get("Expected assertions", "").split("\n") if x.strip()]:
            if not ASSERTION.match(line):
                errors.append((cid, f"assertion not in a known form: `{line[:70]}`"))
        flag = c.get("Flag", "").strip()
        if flag and not flag.startswith(MARKERS):
            errors.append((cid, f"Flag does not start with a marker: `{flag[:50]}`"))
        if re.fullmatch(r"[1-5]\d\d", status) and ep in sections \
                and not re.search(rf"\b{status}\b", sections[ep]) and not flag:
            errors.append((cid, f"status {status} is not stated in the specification section of `{ep}`: "
                                "cite its source and add a marker"))
        if c.get("Source") and not CITATION.search(c["Source"]):
            errors.append((cid, "Source has no citation (a source code in brackets such as [SPEC], or a requirement ID)"))
        if re.search(r"assum|spec gap", c.get("Source", "") + c.get("Expected assertions", ""), re.I) and not flag:
            errors.append((cid, "mentions an assumption or a spec gap but has no marker in Flag"))

        keys = body_keys(c.get("Request data", ""))
        if keys is None:
            warnings.append((cid, "the body is not valid JSON"))
        elif ep in sections:
            for k in keys:
                if not re.search(rf'["`\s]{re.escape(k)}["`:\s]', sections[ep]):
                    warnings.append((cid, f"body field `{k}` is not in the specification section of `{ep}` "
                                          "(right only for unknown-field or mass-assignment cases)"))
        if ep.split(" ")[0] in ("POST", "PUT", "PATCH", "DELETE") and c.get("Category") == "Happy path" \
                and "read-back:" not in c.get("Expected assertions", ""):
            warnings.append((cid, "state-changing happy path without a read-back"))

    seen = {}
    for c in cases:
        key = tuple(re.sub(r"\s+", " ", c.get(k, "")).strip().lower()
                    for k in ("Endpoint", "Auth", "Request data", "Preconditions"))
        seen.setdefault(key, []).append(c["ID"])
    for ids in seen.values():
        if len(ids) > 1:
            warnings.append((", ".join(ids), "same endpoint, auth, request data and preconditions"))

    by_id = {c["ID"]: c for c in cases}
    rows = checklist_rows(a.folder)
    endpoints = list(OrderedDict((re.sub(r"\s+", " ", c["Endpoint"].strip("` ")), None) for c in cases
                                 if c.get("Endpoint")))
    matrix = {ep: {cat: [c["ID"] for c in cases if re.sub(r"\s+", " ", c.get("Endpoint", "").strip("` ")) == ep
                         and c.get("Category") == cat] for cat in CATEGORIES} for ep in endpoints}
    for r in rows:
        for cid in r["cases"]:
            c = by_id.get(cid)
            if not c:
                errors.append((cid, "named in the coverage checklist but no such case"))
            elif re.sub(r"\s+", " ", c["Endpoint"].strip("` ")) != r["endpoint"] or c["Category"] != r["category"]:
                errors.append((cid, f"checklist row says {r['endpoint']} / {r['category']}, the case says "
                                    f"{c['Endpoint']} / {c['Category']}"))
    for ep in endpoints:
        for cat in CATEGORIES:
            if not matrix[ep][cat] and not any(r["endpoint"] == ep and r["category"] == cat and r["na"]
                                               for r in rows):
                errors.append((ep, f"no case and no N/A or marker row for category `{cat}`"))

    print(f"# Self-verification of `{a.folder}` ({'as generated' if a.generated_only else 'final cases'})\n")
    print(f"Cases checked: {len(cases)} · errors: {len(errors)} · warnings: {len(warnings)}\n")
    for title, items in (("Errors", errors), ("Warnings", warnings)):
        print(f"## {title}\n")
        if not items:
            print("None.\n")
            continue
        print("| Where | Problem |\n| --- | --- |")
        for where, msg in items:
            print("| " + where + " | " + esc(msg) + " |")
        print()
    marks = [(c["ID"], c["Flag"]) for c in cases if c.get("Flag", "").strip()]
    order = {"[BLOCKED]": 0, "[NEEDS_CONFIRMATION]": 1, "[ASSUMPTION]": 2}
    marks.sort(key=lambda x: min((v for k, v in order.items() if k in x[1]), default=3))
    print("## Open markers (raise them in the reply)\n")
    if not marks:
        print("None.\n")
    else:
        print("| Case | Marker |\n| --- | --- |")
        for cid, flag in marks:
            print("| " + cid + " | " + esc(flag) + " |")
        print()
    print("## Coverage matrix (case IDs)\n")
    print("| Endpoint | " + " | ".join(CATEGORIES) + " |")
    print("| --- |" + " --- |" * len(CATEGORIES))
    for ep in endpoints:
        cells = []
        for cat in CATEGORIES:
            ids = matrix[ep][cat]
            na = next((r["na"] for r in rows if r["endpoint"] == ep and r["category"] == cat and r["na"]), "")
            cells.append(", ".join(ids) if ids else (esc(na) or "**missing**"))
        print(f"| `{ep}` | " + " | ".join(cells) + " |")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
