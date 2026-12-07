#!/usr/bin/env python3
"""Extract prompt-log entries from a Claude Code session transcript (.jsonl).

Each entry = one prompt the human typed + everything the assistant showed until the next prompt.
Timestamps are converted from UTC to the machine's local time zone, or to --tz <hours offset>.

Usage:
  python3 extract_prompts.py SESSION.jsonl --log prompt_log.md [--list | --write] [--tz 7] [--tool "Claude Code"]
  --log    existing prompt log: numbering continues after its last real PromptNNN and prompts already
           logged (same "Prompt sent" minute, first prompt line, "Output received" minute and first
           output line) are skipped – two sessions that send "làm tiếp" in the same minute stay apart
  --list   only print a numbered index (time + first 80 chars) instead of full entries
  --write  append the new entries to the --log file itself and remove the empty template entry
  --include-incomplete  also emit turns whose answer has not finished; they are marked UNFINISHED and
           a later --write replaces them in place (same number) once the turn has finished
  --keep-marked  also log prompts whose first line says not to log them ("không ghi log", "không cần
           log", "ko cần commit hay log", "no log"); by default they are skipped and reported
  Local commands (/fast, /usage-credits…) that got no model output are skipped and reported.
  --start / --since   manual alternatives to --log
"""
import argparse
import io
import json
import re
import sys
from datetime import datetime, timedelta, timezone

# Text the IDE/harness injects into a user turn; the human did not type it.
INJECTED = re.compile(
    r"<(system-reminder|ide_opened_file|ide_selection|ide_diagnostics|local-command-stdout|"
    r"local-command-caveat|command-message|task-notification)>.*?</\1>",
    re.S,
)
SKIP_PROMPTS = ("[Request interrupted by user", "Caveat: The messages below", "Another Claude session sent a message")
# first line of a prompt the human asked not to log (English and Vietnamese phrasings)
NO_LOG = re.compile(r"(\b(không|ko)\s+log)|(\b(không|ko)\s+(ghi|cần|được)\s+(\S+\s+){0,3}?log\b)|(\bno[- ]log\b)|(do not log)", re.I)
UNFINISHED = "UNFINISHED – run the skill again after this turn to complete"


def ts(raw, tz):
    t = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    return t.astimezone(timezone(timedelta(hours=tz))) if tz is not None else t.astimezone()


def fmt(t):
    return t.strftime("%H:%M %d/%m/%Y")


def prompt_text(msg):
    """Return the typed prompt, or None if this user turn is a tool result / injected turn."""
    content = msg.get("content")
    if isinstance(content, str):
        parts, images = [content], 0
    else:
        if any(c.get("type") == "tool_result" for c in content):
            return None
        parts = [c.get("text", "") for c in content if c.get("type") == "text"]
        images = sum(1 for c in content if c.get("type") == "image")
    text = INJECTED.sub("", "\n".join(parts))
    # Slash command: <command-name>/x</command-name><command-args>y</command-args>
    cmd = re.search(r"<command-name>(.*?)</command-name>", text, re.S)
    if cmd:
        args = re.search(r"<command-args>(.*?)</command-args>", text, re.S)
        text = (cmd.group(1).strip() + " " + (args.group(1).strip() if args else "")).strip()
    text = text.strip()
    if images:
        text += f"\n[{images} image(s) attached]"
    if not text or text.startswith(SKIP_PROMPTS):
        return None
    return text


def tool_line(block):
    inp = block.get("input", {}) or {}
    desc = inp.get("description") or inp.get("file_path") or inp.get("pattern") or inp.get("query")
    if not desc and inp.get("command"):
        desc = inp["command"].splitlines()[0][:100]
    return f"{block.get('name')} {desc or ''}".rstrip()


