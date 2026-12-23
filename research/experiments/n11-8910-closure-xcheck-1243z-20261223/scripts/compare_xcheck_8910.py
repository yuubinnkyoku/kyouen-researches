#!/usr/bin/env python3
"""compare_xcheck_8910.py -- machine verification of the 8910 closure
cross-host xcheck (1243z session, 2026-12-23).

Fresh-cold reproduction of the n11-8910 battery (1219z) STOP_AT_WIN
terminal key 198915 (WIN(1) @15M, dual-service 5947+8910) against the
published 1219z closure raws, plus the k18cal START/END brackets.

Compares are field-level; wall_s and done-file wall-clock stamps are
host metadata and are excluded (lane convention). Every other field
must match exactly. Also rebuilds the published verdict CSV row from
the fresh raws and checks the terminal signature.

Adapted from compare_xcheck_3984.py (2130z session, published kit
n11-3984-closure-xcheck-2130z-20261222; same check structure, 8910
constants and published blob pins).

Usage: python3 compare_xcheck_8910.py  (from anywhere; paths are
resolved relative to this script's kit root).
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "input", "published")
FRESH = os.path.join(ROOT, "output", "raw")
SCRIPTS = os.path.join(ROOT, "scripts")

KID = "198915"
KEY_LO = "1153484729438175232"
KEY_HI = "2056"
LEGAL = "98"
CAP15 = "15000000"
GATE_NODES = "6498284"
THIRD_NODES = "7590846"
THIRD_TTHITS = "4010319"
THIRD_TTOV = "3397058"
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
        ("pub-gate-198915-blob", "gate-198915.txt",
         "53efc8beed72b550d0187117ef31c6c4fe29e086"),
        ("pub-third-198915-blob", "third-198915.txt",
         "64f3f4b099c3bf01e673cbc6dc62844df510dd04"),
        ("pub-legal-198915-blob", "legal-198915.txt",
         "6d62a2e27e8ba9498c3fd9b3381fc2748f76b182"),
        ("pub-verdict-csv-blob", "costchild-verdict-8910.csv",
         "700905ef03117a41559c4e19dedc4cec13c2b103"),
        ("pub-k18cal-gate-blob", "raw-k18cal-gate.txt",
         "61dd0597eb724c2068215555e80bb6c047c11dfe"),
        ("pub-k18cal-third-blob", "raw-k18cal-third.txt",
         "dbd82ebf9d92898b65cce905e2d5198a79762bfe"),
        ("pub-stop-first-win-blob", "stop-first-win.txt",
         "0ca9e76d2f6edd86624940932edd6bc1dcc9863c"),
        ("pub-done-198915-blob", "done-198915.txt",
         "19afcd23f4b5df5aad0f0121485c4c527f696e65"),
    ]
    for name, fname, want in pub_blobs:
        with open(os.path.join(PUB, fname), "rb") as f:
            data = f.read()
        got = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        check(name, got == want, f"got={got}")

    # --- 3. terminal signature: the published STOP_AT_WIN names 198915 ---
    with open(os.path.join(PUB, "stop-first-win.txt"), "r", encoding="utf-8") as f:
        sfw = f.read().strip()
    check("terminal-signature-names-198915",
          sfw == "STOP_FIRST_WIN 198915 12:35:23Z", f"got={sfw!r}")

    # --- 4. gate: 4 fresh-cold passes, node-exact vs published ---
    fg = gate_rows(os.path.join(FRESH, "gate-198915.txt"), KID)
    pg = gate_rows(os.path.join(PUB, "gate-198915.txt"), KID)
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
    check("gate-nodes-6498284", all(b[7] == GATE_NODES for b in bodies), "")

    # --- 5. third: A/B pair-identical, node-exact vs published ---
    ft = third_rows(os.path.join(FRESH, "third-198915.txt"), KID)
    pt = third_rows(os.path.join(PUB, "third-198915.txt"), KID)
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

    # --- 6. legal probe: field-exact vs published (wall_s excluded),
    #      derived == expected ---
    # (The 3984 xcheck compared the legal probe byte-exact; there the
    # two hosts' wall_s coincided at 0.01. Here the published row has
    # wall_s=0.06 and this host produced 0.01, so the compare is
    # field-level with wall_s excluded, per the lane convention that
    # wall-clock stamps are host metadata. Every other byte matches.)
    with open(os.path.join(FRESH, "legal-198915.txt"), "r", encoding="utf-8") as f:
        fl = f.read()
    with open(os.path.join(PUB, "legal-198915.txt"), "r", encoding="utf-8") as f:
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
    # third,198915,5,-1,98,0,2,0,0.06,lo,hi,runlimit:cap,quads,ttOv,memoPower
    check("legal-derived-98", len(lparts) > 4 and lparts[4] == LEGAL,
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
    with open(os.path.join(PUB, "costchild-verdict-8910.csv"), "r",
              encoding="utf-8") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    check("verdict-csv-header",
          lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,"
                      "third_nodes,third_cap,third_pair", f"got={lines[0]!r}")
    check("verdict-csv-row-rebuilt-matches-pub",
          len(lines) > 1 and lines[1] == rebuilt,
          f"rebuilt={rebuilt} pub={lines[1] if len(lines) > 1 else 'none'}")

    # --- 9. done-file structure (wall-clock stamp excluded) ---
    with open(os.path.join(FRESH, "done-198915.txt"), "r", encoding="utf-8") as f:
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
    print(f"XCHECK-8910: {npass} PASS {nfail} FAIL")
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
