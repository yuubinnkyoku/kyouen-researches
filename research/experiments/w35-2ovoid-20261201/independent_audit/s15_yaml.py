"""YAML / front-matter audit of K1472 and K1473 against SCHEMA.md + VOCABULARY.yaml.

Checks
  * front matter parses as YAML
  * required fields (id, title, kind, status, topics, aliases, relations, artifacts)
  * kind / status legality via status_by_kind
  * topics / relation types / artifact roles in vocabulary
  * relation targets exist and are not self loops
  * artifact paths are repo-relative POSIX paths to existing regular files
  * unquoted ": " inside a scalar value (YAML colon-space hazard)
  * stray lone CR, mixed line endings, tabs
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ITEMS = [
    REPO / "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    REPO / "research/knowledge/items/K1473-w35-two-ovoid.md",
]
VOC = yaml.safe_load((REPO / "research/knowledge/VOCABULARY.yaml").read_text(encoding="utf8"))
REQUIRED = ["id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts"]


def split_front_matter(text):
    """Return (front_matter_lines, body, had_fence)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text, False
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1:]), True
    return None, text, False


def load(item):
    raw = item.read_bytes()
    text = raw.decode("utf8")
    fm_lines, body, ok = split_front_matter(text)
    fm = yaml.safe_load("\n".join(fm_lines)) if fm_lines is not None else None
    return raw, text, fm_lines, fm, body, ok


