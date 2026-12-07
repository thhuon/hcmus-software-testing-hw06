#!/usr/bin/env python3
"""Write the record of one sub-agent run from its transcript: header, commands it ran, final report verbatim.

Usage:
  python3 extract_subagent_run.py <sub-agent transcript.jsonl> --out <record.md> --title "<what the run did>"
                                  [--brief <brief file, linked from the record>] [--tz 7]

The transcript path is the one the harness gives when the sub-agent is launched (its output file).
The record holds:
  - the model, and the start and end time (local time zone, or --tz hours from UTC);
  - every tool call the sub-agent made, one line each (tool name + description or first command line),
    so a reader can check which files it opened;
  - the final report, copied verbatim: the message of its hand-back call, or else its last text message.
The transcript is only read by this script; nothing in it is changed. Never read the transcript by hand.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone


def local(raw, tz):
    t = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    return t.astimezone(timezone(timedelta(hours=tz))) if tz is not None else t.astimezone()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("transcript")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--brief")
    ap.add_argument("--tz", type=float, default=None)
    a = ap.parse_args()

    first = last = model = handback = last_text = None
    calls = []
    for line in open(a.transcript, encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("timestamp"):
            t = local(d["timestamp"], a.tz)
            first, last = first or t, t
        if d.get("type") != "assistant":
            continue
        msg = d.get("message", {})
        model = model or msg.get("model")
        for c in msg.get("content", []):
            if c.get("type") == "text" and c.get("text", "").strip():
                last_text = c["text"]
            elif c.get("type") == "tool_use":
                inp = c.get("input") or {}
                if c.get("name") == "SubagentHandback":
                    handback = inp.get("message", "")
                    continue
                what = inp.get("command") or inp.get("file_path") or inp.get("pattern") or inp.get("description") or ""
                what = what.strip().splitlines()[0] if what.strip() else ""
                calls.append(f"{c.get('name')}: {what[:200]}")
    report = handback if handback is not None else last_text
    if report is None:
        sys.exit("error: no final report (hand-back or text message) in the transcript")

    brief = ""
    if a.brief:
        rel = os.path.relpath(a.brief, os.path.dirname(os.path.abspath(a.out)))
        brief = f"Brief: [{os.path.basename(a.brief)}]({rel}). "
    lines = [f"# Sub-agent run – {a.title}", "",
             f"{brief}Model: {model}. Started {first:%H:%M %d/%m/%Y}, finished {last:%H:%M %d/%m/%Y} "
             "(from the sub-agent transcript).",
             "Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, "
             "not retyped.", "", "## Tool calls of the sub-agent", ""]
    lines += [f"{i}. `{c.replace('`', chr(39))}`" for i, c in enumerate(calls, 1)] or ["None."]
    lines += ["", "## Final report (verbatim)", "", "---", "", report.strip(), ""]
    open(a.out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"written {a.out}: {len(calls)} tool calls, report {len(report.splitlines())} lines, model {model}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
