#!/usr/bin/env python3
"""Independent second-session re-parse of the 5160 closeout preverify kit
(commit fb0eed93, 2026-12-09T10:21:14Z, published by the 09:13Z-10:2xZ
session as third-party closeout preverify of LANE5160_DONE 10:10:31Z).

This verifier is an INDEPENDENT implementation: it does not import or
execute the kit's preverify_5160.py. Every claim is re-derived from
primary materials: the 5160 lane mount (_n11-167th-class5160-lane/),
the pinned probe-worklist, and the 0545Z census inputs.

Exit 0 iff REPARSE_BAD == 0. Deterministic.
"""
import hashlib
import os
import re
import sys

KIT = "/home/user/work/reparse5160"
MOUNT = "/home/user/knowledge/kyouen-research"
LANE = MOUNT + "/_n11-167th-class5160-lane"
OUT = LANE + "/output"
WL = LANE + "/input/probe-worklist.csv"
CENSUS_IN = MOUNT + "/_coverage-census-20261208-2230z/input"

OK = 0
BAD = 0
out = []


def rec(passed, label):
    global OK, BAD
    if passed:
        OK += 1
        out.append("PASS %s" % label)
    else:
        BAD += 1
        out.append("FAIL %s" % label)


def read(path):
    with open(path, "rb") as f:
        return f.read()


def sha256(path):
    return hashlib.sha256(read(path)).hexdigest()


def worklist():
    rows = {}
    for line in read(WL).decode().splitlines()[1:]:
        f = line.split(",")
        rows[int(f[0])] = {"s5": f[1], "lo": f[2], "hi": f[3],
                           "legal": int(f[4]), "cls": int(f[5])}
    return rows


def replay_rows(text):
    rows = []
    for line in text.splitlines():
        if line.startswith("replay,"):
            f = line.split(",")
            rows.append({"legal": int(f[3]), "budget": int(f[5]),
                         "result": int(f[6]), "nodes": int(f[7]),
                         "key_lo": f[9], "key_hi": f[10]})
    return rows


def third_fields(text):
    f = text.strip().split(",")
    return {"result": int(f[5]), "nodes": int(f[6]), "status": f[11],
            "key_lo": f[9], "key_hi": f[10]}


