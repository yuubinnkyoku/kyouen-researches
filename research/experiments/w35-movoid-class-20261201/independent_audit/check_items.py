"""YAML / schema / text checks for the five audited knowledge items.

Run: python check_items.py  (writes yaml_check.json next to this file)
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]
ITEMS = [
    "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    "research/knowledge/items/K1473-w35-two-ovoid.md",
    "research/knowledge/items/K1474-w37-three-ovoid-search.md",
    "research/knowledge/items/K1475-moment-sieve-negative.md",
    "research/knowledge/items/K1476-w35-complete-movoid-census.md",
]
OUT = Path(__file__).resolve().parent / "yaml_check.json"
REQUIRED = ["id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts"]

VOC = yaml.safe_load((ROOT / "research/knowledge/VOCABULARY.yaml").read_text(encoding="utf-8"))


def split_front_matter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("no opening ---")
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:]), i + 1
    raise ValueError("no closing ---")


def colon_space_scan(front):
    """Report ': ' occurrences that are not the first key-separator on a line."""
    hits = []
    for lineno, line in enumerate(front.splitlines(), start=2):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        # remove quoted regions to inspect only plain text
        plain = re.sub(r'"[^"]*"', '""', stripped)
        plain = re.sub(r"'[^']*'", "''", plain)
        positions = [m.start() for m in re.finditer(r":\s", plain)]
        # a sequence item may start with '- key: value'
        expected = 1 if re.match(r"^-?\s*[A-Za-z_][\w-]*:\s", plain) else 0
        if len(positions) > expected:
            hits.append({"line": lineno, "text": line, "colon_space_count": len(positions)})
    return hits


def duplicate_fragments(text, width=30):
    """Return 30-char shingles occurring at least twice (whitespace-normalised)."""
    norm = re.sub(r"\s+", " ", text)
    seen = {}
    for i in range(len(norm) - width + 1):
        s = norm[i:i + width]
        if s.strip() == "" or len(set(s)) <= 2:
            continue
        seen[s] = seen.get(s, 0) + 1
    dup = {s: c for s, c in seen.items() if c >= 2}
    # drop shingles fully inside a shorter reported duplicate: keep maximal start positions
    return dup


def dangling_check(front_obj):
    issues = []
    for key in ("scope", "evidence", "title"):
        v = front_obj.get(key)
        if isinstance(v, str):
            if not v.rstrip().endswith(("。", ".", "）", ")", "】", "」")):
                issues.append({"field": key, "why": "does not end with terminal punctuation"})
    for rel in front_obj.get("relations", []) or []:
        note = rel.get("note", "")
        if isinstance(note, str) and note and not note.rstrip().endswith(("。", ".", "）", ")")):
            issues.append({"field": f"relation note -> {rel.get('target')}", "why": "no terminal punctuation",
                           "text": note[-40:]})
    for art in front_obj.get("artifacts", []) or []:
        note = art.get("note", "")
        if isinstance(note, str) and note and not note.rstrip().endswith(("。", ".", "）", ")")):
            issues.append({"field": f"artifact note -> {art.get('path')}", "why": "no terminal punctuation",
                           "text": note[-40:]})
    return issues


def main():
    results = {}
    for rel in ITEMS:
        p = ROOT / rel
        text = p.read_text(encoding="utf-8")
        front, body, body_start = split_front_matter(text)
        entry = {"path": rel, "ok": True, "errors": [], "warnings": []}
        try:
            d = yaml.safe_load(front)
        except Exception as e:  # noqa: BLE001
            entry["ok"] = False
            entry["errors"].append(f"YAML parse error: {e}")
            results[rel] = entry
            continue
        if not isinstance(d, dict):
            entry["ok"] = False
            entry["errors"].append("front matter is not a mapping")
            results[rel] = entry
            continue

        missing = [k for k in REQUIRED if k not in d or d[k] in (None, "", [], {})]
        if missing:
            entry["ok"] = False
            entry["errors"].append(f"missing required fields: {missing}")

        fid = d.get("id")
        if not isinstance(fid, str) or not re.fullmatch(r"K\d{4}", fid):
            entry["ok"] = False
            entry["errors"].append(f"bad id: {fid!r}")
        elif not p.name.startswith(fid + "-"):
            entry["ok"] = False
            entry["errors"].append(f"filename does not start with id {fid}")

        kind = d.get("kind")
        status = d.get("status")
        if kind not in VOC["kinds"]:
            entry["ok"] = False
            entry["errors"].append(f"unknown kind {kind!r}")
        elif status not in VOC["status_by_kind"].get(kind, []):
            entry["ok"] = False
            entry["errors"].append(f"status {status!r} not allowed for kind {kind!r}")

        topics = d.get("topics") or []
        if not isinstance(topics, list) or not topics:
            entry["ok"] = False
            entry["errors"].append("topics is not a non-empty list")
        else:
            bad = [t for t in topics if t not in VOC["topics"]]
            if bad:
                entry["ok"] = False
                entry["errors"].append(f"unknown topics: {bad}")

        aliases = d.get("aliases") or []
        if not isinstance(aliases, list) or not aliases or not all(isinstance(a, str) for a in aliases):
            entry["ok"] = False
            entry["errors"].append("aliases is not a non-empty list of strings")

        rels = d.get("relations") or []
        if not isinstance(rels, list):
            entry["ok"] = False
            entry["errors"].append("relations is not a list")
            rels = []
        for r in rels:
            if not isinstance(r, dict) or set(r) < {"type", "target", "note"}:
                entry["ok"] = False
                entry["errors"].append(f"malformed relation {r!r}")
                continue
            if r["type"] not in VOC["relations"]:
                entry["ok"] = False
                entry["errors"].append(f"unknown relation type {r['type']!r}")
            tgt = str(r["target"])
            if not re.fullmatch(r"K\d{4}", tgt):
                entry["ok"] = False
                entry["errors"].append(f"bad relation target {tgt!r}")
            elif tgt == fid:
                entry["ok"] = False
                entry["errors"].append("self relation")
            else:
                matches = list((ROOT / "research/knowledge/items").glob(f"{tgt}-*.md"))
                if not matches:
                    entry["ok"] = False
                    entry["errors"].append(f"relation target {tgt} has no item file")

        arts = d.get("artifacts") or []
        if not isinstance(arts, list):
            entry["ok"] = False
            entry["errors"].append("artifacts is not a list")
            arts = []
        for a in arts:
            if not isinstance(a, dict) or set(a) < {"path", "role", "note"}:
                entry["ok"] = False
                entry["errors"].append(f"malformed artifact {a!r}")
                continue
            if a["role"] not in VOC["artifact_roles"]:
                entry["ok"] = False
                entry["errors"].append(f"unknown artifact role {a['role']!r}")
            ap = str(a["path"])
            if ap.startswith("/") or "\\" in ap or ap.endswith("/"):
                entry["ok"] = False
                entry["errors"].append(f"artifact path not repo-relative POSIX file: {ap!r}")
            else:
                target = ROOT / ap
                if not target.exists():
                    entry["ok"] = False
                    entry["errors"].append(f"artifact missing: {ap}")
                elif not target.is_file():
                    entry["ok"] = False
                    entry["errors"].append(f"artifact is not a file: {ap}")

        hits = colon_space_scan(front)
        if hits:
            entry["ok"] = False
            entry["errors"].append(f"unquoted colon-space candidates: {hits}")

        dups = duplicate_fragments(body)
        # keep only the longest few to report
        if dups:
            entry["warnings"].append({
                "duplicated_30char_fragments": len(dups),
                "examples": sorted(dups, key=lambda s: -dups[s])[:5],
            })

        entry["dangling_or_unterminated"] = dangling_check(d)
        if entry["dangling_or_unterminated"]:
            entry["warnings"].append({"unterminated_notes": len(entry["dangling_or_unterminated"])})

        entry["fields"] = {
            "id": fid, "kind": kind, "status": status,
            "topics": topics, "n_relations": len(rels), "n_artifacts": len(arts),
            "has_scope": bool(d.get("scope")), "has_evidence": bool(d.get("evidence")),
        }
        entry["artifact_paths"] = [a["path"] for a in arts if isinstance(a, dict)]
        entry["relation_targets"] = [r["target"] for r in rels if isinstance(r, dict)]
        results[rel] = entry

    OUT.write_text(json.dumps(results, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for rel, e in results.items():
        print(("OK  " if e["ok"] else "FAIL") + " " + rel)
        for err in e["errors"]:
            print("   ERROR:", err)
        for w in e["warnings"]:
            print("   warn:", str(w)[:200])
    print("wrote", OUT)


if __name__ == "__main__":
    main()
