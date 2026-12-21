#!/usr/bin/env python3
"""verify-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host.py

140th long-term-lane host, kit 1 verifier: second-host completion of the
q=7 all-full IE order-histogram cell m=20 (the cell the 139th host could
not reach under its 300 s command cap), via a checkpointed/split runner
derived byte-wise from the published repaired script.

Audit-only; no game-theoretic measurement; standard 11x11 empty board
UNKNOWN at all times; no verdict consumed; nodes/wall_s are bookkeeping.

Usage: python3 verify-...py <namespace_root>
Run twice; the output must be byte-identical (all printed values are
deterministic; live wall times are never printed).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from math import comb

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
S = os.path.join(ROOT, "scripts")
O = os.path.join(ROOT, "output")
P = os.path.join(O, "partials")
NODE = "node"

# ---- pins (git blob sha1 of published files on main) ----------------------
PIN_REPAIRED_BLOB = "56ae6e9dd47dc964e756dfe58f62960312b0b369"
PIN_BONFERRONI_BLOB = "98af1b0adadfdfa9e4ef7e821c28f4ffdd080713"
# published records (139th kit namespace outputs, blob-pinned):
#   rerun_m17.jsonl        blob d1b84e484d26188a363062b2d1ba9b23f869d245
#   rerun_m19.jsonl        blob d55be9445ee465ffe5af700ee32c358865acbb4a
#   orders_m20_published   blob 93786315a5d3735a3af30101a97d953ef150734d
#   orders_all_published   blob da1b655938e2c5d148ebb88ad16041c646fcac6d
PIN_M17 = {"mode": "orders", "m": 17, "NC": 14, "rows": 12376,
           "total_tuples": "23459632405221376", "subsets_used": 1728,
           "dropped_orders": 0, "N": "22565741816094424",
           "S": ["0", "904006567122750", "10144446325104", "28508402330",
                 "40082684", "9660", "0", "0", "0", "0", "0", "0", "0", "0", "0"]}
PIN_M19 = {"mode": "orders", "m": 19, "NC": 16, "rows": 27132,
           "total_tuples": "541910085276139776", "subsets_used": 2862,
           "dropped_orders": 0, "N": "530787099713037432",
           "S": ["0", "11191397063168000", "68512653849500", "101243077586",
                 "89307446", "13704", "0", "0", "0", "0", "0", "0", "0", "0",
                 "0", "0", "0"]}
PIN_M20 = {"mode": "orders", "m": 20, "NC": 17, "rows": 38760,
           "total_tuples": "2257018264373760000", "subsets_used": 3606,
           "dropped_orders": 0, "N": "2222301771651513197",
           "S": ["0", "34877912573088000", "161597806080000", "178082887970",
                 "127665157", "15990", "0", "0", "0", "0", "0", "0", "0", "0",
                 "0", "0", "0", "0"]}
# K1715 transfer-matrix new value for m=20 (third algorithm; item
# K1715-four-row-q7-allfull-transfer-matrix.md, blob
# b13b34a1d0476b823281685d7834ac379471ac51 at collection time):
PIN_K1715_M20_N = "2222301771651513197"
# Full published orders_all lines for the other m are not re-pinned here:
# the assembled-file gate [7] checks that the shipped
# orders_assembled_140th.jsonl m=7..16,18 lines are byte-identical to the
# fetched published file (blob da1b6559...) via the shipped sha256 pin in
# MANIFEST-sha256, and every one of those cells was already re-run and
# verified on this same repaired script by the 139th host kit 2.

FAILURES = 0
NPASS = 0


def check(cond, label):
    global FAILURES, NPASS
    if cond:
        NPASS += 1
        print("PASS", label)
    else:
        FAILURES += 1
        print("FAIL", label)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def norm(d):
    d = dict(d)
    for k in ("ms", "ckpt_parts_A", "ckpt_entries_A",
              "ckpt_parts_B", "ckpt_entries_B"):
        d.pop(k, None)
    return d


def run_node(args, expect_rc=0):
    r = subprocess.run([NODE] + args, capture_output=True, text=True)
    if expect_rc is not None and r.returncode != expect_rc:
        raise RuntimeError("node %s rc=%d stderr=%s" %
                           (" ".join(args), r.returncode, r.stderr[:300]))
    return r


def ckpt_cycle(m, state_dir, budget_ms):
    """Full live side+ie cycle for m with the checkpointed runner."""
    for side in ("A", "B"):
        while True:
            run_node([os.path.join(S, "orders_allfull_ckpt.js"),
                      "side", str(m), side, state_dir, str(budget_ms)])
            st = json.load(open(os.path.join(state_dir,
                                             "state_%s.json" % side)))
            if st["done"]:
                break
    return run_node([os.path.join(S, "orders_allfull_ckpt.js"),
                     "ie", str(m), state_dir])


def tiling_ok(state_dir, rows):
    """Both sides: state done, parts tile [0, rows) exactly."""
    for side in ("A", "B"):
        st = json.load(open(os.path.join(state_dir, "state_%s.json" % side)))
        if not st["done"] or st["nextA"] != rows or st["rows"] != rows:
            return False, "state_%s" % side
        expect_a = 0
        for i in range(st["partIdx"]):
            pf = os.path.join(state_dir, "part_%s_%04d.json" % (side, i))
            if not os.path.exists(pf):
                return False, "missing %s" % pf
            p = json.load(open(pf))
            if p["a0"] != expect_a or p["a1"] <= p["a0"]:
                return False, "tiling %s part %d" % (side, i)
            expect_a = p["a1"]
        if expect_a != rows:
            return False, "tiling %s end" % side
    return True, ""


def main():
    # [0] payload integrity
    rep = os.path.join(S, "orders_allfull_repaired_published.js")
    check(git_blob_sha1(rep) == PIN_REPAIRED_BLOB,
          "[0] repaired script git blob sha1 == published pin")
    bon = os.path.join(S, "bonferroni_check_published.py")
    check(git_blob_sha1(bon) == PIN_BONFERRONI_BLOB,
          "[0] bonferroni_check.py git blob sha1 == published pin")
    man = os.path.join(ROOT, "MANIFEST-sha256")
    if os.path.exists(man):
        bad = 0
        for line in open(man):
            line = line.strip()
            if not line:
                continue
            h, p = line.split(None, 1)
            p = p.strip()
            fp = os.path.join(ROOT, p)
            if not os.path.exists(fp) or sha256(fp) != h:
                bad += 1
        check(bad == 0, "[0] MANIFEST sha256 all files exact")
    tmp = tempfile.mkdtemp(prefix="ckpt_verify_")
    gen = os.path.join(tmp, "regen_ckpt.js")
    r = subprocess.run([sys.executable, os.path.join(S, "make_ckpt.py"),
                        rep, os.path.join(S, "ckpt_append.js"), gen],
                       capture_output=True, text=True)
    check(r.returncode == 0, "[0] make_ckpt.py regenerates runner rc=0")
    shipped = os.path.join(S, "orders_allfull_ckpt.js")
    check(sha256(gen) == sha256(shipped),
          "[0] regenerated runner sha256 == shipped runner")

    # [1] m=17 direct: unchanged published repaired script, live re-run
    r = run_node([rep, "17"])
    got = norm(json.loads(r.stdout.strip()))
    check(got == PIN_M17, "[1] m=17 direct re-run == published record "
          "(ms-excluded)")

    # [2] m=17 checkpointed cycle, live (exercises multi-chunk resume)
    d17 = os.path.join(tmp, "m17")
    os.makedirs(d17)
    r = ckpt_cycle(17, d17, 10000)
    got17c = norm(json.loads(r.stdout.strip()))
    check(got17c == PIN_M17,
          "[2] m=17 ckpt cycle (multi-chunk) == published record")
    stA = json.load(open(os.path.join(d17, "state_A.json")))
    stB = json.load(open(os.path.join(d17, "state_B.json")))
    check(stA["partIdx"] >= 2 and stB["partIdx"] >= 2,
          "[2] m=17 ckpt cycle used >=2 chunks per side (resume exercised)")

    # [3] m=19: shipped partials, tiling + live ie merge
    d19 = os.path.join(P, "m19_ckpt")
    ok, why = tiling_ok(d19, 27132)
    check(ok, "[3] m=19 partials tile [0,27132) exactly (%s)" % why)
    r = run_node([shipped, "ie", "19", d19])
    got19 = norm(json.loads(r.stdout.strip()))
    check(got19 == PIN_M19, "[3] m=19 ie merge from shipped partials == "
          "published record")

    # [4] m=20 run1: shipped partials, tiling + live ie merge
    d20a = os.path.join(P, "m20_run1")
    ok, why = tiling_ok(d20a, 38760)
    check(ok, "[4] m=20 run1 partials tile [0,38760) exactly (%s)" % why)
    r = run_node([shipped, "ie", "20", d20a])
    got20a = norm(json.loads(r.stdout.strip()))
    check(got20a == PIN_M20, "[4] m=20 run1 ie merge == published record")

    # [5] m=20 run2: different chunk boundaries, same result
    d20b = os.path.join(P, "m20_run2")
    ok, why = tiling_ok(d20b, 38760)
    check(ok, "[5] m=20 run2 partials tile [0,38760) exactly (%s)" % why)
    r = run_node([shipped, "ie", "20", d20b])
    got20b = norm(json.loads(r.stdout.strip()))
    check(got20b == PIN_M20, "[5] m=20 run2 ie merge == published record")
    check(got20a == got20b,
          "[5] m=20 run1 == run2 (chunk-boundary independence)")
    b1 = json.load(open(os.path.join(d20a, "part_A_0000.json")))["a1"]
    b2 = json.load(open(os.path.join(d20b, "part_A_0000.json")))["a1"]
    check(b1 != b2, "[5] run1 and run2 chunk boundaries differ")

    # [6] cross-algorithm and structural constants
    check(got20a["N"] == PIN_K1715_M20_N,
          "[6] m=20 N == K1715 transfer-matrix value (3rd algorithm)")
    check(got20a["NC"] == 17 and got20a["rows"] == 38760 and
          got20a["subsets_used"] == 3606 and got20a["dropped_orders"] == 0,
          "[6] m=20 structural constants (NC/rows/subsets_used/dropped)")

    # [7] assembled Bonferroni input + published check
    asm = os.path.join(O, "orders_assembled_140th.jsonl")
    lines = [json.loads(x) for x in open(asm) if x.strip()]
    check([d["m"] for d in lines] == list(range(7, 21)),
          "[7] assembled file covers m=7..20 in order")
    check(norm(lines[13]) == got20a and norm(lines[12]) == got19 and
          norm(lines[10]) == norm(json.loads(open(
              os.path.join(O, "m17_direct.jsonl")).read().strip())),
          "[7] assembled m=17/19/20 lines == this kit's own outputs")
    ref = [json.loads(x) for x in open(os.path.join(
        O, "orders_all_published_reference.jsonl")) if x.strip()]
    ok7b = len(ref) == 14 and all(
        norm(lines[d["m"] - 7]) == norm(d) for d in ref
        if d["m"] not in (17, 19, 20))
    check(ok7b, "[7] assembled other-m lines byte-match the published "
          "reference (ms-excluded)")
    r = subprocess.run([sys.executable, bon], stdin=open(asm),
                      capture_output=True, text=True)
    check(r.returncode == 0 and "OVERALL PASS" in r.stdout and
          "TOTAL 118 PASS" in r.stdout,
          "[7] published bonferroni_check.py OVERALL PASS (118 checks)")
    shipped_bon = open(os.path.join(O, "bonferroni_m20.txt")).read()
    check(r.stdout == shipped_bon,
          "[7] fresh bonferroni output byte-identical to shipped capture")

    # [8] S1 closed form S1 == (m-3)*V1cf(m), V1cf = C(m-2,4)^4
    #     + 8*C(m-2,4)^3*C(m-2,5)
    for m, rec in ((17, PIN_M17), (19, PIN_M19), (20, PIN_M20)):
        v1 = comb(m - 2, 4) ** 4 + 8 * comb(m - 2, 4) ** 3 * comb(m - 2, 5)
        check(int(rec["S"][1]) == (m - 3) * v1,
              "[8] m=%d S1 == (m-3)*V1cf closed form" % m)

    # [9] negative controls (all must be detected)
    # T1: tamper one count in a copy of run1 partials. The tampered entry
    # is chosen deterministically and provably load-bearing: the first
    # A-entry (in file order) whose Smask also occurs on the B side with a
    # packed value pb satisfying pa | pb == Smask, so bumping its count by 1
    # changes V(Smask) by at least one B-side count and hence changes N.
    t1 = os.path.join(tmp, "t1")
    shutil.copytree(d20a, t1)
    pfA = os.path.join(t1, "part_A_0000.json")
    pfB = os.path.join(t1, "part_B_0000.json")
    pa_json = json.load(open(pfA))
    pb_json = json.load(open(pfB))
    POW20 = 2 ** 17
    b_by_s = {}
    for k, _c in pb_json["entries"]:
        b_by_s.setdefault(k // POW20, []).append(k % POW20)
    t1_idx = None
    for i, (k, _c) in enumerate(pa_json["entries"]):
        s, pa = k // POW20, k % POW20
        if s == 0 or s not in b_by_s:
            continue
        if any((pa | pb) == s for pb in b_by_s[s]):
            t1_idx = i
            break
    check(t1_idx is not None, "[9] T1 load-bearing partial entry found")
    if t1_idx is not None:
        pa_json["entries"][t1_idx][1] = str(int(pa_json["entries"][t1_idx][1]) + 1)
        json.dump(pa_json, open(pfA, "w"))
        r = run_node([shipped, "ie", "20", t1], expect_rc=None)
        tam = norm(json.loads(r.stdout.strip())) if r.returncode == 0 else None
        check(tam != PIN_M20,
              "[9] T1 tampered partial count detected (result differs)")

    # T2: missing partial file
    t2 = os.path.join(tmp, "t2")
    shutil.copytree(d20a, t2)
    os.remove(os.path.join(t2, "part_B_0000.json"))
    r = run_node([shipped, "ie", "20", t2], expect_rc=None)
    check(r.returncode != 0, "[9] T2 missing partial detected (rc != 0)")

    # T3: incomplete state
    t3 = os.path.join(tmp, "t3")
    shutil.copytree(d20a, t3)
    st = json.load(open(os.path.join(t3, "state_A.json")))
    st["nextA"] = 38759
    st["done"] = False
    json.dump(st, open(os.path.join(t3, "state_A.json"), "w"))
    r = run_node([shipped, "ie", "20", t3], expect_rc=None)
    check(r.returncode != 0, "[9] T3 incomplete state detected (rc != 0)")

    # T4: comparator self-test (tampered pin must not match)
    bad_pin = dict(PIN_M20)
    bad_pin["N"] = "2222301771651513198"
    check(norm(json.loads(open(
        os.path.join(O, "m20_ckpt_ie_run1.jsonl")).read().strip())) != bad_pin,
          "[9] T4 tampered pin comparator fires")

    # T5: tampered append must change the regenerated runner
    t5 = os.path.join(tmp, "append_tampered.js")
    data = open(os.path.join(S, "ckpt_append.js"), "rb").read()
    open(t5, "wb").write(data.replace(b"140th-host", b"140th-hOst", 1))
    gen2 = os.path.join(tmp, "regen2.js")
    subprocess.run([sys.executable, os.path.join(S, "make_ckpt.py"),
                    rep, t5, gen2], capture_output=True)
    check(sha256(gen2) != sha256(shipped),
          "[9] T5 tampered append changes regenerated runner sha")

    # [10] shipped side log consistency with shipped partials
    slog = [json.loads(x) for x in open(os.path.join(O, "ckpt_side_log.jsonl"))
            if x.strip()]
    shipped_runs = {"m19_ckpt": d19, "m20_run1": d20a, "m20_run2": d20b}
    ok10 = True
    for run, sd in shipped_runs.items():
        recs = [x for x in slog if x["run"] == run]
        for side in ("A", "B"):
            st = json.load(open(os.path.join(sd, "state_%s.json" % side)))
            rs = [x for x in recs if x["side"] == side]
            if len(rs) != st["partIdx"]:
                ok10 = False
                continue
            for i, rec in enumerate(rs):
                p = json.load(open(os.path.join(
                    sd, "part_%s_%04d.json" % (side, i))))
                if (rec["a0"] != p["a0"] or rec["a1"] != p["a1"] or
                        rec["entries"] != len(p["entries"])):
                    ok10 = False
    check(ok10, "[10] side log matches shipped partials (a0/a1/entries)")
    m17recs = [x for x in slog if x["run"] == "m17_ckpt"]
    ok10b = len(m17recs) == 6
    expect_a = {"A": 0, "B": 0}
    rows17 = 12376
    for rec in m17recs:
        if rec["a0"] != expect_a[rec["side"]] or rec["a1"] <= rec["a0"]:
            ok10b = False
        expect_a[rec["side"]] = rec["a1"]
    if expect_a["A"] != rows17 or expect_a["B"] != rows17:
        ok10b = False
    check(ok10b, "[10] m=17 session side log tiles [0,12376) per side")

    shutil.rmtree(tmp, ignore_errors=True)
    print("TOTAL %d PASS" % NPASS)
    print("FAILURES: %d" % FAILURES)
    print("OVERALL PASS" if FAILURES == 0 else "OVERALL FAIL")
    sys.exit(0 if FAILURES == 0 else 1)


main()
