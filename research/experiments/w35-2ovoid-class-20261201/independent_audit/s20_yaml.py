"""YAML / schema check for K1472 and K1473 (independent implementation).

Rules taken from research/knowledge/SCHEMA.md and
research/knowledge/VOCABULARY.yaml:
  * front matter delimited by '---', parseable by PyYAML
  * required fields: id, title, kind, status, topics, aliases, relations, artifacts
  * kind in kinds, status allowed for that kind, topics subset of vocabulary
  * relation type in vocabulary, target exists as an item, no self edge
  * artifact role in vocabulary, repo-relative POSIX path that exists and is a file
  * no unquoted ':' + space inside a front matter value
  * markdown links [text](target) resolve; backticked repo paths resolve
  * no dangling reference to a section heading
Writes yaml_check.json.
"""
from __future__ import annotations

import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
ITEMS = os.path.join(ROOT, "research", "knowledge", "items")

TARGETS = [
    "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    "research/knowledge/items/K1473-w35-two-ovoid.md",
]


def load_vocab():
    with open(os.path.join(ROOT, "research", "knowledge", "VOCABULARY.yaml"),
              "r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def item_ids():
    out = {}
    for fn in os.listdir(ITEMS):
        m = re.match(r"^(K\d+)", fn)
        if m:
            out[m.group(1)] = fn
    return out


def main():
    vocab = load_vocab()
    ids = item_ids()
    report = {"vocabulary_keys": sorted(vocab.keys()), "items": {}}
    for rel in TARGETS:
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
        lines = text.split("\n")
        rec = {"path": rel, "errors": [], "warnings": []}
        if not text.startswith("---"):
            rec["errors"].append("file does not start with '---'")
        end = None
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                end = i
                break
        if end is None:
            rec["errors"].append("front matter not terminated")
            report["items"][rel] = rec
            continue
        fm_text = "\n".join(lines[1:end])
        body = "\n".join(lines[end + 1:])
        try:
            fm = yaml.safe_load(fm_text)
        except Exception as exc:  # noqa: BLE001
            rec["errors"].append(f"YAML parse failure: {exc}")
            report["items"][rel] = rec
            continue
        required = ["id", "title", "kind", "status", "topics", "aliases",
                    "relations", "artifacts"]
        for f in required:
            if f not in fm:
                rec["errors"].append(f"missing required field: {f}")
        rec["id"] = fm.get("id")
        rec["kind"] = fm.get("kind")
        rec["status"] = fm.get("status")
        fn = os.path.basename(rel)
        if not fn.startswith(str(fm.get("id")) + "-"):
            rec["errors"].append(f"id {fm.get('id')} does not match filename {fn}")
        if fm.get("kind") not in vocab["kinds"]:
            rec["errors"].append(f"illegal kind: {fm.get('kind')}")
        allowed = vocab["status_by_kind"].get(fm.get("kind"), [])
        if fm.get("status") not in allowed:
            rec["errors"].append(
                f"status {fm.get('status')} not allowed for kind {fm.get('kind')}")
        bad_topics = [t for t in fm.get("topics", []) if t not in vocab["topics"]]
        if bad_topics:
            rec["errors"].append(f"topics outside vocabulary: {bad_topics}")
        rec["topics_ok"] = not bad_topics
        rec["aliases_count"] = len(fm.get("aliases") or [])
        # relations
        rels = fm.get("relations") or []
        rec["relations"] = []
        for r in rels:
            entry = {"type": r.get("type"), "target": r.get("target")}
            if r.get("type") not in vocab["relations"]:
                rec["errors"].append(f"illegal relation type: {r.get('type')}")
            if not re.fullmatch(r"K\d+", str(r.get("target"))):
                rec["errors"].append(f"malformed relation target: {r.get('target')}")
            if r.get("target") == fm.get("id"):
                rec["errors"].append("self relation")
            if r.get("target") not in ids:
                rec["errors"].append(f"dangling relation target: {r.get('target')}")
            entry["target_file"] = ids.get(r.get("target"))
            entry["has_note"] = bool(r.get("note"))
            rec["relations"].append(entry)
        # artifacts
        arts = fm.get("artifacts") or []
        rec["artifacts"] = []
        for a in arts:
            p = str(a.get("path", ""))
            entry = {"path": p, "role": a.get("role")}
            if a.get("role") not in vocab["artifact_roles"]:
                rec["errors"].append(f"illegal artifact role: {a.get('role')}")
            if p.startswith("/") or "://" in p or "\\" in p:
                rec["errors"].append(f"artifact path not repo-relative POSIX: {p}")
            full = os.path.join(ROOT, p.replace("/", os.sep))
            entry["exists"] = os.path.isfile(full)
            entry["is_dir"] = os.path.isdir(full)
            if not entry["exists"]:
                rec["errors"].append(f"artifact path missing: {p}")
            if entry["is_dir"]:
                rec["errors"].append(f"artifact path is a directory: {p}")
            if not a.get("note"):
                rec["warnings"].append(f"artifact without note: {p}")
            rec["artifacts"].append(entry)
        # unquoted colon-space inside a value
        for i, line in enumerate(lines[1:end], start=2):
            m = re.match(r"^\s*-\s*([A-Za-z0-9_-]+):\s(.*)$", line)
            if not m:
                m2 = re.match(r"^\s*([A-Za-z0-9_-]+):\s(.*)$", line)
                if not m2:
                    continue
                m = m2
            val = m.group(2)
            stripped = val.strip()
            if stripped[:1] in ("'", '"'):
                continue
            if ": " in stripped:
                rec["errors"].append(f"line {i}: unquoted colon-space: {line.strip()}")
        # markdown links
        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", body):
            tgt = m.group(1).strip()
            if "://" in tgt or tgt.startswith("#"):
                continue
            full = os.path.normpath(os.path.join(os.path.dirname(path), tgt.split("#")[0]))
            rec.setdefault("links", []).append({"target": tgt, "exists": os.path.exists(full)})
            if not os.path.exists(full):
                rec["warnings"].append(f"broken markdown link: {tgt}")
        # backticked paths that look like repo paths
        back = []
        for m in re.finditer(r"`([^`]+)`", body):
            tok = m.group(1).strip()
            if tok.startswith(("output/", "research/", "../")):
                cands = [os.path.join(ROOT, tok.replace("/", os.sep)),
                         os.path.join(ROOT, "research", "experiments",
                                      "w35-2ovoid-20261201", tok.replace("/", os.sep)),
                         os.path.join(ROOT, "research", "experiments",
                                      "cis-constant-intersection-20261201",
                                      tok.replace("/", os.sep))]
                ok = any(os.path.exists(c) for c in cands)
                back.append({"token": tok, "resolves": ok})
                if not ok:
                    rec["warnings"].append(f"backticked path does not resolve: {tok}")
        rec["backticked_paths"] = back
        # section references
        heads = [ln.strip() for ln in body.split("\n") if ln.strip().startswith("#")]
        rec["headings"] = heads
        for m in re.finditer(r"§\s*([^\s、。）]+)", body):
            rec["warnings"].append(f"section reference: §{m.group(1)}")
        rec["front_matter_key_order"] = [k for k in fm.keys()]
        report["items"][rel] = rec
    with open(os.path.join(HERE, "yaml_check.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    for rel, rec in report["items"].items():
        print("=" * 90)
        print(rel)
        print("  id/kind/status:", rec.get("id"), rec.get("kind"), rec.get("status"))
        print("  errors:", rec["errors"])
        print("  warnings:", rec["warnings"])
        print("  relations:", rec.get("relations"))
        print("  artifacts:", [(a["path"], a["role"], a["exists"]) for a in rec.get("artifacts", [])])
    print("WROTE yaml_check.json")


if __name__ == "__main__":
    main()
