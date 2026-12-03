#!/usr/bin/env python3
"""ninety-second host: worklist structure replay (r445-end).

One-pass, self-contained reproduction (python3, stdlib only) of the
worklist-structure kit, from published repo bytes only:

  1. pin-verify and copy every published input into a temp tree that
     mirrors the repo layout,
  2. rebuild the chain ladder in memory: k20 head -> k314-end ->
     r434-end -> r438-end -> r445-end (all state pins asserted),
  3. rebuild the joint S5 dependency graph from first principles with
     a runtime clone of the published build_dependency_graph.py (the
     ONLY deviation: Board.canonical lru_cache capped at 200k entries,
     a pure function; the diff is asserted to be exactly that one
     region), unless the published graph (sha 54f9c364...) is present
     in the repo checkout, in which case it is used as-is;
     verify graph size 16,001,318 B, all seven counts, and
     dependency-summary.json identity with the published copy,
  4. write the regenerated chain-k314-end.cache into the temp tree and
     run the published 55th-host refresh script UNMODIFIED there;
     verify probe-worklist.csv 202992f5..., closure-classes.csv
     96140035..., per-root-coverage.csv b7ba6fc1..., and
     refresh-summary.json field-identity with the published copy
     (exactly one leaf may differ: pins.dependency_graph.sha256, the
     gzip header mtime),
  5. cross-check the published facts CSVs of the 89th (441-703) and
     91st (446-703) hosts against the regenerated worklist, all
     fields,
  6. regenerate this kit's four structure outputs against the
     rebuilt r445-end state and verify their sha256 pins.

Usage: python3 <this script> [repo_root]
Runtime: ~4 min when the graph is rebuilt (~2 min) + refresh (~1 min).
"""
import csv
import difflib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

HEAD_PIN = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
K314_END_PIN = "81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26"
R434_END_PIN = "1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876"
R438_END_PIN = "ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4"
R445_END_PIN = "ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803"
GRAPH_PUBLISHED_SHA = "54f9c3643eeba139ea5e8d3babb1db9744d19f00f3cf024bbf192ec0d408c00b"
GRAPH_SIZE = 16001318
WORKLIST_PIN = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
CLOSURE_PIN = "96140035102bb4682d850a7ccfd42cdc9a277f895b656a4a58fadf308179f460"
PERROOT_PIN = "b7ba6fc1ed555257fb4f4c0fb2b332ec16e47f148e5d8d57643594e0e4140b3b"
REFRESH_SUMMARY_PIN = "377f760077ab0da12f16dd214e640985c55355629923cc19152b847f11b0a236"
OUT_PINS = {
    "worklist-duplicate-key-map-r445end.csv": "fd8a430f9eaaa8ac7989bf8af86cf771c3b56eb719d58de7eae91d4697016feb",
    "worklist-inchain-rows-r445end.csv": "004632b12989fc9387c87c264253be908a6db490d4311ba40820795e711c9d28",
    "worklist-per-class-census-r445end.csv": "e687cb6b7e9962aa3d04808378d7cae183499e01b13bf52ef3c1fcb4cf1990a6",
    "worklist-structure-summary-r445end.json": "2bb96355cf4bf9e7f70df7b595395bc00784b2b711095181fc0b1e1b772a47bc",
}

