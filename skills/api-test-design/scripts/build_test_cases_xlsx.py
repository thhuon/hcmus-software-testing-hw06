#!/usr/bin/env python3
"""Build the test case workbook of one or more APIs from their Markdown step files.

Usage:
  python3 build_test_cases_xlsx.py --api "<sheet name>=<api folder>" [--api ...] --out <workbook.xlsx>

Each API folder holds (file names are matched by these words, case-insensitive):
  *generation*.md  required  case tables in the skill's fixed format (header with "ID", "Request data", "Expected status")
  *audit*.md       optional  table with "ID" and "Label" (+ "Reason", "Correction")
  *extension*.md   optional  table with "ID" and "Why the AI missed it" (cases added by the human)
  *execution*.md   optional  table with "ID" and "Result" (+ a column whose name contains "request", one with "bug")

Correction cell: "Field: new value" pairs separated by <br>; the field is a column of the fixed case format
(Endpoint, Category, Technique, Target, Preconditions, Auth, Request data, Expected status, Expected assertions,
Source, Flag); ** marks are removed. Lines after "Expected assertions:" that do not start with a field name
are further checks of that list. "Flag:" with nothing after it clears the flag.
"Dropped: <reason>" marks the case as dropped. An unknown field or a duplicated ID stops the build.

The workbook gets one sheet per API and a Summary sheet whose counts are formulas.
The same counts are printed, so the report can copy them without opening the workbook.
Requires openpyxl.
"""
import argparse
import glob
import os
import re
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter, quote_sheetname

CASE_FIELDS = ["Endpoint", "Category", "Technique", "Target", "Preconditions", "Auth", "Request data",
               "Expected status", "Expected assertions", "Source", "Flag"]
COLUMNS = ["ID", "Origin", *CASE_FIELDS, "Audit label", "Audit reason", "Correction", "Status",
           "Why the AI missed it", "Automated request", "Result", "Bug"]
COL = {name: get_column_letter(i + 1) for i, name in enumerate(COLUMNS)}
LABELS = ("VALID", "INVALID", "INCOMPLETE")
MULTILINE = "Expected assertions"  # in a correction, lines after it without a field name belong to it


class BuildError(Exception):
    pass


