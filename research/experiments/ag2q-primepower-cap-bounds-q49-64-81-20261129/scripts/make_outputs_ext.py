#!/usr/bin/env python3
"""Assemble out/results.json for the q=49/64/81 prime-power complete-cap
bounds kit. Reads the raw deterministic logs, verifies the three greedy-
terminal witnesses with BOTH implementations (C census + gf_verify.py),
and hard-fails if they disagree anywhere (GATE)."""
import json, subprocess, sys, hashlib
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
GFCAP = ROOT.parent / "gfcap"  # built from scripts/gfcap.c by fresh_run.sh

FIELDS = {
    49:  ("7", "2", "1,0,1"),
    64:  ("2", "6", "1,1,0,0,0,0,1"),
    81:  ("3", "4", "2,1,0,0,1"),
}

# witnesses: greedy terminal ids from the deterministic 40-restart seed-1 runs
# (q49_greedy40.log r=6, q64_greedy40.log r=0, q81_greedy40.log r=6)
WITNESS_LOG = {
    49: ("q49_greedy40.log", 6, 19),
    64: ("q64_greedy40.log", 0, 23),
    81: ("q81_greedy40.log", 6, 27),
}

def parse_terminal_ids(path, restart, k):
    tag = f"TERMINAL r={restart} size={k} ids:"
    for line in path.read_text().splitlines():
        if line.startswith(tag):
            return [int(x) for x in line[len(tag):].split()]
    raise AssertionError(f"terminal not found: {path.name} r={restart} k={k}")

def census(q, k, ids):
    p, e, mod = FIELDS[q]
    r = subprocess.run([str(GFCAP), p, e, mod, "census", str(k)] +
                       [str(i) for i in ids], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    out = r.stdout
    res = [l for l in out.splitlines() if l.startswith("RESULT")][0]
    d = {}
    for kv in res.split()[1:]:
        a, b = kv.split("=")
        d[a] = b
    cnt = [l for l in out.splitlines() if l.startswith("CENSUS")][0]
    c = {}
    for kv in cnt.split()[1:]:
        a, b = kv.split("=")
        c[a] = int(b)
    assert d["cap"] == "yes" and d["complete"] == "yes" and d["all_dirs"] == "yes", d
    # closed-form consistency (same checks as gf_verify.py, from the C side)
    assert c["sec"] == comb(k, 2), c
    assert c["tan"] == k * (q + 2 - k), c
    assert c["ext"] == q * (q + 1) - c["sec"] - c["tan"], c
    assert c["unatt"] == 0, c
    assert c["dirs"] == q + 1, c
    return c

def pyverify(q, k, ids):
    p, e, mod = FIELDS[q]
    r = subprocess.run(["python3", str(ROOT / "scripts" / "gf_verify.py"),
                        p, e, mod, str(k), json.dumps(ids)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)

def first_admissible_k(q):
    # field-free lemma table (K1410 A/B2/C), computed by the published script
    r = subprocess.run(["python3", str(ROOT / "scripts" / "lemma_bounds_fieldfree.py"),
                        str(q)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)[str(q)]["first_admissible_k"]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    results = {"bounds": {}, "witnesses": {}, "verification": {}, "greedy_hist": {},
               "fields": {}, "heuristic_negative_search": {"note":
        "SA NOTFOUND at k = greedy_min - 1 and below, terminal-subset and random "
        "init, multiple seeds/t0; search-effort context only, NOT a nonexistence claim."}}
    for q in (49, 64, 81):
        log = OUT / WITNESS_LOG[q][0]
        ids = parse_terminal_ids(log, WITNESS_LOG[q][1], WITNESS_LOG[q][2])
        k = len(ids)
        c = census(q, k, ids)
        v = pyverify(q, k, ids)
        assert v["sec"] == c["sec"] and v["tan"] == c["tan"] and v["ext"] == c["ext"], (c, v)
        assert v["all_dirs"] and v["cap"] and v["complete"], v
        fak = first_admissible_k(q)
        results["witnesses"][f"q{q}_k{k}"] = ids
        results["verification"][f"q{q}_k{k}"] = {
            "census_C": c, "pyverifier": v, "gate": "GATE-OK (both implementations agree)"}
        results["fields"][str(q)] = {
            "p": int(FIELDS[q][0]), "e": int(FIELDS[q][1]),
            "modulus_lowdeg_first": FIELDS[q][2] + " (verified irreducible by gfcap selftest)"}
        results["bounds"][f"AG(2,{q})"] = {
            "lower": fak,
            "lower_reason": f"field-free lemmas A/B2/C (first_admissible_k={fak})",
            "upper": k,
            "upper_reason": f"verified complete {k}-cap witness (greedy terminal, both implementations)",
            "status": "bounds only (exact minimum open)"}
        # PG transfer (field-free, K1413 D4/D2): external-line count positive here,
        # and the witness has full direction coverage.
        ext_pg = q * q + q + 1 - comb(k, 2) - k * (q + 2 - k)
        assert ext_pg > 0, ext_pg
        results["bounds"][f"PG(2,{q})"] = {
            "lower": fak,
            "lower_reason": "D4 external-line reduction (every complete arc of this size range has an external line; deleting it gives an AG complete cap)",
            "upper": k,
            "upper_reason": "D2: witness covers all q+1 directions, so cap + line at infinity is a complete arc",
            "pg_external_lines_at_upper": ext_pg,
            "status": "bounds only (exact minimum open)"}
        hist = [l for l in (OUT / WITNESS_LOG[q][0]).read_text().splitlines() if l.startswith("HIST")][0]
        results["greedy_hist"][f"q{q}_greedy40_seed1"] = hist
    OUT.joinpath("results.json").write_text(json.dumps(results, indent=1) + "\n")
    OUT.joinpath("verify_witnesses.json").write_text(json.dumps(
        results["verification"], indent=1) + "\n")
    print("GATE-OK results.json written")

if __name__ == "__main__":
    main()