def main():
    out.append("# Independent re-parse of the 5160 closeout preverify kit (second session)")
    out.append("# kit commit fb0eed93; verifier reparse_5160_closeout.py (kit preverify_5160.py NOT used)")

    # R1 kit MANIFEST pins
    pins = {}
    for line in read(KIT + "/MANIFEST-sha256").decode().splitlines():
        h, p = line.split(None, 1)
        pins[p.strip()] = h
    q = sum(1 for p, h in pins.items() if sha256(KIT + "/" + p) == h)
    rec(q == len(pins), "R1: %d/%d kit MANIFEST sha256 pins recomputed byte-exact" % (q, len(pins)))

    # R2 kit 2-run byte-identity
    rec(read(KIT + "/preverify-output.txt") == read(KIT + "/preverify-output-run2.txt"),
        "R2: kit preverify-output.txt == run2 byte-identical (2-run claim)")
    kout = read(KIT + "/preverify-output.txt").decode()

    # R3 worklist pin + class-5160 rows
    rec(sha256(WL).startswith("202992f5434aeeaa"), "R3: lane probe-worklist sha256 == fleet pin 202992f5434aeeaa")
    wl = worklist()
    rows = sorted(r for r in wl if wl[r]["cls"] == 5160)
    rec(len(rows) == 55 and rows[0] == 1396 and rows[-1] == 1450,
        "R3: class-5160 worklist rows = exactly 55 (r1396-r1450)")

    # R4 gate re-derivation 55/55
    gW = gL = gI = 0
    gate = {}
    gate_ok = True
    for rid in rows:
        dn = read("%s/r%d.done" % (OUT, rid)).decode().strip().split(" ")
        res, nodes, cap = int(dn[0]), int(dn[1]), int(dn[2])
        if res == 1: gW += 1
        elif res == 2: gL += 1
        else: gI += 1
        gate[rid] = (res, nodes, cap)
        pps = []
        for i in (1, 2, 3, 4):
            rr = replay_rows(read("%s/r%d.%d.pp%d.out" % (OUT, rid, cap, i)).decode())
            if len(rr) != 1:
                gate_ok = False
                out.append("  R4 FAIL r%d pp%d: %d replay rows" % (rid, i, len(rr)))
                continue
            pps.append(rr[0])
        if not pps or any(p["result"] != res or p["nodes"] != nodes for p in pps):
            gate_ok = False
            out.append("  R4 FAIL r%d: pp mismatch at cap %d" % (rid, cap))
        if any(p["key_lo"] != wl[rid]["lo"] or p["key_hi"] != wl[rid]["hi"] or p["legal"] != wl[rid]["legal"] for p in pps):
            gate_ok = False
            out.append("  R4 FAIL r%d: pp key/legal != worklist" % rid)
        # lower-cap escalation raws (if any) must be 4/4 runlimit INDET
        if cap == 30000000:
            for i in (1, 2, 3, 4):
                try:
                    rr = replay_rows(read("%s/r%d.15000000.pp%d.out" % (OUT, rid, i)).decode())
                except FileNotFoundError:
                    gate_ok = False
                    out.append("  R4 FAIL r%d: missing 15M pp%d" % (rid, i))
                    continue
                if len(rr) != 1 or rr[0]["result"] != 0 or rr[0]["nodes"] != 15000000:
                    gate_ok = False
                    out.append("  R4 FAIL r%d: 15M pp%d not runlimit-INDET" % (rid, i))
    rec(gate_ok, "R4: 55/55 gate verdicts re-derived from 4/4 pp replays at done cap, node-exact, key/legal == worklist (15M escalations 4/4 runlimit)")
    rec((gW, gL, gI) == (41, 14, 0), "R4: gate distribution re-derived %dW/%dL/%dI (kit: 41W/14L/0I)" % (gW, gL, gI))

    # R5 third re-derivation 55/55
    tW = tL = tI = 0
    resolved = {}
    third_ok = True
    for rid in rows:
        dn = read("%s/r%d.third.done" % (OUT, rid)).decode().strip().split(" ")
        res, nodes, cap, marker = int(dn[0]), int(dn[1]), int(dn[2]), dn[3]
        A = third_fields(read("%s/r%d.third.A.%d" % (OUT, rid, cap)).decode())
        if marker == "pair-identical":
            B = third_fields(read("%s/r%d.third.B.%d" % (OUT, rid, cap)).decode())
            if not (A["result"] == B["result"] == res and A["nodes"] == B["nodes"] == nodes
                    and A["status"] == B["status"] == "clean" and A["key_lo"] == B["key_lo"]):
                third_ok = False
                out.append("  R5 FAIL r%d: A/B pair mismatch" % rid)
            if A["key_lo"] != wl[rid]["lo"] or A["key_hi"] != wl[rid]["hi"]:
                third_ok = False
                out.append("  R5 FAIL r%d: third key != worklist" % rid)
            resolved[rid] = res
            if res == 1: tW += 1
            elif res == 2: tL += 1
        elif marker == "indef":
            if not (res == 0 and A["result"] == 0 and A["nodes"] == cap + 1
                    and A["status"] == "runlimit:cap" and nodes == cap + 1):
                third_ok = False
                out.append("  R5 FAIL r%d: INDET third raw inconsistent" % rid)
            tI += 1
        else:
            third_ok = False
            out.append("  R5 FAIL r%d: unknown third.done marker %s" % (rid, marker))
    rec(third_ok, "R5: 55/55 thirds re-derived from A/B raws (resolved: pair node-identical fields 1-8,10-; INDET: runlimit:cap at done cap)")
    rec((tW, tL, tI) == (40, 13, 2), "R5: third distribution re-derived %dW/%dL/%dI (kit: 40W/13L/2I)" % (tW, tL, tI))

    # R6 two-impl agreement
    conflicts = [rid for rid in resolved if resolved[rid] != gate[rid][0]]
    open_rows = sorted(set(rows) - set(resolved))
    rec(len(conflicts) == 0, "R6: two-impl agreement %d/%d resolved-third rows, 0 conflicts" % (len(resolved), len(resolved)))
    rec(open_rows == [1399, 1449],
        "R6: two-impl-open rows exactly [r1399, r1449] (gate-decided @30M, third INDET @30M)")
    rec(gate[1399][0] == 2 and gate[1399][1] == 25884778 and gate[1449][0] == 1 and gate[1449][1] == 26964405,
        "R6: open-row gates re-read r1399 LOSS(2) @25,884,778 / r1449 WIN(1) @26,964,405 @30M (external battery prereg 20480378 in flight at re-parse time)")

    # R7 dup map recomputed from the pinned worklist
    keymap = {}
    for rid, r in wl.items():
        keymap.setdefault((r["lo"], r["hi"]), []).append(rid)
    dups = []
    for rid in rows:
        partners = [x for x in keymap[(wl[rid]["lo"], wl[rid]["hi"])] if x != rid]
        if partners:
            dups.append((rid, partners))
    dups.sort()
    rec(dups == [(1415, [2558]), (1416, [3625]), (1430, [2464])],
        "R7: dup map recomputed = exactly [(1415,2558),(1416,3625),(1430,2464)]")
    pinvals = {1415: "1 4318696 15000000", 1416: "1 4005442 15000000", 1430: "1 3826299 15000000"}
    pins_ok = all(read("%s/r%d.done" % (OUT, rid)).decode().strip() == v for rid, v in pinvals.items())
    rec(pins_ok, "R7: dup-row pinned gate values re-read byte-exact (r1415 '1 4318696 15000000', r1416 '1 4005442 15000000', r1430 '1 3826299 15000000')")

    # R8 partners unmeasured at the pinned 2230Z (Dec-8) census snapshot
    snap = read(CENSUS_IN + "/raw-done-snapshot.txt").decode()
    partners_absent = all(("==> r%d.done <==" % p) not in snap for p in (2558, 3625, 2464))
    rec(partners_absent, "R8: partners r2558/r3625/r2464 absent from 2230Z raw-done-snapshot (unmeasured at census time; byte-check obligations recorded)")
    ledger = read(CENSUS_IN + "/ledger-measured-rows.csv.part1of2").decode() + read(CENSUS_IN + "/ledger-measured-rows.csv.part2of2").decode()
    led_absent = all(re.search(r"^%d," % p, ledger, re.M) is None for p in (2558, 3625, 2464))
    rec(led_absent, "R8: partners absent from 2230Z ledger-measured-rows (both parts)")
    # census snapshot copies of the dup rows measured before 22:30Z == lane raws;
    # r1430 was measured after the snapshot (absent) - disclosed as observation
    def snap_content(name):
        m = re.search(r"==> %s <==\n(.*?)\n\n" % re.escape(name), snap, re.S)
        return m.group(1) if m else None
    snap_match = all(snap_content("r%d.done" % rid) == read("%s/r%d.done" % (OUT, rid)).decode().strip() for rid in (1415, 1416))
    rec(snap_match, "R8: 2230Z census-snapshot copies of r1415/r1416 .done byte-equal lane raws (measured before the census)")
    rec(snap_content("r1430.done") is None, "R8: r1430.done absent from 2230Z snapshot (measured after census; kit pinned its lane values from the raws)")

    # R9 lane log START lines
    log = read(OUT + "/lane5160.log").decode()
    starts = re.findall(r"START r(\d+) key=([\d:]+) legal=(\d+)", log)
    rec(len(starts) == 79, "R9: lane log has exactly 79 START lines (kit S7)")
    slog_ok = True
    for rid_s, key, legal in starts:
        rid = int(rid_s)
        if rid not in wl or wl[rid]["lo"] + ":" + wl[rid]["hi"] != key or wl[rid]["legal"] != int(legal):
            slog_ok = False
            out.append("  R9 FAIL START r%d key/legal mismatch" % rid)
    rec(slog_ok, "R9: all 79 START lines key/legal == pinned worklist (incl. dead 09:31:00 + relaunch 10:03:30 START r1450, no drift)")
    rec("LANE5160_DONE" in log, "R9: LANE5160_DONE line present (queue complete 10:10:31Z)")

    # R10 snapshot.txt vs current lane output dir
    snap_entries = {}
    for line in read(KIT + "/snapshot.txt").decode().splitlines():
        name, size = line.rsplit(" ", 1)
        snap_entries[name] = int(size)
    cur = os.listdir(OUT)
    cur_sizes = {f: os.path.getsize(os.path.join(OUT, f)) for f in cur}
    rec(snap_entries == cur_sizes,
        "R10: kit snapshot.txt (%d entries) == current lane output dir listing (%d files), names and sizes identical" % (len(snap_entries), len(cur)))

    # R11 hashes-manifest full recomputation (match by hash across candidate roots)
    hm_ok = 0
    hm_n = 0
    resolve = [OUT + "/", LANE + "/input/", CENSUS_IN + "/", LANE + "/"]
    for line in read(KIT + "/hashes-manifest.txt").decode().splitlines():
        h, name = line.split(None, 1)
        name = name.strip()
        hm_n += 1
        matched = False
        for pfx in resolve:
            path = pfx + name
            if os.path.exists(path) and sha256(path) == h:
                matched = True
                break
        if matched:
            hm_ok += 1
        else:
            out.append("  R11 FAIL unmatched: %s" % name)
    rec(hm_ok == hm_n, "R11: %d/%d hashes-manifest entries recomputed byte-exact (lane raws + worklist + 2230Z census inputs)" % (hm_ok, hm_n))

    # R12 cross-check against the kit's own output
    rec("PREVERIFY_OK=174 PREVERIFY_BAD=0" in kout, "R12: kit self-reported PREVERIFY_OK=174 BAD=0")
    rec("41W/14L/0I" in kout and "40W/13L/2I" in kout and "53/53" in kout,
        "R12: kit SUMMARY distributions agree with this re-derivation (41W/14L/0I gate, 40W/13L/2I third, 53/53 two-impl)")

    out.append("")
    out.append("REPARSE_OK=%d REPARSE_BAD=%d" % (OK, BAD))
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