def split_row(line):
    """Cells of a Markdown table row; a pipe escaped as \\| stays in the cell."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip().replace("\\|", "|") for c in cells]


def tables(text):
    """All Markdown tables outside HTML comments and code fences: list of (header, rows)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^(`{3,}).*?^\1\s*$", "", text, flags=re.S | re.M)
    found, lines, i = [], text.splitlines(), 0
    while i < len(lines) - 1:
        if lines[i].lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            header = split_row(lines[i])
            rows, i = [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            found.append((header, rows))
        else:
            i += 1
    return found


def find_col(header, *words):
    """Index of the first header cell that contains all words (case-insensitive), or None."""
    for i, h in enumerate(header):
        if all(w.lower() in h.lower() for w in words):
            return i
    return None


def rows_as_dicts(header, rows):
    out = []
    for r in rows:
        r = r + [""] * (len(header) - len(r))
        out.append({h: r[i] for i, h in enumerate(header)})
    return out


def one_file(folder, word, required):
    files = [f for f in glob.glob(os.path.join(folder, "*.md")) if word in os.path.basename(f).lower()]
    if len(files) > 1:
        raise BuildError(f"{folder}: several *{word}*.md files: {files}")
    if not files:
        if required:
            raise BuildError(f"{folder}: no *{word}*.md file")
        return None
    return open(files[0], encoding="utf-8").read()


def clean(value):
    return re.sub(r"<br\s*/?>", "\n", value.replace("**", "")).strip()


def case_tables(text):
    for header, rows in tables(text):
        if find_col(header, "ID") == 0 and find_col(header, "request data") is not None \
                and find_col(header, "expected status") is not None:
            yield header, rows


def to_case(d, header):
    case = {}
    for field in CASE_FIELDS:
        i = find_col(header, field)
        case[field] = clean(d[header[i]]) if i is not None else ""
    return case


def load_api(folder):
    cases, order = {}, []

    def add(cid, case, where):
        if not cid:
            return
        if cid in cases:
            raise BuildError(f"{folder}: ID {cid} appears twice ({where})")
        cases[cid] = case
        order.append(cid)

    gen = one_file(folder, "generation", True)
    for header, rows in case_tables(gen):
        for d in rows_as_dicts(header, rows):
            cid = d[header[0]].strip()
            add(cid, {"ID": cid, "Origin": "AI", **to_case(d, header)}, "generation")

    audit = one_file(folder, "audit", False)
    if audit:
        for header, rows in tables(audit):
            il, ii = find_col(header, "label"), find_col(header, "ID")
            if il is None or ii != 0:
                continue
            ir, ic = find_col(header, "reason"), find_col(header, "correction")
            for r in rows:
                r = r + [""] * (len(header) - len(r))
                cid = r[0].strip()
                if cid not in cases:
                    raise BuildError(f"{folder}: audit row {cid} has no generated case")
                c = cases[cid]
                if "Audit label" in c:
                    raise BuildError(f"{folder}: case {cid} is audited twice")
                c["Audit label"] = clean(r[il])
                c["Audit reason"] = clean(r[ir]) if ir is not None else ""
                corr = r[ic].strip() if ic is not None else ""
                c["Correction"] = clean(corr)
                if re.match(r"^\**dropped\b", corr, re.I):
                    c["Status"] = "Dropped"
                    continue
                last = None
                for part in re.split(r"<br\s*/?>", corr):
                    part = part.replace("**", "").strip()
                    if not part:
                        continue
                    m = re.match(r"^([A-Za-z ]+):\s*(.*)$", part, re.S)
                    field = next((f for f in CASE_FIELDS if m and f.lower() == m.group(1).strip().lower()), None)
                    if not field and last == MULTILINE:
                        c[last] += "\n" + part  # next check of a multi-line assertion list
                        continue
                    if not field:
                        raise BuildError(f"{folder}: correction of {cid} has an unknown field: {part[:60]!r} "
                                         f"(known: {', '.join(CASE_FIELDS)})")
                    c[field] = m.group(2).strip()
                    last = field

    ext = one_file(folder, "extension", False)
    if ext:
        for header, rows in tables(ext):
            iw = find_col(header, "why")
            if find_col(header, "ID") != 0 or iw is None:
                continue
            for d in rows_as_dicts(header, rows):
                cid = d[header[0]].strip()
                add(cid, {"ID": cid, "Origin": "Human", **to_case(d, header),
                          "Why the AI missed it": clean(d[header[iw]])}, "extension")

    exe = one_file(folder, "execution", False)
    if exe:
        for header, rows in tables(exe):
            ires = find_col(header, "result")
            if find_col(header, "ID") != 0 or ires is None:
                continue
            ireq, ibug = find_col(header, "request"), find_col(header, "bug")
            for r in rows:
                r = r + [""] * (len(header) - len(r))
                cid = r[0].strip()
                if cid not in cases:
                    raise BuildError(f"{folder}: execution row {cid} has no case")
                res = clean(r[ires])
                low = res.lower()
                res = "Pass" if low in ("pass", "passed") else "Fail" if low in ("fail", "failed") else res
                cases[cid].update({"Automated request": clean(r[ireq]) if ireq is not None else "",
                                   "Result": res, "Bug": clean(r[ibug]) if ibug is not None else ""})

    for cid in order:
        cases[cid].setdefault("Status", "Final")
    return [cases[c] for c in order]


def label_of(c):
    word = (c.get("Audit label") or "").split()
    return word[0].upper() if word and word[0].upper() in LABELS else ""


def counts(cases):
    ai = [c for c in cases if c["Origin"] == "AI"]
    final = [c for c in cases if c["Status"] != "Dropped"]
    k = {"Generated by AI": len(ai)}
    for lab in LABELS:
        k[lab] = sum(label_of(c) == lab for c in ai)
    k["Not audited"] = len(ai) - sum(k[lab] for lab in LABELS)
    k["Dropped"] = sum(c["Status"] == "Dropped" for c in cases)
    k["Added by human"] = sum(c["Origin"] == "Human" for c in cases)
    k["Final cases"] = len(final)
    k["Passed"] = sum(c.get("Result") == "Pass" for c in final)
    k["Failed"] = sum(c.get("Result") == "Fail" for c in final)
    k["Executed"] = k["Passed"] + k["Failed"]
    k["Not run"] = k["Final cases"] - k["Executed"]
    k["Cases linked to a bug"] = sum(bool(c.get("Bug")) for c in final)
    k["Open markers"] = sum(("[NEEDS_CONFIRMATION]" in c.get("Flag", "") or "[BLOCKED]" in c.get("Flag", ""))
                            for c in final)
    return k


def formulas(sheet, n):
    s = quote_sheetname(sheet)
    rng = lambda col: f"{s}!${COL[col]}$2:${COL[col]}${max(n + 1, 2)}"  # noqa: E731
    f = {"Generated by AI": f'=COUNTIF({rng("Origin")},"AI")'}
    for lab in LABELS:
        f[lab] = f'=COUNTIF({rng("Audit label")},"{lab}")+COUNTIF({rng("Audit label")},"{lab} *")'
    f["Not audited"] = None  # filled from the row's own cells
    f["Dropped"] = f'=COUNTIF({rng("Status")},"Dropped")'
    f["Added by human"] = f'=COUNTIF({rng("Origin")},"Human")'
    f["Final cases"] = f'=COUNTIF({rng("Status")},"Final")'
    f["Passed"] = f'=COUNTIFS({rng("Status")},"Final",{rng("Result")},"Pass")'
    f["Failed"] = f'=COUNTIFS({rng("Status")},"Final",{rng("Result")},"Fail")'
    f["Executed"] = None
    f["Not run"] = None
    f["Cases linked to a bug"] = f'=COUNTIFS({rng("Status")},"Final",{rng("Bug")},"?*")'
    f["Open markers"] = (f'=COUNTIFS({rng("Status")},"Final",{rng("Flag")},"*[NEEDS_CONFIRMATION]*")'
                         f'+COUNTIFS({rng("Status")},"Final",{rng("Flag")},"*[BLOCKED]*")')
    return f


def build(apis, out):
    wb = Workbook()
    summary = wb.active
    summary.title = "Summary"
    head_font, fill = Font(bold=True), PatternFill("solid", fgColor="DDEBF7")
    metrics = list(counts([]).keys())
    summary.append(["API", *metrics])
    printed = []
    for name, folder in apis:
        cases = load_api(folder)
        ws = wb.create_sheet(name[:31])
        ws.append(COLUMNS)
        for c in cases:
            ws.append([c.get(col, "") for col in COLUMNS])
        for cell in ws[1]:
            cell.font, cell.fill = head_font, fill
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        widths = {"ID": 10, "Origin": 8, "Endpoint": 26, "Category": 18, "Technique": 16, "Target": 24,
                  "Preconditions": 30, "Auth": 14, "Request data": 40, "Expected status": 10,
                  "Expected assertions": 45, "Source": 24, "Flag": 30, "Audit label": 14, "Audit reason": 40, "Correction": 40,
                  "Status": 9, "Why the AI missed it": 35, "Automated request": 30, "Result": 9, "Bug": 12}
        for col, w in widths.items():
            ws.column_dimensions[COL[col]].width = w
        ws.freeze_panes = "B2"

        r = summary.max_row + 1
        f = formulas(ws.title, len(cases))
        letter = {m: get_column_letter(i + 2) for i, m in enumerate(metrics)}
        f["Not audited"] = (f'={letter["Generated by AI"]}{r}-{letter["VALID"]}{r}'
                            f'-{letter["INVALID"]}{r}-{letter["INCOMPLETE"]}{r}')
        f["Executed"] = f'={letter["Passed"]}{r}+{letter["Failed"]}{r}'
        f["Not run"] = f'={letter["Final cases"]}{r}-{letter["Executed"]}{r}'
        summary.append([name, *[f[m] for m in metrics]])
        printed.append((name, counts(cases)))

    first, last = 2, summary.max_row
    summary.append(["Total", *[f"=SUM({get_column_letter(i + 2)}{first}:{get_column_letter(i + 2)}{last})"
                               for i in range(len(metrics))]])
    for cell in summary[1]:
        cell.font, cell.fill = head_font, fill
    for cell in summary[summary.max_row]:
        cell.font = head_font
    summary.column_dimensions["A"].width = 24
    for i in range(len(metrics)):
        summary.column_dimensions[get_column_letter(i + 2)].width = 14
    wb.save(out)

    print("| Metric | " + " | ".join(n for n, _ in printed) + " | Total |")
    print("| --- |" + " ---: |" * (len(printed) + 1))
    for m in metrics:
        vals = [k[m] for _, k in printed]
        print(f"| {m} | " + " | ".join(map(str, vals)) + f" | {sum(vals)} |")
    print(f"written {out}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--api", action="append", required=True, help='"<sheet name>=<api folder>"')
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    apis = []
    for spec in a.api:
        if "=" not in spec:
            ap.error(f'--api needs "<sheet name>=<folder>": {spec}')
        name, folder = spec.split("=", 1)
        apis.append((name.strip(), folder.strip()))
    try:
        build(apis, a.out)
    except BuildError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
