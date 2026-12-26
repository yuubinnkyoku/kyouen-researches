"""Parse opencode --format json NDJSON stream(s) into a compact event summary.

Usage: python extract_answer.py <tag>
Reads <tag>.stdout.jsonl beside this script. Writes <tag>.answer.md (all text
parts concatenated) and prints event types / token usage / hashes.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    tag = sys.argv[1]
    raw_path = HERE / f"{tag}.stdout.jsonl"
    raw = raw_path.read_bytes()
    text_parts = []
    events = []
    for i, line in enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            events.append((i, "NON_JSON", len(line)))
            continue
        typ = obj.get("type")
        part = obj.get("part", {}) or {}
        ptyp = part.get("type")
        rec = {"line": i, "type": typ, "part_type": ptyp}
        if typ == "text" or ptyp == "text":
            txt = part.get("text", "")
            text_parts.append(txt)
            rec["text_chars"] = len(txt)
        if typ == "tool" or ptyp in ("tool", "tool-invocation", "tool-call", "tool-result"):
            rec["tool"] = part.get("tool") or part.get("name")
            state = part.get("state", {}) or {}
            rec["tool_status"] = state.get("status")
            if "tool" in part:
                rec["tool_name"] = part.get("tool")
                rec["callID"] = part.get("callID")
        if ptyp == "step-finish" or typ == "step_finish":
            rec["reason"] = part.get("reason")
            rec["tokens"] = part.get("tokens")
            rec["cost"] = part.get("cost")
        if ptyp == "reasoning":
            rtxt = part.get("text", "")
            rec["reasoning_chars"] = len(rtxt)
        if typ == "error" or ptyp == "error" or obj.get("error"):
            rec["error"] = obj.get("error", part.get("error"))
        if typ == "step_start":
            rec["sessionID"] = obj.get("sessionID") or part.get("sessionID")
            rec["messageID"] = part.get("messageID")
        if ptyp == "step-finish" or typ == "step_finish":
            rec["messageID"] = part.get("messageID")
        events.append((i, rec))
    print(f"raw={raw_path.name} bytes={len(raw)} sha256={hashlib.sha256(raw).hexdigest()}")
    print("events:")
    for i, rec in events:
        if isinstance(rec, str):
            print(f"  line {i}: {rec}")
        else:
            print(f"  line {i}: {json.dumps(rec, ensure_ascii=False)}")
    answer = "\n\n".join(text_parts).strip()
    ans_path = HERE / f"{tag}.answer.md"
    if text_parts:
        ans_path.write_text(answer + "\n", encoding="utf-8")
        words = len(answer.split())
        print(f"answer: {len(answer)} chars, {words} words -> {ans_path.name}")
    else:
        print("answer: NO TEXT PARTS (no final answer in captured stream)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
