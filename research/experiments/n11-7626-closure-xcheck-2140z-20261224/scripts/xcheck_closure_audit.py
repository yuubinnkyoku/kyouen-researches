#!/usr/bin/env python3
"""Independent re-derivation of costchild-verdict-7626.csv from the published
merged raws (raw-gate-passes.txt / raw-third.txt), plus structural invariants
of the merged raws themselves. Written from the published lane-protocol rules
(extraction rules documented in build_verdict_7626.py docstring), NOT by
importing the published script. Used by the 2140z cross-host xcheck of the
7626 closure. 11x11 empty board: UNKNOWN; verdicts not consumed.
"""
import hashlib
import re
import sys

PUB = "pubraw"
FAIL = 0


def check(name, ok, detail=""):
    global FAIL
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok:
        FAIL += 1


def main():
    # ---- keys file ----
    keys = {}
    order = []
    with open("input/keys-7626.txt") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 3:
                keys[parts[0]] = (parts[1], parts[2])
                order.append(parts[0])
    check("keys-7626.txt 62 keys", len(keys) == 62, f"n={len(keys)}")

    # ---- merged gate rows ----
    gate = {}  # (kid, cap, tag) -> (result, nodes, legal, lo, hi)
    k18_gate = []
    with open(f"{PUB}/raw-gate-passes.txt") as f:
        for line in f:
            if ",replay," not in line:
                continue
            row = line.rstrip("\n").split(",")
            kid, cap, tag = row[0], row[1], row[2]
            rec = (row[9], row[10], row[6], row[12], row[13])
            if kid == "k18cal":
                k18_gate.append((cap, tag) + rec)
            else:
                gate[(kid, cap, tag)] = rec
    n30 = sum(1 for (k, c, t) in gate if c == "30000000")
    check("merged gate rows total 196 (45 keys x4 @15M + 2 keys x8 battery), no k18cal rows",
          len(gate) == 196 and len(k18_gate) == 0 and n30 == 8,
          f"kid={len(gate)} k18={len(k18_gate)} rows30M={n30}")
    check("merged gate file contains no k18cal rows (brackets live in raw-k18cal-*.txt)",
          len(k18_gate) == 0)

    # ---- merged third rows ----
    third = {}  # (kid, cap, tag) -> fields from 'third' onward
    k18_third = []
    with open(f"{PUB}/raw-third.txt") as f:
        for line in f:
            parts = line.rstrip("\n").split(",")
            if len(parts) > 12 and parts[3] == "third":
                if parts[0] == "k18cal":
                    k18_third.append(parts)
                else:
                    third[(parts[0], parts[1], parts[2])] = parts[3:]
    check("merged third kid rows 102 (43x2 + 3x4 escalation + 2x2 @30M), no k18cal rows",
          len(third) == 102 and len(k18_third) == 0, f"n={len(third)}")
    check("merged raws contain no k18cal rows (k18cal brackets are separate files)",
          len(k18_third) == 0)

    # ---- per-key structural invariants + CSV row derivation ----
    done_kids = sorted({k for (k, _, _) in gate}, key=int)
    check("done kids 47", len(done_kids) == 47, f"n={len(done_kids)}")

    rows = []
    notes = []
    for kid in done_kids:
        key, legal = keys[kid]
        lo, hi = key.split(":")
        caps = {c for (k, c, t) in gate if k == kid}
        cap = "30000000" if "30000000" in caps else "15000000"
        gp = "b1" if cap == "30000000" else "pp1"
        passes = ["b1", "b2", "b3", "b4"] if cap == "30000000" else ["pp1", "pp2", "pp3", "pp4"]
        gvals = {gate[(kid, cap, p)] for p in passes if (kid, cap, p) in gate}
        node_exact4 = len(gvals) == 1 and all(
            (kid, cap, p) in gate for p in passes)
        gres, gnodes, glegal, glo, ghi = gate[(kid, cap, gp)]
        # third at resolving cap, escalation per lane convention
        tA = third.get((kid, cap, "A"))
        tB = third.get((kid, cap, "B"))
        tcap = cap
        note = ""
        if tA is None or tA[5] == "0":
            tA30 = third.get((kid, "30000000", "A30"))
            tB30 = third.get((kid, "30000000", "B30"))
            if tA30 is not None:
                tA, tB, tcap = tA30, tB30, "30000000"
                note = "third-INDET-at-gate-cap-escalated-30M"
        if tA is None or tA[5] == "0":
            tA60 = third.get((kid, "60000000", "A60"))
            tB60 = third.get((kid, "60000000", "B60"))
            if tA60 is not None and tA60[5] != "0":
                tA, tB, tcap = tA60, tB60, "60000000"
                note = "third-INDET-at-30M-escalated-60M-supp"
        if tA is None or tB is None:
            check(f"{kid} third pair present", False)
            continue

        def strip_wall(fs):
            return fs[:8] + fs[9:]
        pair = "identical" if strip_wall(tA) == strip_wall(tB) else "MISMATCH"
        tres, tnodes = tA[5], tA[6]
        # invariants
        ok_inv = (
            node_exact4
            and glegal == legal
            and tA[3] == legal and tA[4] == legal  # legalIn, legalDerived (fields 3,4 of tA)
            and tA[2] == "5"
            and tA[9] == lo and tA[10] == hi
            and glo == lo and ghi == hi
        )
        check(f"{kid} invariants (gate 4/4 node-exact, legal {legal}, key match)",
              ok_inv,
              f"gate4={node_exact4} gres={gres} gnodes={gnodes} tres={tres} tnodes={tnodes}")
        rows.append([kid, key, legal, cap, gres, gnodes, tres, tnodes, tcap, pair])
        if note:
            notes.append((kid, note))

    # ---- compare with the published CSV ----
    pub_rows = []
    with open(f"{PUB}/costchild-verdict-7626.csv", newline="") as f:
        import csv as csvmod
        rd = csvmod.reader(f)
        header = next(rd)
        for r in rd:
            pub_rows.append(r)
    check("published CSV header", header == ["row", "key", "legal", "cap",
          "verdict", "nodes", "third_verdict", "third_nodes", "third_cap",
          "third_pair"], str(header))
    check("published CSV 47 rows", len(pub_rows) == 47, f"n={len(pub_rows)}")
    mismatch = 0
    for mine, pubs in zip(rows, pub_rows):
        if mine != pubs:
            mismatch += 1
            print("CSV MISMATCH mine=", mine, "pub=", pubs)
    check("re-derived CSV == published CSV (47/47 rows, all 10 columns)",
          mismatch == 0 and len(rows) == len(pub_rows), f"mismatches={mismatch}")

    # ---- closure claims cross-check ----
    verdicts = {}
    for r in rows:
        v = r[4] if r[6] != "0" else "INDET"
        verdicts.setdefault(v, []).append(r[0])
    check("closure claim: 45 LOSS(2)", len(verdicts.get("2", [])) == 45,
          str(sorted(verdicts.get("2", []))))
    check("closure claim: 1 WIN(1) = 56097", verdicts.get("1") == ["56097"],
          str(verdicts.get("1")))
    indet = [r[0] for r in rows if r[6] == "0"]
    check("closure claim: 1 INDET@30M = 274934", indet == ["274934"], str(indet))
    esc = sorted(k for k, _ in notes)
    check("closure claim: 4 third-escalation notes (274524/274926/274934/274958)",
          esc == ["274524", "274926", "274934", "274958"], str(esc))
    check("closure claim: 0 gate==third verdict mismatches, 0 pair mismatches",
          all(r[4] == r[6] or r[6] == "0" for r in rows)
          and all(r[9] == "identical" for r in rows))

    print(f"\nTOTAL: {'ALL PASS' if FAIL == 0 else str(FAIL) + ' FAILURES'}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
