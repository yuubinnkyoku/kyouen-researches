"""YAML / front-matter audit for K1472..K1476.

Checks
  * required fields and types
  * kind/status against VOCABULARY.yaml status_by_kind
  * id matches the filename prefix
  * topics subset of the controlled vocabulary
  * artifact paths exist (repo-relative file), role vocabulary, note present,
    no absolute path / URL / directory
  * relation types in vocabulary, targets exist, notes present, no self loops
  * unquoted ": " inside plain YAML scalars
  * dangling / truncated fragments: empty values, unbalanced brackets and
    backticks, TODO markers, Knnnn references that do not exist,
    backticked research/ paths that do not exist

Read-only; writes yaml_check.json.
"""
import glob
import json
import os
import re

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
ITEMS = [
    "K1472-constant-intersection-spectrum.md",
    "K1473-w35-two-ovoid.md",
    "K1474-w37-three-ovoid-search.md",
    "K1475-moment-sieve-negative.md",
    "K1476-w35-complete-movoid-census.md",
]
ITEMDIR = os.path.join(ROOT, "research/knowledge/items")
VOCAB = yaml.safe_load(open(os.path.join(ROOT, "research/knowledge/VOCABULARY.yaml"),
                            encoding="utf-8"))

report = {"items": {}, "summary": {}}


def item_exists(k):
    return bool(glob.glob(os.path.join(ITEMDIR, f"{k}-*.md"))) or \
        os.path.isfile(os.path.join(ITEMDIR, f"{k}.md"))


def split_front(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, None, None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), lines[:i], lines[i + 1:]
    return None, None, None


