#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""YAML / front-matter checks for K1465 and K1466 (audit2).

Reproduces the repository's own validator rules (tools/knowledge/common.py) for the
two audited items without calling layout_errors() (which would run `git ls-files`;
this audit must not run any git command).  Writes only `yaml_results.json` here.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ITEMS = REPO / "research/knowledge/items"
VOCAB = yaml.safe_load((REPO / "research/knowledge/VOCABULARY.yaml").read_text(encoding="utf-8"))
TARGETS = ["research/knowledge/items/K1465-w33-blocking-number-eleven.md",
           "research/knowledge/items/K1466-uniform-board-blocking-number-table.md",
           "research/knowledge/items/K1467-ag2q-minimum-blocking-sets.md"]

ALLOWED_FIELDS = {"id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts",
                  "scope", "evidence", "solution", "date", "created", "tags"}
REQUIRED_FIELDS = {"id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts"}


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise ValueError(f"duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def all_ids():
    ids = {}
    for path in sorted(ITEMS.glob("*.md")):
        m = re.match(r"(K[0-9]{4,})-", path.name)
        if m:
            ids[m.group(1)] = path.relative_to(REPO).as_posix()
    return ids


def colon_space_scan(front_text):
    """Report front-matter lines whose scalar value contains an unquoted ': '.

    In YAML a plain scalar cannot contain ': ' (it starts a mapping), so a hit here
    means either a quoted scalar (allowed) or a genuinely broken value.
    """
    hits = []
    for lineno, line in enumerate(front_text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = re.match(r"^(?P<indent>\s*)(?P<dash>- )?(?P<key>[A-Za-z_][A-Za-z0-9_]*):(?P<rest>.*)$", line)
        if not m:
            if ": " in line:
                hits.append({"line": lineno, "text": line, "reason": "no key prefix but contains ': '"})
            continue
        rest = m.group("rest")
        if not rest.startswith(" "):
            continue
        value = rest[1:].strip()
        if not value:
            continue
        if ": " not in value:
            continue
        quoted = ((value.startswith('"') and value.endswith('"'))
                  or (value.startswith("'") and value.endswith("'")))
        hits.append({"line": lineno, "text": line, "quoted": quoted,
                     "reason": "quoted scalar" if quoted else "UNQUOTED ': ' inside value"})
    return hits


def check_item(rel_path, known_ids):
    path = REPO / rel_path
    text = path.read_text(encoding="utf-8-sig")
    m = re.fullmatch(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.S)
    out = {"path": rel_path, "errors": [], "warnings": [], "facts": {}}
    if not m:
        out["errors"].append("missing front matter")
        return out
    front, body = m.group(1), m.group(2)
    try:
        item = yaml.load(front, Loader=UniqueLoader)
    except (yaml.YAMLError, ValueError) as exc:
        out["errors"].append(f"YAML parse failed: {exc}")
        return out
    if not isinstance(item, dict):
        out["errors"].append("front matter is not a mapping")
        return out

    idents = item.get("id")
    out["facts"]["id"] = idents
    out["facts"]["fields"] = sorted(item)
    if REQUIRED_FIELDS - set(item):
        out["errors"].append(f"missing required fields: {sorted(REQUIRED_FIELDS - set(item))}")
    if set(item) - ALLOWED_FIELDS:
        out["errors"].append(f"unknown fields: {sorted(set(item) - ALLOWED_FIELDS)}")
    if not isinstance(idents, str) or not re.fullmatch(r"K[0-9]{4,}", str(idents)):
        out["errors"].append(f"invalid id: {idents!r}")
    else:
        stem = Path(rel_path).stem
        if not re.fullmatch(re.escape(idents) + r"(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?", stem):
            out["errors"].append(f"filename does not match <id>-<lowercase-slug>: {stem}")
        if not stem.startswith(idents + "-"):
            out["errors"].append(f"filename does not start with id + '-': {stem}")
    for field in ("title", "scope", "evidence"):
        if field in item and (not isinstance(item[field], str) or not item[field].strip()):
            out["errors"].append(f"{field} must be a nonempty string")
    if len(body.strip()) < 60:
        out["warnings"].append("short knowledge body")

    for field, values in (("kind", "kinds"), ("status", "statuses")):
        if item.get(field) not in VOCAB[values]:
            out["errors"].append(f"invalid {field}: {item.get(field)!r}")
        else:
            out["facts"][field] = item[field]
    kind = item.get("kind")
    if kind in VOCAB["kinds"] and item.get("status") not in VOCAB["status_by_kind"][kind]:
        out["errors"].append(f"status {item.get('status')!r} not allowed for kind {kind!r}")
    else:
        out["facts"]["kind_status_legal"] = True

    for field in ("topics", "aliases", "relations", "artifacts"):
        if not isinstance(item.get(field), list):
            out["errors"].append(f"{field} must be a list")
    topics = item.get("topics") or []
    bad_topics = [t for t in topics if t not in VOCAB["topics"]]
    if bad_topics:
        out["errors"].append(f"unknown topics: {bad_topics}")
    if not topics:
        out["errors"].append("at least one topic required")
    out["facts"]["topics"] = topics

    aliases = item.get("aliases") or []
    out["facts"]["aliases"] = aliases
    for alias in aliases:
        if not isinstance(alias, str) or not alias.strip():
            out["errors"].append("alias must be a nonempty string")
        elif re.fullmatch(r"K[0-9]{4,}", alias):
            out["errors"].append(f"alias impersonates a K id: {alias}")

    artifacts = item.get("artifacts") or []
    out["facts"]["artifacts"] = []
    for art in artifacts:
        if not isinstance(art, dict):
            out["errors"].append("artifact must be a mapping")
            continue
        if set(art) - {"path", "role", "note", "commit", "anchor"}:
            out["errors"].append(f"unknown artifact field: {sorted(set(art) - {'path', 'role', 'note', 'commit', 'anchor'})}")
        p = art.get("path", "")
        entry = {"path": p, "role": art.get("role"), "exists": False}
        out["facts"]["artifacts"].append(entry)
        if (not isinstance(p, str) or not p or "\\" in p or ":" in p
                or Path(p).is_absolute() or ".." in Path(p).parts):
            out["errors"].append(f"invalid artifact path: {p!r}")
            continue
        target = REPO / p
        entry["exists"] = target.is_file()
        if not target.is_file():
            out["errors"].append(f"artifact missing: {p}")
        else:
            try:
                entry["inside_repo"] = target.resolve().is_relative_to(REPO.resolve())
            except OSError:
                entry["inside_repo"] = False
        if art.get("role") not in VOCAB["artifact_roles"]:
            out["errors"].append(f"unknown artifact role: {art.get('role')!r} for {p}")
        if not isinstance(art.get("note"), str) or not art["note"].strip():
            out["errors"].append(f"artifact requires a useful note: {p}")
        if "commit" in art and not re.fullmatch(r"[0-9a-f]{40}", str(art["commit"])):
            out["errors"].append(f"commit must be a full 40-hex SHA: {p}")

    relations = item.get("relations") or []
    out["facts"]["relations"] = []
    for rel in relations:
        if not isinstance(rel, dict):
            out["errors"].append("relation must be a mapping")
            continue
        if set(rel) - {"type", "target", "note"}:
            out["errors"].append(f"unknown relation field: {sorted(set(rel) - {'type', 'target', 'note'})}")
        rt, rtg = rel.get("type"), rel.get("target")
        out["facts"]["relations"].append({"type": rt, "target": rtg, "note": rel.get("note")})
        if rt not in VOCAB["relations"]:
            out["errors"].append(f"unknown relation type: {rt!r}")
        if not isinstance(rtg, str) or rtg not in known_ids:
            out["errors"].append(f"relation target does not exist: {rtg!r}")
        if rtg == idents and rt in {"depends_on", "supersedes"}:
            out["errors"].append(f"{rt} self-reference")

    hits = colon_space_scan(front)
    out["facts"]["colon_space_hits"] = hits
    unquoted = [h for h in hits if not h.get("quoted")]
    if unquoted:
        out["errors"].append(f"unquoted ': ' inside a scalar on lines {[h['line'] for h in unquoted]}")
    out["facts"]["colon_space_unquoted_count"] = len(unquoted)
    out["facts"]["colon_space_total"] = len(hits)
    out["ok"] = not out["errors"]
    return out


def main():
    known_ids = all_ids()
    results = {"targets": TARGETS, "known_relation_targets_found": {}, "items": []}
    for rel in TARGETS:
        r = check_item(rel, known_ids)
        results["items"].append(r)
        for reln in r["facts"].get("relations", []):
            t = reln.get("target")
            results["known_relation_targets_found"][t] = known_ids.get(t, None)
    results["all_ids_count"] = len(known_ids)
    results["all_ok"] = all(r["ok"] for r in results["items"])
    (HERE / "yaml_results.json").write_text(
        json.dumps(results, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for r in results["items"]:
        print(r["path"], "OK" if r["ok"] else "ERRORS")
        for e in r["errors"]:
            print("  ERROR:", e)
        for w in r["warnings"]:
            print("  WARN:", w)
        print("  facts:", json.dumps({k: v for k, v in r["facts"].items()
                                      if k in ("id", "kind", "status", "kind_status_legal",
                                               "topics", "colon_space_total",
                                               "colon_space_unquoted_count")}, ensure_ascii=False))
    print("all_ok:", results["all_ok"])


if __name__ == "__main__":
    main()
