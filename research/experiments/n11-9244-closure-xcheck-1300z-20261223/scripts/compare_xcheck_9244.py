#!/usr/bin/env python3
"""compare_xcheck_9244.py -- machine verification of the 9244 closure
cross-host xcheck (1300z session, 2026-12-23).

Fresh-cold reproduction of the n11-9244 battery (1219z) STOP_AT_WIN
terminal key 321506 (WIN(1) @15M, dual-service 9244+13811) against the
published 1219z closure raws, plus the k18cal START/END brackets.

Compares are field-level; wall_s and done-file wall-clock stamps are
host metadata and are excluded (lane convention). Every other field
must match exactly. Also rebuilds the published verdict CSV row from
the fresh raws and checks the terminal signature.

Structural adaptation from compare_xcheck_8910.py (1243z session,
published kit n11-8910-closure-xcheck-1243z-20261223): the 321506
third protocol has the A/B pair INDET at the 15M cap (runlimit:cap,
nodes=cap+1) followed by the A30/B30 escalation pair WIN at 30M, so
the third section expects 4 rows (A, B @15M pair-identical INDET;
A30, B30 @30M pair-identical WIN) instead of the 8910 case's direct
2-row WIN pair. All other check structure is inherited unchanged.

Usage: python3 compare_xcheck_9244.py  (from anywhere; paths are
resolved relative to this script's kit root).
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "input", "published")
FRESH = os.path.join(ROOT, "output", "raw")
SCRIPTS = os.path.join(ROOT, "scripts")

KID = "321506"
KEY_LO = "5800777057541554176"
KEY_HI = "32"
LEGAL = "90"
CAP15 = "15000000"
CAP30 = "30000000"
GATE_NODES = "13556779"
THIRD15_NODES = "15000001"
THIRD15_TTHITS = "8050709"
THIRD15_TTOV = "10805686"
THIRD30_NODES = "16032224"
THIRD30_TTHITS = "8608611"
THIRD30_TTOV = "11837920"
K18_LO = "1152921504606848033"
K18_HI = "268435456"
K18_NODES = "2794769"
K18_THIRD_NODES = "3206199"
K18_THIRD_TTHITS = "1825665"
K18_THIRD_TTOV = "66792"

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def gate_rows(path, kid):
    """Return list of (tag, fields-without-wall) for replay rows of kid."""
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            parts = line.split(",")
            if len(parts) >= 14 and parts[0] == kid and parts[3] == "replay":
                # kid,cap,tag,replay,order,stones,legal,is_or,budget,result,
                # nodes,wall_s,key_lo,key_hi
                out.append((parts[2], (parts[3], parts[4], parts[5], parts[6],
                                       parts[7], parts[8], parts[9], parts[10], parts[12], parts[13])))
    return out


def third_rows(path, kid):
    """Return list of (tag, fields-without-wall) for third rows of kid."""
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            parts = line.split(",")
            if len(parts) >= 18 and parts[0] == kid and parts[3] == "third":
                # kid,cap,tag,third,row,stones,legal1,legal2,result,nodes,
                # ttHits,wall_s,lo,hi,clean,quads,ttOv,memoPower
                out.append((parts[2], (parts[4], parts[5], parts[6], parts[7],
                                       parts[8], parts[9], parts[10], parts[12], parts[13], parts[14], parts[15], parts[16], parts[17])))
    return out


def main():
    # --- 1. engine sha256 pins (fail-closed, lane convention) ---
    pins = [
        ("engine-jsreplay-sha256", os.path.join(SCRIPTS, "jsreplay.js"),
         "845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df"),
        ("engine-third_impl-sha256", os.path.join(SCRIPTS, "third_impl.js"),
         "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"),
    ]
    for name, path, want in pins:
        got = sha256_file(path)
        check(name, got == want, f"got={got}")

    # --- 2. published inputs are the closure raws (git blob SHA pins) ---
    pub_blobs = [
        ("pub-gate-321506-blob", "gate-321506.txt",
         "cbbb007606356621395197be45ef7d3a849acb44"),
        ("pub-third-321506-blob", "third-321506.txt",
         "764c33fa860637b383aadc67a48f539df424981c"),
        ("pub-legal-321506-blob", "legal-321506.txt",
         "59e4be0ba327b0893155364732b3c9915a35b42e"),
        ("pub-verdict-csv-blob", "costchild-verdict-9244.csv",
         "838a160cbfac0a755e875a768c7bb9348206b242"),
        ("pub-k18cal-gate-blob", "raw-k18cal-gate.txt",
         "63ab96186eac1bbde971a1d3fe53693021106e08"),
        ("pub-k18cal-third-blob", "raw-k18cal-third.txt",
         "c62c86eddc5e9ee3e63ef444cc8c8ff6c61617d0"),
        ("pub-stop-first-win-blob", "stop-first-win.txt",
         "acb39d3e8597e7a6b59ba8219deea8fcf7b6c494"),
        ("pub-done-321506-blob", "done-321506.txt",
         "cd7fe76afd95b90b944a380752ba0bf912600c58"),
    ]
    for name, fname, want in pub_blobs:
        with open(os.path.join(PUB, fname), "rb") as f:
            data = f.read()
        got = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        check(name, got == want, f"got={got}")

    # --- 3. terminal signature: the published STOP_AT_WIN names 321506 ---
    with open(os.path.join(PUB, "stop-first-win.txt"), "r", encoding="utf-8") as f:
        sfw = f.read().strip()
    check("terminal-signature-names-321506",
          sfw == "STOP_FIRST_WIN 321506 13:01:51Z", f"got={sfw!r}")

    # --- 4. gate: 4 fresh-cold passes, node-exact vs published ---
    fg = gate_rows(os.path.join(FRESH, "gate-321506.txt"), KID)
    pg = gate_rows(os.path.join(PUB, "gate-321506.txt"), KID)
    check("gate-row-count-4-fresh", len(fg) == 4, f"got={len(fg)}")
    check("gate-row-count-4-pub", len(pg) == 4, f"got={len(pg)}")
    exp_fields = ("replay", "0", "5", LEGAL, "0", CAP15, "1", GATE_NODES,
                  KEY_LO, KEY_HI)
    for tag, fields in fg:
        check(f"gate-{tag}-fields-exact", fields == exp_fields,
              f"got={fields}")
    pub_map = dict(pg)
    for tag, fields in fg:
        check(f"gate-{tag}-vs-published", fields == pub_map.get(tag),
              f"fresh={fields} pub={pub_map.get(tag)}")
    bodies = [fields for _, fields in fg]
    check("gate-4of4-identical", all(b == bodies[0] for b in bodies), "")
    check("gate-result-win-1", all(b[6] == "1" for b in bodies), "")
    check("gate-nodes-13556779", all(b[7] == GATE_NODES for b in bodies), "")

    # --- 5. third: A/B @15M pair-identical INDET (runlimit:cap),
    #      A30/B30 @30M pair-identical WIN, node-exact vs published ---
    ft = third_rows(os.path.join(FRESH, "third-321506.txt"), KID)
    pt = third_rows(os.path.join(PUB, "third-321506.txt"), KID)
    check("third-row-count-4-fresh", len(ft) == 4, f"got={len(ft)}")
    check("third-row-count-4-pub", len(pt) == 4, f"got={len(pt)}")
    exp_third15 = (KID, "5", LEGAL, LEGAL, "0", THIRD15_NODES, THIRD15_TTHITS,
                   KEY_LO, KEY_HI, "runlimit:cap", "quads=95670",
                   f"ttOverwrites={THIRD15_TTOV}", "memoPower=22")
    exp_third30 = (KID, "5", LEGAL, LEGAL, "1", THIRD30_NODES, THIRD30_TTHITS,
                    KEY_LO, KEY_HI, "clean", "quads=95670",
                    f"ttOverwrites={THIRD30_TTOV}", "memoPower=22")
    ftmap = dict(ft)
    for tag in ("A", "B"):
        check(f"third-{tag}-fields-exact-15M",
              ftmap.get(tag) == exp_third15, f"got={ftmap.get(tag)}")
    for tag in ("A30", "B30"):
        check(f"third-{tag}-fields-exact-30M",
              ftmap.get(tag) == exp_third30, f"got={ftmap.get(tag)}")
    pub_tmap = dict(pt)
    for tag, fields in ft:
        check(f"third-{tag}-vs-published", fields == pub_tmap.get(tag),
              f"fresh={fields} pub={pub_tmap.get(tag)}")
    check("third-A-B-pair-identical-15M", ftmap.get("A") == ftmap.get("B"), "")
    check("third-A30-B30-pair-identical-30M",
          ftmap.get("A30") == ftmap.get("B30"), "")
    check("third-15M-indet-runlimit-cap",
          ftmap.get("A") is not None and ftmap.get("A")[9] == "runlimit:cap", "")
    check("third-30M-result-win-1",
          ftmap.get("A30") is not None and ftmap.get("A30")[4] == "1", "")

    # --- 6. legal probe: field-exact vs published (wall_s excluded),
    #      derived == expected ---
    with open(os.path.join(FRESH, "legal-321506.txt"), "r", encoding="utf-8") as f:
        fl = f.read()
    with open(os.path.join(PUB, "legal-321506.txt"), "r", encoding="utf-8") as f:
        pl = f.read()
    fl_parts = fl.strip().split(",")
    pl_parts = pl.strip().split(",")
    check("legal-field-count", len(fl_parts) == len(pl_parts),
          f"fresh={len(fl_parts)} pub={len(pl_parts)}")
    check("legal-fields-exact-minus-wall",
          [p for i, p in enumerate(fl_parts) if i != 8] ==
          [p for i, p in enumerate(pl_parts) if i != 8],
          f"fresh={fl_parts} pub={pl_parts}")
    lparts = fl_parts
    # third,321506,5,-1,90,0,2,0,0.01,lo,hi,runlimit:cap,quads,ttOv,memoPower
    check("legal-derived-90", len(lparts) > 4 and lparts[4] == LEGAL,
          f"got={lparts[4] if len(lparts) > 4 else 'short'}")
    check("legal-runlimit-cap", len(lparts) > 11 and lparts[11] == "runlimit:cap",
          f"got={lparts[11] if len(lparts) > 11 else 'short'}")
    # keys-xcheck expected legal
    with open(os.path.join(ROOT, "input", "keys-xcheck.txt"), "r",
              encoding="utf-8") as f:
        kline = f.read().strip()
    check("keys-xcheck-line", kline == f"{KID} {KEY_LO}:{KEY_HI} {LEGAL}",
          f"got={kline!r}")

    # --- 7. k18cal brackets: START+END gate 4 rows, third 2 rows ---
    fkg = gate_rows(os.path.join(FRESH, "raw-k18cal-gate.txt"), "k18cal")
    pkg = gate_rows(os.path.join(PUB, "raw-k18cal-gate.txt"), "k18cal")
    check("k18cal-gate-row-count-4-fresh", len(fkg) == 4, f"got={len(fkg)}")
    check("k18cal-gate-row-count-4-pub", len(pkg) == 4, f"got={len(pkg)}")
    exp_k18 = ("replay", "0", "5", "88", "0", CAP15, "2", K18_NODES,
               K18_LO, K18_HI)
    for tag, fields in fkg:
        check(f"k18cal-gate-{tag}-fields-exact", fields == exp_k18,
              f"got={fields}")
    pkmap = dict(pkg)
    for tag, fields in fkg:
        check(f"k18cal-gate-{tag}-vs-published", fields == pkmap.get(tag),
              f"fresh={fields} pub={pkmap.get(tag)}")

    fkt = third_rows(os.path.join(FRESH, "raw-k18cal-third.txt"), "k18cal")
    pkt = third_rows(os.path.join(PUB, "raw-k18cal-third.txt"), "k18cal")
    check("k18cal-third-row-count-2-fresh", len(fkt) == 2, f"got={len(fkt)}")
    check("k18cal-third-row-count-2-pub", len(pkt) == 2, f"got={len(pkt)}")
    exp_k18t = ("k18cal", "5", "88", "88", "2", K18_THIRD_NODES,
                K18_THIRD_TTHITS, K18_LO, K18_HI, "clean", "quads=95670",
                f"ttOverwrites={K18_THIRD_TTOV}", "memoPower=22")
    for tag, fields in fkt:
        check(f"k18cal-third-{tag}-fields-exact", fields == exp_k18t,
              f"got={fields}")
    pktmap = dict(pkt)
    for tag, fields in fkt:
        check(f"k18cal-third-{tag}-vs-published", fields == pktmap.get(tag),
              f"fresh={fields} pub={pktmap.get(tag)}")

    # --- 8. verdict CSV row rebuilt from fresh raws == published row ---
    gate_result = bodies[0][6]
    gate_nodes = bodies[0][7]
    third_result = ftmap.get("A30")[4]
    third_nodes = ftmap.get("A30")[5]
    pair = "identical" if (ftmap.get("A") == ftmap.get("B")
                          and ftmap.get("A30") == ftmap.get("B30")) else "DIFFER"
    rebuilt = (f"{KID},{KEY_LO}:{KEY_HI},{LEGAL},{CAP15},{gate_result},"
               f"{gate_nodes},{third_result},{third_nodes},{CAP30},{pair}")
    with open(os.path.join(PUB, "costchild-verdict-9244.csv"), "r",
              encoding="utf-8") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    check("verdict-csv-header",
          lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,"
                      "third_nodes,third_cap,third_pair", f"got={lines[0]!r}")
    row_found = any(l == rebuilt for l in lines[1:])
    check("verdict-csv-row-rebuilt-matches-pub",
          row_found, f"rebuilt={rebuilt} pub={lines[1:]}")

    # --- 9. done-file structure (wall-clock stamp excluded) ---
    with open(os.path.join(FRESH, "done-321506.txt"), "r", encoding="utf-8") as f:
        fd = f.read().strip()
    fd_parts = fd.rsplit(" ", 1)
    check("done-structure",
          len(fd_parts) == 2 and fd_parts[0] ==
          f"KEY_DONE {KID} capres={CAP15} res15=1", f"got={fd!r}")

    # --- report ---
    npass = sum(1 for _, ok, _ in results if ok)
    nfail = sum(1 for _, ok, _ in results if not ok)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}" + (f" :: {detail}" if (detail and not ok) else ""))
    print(f"XCHECK-9244: {npass} PASS {nfail} FAIL")
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