def check(item):
    raw, text, fm_lines, fm, body, ok = load(item)
    r = {"path": str(item.relative_to(REPO)).replace("\\", "/"), "size": len(raw),
         "sha256": __import__("hashlib").sha256(raw).hexdigest().upper(),
         "front_matter_found": ok, "problems": [], "notes": []}
    if not ok:
        r["problems"].append("no front matter")
        return r
    if not isinstance(fm, dict):
        r["problems"].append("front matter is not a YAML mapping")
        return r
    # required fields
    for f in REQUIRED:
        if f not in fm:
            r["problems"].append(f"missing required field: {f}")
    # id vs filename
    m = re.match(r"^(K\d{4})-", item.name)
    if m and fm.get("id") != m.group(1):
        r["problems"].append(f"id {fm.get('id')} != filename prefix {m.group(1)}")
    # kind / status
    kind, status = fm.get("kind"), fm.get("status")
    if kind not in VOC["kinds"]:
        r["problems"].append(f"illegal kind: {kind}")
    if status not in VOC["statuses"]:
        r["problems"].append(f"illegal status: {status}")
    if kind in VOC["status_by_kind"] and status not in VOC["status_by_kind"][kind]:
        r["problems"].append(f"status {status} not allowed for kind {kind}; allowed={VOC['status_by_kind'][kind]}")
    r["kind"] = kind
    r["status"] = status
    # topics
    bad_topics = [t for t in fm.get("topics") or [] if t not in VOC["topics"]]
    if bad_topics:
        r["problems"].append(f"unknown topics: {bad_topics}")
    if not fm.get("topics"):
        r["notes"].append("topics empty")
    # aliases
    if not fm.get("aliases"):
        r["notes"].append("aliases empty")
    # relations
    rels = fm.get("relations") or []
    r["relation_count"] = len(rels)
    for rel in rels:
        t = rel.get("type")
        tgt = rel.get("target")
        if t not in VOC["relations"]:
            r["problems"].append(f"illegal relation type: {t}")
        if tgt == fm.get("id"):
            r["problems"].append("self relation")
        hits = list((REPO / "research/knowledge/items").glob(f"{tgt}-*.md")) if tgt else []
        if not hits:
            r["problems"].append(f"relation target does not exist: {tgt}")
        if "note" not in rel:
            r["notes"].append(f"relation {t}->{tgt} has no note")
    # artifacts
    arts = fm.get("artifacts") or []
    r["artifact_count"] = len(arts)
    seen = set()
    for a in arts:
        p = a.get("path", "")
        role = a.get("role")
        if role not in VOC["artifact_roles"]:
            r["problems"].append(f"illegal artifact role: {role} ({p})")
        if not p or p.startswith("/") or p.startswith("\\") or ":" in p or p.endswith("/"):
            r["problems"].append(f"artifact path not repo-relative POSIX: {p!r}")
        full = REPO / p
        if not full.exists():
            r["problems"].append(f"artifact path does not exist: {p}")
        elif not full.is_file():
            r["problems"].append(f"artifact path is not a file: {p}")
        if p in seen:
            r["problems"].append(f"duplicate artifact path: {p}")
        seen.add(p)
        if "note" not in a:
            r["notes"].append(f"artifact {p} has no note")
    # colon-space hazard: a scalar value containing ": " that is not quoted
    colon_hazards = []
    for ln, line in enumerate(fm_lines, 1):
        s = line
        if not s.strip() or s.lstrip().startswith("#"):
            continue
        # top-level key: value  (first colon+space at top level)
        mm = re.match(r"^(\s*)([A-Za-z_][\w-]*):\s(.*)$", s)
        if not mm:
            continue
        val = mm.group(3)
        if val.startswith(('"', "'")):
            continue
        if ": " in val:
            colon_hazards.append({"line": ln, "text": s, "value": val})
    if colon_hazards:
        r["problems"].append(f"unquoted colon-space in {len(colon_hazards)} scalar value(s)")
        r["colon_hazards"] = colon_hazards
    # list-scalar values ("- x: y" style) with colon-space
    for ln, line in enumerate(fm_lines, 1):
        mm = re.match(r"^\s*-\s+([A-Za-z_][\w-]*):\s(.*)$", line)
        if mm and not mm.group(2).startswith(('"', "'")) and ": " in mm.group(2):
            r["problems"].append(f"unquoted colon-space in list item line {ln}: {line}")
    # raw byte checks
    r["crlf"] = raw.count(b"\r\n")
    lone = raw.count(b"\r") - raw.count(b"\r\n")
    r["lone_cr"] = lone
    r["lf_only"] = raw.count(b"\n") - raw.count(b"\r\n")
    if lone:
        idx = 0
        pos = []
        while True:
            i = raw.find(b"\r", idx)
            if i < 0:
                break
            if raw[i + 1:i + 2] != b"\n":
                pos.append({"line": raw[:i].count(b"\n") + 1,
                            "context": raw[max(0, i - 40):i + 20].decode("utf8", "replace")})
            idx = i + 1
        r["lone_cr_positions"] = pos
        r["problems"].append(f"{lone} lone CR byte(s) (mid-line carriage return)")
    if b"\t" in raw:
        r["problems"].append("tab character present")
    # title quoting
    for ln, line in enumerate(fm_lines, 1):
        if line.startswith("title:"):
            v = line.split(":", 1)[1].strip()
            if not (v.startswith('"') and v.endswith('"')):
                r["notes"].append("title not quoted")
    return r


def main():
    out = {"vocabulary": {"kinds": VOC["kinds"], "statuses": VOC["statuses"],
                          "status_by_kind": VOC["status_by_kind"],
                          "artifact_roles": VOC["artifact_roles"],
                          "relations": VOC["relations"]},
           "items": [check(i) for i in ITEMS]}
    (HERE / "yaml_check.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n",
                                          encoding="utf8")
    for it in out["items"]:
        print("=" * 100)
        print(it["path"], it["size"], "bytes", it["sha256"])
        print(" kind/status:", it.get("kind"), "/", it.get("status"),
              " relations:", it.get("relation_count"), " artifacts:", it.get("artifact_count"))
        print(" problems:", it["problems"] or "none")
        print(" notes:", it["notes"] or "none")
        if it.get("colon_hazards"):
            print(" colon hazards:", json.dumps(it["colon_hazards"], ensure_ascii=False, indent=1))
        print(" raw: crlf", it["crlf"], "lf-only", it["lf_only"], "lone-cr", it["lone_cr"])
    print("\nwrote", HERE / "yaml_check.json")


if __name__ == "__main__":
    main()
