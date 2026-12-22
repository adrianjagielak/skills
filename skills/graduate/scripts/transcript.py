#!/usr/bin/env python3
"""Print the readable part of a Claude Code or Codex session transcript.

Keeps what the user and agent said, and short previews of tool calls and
results. Drops reasoning, injected context and bookkeeping. Each entry starts
with its line number in the source file, so details can be looked up there.

  transcript.py --list                      sessions for the current directory
  transcript.py --current > out.txt         this Claude Code session
  transcript.py PATH > out.txt              any transcript
  transcript.py PATH --grep 'rate.?limit'   only entries that match

Claude Code keeps subagent transcripts beside the session file, in
<session-id>/subagents/. Pass those paths too.

The output can contain secrets. Write it outside the repository.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

HOME = Path.home()


def claude_roots():
    roots = [os.environ.get("CLAUDE_CONFIG_DIR"), HOME / ".claude"]
    return list(dict.fromkeys(Path(r) / "projects" for r in roots if r))


def records(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for number, line in enumerate(f, 1):
            try:
                record = json.loads(line)
            except ValueError:
                continue  # a live session's last line may be half written
            if isinstance(record, dict):
                yield number, record


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = [b if isinstance(b, str) else b.get("text") or ""
                 for b in content if isinstance(b, (str, dict))]
        return "\n".join(p for p in parts if p)
    return "" if content is None else json.dumps(content, ensure_ascii=False)


def claude_entries(record):
    kind = record.get("type")
    if kind not in ("user", "assistant") or record.get("isMeta"):
        return
    content = (record.get("message") or {}).get("content")
    if record.get("isCompactSummary"):
        yield "COMPACTION SUMMARY", text_of(content), False
        return
    if isinstance(content, str):
        content = [{"type": "text", "text": content}]
    for block in content or []:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "text":
            yield kind.upper(), block.get("text") or "", False
        elif block.get("type") == "tool_use":
            args = json.dumps(block.get("input"), ensure_ascii=False)
            yield f"TOOL {block.get('name')}", args, True
        elif block.get("type") == "tool_result":
            label = "RESULT (error)" if block.get("is_error") else "RESULT"
            yield label, text_of(block.get("content")), True


def codex_entries(record):
    payload = record.get("payload") or {}
    if record.get("type") == "compacted":
        yield "COMPACTION SUMMARY", text_of(payload.get("message")) or "(no readable summary)", False
        return
    if record.get("type") != "response_item":
        return
    kind = payload.get("type") or ""
    if kind == "message" and payload.get("role") in ("user", "assistant"):
        yield payload["role"].upper(), text_of(payload.get("content")), False
    elif kind == "agent_message":
        yield "AGENT MESSAGE", text_of(payload.get("content")), False
    elif kind.endswith("_call_output"):
        yield "RESULT", text_of(payload.get("output")), True
    elif kind.endswith("_call"):
        args = payload.get("arguments") or payload.get("input") or payload.get("action")
        yield f"TOOL {payload.get('name') or kind}", text_of(args), True


def clean(text):
    text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.S)
    return text.strip()


def session_cwd(path):
    for number, record in records(path):
        cwd = record.get("cwd") or (record.get("payload") or {}).get("cwd")
        if cwd:
            return cwd
        if number > 200:
            break
    return None


def list_sessions(directory):
    here = os.path.realpath(directory)
    slug = re.sub(r"[^A-Za-z0-9]", "-", here)
    found = [p for root in claude_roots() for p in root.glob(f"{slug}/*.jsonl")]
    found += (HOME / ".codex" / "sessions").rglob("*.jsonl")
    found = [p for p in found if os.path.realpath(session_cwd(p) or "/") == here]
    for path in sorted(found, key=lambda p: p.stat().st_mtime, reverse=True):
        when = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"{when}  {path.stat().st_size // 1024:>7} KB  {path}")
    if not found:
        sys.exit(f"No sessions found for {here}")


def current_session():
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    if not session:
        sys.exit("No CLAUDE_CODE_SESSION_ID here. Use --list, then pass a path.")
    for root in claude_roots():
        for path in root.glob(f"*/{session}.jsonl"):
            return path
    sys.exit(f"No transcript found for session {session}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", nargs="?", type=Path)
    parser.add_argument("--current", action="store_true", help="this Claude Code session")
    parser.add_argument("--list", action="store_true", help="list sessions for --dir")
    parser.add_argument("--dir", default=".", help="project directory for --list")
    parser.add_argument("--grep", metavar="REGEX", help="only entries that match")
    parser.add_argument("--preview", type=int, default=400, metavar="N",
                        help="characters kept per tool call or result (default 400)")
    args = parser.parse_args()

    if args.list:
        return list_sessions(args.dir)
    if not args.path and not args.current:
        parser.error("give a transcript path, --current or --list")
    path = args.path or current_session()
    pattern = re.compile(args.grep, re.I) if args.grep else None

    printed = 0
    for number, record in records(path):
        entries = codex_entries if "payload" in record else claude_entries
        for label, text, is_tool in entries(record):
            text = clean(text)
            if not text or (pattern and not pattern.search(text)):
                continue
            if is_tool and len(text) > args.preview:
                text = f"{text[:args.preview]} … [{len(text) - args.preview} more characters]"
            print(f"\n[{number}] {label}\n{text}")
            printed += 1
    if not printed:
        sys.exit(f"Nothing to show in {path}")


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        if isinstance(error, BrokenPipeError):
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        else:
            sys.exit(f"transcript.py: {error}")
