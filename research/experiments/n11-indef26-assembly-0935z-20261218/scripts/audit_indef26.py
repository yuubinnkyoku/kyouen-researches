#!/usr/bin/env python3
"""audit_indef26.py -- INDET-26 closure assembly audit (long-lane session 2026-12-18)

Pure assembly: NO new measurements. Re-derives every decision for the 26
public-ledger INDET rows (and 6 third-upgrade bonus rows) from raw evidence
files already published on main, fetched fresh and sha256-pinned against each
kit's own MANIFEST-sha256 (637/639 byte-exact; 2 documented non-blocking
exceptions, see fetch-notes).

Checks per row:
  G1  gate: >=4 pass files at one cap, node-exact on (legal,is_or,budget,result,
      nodes), result in {1,2}, key(lo:hi) == ledger key
  T1  third: A/B pair at one cap, identical on fields 1-8,10- (wallS excluded),
      result in {1,2}, key == ledger key
  X1  two-impl agreement: gate result == third result
  X2  cross-kit: every gate (cap,verdict,nodes) and third (cap,result,nodes)
      agrees node-exact across all evidence kits
  X3  done-file corroboration where present (gate .done / third .done / esc.done)
  L1  ledger join: key and legal match the 1200z public ledger row

Emits: audit-report.txt, results-gate-indef26.csv (refresh source format),
summary.json. 11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import glob
import json
import os
import sys

EV = "/home/user/work/ev"
LEDGER = "/home/user/work/ledger-measured-rows.csv"
OUT = "/home/user/work/assembly-out"
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- ledger
ledger = {}
with open(LEDGER) as f:
    hdr = f.readline().strip().split(",")
    for line in f:
        p = line.rstrip("\n").split(",")
        d = dict(zip(hdr, p))
        ledger[int(d["probe_order"])] = d

indet_rows = sorted(r for r, d in ledger.items() if d["verdict_label"] == "INDET")
BONUS = [2280, 2289, 2292, 2331, 3294, 3333]

# ---------------------------------------------------------------- evidence map
K = {
    "170th": "n11-indef-rows-100m-exploratory-battery-one-hundred-seventieth-host",
    "177th": "n11-indef100m-battery-class5690-r1079-r1112-r1119-one-hundred-seventy-seventh-host",
    "194th": "n11-indef100m-battery-class12857-r1254-one-hundred-ninety-fourth-host",
    "196th-shv": "n11-indef100m-battery-class12857-r1254-shv-one-hundred-ninety-sixth-host",
    "197th": "n11-indef100m-battery-class16901-r818-r847-one-hundred-ninety-seventh-host",
    "201st-shv": "n11-indef100m-battery-class16901-r818-r847-shv-two-hundred-first-host",
    "211th": "n11-indef100m-battery-class5535-r1690-two-hundred-eleventh-host",
    "221st-11641": "n11-indef100m-battery-class11641-r1816-two-hundred-twenty-first-host",
    "221st-22637": "n11-indef100m-battery-class22637-r2023-two-hundred-twenty-first-host",
    "225th": "n11-indef100m-battery-class6040-r1764-two-hundred-fifty-fifth-placeholder",
    "225th-real": "n11-indef100m-battery-class6040-r1764-two-hundred-twenty-fifth-host",
    "235th": "n11-indef100m-batteries-r985-r1009-two-hundred-thirty-fifth-host",
    "240th": "n11-r1019-indef100m-battery-two-hundred-fortieth-host",
    "242nd": "n11-r1572-indef100m-battery-two-hundred-forty-second-host",
    "0900z": "n11-4137-r2281-winform-60m-escalation-0900z-20261213",
    "0840z": "n11-4137-r2280-winform-60m-third-battery-0840z-20261213",
    "1002z": "n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213",
    "2155z": "n11-4137-residue-60m-esc-2155z-20261213",
    "1215z": "n11-4137-residue-5rows-60m-esc-1215z-20261214",
    "1155z": "n11-185th-indefesc-third-1155z-20261216",
    "1250z": "n11-185th-gateesc-1250z-20261216",
    "1230z": "n11-185th-indefesc-third-xcheck-1230z-20261216",
}
K["225th"] = K["225th-real"]

def g(kit, pat):
    return sorted(glob.glob(os.path.join(EV, K[kit], pat)))

GATE = {   # row -> list of (kit, glob)
    735:  [("170th", "output/gate/r735.100000000.pp*.out")],
    750:  [("170th", "output/gate/r750.100000000.pp*.out")],
    818:  [("197th", "output/gate/r818.100000000.pp*.out")],
    847:  [("197th", "output/gate/r847.100000000.pp*.out")],
    985:  [("170th", "output/gate/r985.100000000.pp*.out"),
           ("235th", "output/r985.100000000.pp*.out")],
    1009: [("235th", "output/r1009.100000000.pp*.out")],
    1019: [("240th", "output/r1019.100000000.pp*.out")],
    1079: [("177th", "output/gate/r1079.100000000.pp*.out")],
    1112: [("177th", "output/gate/r1112.100000000.pp*.out")],
    1119: [("177th", "output/gate/r1119.100000000.pp*.out")],
    1254: [("194th", "output/gate/r1254.100000000.pp*.out")],
    1572: [("242nd", "output/r1572.100000000.pp*.out")],
    1690: [("211th", "output/gate/r1690.100000000.pp*.out")],
    1764: [("225th", "output/gate/r1764.100000000.pp*.out")],
    1816: [("221st-11641", "output/gate/r1816.100000000.pp*.out")],
    2023: [("221st-22637", "output/gate/r2023.100000000.pp*.out")],
    2281: [("0900z", "output/r2281.60000000.pp*.out")],
    2288: [("1002z", "r2288/esc/r2288.60000000.pp*.out")],
    2301: [("2155z", "r2301/esc/r2301.60000000.pp*.out")],
    2302: [("2155z", "r2302/esc/r2302.60000000.pp*.out")],
    2319: [("1215z", "r2319/esc/r2319.60000000.pp*.out")],
    2321: [("1215z", "r2321/esc/r2321.60000000.pp*.out")],
    2324: [("1215z", "r2324/esc/r2324.60000000.pp*.out")],
    2325: [("1215z", "r2325/esc/r2325.60000000.pp*.out")],
    3310: [("1250z", "output/r3310.40000000.pp*.out")],
    3326: [("1250z", "output/r3326.40000000.pp*.out")],
}
THIRD = {  # row -> list of (kit, glob covering A and B at any cap)
    735:  [("170th", "output/third/r735.thirdx.100000000.[AB]")],
    750:  [("170th", "output/third/r750.thirdx.100000000.[AB]")],
    818:  [("197th", "output/third/r818.third.[AB].100000000")],
    847:  [("197th", "output/third/r847.third.[AB].100000000")],
    985:  [("170th", "output/third/r985.thirdx.100000000.[AB]"),
           ("235th", "output/r985.third.[AB].100000000")],
    1009: [("235th", "output/r1009.third.[AB].100000000")],
    1019: [("240th", "output/r1019.third.[AB].100000000")],
    1079: [("177th", "output/third/r1079.thirdx.100000000.[AB]")],
    1112: [("177th", "output/third/r1112.thirdx.100000000.[AB]")],
    1119: [("177th", "output/third/r1119.thirdx.100000000.[AB]")],
    1254: [("194th", "output/third/r1254.third.[AB].100000000")],
    1572: [("242nd", "output/r1572.third.[AB].100000000")],
    1690: [("211th", "output/third/r1690.third.[AB].100000000")],
    1764: [("225th", "output/third/r1764.third.[AB].100000000")],
    1816: [("221st-11641", "output/third/r1816.third.[AB].100000000")],
    2023: [("221st-22637", "output/third/r2023.third.[AB].100000000")],
    2281: [("0900z", "output/r2281.third.[AB].60000000")],
    2288: [("1002z", "r2288/esc/r2288.third.[AB].60000000")],
    2301: [("2155z", "r2301/esc/r2301.third.[AB].*")],
    2302: [("2155z", "r2302/esc/r2302.third.[AB].*")],
    2319: [("1215z", "r2319/esc/r2319.third.[AB].60000000")],
    2321: [("1215z", "r2321/esc/r2321.third.[AB].60000000")],
    2324: [("1215z", "r2324/esc/r2324.third.[AB].60000000")],
    2325: [("1215z", "r2325/esc/r2325.third.[AB].60000000")],
    3310: [("1155z", "output/r3310.third.[AB].*"), ("1230z", "output/remeasure/r3310.third.[AB].*")],
    3326: [("1155z", "output/r3326.third.[AB].*"), ("1230z", "output/remeasure/r3326.third.[AB].*")],
    2280: [("0840z", "output/third.[AB].60000000")],
    2289: [("1002z", "r2289/esc/r2289.third.[AB].60000000")],
    2292: [("2155z", "r2292/esc/r2292.third.[AB].60000000")],
    2331: [("1215z", "r2331/esc/r2331.third.[AB].60000000")],
    3294: [("1155z", "output/r3294.third.[AB].*"), ("1230z", "output/remeasure/r3294.third.[AB].*")],
    3333: [("1155z", "output/r3333.third.[AB].*"), ("1230z", "output/remeasure/r3333.third.[AB].*")],
}

def parse_replay(path):
    for line in open(path):
        if line.startswith("replay,"):
            p = line.strip().split(",")
            return dict(legal=int(p[3]), is_or=int(p[4]), budget=int(p[5]),
                        result=int(p[6]), nodes=int(p[7]), lo=p[9], hi=p[10])
    return None

def parse_third(path):
    for line in open(path):
        if line.startswith("third,"):
            p = line.strip().split(",")
            return dict(fields=p, legalA=int(p[3]), legalB=int(p[4]), result=int(p[5]),
                        nodes=int(p[6]), lo=p[9], hi=p[10], status=p[11])
    return None

def cap_of_third(path):
    # cap from filename: trailing .<cap>, or .<cap>.A / .<cap>.B (thirdx layout)
    base = os.path.basename(path)
    parts = base.split(".")
    for seg in reversed(parts):
        try:
            return int(seg)
        except ValueError:
            continue
    return None

report = []
csv_rows = []
summary = {"rows": {}, "errors": []}

def emit(s=""):
    report.append(s)

for row in sorted(set(indet_rows + BONUS)):
    led = ledger[row]
    key = f"{led['lo']}:{led['hi']}"
    legal = int(led["legal"])
    emit(f"== r{row}  key={key} legal={legal} class={led['serving_class']} "
         f"ledger={led['verdict_label']}(cap {led['decisive_cap'] or '-'})")
    problems = []

    # ---- gate evidence
    gate_ev = {}   # (kit,cap) -> list of parsed passes
    for kit, pat in GATE.get(row, []):
        files = g(kit, pat)
        bycap = {}
        for fp in files:
            pr = parse_replay(fp)
            if pr is None:
                problems.append(f"unparseable replay {fp}")
                continue
            bycap.setdefault(pr["budget"], []).append((fp, pr))
        for cap, passes in bycap.items():
            gate_ev[(kit, cap)] = passes
    gate_decision = None   # (cap, verdict, nodes, sig)
    gate_sigs = {}         # cap -> set of (verdict, nodes) across kits
    for (kit, cap), passes in sorted(gate_ev.items(), key=lambda x: (x[0][1], x[0][0])):
        sigs = set((p["legal"], p["is_or"], p["budget"], p["result"], p["nodes"]) for _, p in passes)
        keys = set((p["lo"], p["hi"]) for _, p in passes)
        node_exact = len(sigs) == 1
        key_ok = keys == {(led["lo"], led["hi"])}
        verdict = passes[0][1]["result"]
        nodes = passes[0][1]["nodes"]
        emit(f"  gate[{kit}] cap={cap} passes={len(passes)} node_exact={node_exact} "
             f"result={verdict} nodes={nodes} key_ok={key_ok}")
        if not key_ok:
            problems.append(f"gate key mismatch {keys}")
        gate_sigs.setdefault(cap, set()).add((verdict, nodes))
        if len(passes) >= 4 and node_exact and verdict in (1, 2) and key_ok:
            if gate_decision is None or cap < gate_decision[0]:
                gate_decision = (cap, verdict, nodes, passes[0][1])
    for cap, s in gate_sigs.items():
        if len(s) > 1:
            problems.append(f"gate cross-kit node mismatch at cap {cap}: {sorted(s)}")

    # ---- third evidence
    third_ev = {}   # (kit,cap) -> (A_parsed, B_parsed, A_path, B_path)
    for kit, pat in THIRD.get(row, []):
        files = g(kit, pat)
        bycap = {}
        for fp in files:
            pt = parse_third(fp)
            if pt is None:
                problems.append(f"unparseable third {fp}")
                continue
            side = "A" if ".A" in os.path.basename(fp) or ".thirdx" in os.path.basename(fp) else None
            bycap.setdefault(cap_of_third(fp), {})[fp] = pt
        for cap, d in bycap.items():
            if len(d) == 2:
                (fa, pa), (fb, pb) = sorted(d.items())
                third_ev[(kit, cap)] = (pa, pb, fa, fb)
            else:
                emit(f"  third[{kit}] cap={cap}: incomplete pair ({len(d)} files)")
    third_decision = None
    third_sigs = {}
    for (kit, cap), (pa, pb, fa, fb) in sorted(third_ev.items(), key=lambda x: (x[0][1], x[0][0])):
        fa_ = pa["fields"]; fb_ = pb["fields"]
        pair_ident = (fa_[:8] == fb_[:8]) and (fa_[9:] == fb_[9:])
        key_ok = (pa["lo"], pa["hi"]) == (led["lo"], led["hi"])
        legal_ok = pa["legalA"] == legal and pa["legalB"] == legal
        emit(f"  third[{kit}] cap={cap} pair_identical={pair_ident} result={pa['result']} "
             f"nodes={pa['nodes']} key_ok={key_ok} legal_ok={legal_ok} status={pa['status']}")
        if not key_ok:
            problems.append("third key mismatch")
        if not legal_ok:
            problems.append(f"third legal mismatch {pa['legalA']}/{pa['legalB']} vs ledger {legal}")
        third_sigs.setdefault(cap, set()).add((pa["result"], pa["nodes"]))
        if pair_ident and pa["result"] in (1, 2) and key_ok and legal_ok:
            if third_decision is None or cap < third_decision[0]:
                third_decision = (cap, pa["result"], pa["nodes"])
    for cap, s in third_sigs.items():
        if len(s) > 1:
            problems.append(f"third cross-kit node mismatch at cap {cap}: {sorted(s)}")

    # ---- done-file corroboration
    for kit in set(k for k, _ in GATE.get(row, []) + THIRD.get(row, [])):
        for pat in [f"output/**/r{row}.done", f"output/r{row}.done", f"r{row}/esc/r{row}.esc.done",
                    f"r{row}/esc/r{row}.third.done", f"output/r{row}.third.done",
                    f"r{row}/lane/r{row}.done", f"r{row}/lane/r{row}.third.done",
                    f"output/r{row}.esc.done", f"evidence/lane-raws/r{row}.done",
                    f"evidence/lane-raws/r{row}.third.done", f"output/r{row}.third.esc.done"]:
            for fp in g(kit, pat):
                txt = open(fp).read().strip()
                emit(f"  done[{kit}] {os.path.basename(fp)}: {txt[:80]}")

    # ---- verdict assembly
    if row in BONUS:
        # gate side: join from the published ledger (already-consumed decisive source)
        if led["verdict_label"] not in ("WIN", "LOSS"):
            problems.append(f"bonus row r{row} not gate-decisive in ledger ({led['verdict_label']})")
        gcap = int(led["decisive_cap"]); gverdict = int(led["verdict"]); gnodes = int(led["decisive_nodes"])
        emit(f"  gate join from ledger: cap={gcap} verdict={gverdict} nodes={gnodes} (no new gate measurement)")
    else:
        if gate_decision is None:
            problems.append("no decisive 4-pass gate evidence")
        else:
            gcap, gverdict, gnodes, _ = gate_decision
        if led["verdict_label"] != "INDET":
            problems.append(f"r{row} not INDET in ledger ({led['verdict_label']})")
    if third_decision is None:
        problems.append("no decisive pair-identical third evidence")
    else:
        tcap, tverdict, tnodes = third_decision
        if gverdict != tverdict:
            problems.append(f"two-impl disagreement gate={gverdict} third={tverdict}")

    if problems:
        emit("  PROBLEMS:")
        for p in problems:
            emit(f"    - {p}")
        summary["errors"].append({"row": row, "problems": problems})
        csv_rows.append(None)
    else:
        emit(f"  ASSEMBLED: gate {gverdict}@{gcap} nodes={gnodes} | third {tverdict}@{tcap} "
             f"nodes={tnodes} | two_impl=YES")
        csv_rows.append((row, key, legal, gcap, gverdict, gnodes, tverdict, tnodes, tcap, "pair-identical"))
        summary["rows"][row] = dict(key=key, legal=legal, gate_cap=gcap, gate_verdict=gverdict,
                                   gate_nodes=gnodes, third_cap=tcap, third_verdict=tverdict,
                                   third_nodes=tnodes, bonus=row in BONUS)
    emit()

# ---------------------------------------------------------------- outputs
with open(os.path.join(OUT, "audit-report.txt"), "w") as f:
    f.write("\n".join(report) + "\n")

ok_rows = [r for r in csv_rows if r]
with open(os.path.join(OUT, "results-gate-indef26.csv"), "w") as f:
    f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
    for r in sorted(ok_rows):
        f.write(",".join(str(x) for x in r) + "\n")

summary["n_indet_target"] = len(indet_rows)
summary["n_bonus"] = len(BONUS)
summary["n_assembled"] = len(ok_rows)
summary["n_error_rows"] = len(summary["errors"])
with open(os.path.join(OUT, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1)

print(f"indet_rows={len(indet_rows)} bonus={len(BONUS)} assembled={len(ok_rows)} errors={len(summary['errors'])}")
if summary["errors"]:
    for e in summary["errors"][:5]:
        print("ERR", e["row"], e["problems"][:3])
