#!/usr/bin/env python3
"""build_verdict.py (added 1900z) - protocol verifier + verdict CSV builder
for the n11 class-3392 battery kit.

Reads the append-only raw transcripts in output/raw/ and input/keys-3392.txt
(the 55 keys in worklist priority order) and checks, per key:

- gate: 4 fresh-cold passes @15M node-exact on
  (id,stones,legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery
  (4 passes, node-exact). (In this battery no key needed the 30M battery.)
- third: A/B pair at the resolving cap, identical on all fields except
  the A/B tag and wallS; third cap == gate resolving cap.
- legal probe == worklist legal (fail-closed).
- gate result == third result at the resolving cap.
- key string (lo:hi) == worklist key string.
- full-raw audit: 0 WIN rows anywhere (no result=1 gate row, no third
  verdict 1).

Then regenerates output/costchild-verdict-3392.csv (55 rows,
keyid-ascending) deterministically. Exit 1 on any failure.
"""
import sys, os

RAW = "output/raw"

def main():
    gate = {}
    for line in open(os.path.join(RAW, "raw-gate-passes.txt")):
        line = line.rstrip("\n")
        if not line:
            continue
        f = line.split(",")
        if len(f) >= 3 and f[3] == "replay":
            gate.setdefault(f[0], []).append((f[1], f[2], f[4:]))
    third = {}
    for line in open(os.path.join(RAW, "raw-third.txt")):
        line = line.rstrip("\n")
        if not line:
            continue
        f = line.split(",")
        if len(f) >= 4 and f[3] == "third":
            third.setdefault(f[0], {})[f[2]] = f

    fails = []
    n_win = 0
    for key, passes in gate.items():
        for cap, tag, f in passes:
            if f[5] == "1":
                n_win += 1
                fails.append(f"WIN row {key} {cap} {tag}")
    print(f"audit: {len(gate)} distinct gate keys, "
          f"{sum(len(v) for v in gate.values())} passes, WIN rows = {n_win}")

    keys_full = [l.split() for l in open("input/keys-3392.txt") if l.strip()]
    assert len(keys_full) == 55, f"expected 55 keys, got {len(keys_full)}"

    def strip_walls(f):
        # exclude the A/B tag (index 2) and wallS (index 11)
        return f[:2] + f[3:11] + f[12:]

    for kid, keystr, legal_exp in keys_full:
        passes = gate.get(kid, [])
        p15 = [p for p in passes if p[0] == "15000000" and p[1].startswith("pp")]
        if len(p15) != 4:
            fails.append(f"{kid}: expected 4 pp passes @15M, got {len(p15)}")
            continue
        sigs = set(tuple(f[0:2] + f[2:4] + f[4:7]) for _, _, f in p15)
        if len(sigs) != 1:
            fails.append(f"{kid}: gate passes not node-exact: {sigs}")
        res15 = p15[0][2][5]
        cap, verdict, nodes = "15000000", res15, p15[0][2][6]
        if res15 == "0":
            b30 = [p for p in passes if p[0] == "30000000" and p[1].startswith("b")]
            if len(b30) != 4:
                fails.append(f"{kid}: expected 4 b passes @30M, got {len(b30)}")
                continue
            sigs30 = set(tuple(f[0:2] + f[2:4] + f[4:7]) for _, _, f in b30)
            if len(sigs30) != 1:
                fails.append(f"{kid}: 30M battery not node-exact")
            cap, verdict, nodes = "30000000", b30[0][2][5], b30[0][2][6]
        t = third.get(kid, {})
        ta, tb = t.get("A"), t.get("B")
        if ta is None or tb is None:
            fails.append(f"{kid}: missing third A/B")
            continue
        if ta[1] != cap or tb[1] != cap:
            fails.append(f"{kid}: third cap {ta[1]}/{tb[1]} != resolving cap {cap}")
        if strip_walls(ta) != strip_walls(tb):
            fails.append(f"{kid}: third A/B not pair-identical (wallS/tag excluded)")
        if ta[8] != verdict:
            fails.append(f"{kid}: third result {ta[8]} != gate result {verdict}")
        if ta[12] + ":" + ta[13] != keystr:
            fails.append(f"{kid}: key string mismatch {ta[12]}:{ta[13]} != {keystr}")
        legal_file = os.path.join(RAW, f"legal-{kid}.txt")
        if not os.path.exists(legal_file):
            fails.append(f"{kid}: missing legal probe file")
        else:
            lf = open(legal_file).read().strip().split("\n")[0].split(",")
            if lf[4] != legal_exp:
                fails.append(f"{kid}: legal derived {lf[4]} != expected {legal_exp}")

    print(f"per-key protocol checks done for {len(keys_full)} keys; "
          f"failures: {len(fails)}")

    rows = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,"
            "third_cap,third_pair"]
    kv = []
    for kid, keystr, legal_exp in keys_full:
        passes = gate[kid]
        p15 = [p for p in passes if p[0] == "15000000" and p[1].startswith("pp")]
        res15 = p15[0][2][5]
        if res15 == "0":
            b30 = [p for p in passes if p[0] == "30000000" and p[1].startswith("b")]
            cap, verdict, nodes = "30000000", b30[0][2][5], b30[0][2][6]
        else:
            cap, verdict, nodes = "15000000", res15, p15[0][2][6]
        t = third[kid]["A"]
        kv.append((int(kid), ",".join([kid, keystr, legal_exp, cap, verdict,
                                       nodes, t[8], t[9], t[1], "identical"])))
    kv.sort()
    rows.extend(r for _, r in kv)
    csv = "\n".join(rows) + "\n"
    with open("output/costchild-verdict-3392.csv", "w") as fh:
        fh.write(csv)
    print(f"verdict CSV written: {len(kv)} rows")

    if fails:
        print("FAILURES:")
        for f_ in fails:
            print(" -", f_)
        sys.exit(1)
    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