for name in ITEMS:
    path = os.path.join(ITEMDIR, name)
    text = open(path, encoding="utf-8").read()
    raw, fm_lines, body_lines = split_front(text)
    body = "\n".join(body_lines or [])
    r = {"file": name, "errors": [], "warnings": [], "fields": {}}

    if raw is None:
        r["errors"].append("no YAML front matter")
        report["items"][name] = r
        continue
    try:
        fm = yaml.safe_load(raw)
    except Exception as e:
        r["errors"].append(f"YAML parse error: {e}")
        report["items"][name] = r
        continue
    if not isinstance(fm, dict):
        r["errors"].append("front matter is not a mapping")
        report["items"][name] = r
        continue

    required = ["id", "title", "kind", "status", "topics", "aliases",
                "relations", "artifacts"]
    for k in required:
        if k not in fm:
            r["errors"].append(f"missing required field: {k}")
    r["fields"] = {k: fm.get(k) for k in required}

    # id vs filename
    prefix = name.split("-")[0]
    if fm.get("id") != prefix:
        r["errors"].append(f"id {fm.get('id')!r} != filename prefix {prefix!r}")

    # kind / status
    kind, status = fm.get("kind"), fm.get("status")
    if kind not in VOCAB["kinds"]:
        r["errors"].append(f"kind {kind!r} not in vocabulary")
    else:
        allowed = VOCAB["status_by_kind"].get(kind, [])
        if status not in allowed:
            r["errors"].append(f"status {status!r} not allowed for kind {kind!r} (allowed {allowed})")
    if status not in VOCAB["statuses"]:
        r["errors"].append(f"status {status!r} not in vocabulary")

    # title
    title = fm.get("title")
    if not isinstance(title, str) or not title.strip():
        r["errors"].append("title empty")
    else:
        if title.rstrip().endswith(("、", ",", ":", "：", "—", "-")):
            r["warnings"].append(f"title ends with a dangling character: {title[-1]!r}")

    # topics / aliases
    topics = fm.get("topics")
    if not isinstance(topics, list) or not topics:
        r["errors"].append("topics is not a non-empty list")
    else:
        bad = [t for t in topics if t not in VOCAB["topics"]]
        if bad:
            r["errors"].append(f"topics not in vocabulary: {bad}")
        if len(set(topics)) != len(topics):
            r["warnings"].append("duplicate topics")
    aliases = fm.get("aliases")
    if not isinstance(aliases, list) or not aliases:
        r["errors"].append("aliases is not a non-empty list")
    else:
        if any((not isinstance(a, str)) or not a.strip() for a in aliases):
            r["errors"].append("empty alias")
        if len(set(aliases)) != len(aliases):
            r["warnings"].append("duplicate aliases")

    # relations
    rels = fm.get("relations")
    if not isinstance(rels, list) or not rels:
        r["errors"].append("relations is not a non-empty list")
    else:
        for i, rel in enumerate(rels):
            if not isinstance(rel, dict):
                r["errors"].append(f"relations[{i}] not a mapping")
                continue
            for k in ("type", "target", "note"):
                if k not in rel or (k == "note" and not str(rel.get(k, "")).strip()):
                    r["errors"].append(f"relations[{i}] missing/empty {k}")
            rt = rel.get("type")
            if rt not in VOCAB["relations"]:
                r["errors"].append(f"relations[{i}] type {rt!r} not in vocabulary")
            tgt = str(rel.get("target", ""))
            if not re.fullmatch(r"K\d{4}", tgt):
                r["errors"].append(f"relations[{i}] malformed target {tgt!r}")
            elif tgt == fm.get("id"):
                r["errors"].append(f"relations[{i}] self loop")
            elif not item_exists(tgt):
                r["errors"].append(f"relations[{i}] target {tgt} has no item file")
            if rt in ("depends_on", "supersedes") and tgt == fm.get("id"):
                r["errors"].append(f"relations[{i}] forbidden self {rt}")
        targets = [rel.get("target") for rel in rels if isinstance(rel, dict)]
        if len(set(targets)) != len(targets):
            r["warnings"].append("duplicate relation targets")

    # artifacts
    arts = fm.get("artifacts")
    if not isinstance(arts, list) or not arts:
        r["errors"].append("artifacts is not a non-empty list")
    else:
        for i, art in enumerate(arts):
            if not isinstance(art, dict):
                r["errors"].append(f"artifacts[{i}] not a mapping")
                continue
            for k in ("path", "role", "note"):
                if k not in art or not str(art.get(k, "")).strip():
                    r["errors"].append(f"artifacts[{i}] missing/empty {k}")
            p = str(art.get("path", ""))
            role = art.get("role")
            if role not in VOCAB["artifact_roles"]:
                r["errors"].append(f"artifacts[{i}] role {role!r} not in vocabulary")
            if p.startswith("/") or re.match(r"^[A-Za-z]:[\\/]", p):
                r["errors"].append(f"artifacts[{i}] absolute path {p!r}")
            if "://" in p:
                r["errors"].append(f"artifacts[{i}] external URL {p!r}")
            if "\\" in p:
                r["warnings"].append(f"artifacts[{i}] backslash path {p!r}")
            full = os.path.join(ROOT, p)
            if os.path.isdir(full):
                r["errors"].append(f"artifacts[{i}] path is a directory {p!r}")
            elif not os.path.isfile(full):
                r["errors"].append(f"artifacts[{i}] path missing {p!r}")

    # unquoted colon-space inside plain scalars
    colon_lines = []
    for ln in fm_lines:
        m = re.match(r"^(\s*)(-\s+)?([A-Za-z_]+):\s+(.*)$", ln)
        if not m:
            continue
        val = m.group(4)
        if val[:1] in ("'", '"', "|", ">", "[", "{"):
            continue
        if ": " in val:
            colon_lines.append(ln)
    if colon_lines:
        r["errors"].append(f"unquoted colon-space in plain scalar: {colon_lines}")

    # dangling / truncated fragments
    body_checks = {}
    for ch_open, ch_close, label in (("(", ")", "ascii-paren"),
                                     ("（", "）", "jp-paren"),
                                     ("[", "]", "bracket"),
                                     ("「", "」", "jp-quote"),
                                     ("『", "』", "jp-double-quote")):
        if body.count(ch_open) != body.count(ch_close):
            r["warnings"].append(
                f"unbalanced {label}: {body.count(ch_open)} vs {body.count(ch_close)}")
    odd_backtick = [i + 1 for i, ln in enumerate(body_lines)
                    if not ln.strip().startswith("```") and ln.count("`") % 2]
    if odd_backtick:
        r["warnings"].append(f"lines with odd backtick count: {odd_backtick}")
    markers = re.findall(r"\b(TODO|FIXME|TBD|XXX)\b", body)
    if markers:
        r["warnings"].append(f"placeholder markers: {set(markers)}")

    # Knnnn references exist
    refs = sorted(set(re.findall(r"K(\d{4})", body)))
    missing = [k for k in refs if not item_exists("K" + k)]
    if missing:
        r["warnings"].append(f"K references without item file: {missing}")

    # backticked research/... paths exist
    ticked = re.findall(r"`(research/[^`]+)`", body)
    missing_paths = [p for p in ticked if not os.path.exists(os.path.join(ROOT, p))]
    if missing_paths:
        r["warnings"].append(f"backticked research paths missing: {missing_paths}")

    # body must not be empty / stub
    if len(body.strip()) < 200:
        r["errors"].append("body too short")
    if re.search(r"^\s*#\s*$", body, re.M):
        r["warnings"].append("empty markdown heading")

    r["k_refs"] = refs
    r["n_artifacts"] = len(arts or [])
    r["n_relations"] = len(rels or [])
    report["items"][name] = r

report["summary"] = {
    "n_items": len(ITEMS),
    "items_with_errors": [n for n, r in report["items"].items() if r["errors"]],
    "items_with_warnings": [n for n, r in report["items"].items() if r["warnings"]],
}
with open(os.path.join(os.path.dirname(__file__), "yaml_check.json"), "w",
          encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=1)

for name, r in report["items"].items():
    print(f"== {name}")
    print(f"   kind={r['fields'].get('kind')} status={r['fields'].get('status')} "
          f"relations={r.get('n_relations')} artifacts={r.get('n_artifacts')}")
    for e in r["errors"]:
        print("   ERROR  ", e)
    for w in r["warnings"]:
        print("   WARN   ", w)
print()
print("summary:", json.dumps(report["summary"], ensure_ascii=False))
