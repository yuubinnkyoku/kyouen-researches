#!/usr/bin/env python3
"""compare_xcheck_8910.py -- machine verification of the 8910 closure
cross-host xcheck (1243z session, 2026-12-23).

Fresh-cold reproduction of the n11-8910 battery (1219z) STOP_AT_WIN
closure keys -- terminal WIN child 198915 (dual-service 5947+8910) and
the LOSS(2) control 273954 (dual-service 8910+11689) -- against the
published 1219z closure raws, plus the k18cal START/END brackets.

Compares are field-level; wall_s and done-file wall-clock stamps are
host metadata and are excluded (lane convention). Every other field
must match exactly. Also rebuilds both published verdict CSV rows from
the fresh raws and checks the terminal signature.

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

CAP15 = "15000000"
K18_LO = "1152921504606848033"
K18_HI = "268435456"
K18_NODES = "2794769"
K18_THIRD_NODES = "3206199"
K18_THIRD_TTHITS = "1825665"
K18_THIRD_TTOV = "66792"

# kid -> (key_lo, key_hi, legal, gate_result, gate_nodes,
#         third_result, third_nodes, third_tthits, third_ttov)
KEYS = {
    "273954": ("1152921779484819456", "2056", "104", "2", "4858079",
               "2", "5698531", "3019525", "1543451"),
    "198915": ("1153484729438175232", "2056", "98", "1", "6498284",
               "1", "7590846", "4010319", "3397058"),
}
# published priority order (keys-8910.txt / children CSV)
ORDER = ["273954", "198915"]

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

def legal_fields(path):
    """Return the legal-probe row fields with wall_s (field 9) excluded."""
    with open(path, "r", encoding="utf-8") as f:
        line = f.read().strip()
    parts = line.split(",")
    # third,row,stones,legal(-1),legalDerived,result,?,nodes,wall_s,lo,hi,
    # runlimit:cap,quads,ttOv,memoPower
    return parts[:8] + parts[9:]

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
        ("pub-gate-273954-blob", "gate-273954.txt",
         "e81456be0a6bd38831c497e006e91411bb8d9f3d"),
        ("pub-third-198915-blob", "third-198915.txt",
         "64f3f4b099c3bf01e673cbc6dc62844df510dd04"),
        ("pub-third-273954-blob", "third-273954.txt",
         "3fd2b3537c4b52e8a84b6b3f6c5a8089bc20f5da"),
        ("pub-legal-198915-blob", "legal-198915.txt",
         "6d62a2e27e8ba9498c3fd9b3381fc2748f76b182"),
        ("pub-legal-273954-blob", "legal-273954.txt",
         "b80f137d866515f3fbbb3209bf78bdd1a9e6fb41"),
        ("pub-done-198915-blob", "done-198915.txt",
         "19afcd23f4b5df5aad0f0121485c4c527f696e65"),
        ("pub-done-273954-blob", "done-273954.txt",
         "87f4ebf535bb65e2a49fb7caf3af8e92853a2e39"),
        ("pub-stop-first-win-blob", "stop-first-win.txt",
         "0ca9e76d2f6edd86624940932edd6bc1dcc9863c"),
        ("pub-verdict-csv-blob", "costchild-verdict-8910.csv",
         "700905ef03117a41559c4e19dedc4cec13c2b103"),
        ("pub-k18cal-gate-blob", "raw-k18cal-gate.txt",
         "61dd0597eb724c2068215555e80bb6c047c11dfe"),
        ("pub-k18cal-third-blob", "raw-k18cal-third.txt",
         "dbd82ebf9d92898b65cce905e2d5198a79762bfe"),
        ("pub-slice-198915-blob", "slice-198915.log",
         "17b9d6d0c02951657d0d55f38c4a436e76ac17ff"),
        ("pub-slice-273954-blob", "slice-273954.log",
         "b740cc00e98506d7ded0be3c7a301aafe99ff7f3"),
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
    with open(os.path.join(FRESH, "stop-first-win.txt"), "r", encoding="utf-8") as f:
        fsfw = f.read().strip()
    check("fresh-stop-first-win-names-198915",
          fsfw.split()[0:2] == ["STOP_FIRST_WIN", "198915"],
          f"got={fsfw!r}")

    # --- 4. per-key gate / third / legal / done ---
    rebuilt_rows = {}
    for kid in ORDER:
        klo, khi, legal, gres, gnodes, tres, tnodes, tthits, ttov = KEYS[kid]
        fg = gate_rows(os.path.join(FRESH, "gate-%s.txt" % kid), kid)
        pg = gate_rows(os.path.join(PUB, "gate-%s.txt" % kid), kid)
        check(f"gate-{kid}-row-count-4-fresh", len(fg) == 4, f"got={len(fg)}")
        check(f"gate-{kid}-row-count-4-pub", len(pg) == 4, f"got={len(pg)}")
        exp_fields = ("replay", "0", "5", legal, "0", CAP15, gres, gnodes,
                      klo, khi)
        for tag, fields in fg:
            check(f"gate-{kid}-{tag}-fields-exact", fields == exp_fields,
                  f"got={fields}")
        pub_map = dict(pg)
        for tag, fields in fg:
            check(f"gate-{kid}-{tag}-vs-published",
                  fields == pub_map.get(tag),
                  f"fresh={fields} pub={pub_map.get(tag)}")
        bodies = [fields for _, fields in fg]
        check(f"gate-{kid}-4of4-identical",
              all(b == bodies[0] for b in bodies), "")
        check(f"gate-{kid}-result-{gres}",
              all(b[6] == gres for b in bodies), "")
        check(f"gate-{kid}-nodes-{gnodes}",
              all(b[7] == gnodes for b in bodies), "")

        ft = third_rows(os.path.join(FRESH, "third-%s.txt" % kid), kid)
        pt = third_rows(os.path.join(PUB, "third-%s.txt" % kid), kid)
        check(f"third-{kid}-row-count-2-fresh", len(ft) == 2, f"got={len(ft)}")
        check(f"third-{kid}-row-count-2-pub", len(pt) == 2, f"got={len(pt)}")
        exp_third = (kid, "5", legal, legal, tres, tnodes, tthits,
                     klo, khi, "clean", "quads=95670",
                     f"ttOverwrites={ttov}", "memoPower=22")
        for tag, fields in ft:
            check(f"third-{kid}-{tag}-fields-exact", fields == exp_third,
                  f"got={fields}")
        pub_tmap = dict(pt)
        for tag, fields in ft:
            check(f"third-{kid}-{tag}-vs-published",
                  fields == pub_tmap.get(tag),
                  f"fresh={fields} pub={pub_tmap.get(tag)}")
        tbodies = [fields for _, fields in ft]
        check(f"third-{kid}-A-B-pair-identical", tbodies[0] == tbodies[1], "")
        check(f"third-{kid}-result-{tres}",
              all(t[4] == tres for t in tbodies), "")
        check(f"third-{kid}-result-equals-gate-result", tres == gres, "")

        fl = legal_fields(os.path.join(FRESH, "legal-%s.txt" % kid))
        pl = legal_fields(os.path.join(PUB, "legal-%s.txt" % kid))
        check(f"legal-{kid}-fields-exact-vs-pub", fl == pl,
              f"fresh={fl} pub={pl}")
        with open(os.path.join(FRESH, "legal-%s.txt" % kid),
                  "r", encoding="utf-8") as f:
            ftxt = f.read().strip()
        lparts = ftxt.split(",")
        check(f"legal-{kid}-derived-{legal}",
              len(lparts) > 4 and lparts[4] == legal,
              f"got={lparts[4] if len(lparts) > 4 else 'short'}")
        check(f"legal-{kid}-runlimit-cap",
              len(lparts) > 11 and lparts[11] == "runlimit:cap",
              f"got={lparts[11] if len(lparts) > 11 else 'short'}")

        with open(os.path.join(FRESH, "done-%s.txt" % kid),
                  "r", encoding="utf-8") as f:
            fd = f.read().strip()
        fd_parts = fd.rsplit(" ", 1)
        check(f"done-{kid}-structure",
              len(fd_parts) == 2 and fd_parts[0] ==
              f"KEY_DONE {kid} capres={CAP15} res15={gres}",
              f"got={fd!r}")

        pair = "identical" if tbodies[0] == tbodies[1] else "DIFFER"
        rebuilt_rows[kid] = (f"{kid},{klo}:{khi},{legal},{CAP15},{gres},"
                             f"{gnodes},{tres},{tnodes},{CAP15},{pair}")

    # --- 5. keys-xcheck expected lines ---
    with open(os.path.join(ROOT, "input", "keys-xcheck.txt"), "r",
              encoding="utf-8") as f:
        klines = [l.strip() for l in f if l.strip()]
    check("keys-xcheck-line-count-2", len(klines) == 2, f"got={len(klines)}")
    for kid, line in zip(ORDER, klines):
        klo, khi, legal = KEYS[kid][0], KEYS[kid][1], KEYS[kid][2]
        check(f"keys-xcheck-line-{kid}",
              line == f"{kid} {klo}:{khi} {legal}", f"got={line!r}")

    # --- 6. k18cal brackets: START+END gate 4 rows, third 2 rows ---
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
        check(f"k18cal-gate-{tag}-vs-published",
              fields == pkmap.get(tag),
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
        check(f"k18cal-third-{tag}-vs-published",
              fields == pktmap.get(tag),
              f"fresh={fields} pub={pktmap.get(tag)}")

    # --- 7. verdict CSV rows rebuilt from fresh raws == published rows ---
    with open(os.path.join(PUB, "costchild-verdict-8910.csv"), "r",
              encoding="utf-8") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    check("verdict-csv-header",
          lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,"
                      "third_nodes,third_cap,third_pair", f"got={lines[0]!r}")
    pub_rows = {}
    for l in lines[1:]:
        pub_rows[l.split(",")[0]] = l
    check("verdict-csv-pub-row-count-2", len(pub_rows) == 2,
          f"got={len(pub_rows)}")
    for kid in ORDER:
        check(f"verdict-csv-row-{kid}-rebuilt-matches-pub",
              pub_rows.get(kid) == rebuilt_rows[kid],
              f"rebuilt={rebuilt_rows[kid]} pub={pub_rows.get(kid)}")

    # --- report ---
    npass = sum(1 for _, ok, _ in results if ok)
    nfail = sum(1 for _, ok, _ in results if not ok)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}" + (f" :: {detail}" if (detail and not ok) else ""))
    print(f"XCHECK-8910: {npass} PASS / {nfail} FAIL")
    sys.exit(1 if nfail else 0)


if __name__ == "__main__":
    main()
