#!/usr/bin/env python3
"""compare_xcheck_29004.py -- machine verification of the 29004 closure
cross-host xcheck (2350z session, 2026-12-22).

Fresh-cold reproduction of the n11-29004 battery (1750z-b, closed by the
2130z resume) STOP_AT_WIN terminal key 140131 (WIN(1) @15M, the first WIN
witness for the class 29004; not dual-service) against the published
closure raws, plus the k18cal START/END brackets.

Compares are field-level; wall_s and done-file wall-clock stamps are
host metadata and are excluded (lane convention). Every other field
must match exactly. Also rebuilds the published verdict CSV row from
the fresh raws and checks the terminal signature.

Usage: python3 compare_xcheck_29004.py  (from anywhere; paths are
resolved relative to this script's kit root).
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "input", "published")
FRESH = os.path.join(ROOT, "output", "raw")
SCRIPTS = os.path.join(ROOT, "scripts")

KID = "140131"
KEY_LO = "1153502115465789456"
KEY_HI = "0"
LEGAL = "89"
CAP15 = "15000000"
GATE_NODES = "11321357"
THIRD_NODES = "13440605"
THIRD_TTHITS = "7088873"
THIRD_TTOV = "9246301"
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
        ("pub-gate-140131-blob", "gate-140131.txt",
         "0dfd0cc821ce73604ed5f2eca3a035fdf0b5e89c"),
        ("pub-third-140131-blob", "third-140131.txt",
         "32f6304af4e55505daa40b024d6d8031ceaaaaba"),
        ("pub-legal-140131-blob", "legal-140131.txt",
         "f40e4d7fb0eb94e7caf45ca00d1911ffeb621a09"),
        ("pub-verdict-csv-blob", "costchild-verdict-29004.csv",
         "2c7ec11c9eed24cae23fa69e5129b2bdcb50f786"),
        ("pub-k18cal-gate-blob", "raw-k18cal-gate.txt",
         "20a81117e9b24bdf62b3418e6ae4557466956fdb"),
        ("pub-k18cal-third-blob", "raw-k18cal-third.txt",
         "c04aa30b7a95475938eeb49aff20d41da4c8372b"),
        ("pub-stop-first-win-blob", "stop-first-win.txt",
         "2a6ab4ab58fa2a8f3292da444ebce025eafef681"),
        ("pub-done-140131-blob", "done-140131.txt",
         "00e5fb012436bd30948be4a57fe344d2e593684b"),
    ]
    for name, fname, want in pub_blobs:
        with open(os.path.join(PUB, fname), "rb") as f:
            data = f.read()
        got = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        check(name, got == want, f"got={got}")

    # --- 3. terminal signature: the published STOP_AT_WIN names 140131 ---
    with open(os.path.join(PUB, "stop-first-win.txt"), "r", encoding="utf-8") as f:
        sfw = f.read().strip()
    check("terminal-signature-names-140131",
          sfw == "STOP_FIRST_WIN 140131 22:40:36Z", f"got={sfw!r}")

    # --- 4. gate: 4 fresh-cold passes, node-exact vs published ---
    fg = gate_rows(os.path.join(FRESH, "gate-140131.txt"), KID)
    pg = gate_rows(os.path.join(PUB, "gate-140131.txt"), KID)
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
    check("gate-nodes-11321357", all(b[7] == GATE_NODES for b in bodies), "")

    # --- 5. third: A/B pair-identical, node-exact vs published ---
    ft = third_rows(os.path.join(FRESH, "third-140131.txt"), KID)
    pt = third_rows(os.path.join(PUB, "third-140131.txt"), KID)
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
    with open(os.path.join(FRESH, "legal-140131.txt"), "r", encoding="utf-8") as f:
        fl = f.read()
    with open(os.path.join(PUB, "legal-140131.txt"), "r", encoding="utf-8") as f:
        pl = f.read()
    check("legal-byte-exact-vs-pub", fl == pl, "")
    lparts = fl.strip().split(",")
    # third,140131,5,-1,89,0,2,0,0.01,lo,hi,runlimit:cap,quads,ttOv,memoPower
    check("legal-derived-89", len(lparts) > 4 and lparts[4] == LEGAL,
          f"got={lparts[4] if len(lparts) > 4 else 'short'}")
    check("legal-runlimit-cap", len(lparts) > 11 and lparts[11] == "runlimit:cap",
          f"got={lparts[11] if len(lparts) > 11 else 'short'}")
    # keys-xcheck expected legal
    with open(os.path.join(ROOT, "input", "keys-xcheck.txt"), "r",
              encoding="utf-8") as f:
        kline = f.read().strip()
    check("keys-xcheck-line", kline == f"{KID} {KEY_LO}:{KEY_HI} {LEGAL}",
          f"got={kline!r}")

    # --- 7. k18cal brackets ---
    # Fresh side: START + END brackets (4 gate rows, 2 third rows), each
    # row pin-matched. Published side: the closure kit carries 4 brackets
    # (START / RESUME-2130z / RESUME-2130z-B / END = 8 gate rows, 4 third
    # rows); every published row must be pin-matched too.
    fkg = gate_rows(os.path.join(FRESH, "raw-k18cal-gate.txt"), "k18cal")
    pkg = gate_rows(os.path.join(PUB, "raw-k18cal-gate.txt"), "k18cal")
    check("k18cal-gate-row-count-4-fresh", len(fkg) == 4, f"got={len(fkg)}")
    check("k18cal-gate-row-count-8-pub", len(pkg) == 8, f"got={len(pkg)}")
    exp_k18 = ("replay", "0", "5", "88", "0", CAP15, "2", K18_NODES,
               K18_LO, K18_HI)
    for tag, fields in fkg:
        check(f"k18cal-gate-{tag}-fields-exact", fields == exp_k18,
              f"got={fields}")
    for tag, fields in pkg:
        check(f"k18cal-gate-pub-{tag}-fields-exact", fields == exp_k18,
              f"got={fields}")

    fkt = third_rows(os.path.join(FRESH, "raw-k18cal-third.txt"), "k18cal")
    pkt = third_rows(os.path.join(PUB, "raw-k18cal-third.txt"), "k18cal")
    check("k18cal-third-row-count-2-fresh", len(fkt) == 2, f"got={len(fkt)}")
    check("k18cal-third-row-count-4-pub", len(pkt) == 4, f"got={len(pkt)}")
    exp_k18t = ("k18cal", "5", "88", "88", "2", K18_THIRD_NODES,
                K18_THIRD_TTHITS, K18_LO, K18_HI, "clean", "quads=95670",
                f"ttOverwrites={K18_THIRD_TTOV}", "memoPower=22")
    for tag, fields in fkt:
        check(f"k18cal-third-{tag}-fields-exact", fields == exp_k18t,
              f"got={fields}")
    for tag, fields in pkt:
        check(f"k18cal-third-pub-{tag}-fields-exact", fields == exp_k18t,
              f"got={fields}")

    # --- 8. verdict CSV row rebuilt from fresh raws == published row ---
    gate_result = bodies[0][6]
    gate_nodes = bodies[0][7]
    third_result = tbodies[0][4]
    third_nodes = tbodies[0][5]
    pair = "identical" if tbodies[0] == tbodies[1] else "DIFFER"
    rebuilt = (f"{KID},{KEY_LO}:{KEY_HI},{LEGAL},{CAP15},{gate_result},"
               f"{gate_nodes},{third_result},{third_nodes},{CAP15},{pair}")
    with open(os.path.join(PUB, "costchild-verdict-29004.csv"), "r",
              encoding="utf-8") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    check("verdict-csv-header",
          lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,"
                      "third_nodes,third_cap,third_pair", f"got={lines[0]!r}")
    check("verdict-csv-38-rows", len(lines) == 39, f"got={len(lines)}")
    pub_rows = [l for l in lines[1:] if l.split(",")[0] == KID]
    check("verdict-csv-row-rebuilt-matches-pub",
          len(pub_rows) == 1 and pub_rows[0] == rebuilt,
          f"rebuilt={rebuilt} pub={pub_rows}")

    # --- 9. done-file structure (wall-clock stamp excluded) ---
    with open(os.path.join(FRESH, "done-140131.txt"), "r", encoding="utf-8") as f:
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
    print(f"XCHECK-29004: {npass} PASS {nfail} FAIL")
    sys.exit(0 if nfail == 0 else 1)


if __name__ == "__main__":
    main()
