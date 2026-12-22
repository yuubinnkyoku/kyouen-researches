#!/usr/bin/env python3
"""compare_xcheck_3984.py -- machine verification of the 3984 closure
cross-host xcheck (2130z session, 2026-12-22).

Fresh-cold reproduction of the n11-3984 battery (2105z) STOP_AT_WIN
terminal key 145989 (WIN(1) @15M, dual-service 3984+6439) against the
published 2105z closure raws, plus the k18cal START/END brackets.

Compares are field-level; wall_s and done-file wall-clock stamps are
host metadata and are excluded (lane convention). Every other field
must match exactly. Also rebuilds the published verdict CSV row from
the fresh raws and checks the terminal signature.

Usage: python3 compare_xcheck_3984.py  (from anywhere; paths are
resolved relative to this script's kit root).
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "input", "published")
FRESH = os.path.join(ROOT, "output", "raw")
SCRIPTS = os.path.join(ROOT, "scripts")

KID = "145989"
KEY_LO = "1153484454562367488"
KEY_HI = "128"
LEGAL = "90"
CAP15 = "15000000"
GATE_NODES = "4251242"
THIRD_NODES = "4962344"
THIRD_TTHITS = "2659331"
THIRD_TTOV = "894027"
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


def rows(path, prefix):
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if line.startswith(prefix) and ",replay," not in line[:0]:
                parts = line.split(",")
                if parts and parts[0] == prefix.split(",")[0]:
                    out.append(parts)
    return out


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
                                       parts[7], parts[8], parts[9], parts[10],
                                       parts[12], parts[13])))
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
                                       parts[8], parts[9], parts[10], parts[12],
                                       parts[13], parts[14], parts[15], parts[16],
                                       parts[17])))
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
        ("pub-gate-145989-blob", "gate-145989.txt",
         "6d9aa083a7d26a828afa94c6053b82d9dc2e06c1"),
        ("pub-third-145989-blob", "third-145989.txt",
         "97f3bb712dcc3a16c8c76c5a32619486b12ef564"),
        ("pub-legal-145989-blob", "legal-145989.txt",
         "f5711d212b32928436c252041159377505eda786"),
        ("pub-verdict-csv-blob", "costchild-verdict-3984.csv",
         "4995bcda8526db688f95b70f4978ca84712dfbe3"),
        ("pub-k18cal-gate-blob", "raw-k18cal-gate.txt",
         "63ab96186eac1bbde971a1d3fe53693021106e08"),
        ("pub-k18cal-third-blob", "raw-k18cal-third.txt",
         "006bd6f0fb50c72d8027a475e75deed31e78f54f"),
        ("pub-stop-first-win-blob", "stop-first-win.txt",
         "2bce794ac492205c57ab05037cdf12ac69d68ff3"),
        ("pub-done-145989-blob", "done-145989.txt",
         "d0c718c275034d1878711510bf31341adda62fb7"),
    ]
    for name, fname, want in pub_blobs:
        with open(os.path.join(PUB, fname), "rb") as f:
            data = f.read()
        got = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        check(name, got == want, f"got={got}")

    # --- 3. terminal signature: the published STOP_AT_WIN names 145989 ---
    with open(os.path.join(PUB, "stop-first-win.txt"), "r", encoding="utf-8") as f:
        sfw = f.read().strip()
    check("terminal-signature-names-145989",
          sfw == "STOP_FIRST_WIN 145989 21:10:07Z", f"got={sfw!r}")

    # --- 4. gate: 4 fresh-cold passes, node-exact vs published ---
    fg = gate_rows(os.path.join(FRESH, "gate-145989.txt"), KID)
    pg = gate_rows(os.path.join(PUB, "gate-145989.txt"), KID)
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
    check("gate-nodes-4251242", all(b[7] == GATE_NODES for b in bodies), "")

    # --- 5. third: A/B pair-identical, node-exact vs published ---
    ft = third_rows(os.path.join(FRESH, "third-145989.txt"), KID)
    pt = third_rows(os.path.join(PUB, "third-145989.txt"), KID)
    check("third-row-count-2-fresh", len(ft) == 2, f"got={len(ft)}")
    check("third-row-count-2-pub", len(pt) == 2, f"got={len(pt)}")
    exp_third = (KID, "5", LEGAL, LEGAL, "1", THIRD_NODES, THIRD_TTHITS,
                 KEY_LO, KEY_HI, "clean", "quads=95670",
                 f"ttOverwrites={THIRD_TTOV}", "memoPower=22")
    for tag, fields in ft:
        check(f"third-{tag}-fields-exact", fields == exp_third,
              f"got={fields}")
    pub_tmap = dict(pt)
    for tag, fields in ft:
        check(f"third-{tag}-vs-published", fields == pub_tmap.get(tag),
              f"fresh={fields} pub={pub_tmap.get(tag)}")
    tbodies = [fields for _, fields in ft]
    check("third-A-B-pair-identical", tbodies[0] == tbodies[1], "")
    check("third-result-win-1", all(t[4] == "1" for t in tbodies), "")

    # --- 6. legal probe: byte-exact vs published, derived == expected ---
    with open(os.path.join(FRESH, "legal-145989.txt"), "r", encoding="utf-8") as f:
        fl = f.read()
    with open(os.path.join(PUB, "legal-145989.txt"), "r", encoding="utf-8") as f:
        pl = f.read()
    check("legal-byte-exact-vs-pub", fl == pl, "")
    lparts = fl.strip().split(",")
    # third,145989,5,-1,90,0,2,0,0.01,lo,hi,runlimit:cap,quads,ttOv,memoPower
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
    third_result = tbodies[0][4]
    third_nodes = tbodies[0][5]
    pair = "identical" if tbodies[0] == tbodies[1] else "DIFFER"
    rebuilt = (f"{KID},{KEY_LO}:{KEY_HI},{LEGAL},{CAP15},{gate_result},"
               f"{gate_nodes},{third_result},{third_nodes},{CAP15},{pair}")
    with open(os.path.join(PUB, "costchild-verdict-3984.csv"), "r",
              encoding="utf-8") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    check("verdict-csv-header",
          lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,"
                      "third_nodes,third_cap,third_pair", f"got={lines[0]!r}")
    check("verdict-csv-row-rebuilt-matches-pub",
          len(lines) > 1 and lines[1] == rebuilt,
          f"rebuilt={rebuilt} pub={lines[1] if len(lines) > 1 else 'none'}")

    # --- 9. done-file structure (wall-clock stamp excluded) ---
    with open(os.path.join(FRESH, "done-145989.txt"), "r", encoding="utf-8") as f:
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
    print(f"XCHECK-3984: {npass} PASS {nfail} FAIL")
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