def parse(path, tz):
    turns, cur = [], None
    for line in open(path, encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue  # blank, NUL-padded or half-written line (e.g. the session is still running)
        if d.get("isSidechain") or d.get("type") not in ("user", "assistant"):
            continue
        msg = d.get("message", {})
        if d["type"] == "user" and not d.get("isMeta"):
            p = prompt_text(msg)
            if d.get("isCompactSummary") or (p or "").startswith("This session is being continued from a previous conversation"):
                # context compaction: not a prompt; the output after it still belongs to the running turn
                continue
            if p is not None:
                cur = {"prompt": p, "sent": ts(d["timestamp"], tz), "recv": None, "out": [], "model": None,
                       "done": False}
                turns.append(cur)
                continue
        if d["type"] == "assistant" and cur is not None:
            cur["recv"] = ts(d["timestamp"], tz)
            cur["model"] = cur["model"] or msg.get("model")
            # a turn is finished when its last assistant message ends the turn
            cur["done"] = msg.get("stop_reason") == "end_turn"
            for c in msg.get("content", []):
                if c.get("type") == "text" and c.get("text", "").strip():
                    cur["out"].append(c["text"].strip())
                elif c.get("type") == "tool_use":
                    cur["out"].append(tool_line(c))
    return turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("session")
    ap.add_argument("--start", type=int, default=1, help="number of the first PromptNNN")
    ap.add_argument("--tz", type=float, default=None, help="hours offset from UTC (default: local time zone)")
    ap.add_argument("--tool", default="Claude Code")
    ap.add_argument("--since", help='skip prompts sent before "HH:MM dd/mm/yyyy" (local time)')
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--log", help="existing prompt_log.md to continue")
    ap.add_argument("--write", action="store_true", help="append to the --log file in place")
    ap.add_argument("--include-incomplete", action="store_true")
    ap.add_argument("--keep-marked", action="store_true")
    a = ap.parse_args()
    if a.write and not a.log:
        ap.error("--write needs --log")

    turns = parse(a.session, a.tz)
    # local commands (/fast, /usage-credits…) run in Claude Code are never answered by the model:
    # a slash prompt with no output that is followed by another prompt is not an AI interaction
    local = [t for t in turns[:-1] if t["prompt"].startswith("/") and not t["out"]]
    for t in local:
        print(f"skipped local command {fmt(t['sent'])} {t['prompt'][:40]!r}", file=sys.stderr)
    turns = [t for t in turns if t not in local]
    if not a.keep_marked:
        for t in [t for t in turns if NO_LOG.search(t["prompt"].splitlines()[0])]:
            print(f"skipped (human asked not to log) {fmt(t['sent'])} {t['prompt'][:60]!r}", file=sys.stderr)
        turns = [t for t in turns if not NO_LOG.search(t["prompt"].splitlines()[0])]
    if not a.include_incomplete:
        for t in [t for t in turns if not t["done"]]:
            print(f"skipped unfinished turn {fmt(t['sent'])} {t['prompt'][:60]!r} - run again when it has finished",
                  file=sys.stderr)
        turns = [t for t in turns if t["done"]]
    if a.since:
        since = datetime.strptime(a.since, "%H:%M %d/%m/%Y")
        since = since.replace(tzinfo=timezone(timedelta(hours=a.tz))) if a.tz is not None else since.astimezone()
        turns = [t for t in turns if t["sent"] >= since]

    text = open(a.log, encoding="utf-8").read() if a.log else ""
    # drop the template's empty entry (its "Prompt sent" is still HH:MM dd/mm/yyyy)
    text = re.sub(r"^## Prompt\d+[^\n]*\n(?:(?!^## Prompt).)*?- \*\*Prompt sent:\*\* HH:MM.*?(?=^## Prompt|\Z)", "",
                  text, flags=re.M | re.S)
    existing = blocks(text)  # key -> (number, unfinished, block text)
    if a.log:
        a.start = max((e[0] for es in existing.values() for e in es), default=0) + 1

    new, replace = [], {}
    for t in turns:
        key = (fmt(t["sent"]), t["prompt"].splitlines()[0])
        out1 = next((l for l in "\n".join(t["out"]).splitlines() if l.strip()), "")
        same = [e for e in existing.get(key, [])
                if not e[1] and e[3] == (fmt(t["recv"]) if t["recv"] else None) and e[4] == out1]
        open_ = [e for e in existing.get(key, []) if e[1]]
        if same:
            continue  # already logged
        if open_:  # logged while unfinished -> refresh in place
            replace[(key, open_[0][0])] = (t, open_[0])
        else:
            new.append(t)

    if a.list:
        for (key, n), (t, _) in replace.items():
            print(f"{n:03d}  {key[0]}  (update unfinished entry) {t['prompt'][:60]!r}")
        for i, t in enumerate(new):
            print(f"{i + a.start:03d}  {fmt(t['sent'])}  {t['prompt'][:80]!r}")
        return

    rendered = "".join(render(t, i + a.start, a.tool) for i, t in enumerate(new))
    if not a.write:
        sys.stdout.write(rendered)
        return
    for (key, n), (t, e) in replace.items():
        old = e[2]
        fresh = render(t, n, a.tool)
        # keep what the human / agent already filled in by hand
        for field in ("Task / step", "Purpose", "Used in"):
            kept = re.search(rf"^- \*\*{re.escape(field)}:\*\* (.+)$", old, re.M)
            if kept and kept.group(1).strip() != "TODO":
                fresh = fresh.replace(f"- **{field}:** TODO", f"- **{field}:** {kept.group(1)}", 1)
        text = text.replace(old, fresh)
    text = text.rstrip() + "\n\n" + rendered
    open(a.log, "w", encoding="utf-8").write(text.rstrip() + "\n")
    print(f"appended {len(new)}, updated {len(replace)} entr{'y' if len(new) + len(replace) == 1 else 'ies'} in {a.log}",
          file=sys.stderr)


def blocks(text):
    """Existing log entries: (sent, first prompt line) -> list of
    (number, unfinished?, exact block text, received, first output line)."""
    found = {}
    heads = list(re.finditer(r"^## Prompt(\d+)", text, re.M))
    for i, h in enumerate(heads):
        body = text[h.start(): heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        sent = re.search(r"\*\*Prompt sent:\*\* (\d\d:\d\d \d\d/\d\d/\d{4})", body)
        recv = re.search(r"\*\*Output received:\*\* (\d\d:\d\d \d\d/\d\d/\d{4})", body)
        first = re.search(r"`{3,}text\n(.*?)\n", body)
        out = re.search(r"AI output \(verbatim\):\*\*\n\n(`{3,})text\n(.*?)\n\1\n", body, re.S)
        out1 = next((l for l in out.group(2).splitlines() if l.strip()), "") if out else ""
        if sent and first:
            found.setdefault((sent.group(1), first.group(1)), []).append(
                (int(h.group(1)), UNFINISHED in body, body, recv.group(1) if recv else None,
                 out1))
    return found


def render(t, n, tool):
    model = f" ({t['model']})" if t["model"] else ""
    recv = fmt(t["recv"]) if t["recv"] else "NO OUTPUT (interrupted?)"
    if not t["done"]:
        recv += f" ({UNFINISHED})"
    return (f"## Prompt{n:03d} – {tool}{model}\n\n"
            f"- **Prompt sent:** {fmt(t['sent'])}\n"
            f"- **Output received:** {recv}\n"
            "- **Task / step:** TODO\n- **Purpose:** TODO\n- **Prompt (verbatim):**\n\n"
            + fence(t["prompt"])
            + "- **AI output (verbatim):**\n\n"
            + fence("\n".join(t["out"]))
            + "- **Used in:** TODO\n\n---\n\n")


def fence(body):
    """Code fence longer than any backtick run inside body, so pasted Markdown cannot break it."""
    longest = max((len(m) for m in re.findall(r"`+", body)), default=0)
    f = "`" * max(3, longest + 1)
    return f"{f}text\n{body}\n{f}\n\n"


if __name__ == "__main__":
    main()