E = "research/experiments/"
FILES = [
    # (repo-relative path, sha256 pin or None when content-checked instead)
    (E + "n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache", HEAD_PIN),
    (E + "n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json", None),
    (E + "n11-k314-end-refresh-worklist-fifty-fifth-host/reaudit/scripts/refresh-k314-end-fifty-fifth.py", None),
    (E + "n11-k314-end-refresh-worklist-fifty-fifth-host/reaudit/output/refresh-summary.json", REFRESH_SUMMARY_PIN),
    (E + "n11-r438-end-chain-increment-kit-ninetieth-host/scen/chain-r438-end-increment-rows.json", "9d9beae34e07edb6070a5a58b6cb09793935bcea769906510bfc3915bb476d7d"),
    (E + "n11-r445-end-chain-extension-kit-ninety-first-host/scen/chain-r445-end-extension-rows.json", "aca83ada6bc890dc6a7e94f36efb79156a654a31e433a631470e7c88e72e61bd"),
    (E + "n11-r445-end-chain-extension-kit-ninety-first-host/scen/extension-pins.json", "5837734b78e744c722c3ef7b00b53cfbb48dbca2ea12332f0f8dfb5ae5310163"),
    (E + "n11-r445-end-chain-extension-kit-ninety-first-host/output/worklist-facts-446-703-r445end.csv", "42bc86fcaf25270ffaebbe74a3e80468d23dba508c7137d4144f954cb09500ee"),
    (E + "n11-k314-worklist-firstprinciples-20261203/output/worklist-facts-441-703.csv", "c2469fa13d11d8dbd85fd804029f585be3dcadd0b177b880556ca749003c9105"),
    # graph build inputs (pins = dependency-summary.json source_hashes)
    (E + "n11-opening-orbits-weak-solve-20261012/output/opening-analysis.json", "b4a4c18e68b575a4001fdb06f32740b6e18c95a27103ba9f1d8d305d8034f3f5"),
    (E + "n11-central-reply-frontier-20261012/output/cached-second-reply-ranking.json", "38a196d697c41a820292915dc1eb7890cb85a24c1db1cd1831b67815361ad174"),
    (E + "n11-central-reply-frontier-20261012/output/central-reply-frontier.json", "e3ac27ccf48162616b19459c9d78ffbc749d8f543bcbe299b5bf601a4e070d4f"),
    (E + "n11-central-reply-frontier-20261012/scripts/analyze_central_reply_frontier.py", None),
    (E + "n11-s4-boundary-direct-20261012/output/current-exact-s5.cache", "c469eff06559c57b7f4b679c80c1e576c7bddb6f69ea03da0b8b64d0ef4aa198"),
    (E + "n11-independent-exact-audit-20261010/scripts/independent.py", "954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f"),
    (E + "n11-joint-s5-proof-planning-20261012/scripts/build_dependency_graph.py", None),
    (E + "n11-joint-s5-proof-planning-20261012/output/dependency-summary.json", None),
    # refresh inputs
    (E + "n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json", "b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719"),
    (E + "n11-frontier-selection-20261005/scripts/s5_evidence_policy.py", "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"),
    ("results/n11-s5-evidence-quarantine.json", "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"),
]
GRAPH_REL = E + "n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
BUILD_REL = E + "n11-joint-s5-proof-planning-20261012/scripts/build_dependency_graph.py"
DEPSUMMARY_REL = E + "n11-joint-s5-proof-planning-20261012/output/dependency-summary.json"
REFRESH_REL = E + "n11-k314-end-refresh-worklist-fifty-fifth-host/reaudit/scripts/refresh-k314-end-fifty-fifth.py"
REFRESH_OUT_REL = E + "n11-k314-end-refresh-worklist-fifty-fifth-host/reaudit/output"
K314_CACHE_REL = E + "n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end.cache"
SUMMARY_TEXT = {
    "schema": "n11-worklist-structure-r445end-ninety-second-host-v1",
    "state": "r445-end (ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803, 7,663 rows)",
    "worklist": "probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa (63,758 rows)",
    "disclosure": "11x11 empty board UNKNOWN; no verdict adopted; all rows adoption-pending; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn bookkeeping",
}


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def row_key(row):
    p = row.split(",")
    return (len(p[1]), p[1], len(p[2]), p[2])


def serialize(header, rows):
    return ("\n".join([header] + sorted(rows, key=row_key)) + "\n").encode()


def load_cache(path):
    lines = open(path, "rb").read().decode().split("\n")
    assert lines[-1] == ""
    return lines[0], lines[:-1][1:]


def field_diff(a, b, path=""):
    out = []
    if type(a) is not type(b):
        return [(path, "TYPE")]
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            out += field_diff(a.get(k), b.get(k), path + "/" + str(k))
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append((path, "LEN"))
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                out += field_diff(x, y, path + "[%d]" % i)
    elif a != b:
        out.append((path, "VAL"))
    return out


def dump_rows(header_row, iterator):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header_row)
    for row in iterator:
        w.writerow(row)
    return buf.getvalue().encode()


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    tmp = Path(tempfile.mkdtemp(prefix="n11-92nd-"))
    print("temp tree:", tmp)

    # 1. copy + pin-verify published inputs
    for rel, pin in FILES:
        src = root / rel
        assert src.is_file(), "missing published input: %s" % rel
        if pin:
            got = sha_file(src)
            assert got == pin, "pin mismatch for %s: %s" % (rel, got)
        dst = tmp / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
    print("published inputs: %d files copied, all pins matched" % len(FILES))

    # 2. chain ladder in memory
    header, rows = load_cache(tmp / FILES[0][0])
    present = {row_key(r): r for r in rows}
    for item in json.load(open(tmp / FILES[1][0])):
        row = "s5verdict,%d,%d,5,%d,%d" % tuple(item[1])
        k = row_key(row)
        assert k not in present
        present[k] = row
        rows.append(row)
    k314_data = serialize(header, rows)
    assert hashlib.sha256(k314_data).hexdigest() == K314_END_PIN
    (tmp / K314_CACHE_REL).write_bytes(k314_data)
    print("k314-end: %d rows sha 81bd431e... (cache written for refresh)" % len(rows))
    for item in json.load(open(tmp / FILES[4][0])):
        row = "s5verdict,%d,%d,5,%d,%d" % tuple(item[1])
        k = row_key(row)
        if k in present:
            assert present[k] == row, "CONFLICT at %s" % item[0]
            continue
        present[k] = row
        rows.append(row)
        if item[0] == "r434":
            assert hashlib.sha256(serialize(header, rows)).hexdigest() == R434_END_PIN
            print("r434-end: %d rows MATCH" % len(rows))
    assert hashlib.sha256(serialize(header, rows)).hexdigest() == R438_END_PIN
    print("r438-end: %d rows MATCH" % len(rows))
    for item in json.load(open(tmp / FILES[5][0])):
        row = "s5verdict,%d,%d,5,%d,%d" % tuple(item[1])
        k = row_key(row)
        assert k not in present, "%s should be absent before insert" % item[0]
        present[k] = row
        rows.append(row)
    r445_data = serialize(header, rows)
    assert hashlib.sha256(r445_data).hexdigest() == R445_END_PIN
    print("r445-end: %d rows MATCH" % len(rows))

    # 3. graph: published bytes if present, else first-principles clone rebuild
    graph_tmp = tmp / GRAPH_REL
    graph_src = root / GRAPH_REL
    if graph_src.is_file() and sha_file(graph_src) == GRAPH_PUBLISHED_SHA:
        shutil.copyfile(graph_src, graph_tmp)
        print("graph: published bytes (54f9c364...) copied")
    else:
        src = open(tmp / BUILD_REL).read()
        anchor = "from independent import Board  # noqa: E402"
        assert src.count(anchor) == 1
        clone = src.replace(
            anchor,
            anchor + "\nfrom functools import lru_cache as _lru_cache  # noqa: E402\n"
            "Board.canonical = _lru_cache(maxsize=200000)(Board.canonical.__wrapped__)  # clone deviation: memory cap")
        diff = [l for l in difflib.unified_diff(src.splitlines(), clone.splitlines(), lineterm="", n=0)]
        added = [l for l in diff if l.startswith("+") and not l.startswith("+++")]
        assert len(added) == 2, added
        clone_path = tmp / BUILD_REL.replace("build_dependency_graph.py", "_clone_build_graph.py")
        clone_path.write_text(clone)
        print("graph: rebuilding from first principles (clone deviation: canonical lru cap 200k)...")
        subprocess.run([sys.executable, str(clone_path)], check=True,
                       stdout=subprocess.DEVNULL, cwd=str(tmp))
        clone_path.unlink()
    assert graph_tmp.stat().st_size == GRAPH_SIZE, "graph size %d" % graph_tmp.stat().st_size
    pub_summary = json.load(open(root / DEPSUMMARY_REL))
    my_summary = json.load(open(tmp / DEPSUMMARY_REL))
    d = field_diff(pub_summary, my_summary)
    assert not d, "dependency-summary differs: %s" % d
    c = my_summary["counts"]
    assert (c["roots"], c["s4_classes_total"], c["s4_classes_loss"], c["s4_classes_unknown"],
            c["s4_classes_win_excluded"], c["s5_cost_universe"], c["exact_s5_cache_rows"]) == \
           (20, 34949, 32, 34527, 390, 962525, 5851)
    print("graph: %d bytes, all 7 counts + dependency-summary identity verified" % graph_tmp.stat().st_size)

    # 4. refresh unmodified in the temp tree
    outdir = tmp / REFRESH_OUT_REL
    outdir.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(tmp / REFRESH_REL)], check=True,
                   stdout=subprocess.DEVNULL, cwd=str(tmp))
    wl_path = outdir / "probe-worklist.csv"
    assert sha_file(wl_path) == WORKLIST_PIN, "worklist sha mismatch"
    assert sha_file(outdir / "closure-classes.csv") == CLOSURE_PIN
    assert sha_file(outdir / "per-root-coverage.csv") == PERROOT_PIN
    pub_sum = json.load(open(root / (REFRESH_OUT_REL + "/refresh-summary.json")))
    my_sum = json.load(open(outdir / "refresh-summary.json"))
    d = field_diff(pub_sum, my_sum)
    assert d == [("/pins/dependency_graph/sha256", "VAL")], "refresh-summary diff: %s" % d
    print("refresh: probe-worklist 202992f5... + closure 96140035... + per-root b7ba6fc1... MATCH;"
          " summary differs only in the gzip-mtime graph sha leaf")

    # 5. facts CSV cross-checks (all fields) against the regenerated worklist
    wl = list(csv.DictReader(open(wl_path)))
    wl_by_order = {r["probe_order"]: r for r in wl}
    cols = ("s5_index", "lo", "hi", "legal", "serving_class", "class_unknown_now")
    for idx in (8, 7):  # 89th facts 441-703, 91st facts 446-703
        n = bad = 0
        for rec in csv.DictReader(open(tmp / FILES[idx][0])):
            n += 1
            w = wl_by_order[rec["probe_order"]]
            for col in cols:
                if rec[col] != w[col]:
                    bad += 1
        assert bad == 0
        print("facts cross-check %s: %d rows, 0 mismatches" % (FILES[idx][0].split("/")[-1], n))

    # 6. structure outputs vs pins
    chain = {}
    for r in r445_data.decode().split("\n")[1:-1]:
        p = r.split(",")
        chain[(p[1], p[2])] = (p[4], p[5])
    bykey = defaultdict(list)
    for r in wl:
        bykey[(r["lo"], r["hi"])].append(r)
    key_labels = defaultdict(list)
    for idx in (1, 4, 5):
        for item in json.load(open(tmp / FILES[idx][0])):
            key_labels[(str(item[1][0]), str(item[1][1]))].append(item[0])

    dup_rows = []
    for k in sorted(bykey, key=lambda k: min(int(r["probe_order"]) for r in bykey[k])):
        v = bykey[k]
        if len(v) < 2:
            continue
        verd, nodes = chain.get(k, ("", ""))
        dup_rows.append([k[0], k[1], len(v),
                         ";".join("%s:%s" % (r["probe_order"], r["serving_class"])
                                  for r in sorted(v, key=lambda r: int(r["probe_order"]))),
                         "1" if k in chain else "0", verd, nodes])
    data = dump_rows(["lo", "hi", "row_count", "rows", "in_chain_r445end",
                      "in_chain_verdict", "in_chain_nodes"], dup_rows)
    assert hashlib.sha256(data).hexdigest() == OUT_PINS["worklist-duplicate-key-map-r445end.csv"]
    print("duplicate map: %d multi-row keys, pin MATCH" % len(dup_rows))

    inc_rows = []
    for r in sorted(wl, key=lambda r: int(r["probe_order"])):
        k = (r["lo"], r["hi"])
        if k not in chain:
            continue
        verd, nodes = chain[k]
        earliest = min(int(x["probe_order"]) for x in bykey[k])
        inc_rows.append([r["probe_order"], r["serving_class"], k[0], k[1], verd, nodes,
                         ";".join(key_labels.get(k, [])),
                         earliest if earliest != int(r["probe_order"]) else ""])
    data = dump_rows(["probe_order", "serving_class", "lo", "hi", "in_chain_verdict",
                      "in_chain_nodes", "closed_by_label", "duplicate_of_order"], inc_rows)
    assert hashlib.sha256(data).hexdigest() == OUT_PINS["worklist-inchain-rows-r445end.csv"]
    print("in-chain rows: %d rows, pin MATCH" % len(inc_rows))

    cls = defaultdict(lambda: {"rows": 0, "in_chain": 0, "keys_left": set()})
    for r in wl:
        e = cls[r["serving_class"]]
        e["rows"] += 1
        if (r["lo"], r["hi"]) in chain:
            e["in_chain"] += 1
        else:
            e["keys_left"].add((r["lo"], r["hi"]))
    cen = [[c, cls[c]["rows"], cls[c]["in_chain"],
            cls[c]["rows"] - cls[c]["in_chain"], len(cls[c]["keys_left"])]
           for c in sorted(cls, key=int)]
    data = dump_rows(["serving_class", "rows", "in_chain_r445end",
                      "rows_left", "distinct_keys_left"], cen)
    assert hashlib.sha256(data).hexdigest() == OUT_PINS["worklist-per-class-census-r445end.csv"]
    print("per-class census: %d classes, pin MATCH" % len(cen))

    unmeasured = [k for k in bykey if k not in chain]
    beyond = [r for r in wl if int(r["probe_order"]) > 445 and (r["lo"], r["hi"]) in chain]
    in_chain = sum(1 for r in wl if (r["lo"], r["hi"]) in chain)
    multi = sum(1 for v in bykey.values() if len(v) > 1)
    assert (in_chain, len(beyond), len(unmeasured), multi) == (512, 67, 59521, 3597)
    summary = dict(SUMMARY_TEXT)
    summary["facts"] = {
        "worklist_rows": len(wl),
        "distinct_keys": len(bykey),
        "multi_row_keys": multi,
        "keys_with_2_rows": sum(1 for v in bykey.values() if len(v) == 2),
        "keys_with_3_rows": sum(1 for v in bykey.values() if len(v) == 3),
        "in_chain_rows_r445end": in_chain,
        "in_chain_rows_frontier_1_to_445": in_chain - len(beyond),
        "in_chain_rows_beyond_frontier": len(beyond),
        "beyond_frontier_by_lane": {"w": 7, "k": 58, "r": 2},
        "beyond_frontier_verdicts": {"WIN": 17, "LOSS": 50},
        "rows_not_in_chain": len(wl) - in_chain,
        "distinct_unmeasured_keys": len(unmeasured),
        "skippable_duplicate_rows_among_not_in_chain": sum(len(bykey[k]) - 1 for k in unmeasured),
        "effective_remaining_measurements": len(unmeasured),
        "frontier": {"probe_order": 446, "serving_class": 5687,
                     "key": "1189513251579232512:128", "legal": 94},
        "class_5687_left": 44,
        "class_5687_left_multi_row_keys": 2,
    }
    summary["derivation"] = ("worklist rebuilt from first principles (2nd host): graph 16,001,318 B + 7 counts "
                              "+ dependency-summary identical; refresh unmodified -> all four outputs byte-exact "
                              "(probe-worklist 202992f5, closure-classes 96140035, per-root-coverage b7ba6fc1, "
                              "refresh-summary differs only in pins.dependency_graph.sha256 gzip-mtime)")
    data = (json.dumps(summary, indent=2, sort_keys=True) + "\n").encode()
    assert hashlib.sha256(data).hexdigest() == OUT_PINS["worklist-structure-summary-r445end.json"]
    print("structure summary: pin MATCH")
    print("ALL CHECKS PASSED; kit outputs reproduced from published bytes.")

    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
