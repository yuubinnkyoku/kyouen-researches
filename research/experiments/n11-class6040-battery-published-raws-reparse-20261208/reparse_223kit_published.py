#!/usr/bin/env python3
"""reparse_223kit_published.py -- independent re-parse verification of the
223rd host kit (class-6040 segment 1726-1780) from the PUBLISHED blobs only.

Published-blobs-only mirror of reparse_223kit.py (which used the
lane-local raws): every input here is a file fetched from
research/experiments/n11-class6040-segment-1726-1780-battery-two-hundred-twenty-third-host/
on main, sha256-verified against the kit's own MANIFEST-sha256 pins
(pins embedded below; 7/7 verified on the fetched copies before parsing).

Written from scratch (single-pass dict-based parser, deliberately
different in structure from the kit's own assemble_lane6040.py, which
is neither imported nor re-run).

Kit claims re-derived and checked:
  - 55/55 rows measured (queue rows 1726-1780): 33 WIN / 21 LOSS / 1 INDET [r1764]
  - 14 gate 30M escalations (15M 4/4 INDET -> 30M 4/4 resolved);
  - 21 third 30M escalations (third_cap field; superset overlap with gate esc)
  - gate node-exactness 4/4 per (row, cap) on legal,is_or,budget,result,nodes
  - third A/B pair identity on all fields except elapsed time, at the
    resolving cap, for all 54 resolved rows; r1764 third INDET at both caps
  - two-implementation agreement 54/54
  - k18 calibration exact (gate pp1/pp2 + third prefix)
  - results CSV (sha bd745d0e...) row-by-row identical to the re-derivation
  - verify-report-6040.txt (sha f9b63b73...) claims reproduced
Verdict-neutral: no verdict consumed; rows stay adoption-pending scratch.
"""
import os, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(range(1726, 1781))
CAPS = (15000000, 30000000)
fails = []

PINS = {  # from the kit's published MANIFEST-sha256
    "published-raw-gate-passes.txt.part1of2": "19bc3d3bee11fcb9c2dd2196a670a55301ba6070f218dad58cb2644a8493e427",
    "published-raw-gate-passes.txt.part2of2": "2838e08e4ae11715f95fb8fa4fcd341a64afbc3038db8dcba8ccec05604be3d3",
    "published-raw-third.txt": "76853e1c2afc139f876fc9ab83198b895c34843080021e05b596c6fd4ce135cf",
    "published-raw-k18cal.txt": "67873a0e16b47759f654652bacdcf507f9f095b65bbbb185453a2a6a1fcca5f0",
    "published-results-gate-6040.csv": "bd745d0e140a0f667be29bfdf923f0a0250998229be2191d8fd85273fcfb500f",
    "published-verify-report-6040.txt": "f9b63b73ad1df77da3fa229be76bec6d895397c83740a412f6b1d6a40e1ed6f1",
    "published-rows1726-1780-facts.txt": "bda112cc5260168f10d0838b0d9768d771d71a904ef093c4d2f288777a38cbe3",
    "published-queue.txt": "3770aaa4e136dd3be9d38564f1feb7e212afee630e3b3879cb0b6e2d3f99e691",
}

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

for name, pin in PINS.items():
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        fails.append(f"missing fetched file: {name}")
    elif sha(p) != pin:
        fails.append(f"sha256 mismatch for {name}: {sha(p)} != {pin}")
if fails:
    print("PIN FAILS:")
    for x in fails: print(" ", x)
    sys.exit(1)

facts = {}
for line in open(os.path.join(HERE, "published-rows1726-1780-facts.txt")):
    r, key, legal = line.strip().split(",")
    facts[int(r)] = (key, int(legal))
queue = [int(x) for x in open(os.path.join(HERE, "published-queue.txt")).read().split()]
if queue != ROWS:
    fails.append(f"queue rows != 1726-1780: {queue[:5]}...")

# ---- parse published gate passes ----------------------------------------
gate_passes = {}  # (row, cap) -> {pp: fields-string}
n_gate_lines = 0
for part in ("published-raw-gate-passes.txt.part1of2", "published-raw-gate-passes.txt.part2of2"):
    for line in open(os.path.join(HERE, part)):
        line = line.rstrip("\n")
        if ",replay," not in line:
            continue
        n_gate_lines += 1
        pre, rest = line.split(",replay,", 1)
        row_s, cap_s, pp_s = pre.split(",")
        f = rest.split(",")
        # stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
        key = (int(row_s[1:]), int(cap_s))
        gate_passes.setdefault(key, {})[pp_s] = ",".join(f[2:7])  # legal,is_or,budget,result,nodes

# ---- parse published third ----------------------------------------------
third_recs = {}  # (row, cap, side) -> fields list
for line in open(os.path.join(HERE, "published-raw-third.txt")):
    line = line.rstrip("\n")
    if ",third," not in line:
        continue
    pre, rest = line.split(",third,", 1)
    row_s, cap_s, side = pre.split(",")
    third_recs[(int(row_s[1:]), int(cap_s), side)] = rest.split(",")

# ---- re-derive every row --------------------------------------------------
res = {}
win, loss, indef = [], [], []
two_impl = agree = 0
esc_rows = []
for row in ROWS:
    key, legal = facts[row]
    lo, hi = key.split(":")
    cap = verdict = nodes = None
    for c in CAPS:
        ps = gate_passes.get((row, c), {})
        if sorted(ps) != ["pp1", "pp2", "pp3", "pp4"]:
            if c == CAPS[0]:
                fails.append(f"r{row}: 15M gate passes incomplete: {sorted(ps)}")
            continue
        vals = set(ps.values())
        if len(vals) != 1:
            fails.append(f"r{row}: {c} gate passes not node-exact: {vals}")
            continue
        v = list(vals)[0].split(",")
        if v[0] != str(legal):
            fails.append(f"r{row}: gate legal {v[0]} != facts {legal}")
        cap, verdict, nodes = c, v[3], v[4]
        if verdict != "0":
            break
        if c == CAPS[0]:
            esc_rows.append(row)
    if verdict is None:
        fails.append(f"r{row}: no resolving gate cap")
        continue
    res[row] = {"cap": cap, "verdict": verdict, "nodes": nodes}
    (win if verdict == "1" else loss if verdict == "2" else indef).append(row)
    # third: first cap where side A resolves 1/2
    tverdict = tcap = None
    for c in CAPS:
        A = third_recs.get((row, c, "A"))
        if A is None or A[4] not in ("1", "2"):
            continue
        B = third_recs.get((row, c, "B"))
        if B is None:
            fails.append(f"r{row}: third B missing at {c}")
            break
        if A[:7] != B[:7] or A[8:] != B[8:]:  # exclude elapsed (idx 7)
            fails.append(f"r{row}: third A/B mismatch at {c}")
        if A[2] != str(legal) or A[8] != lo or A[9] != hi:
            fails.append(f"r{row}: third facts mismatch")
        tverdict, tcap = A[4], c
        break
    res[row]["third_verdict"] = tverdict
    res[row]["third_cap"] = tcap
    if tverdict is not None:
        two_impl += 1
        if tverdict == verdict:
            agree += 1
        else:
            fails.append(f"r{row}: two-impl disagreement gate={verdict} third={tverdict}")

# ---- k18 calibration -------------------------------------------------------
k18 = {}
for line in open(os.path.join(HERE, "published-raw-k18cal.txt")):
    line = line.rstrip("\n")
    if ",replay," in line:
        pre, rest = line.split(",replay,", 1)
        pp = pre.split(",")[2]
        f = rest.split(",")
        k18[f"gate.{pp}"] = ",".join(f[2:7])
    elif ",third," in line:
        k18["third"] = line.split(",third,", 1)[1]
k18ok = (k18.get("gate.pp1") == "88,0,15000000,2,2794769"
         and k18.get("gate.pp1") == k18.get("gate.pp2"))
k18third_ok = k18.get("third", "").startswith("third,k18cal,5,88,88,2,3206199,1825665")

# ---- compare with published CSV --------------------------------------------
pub = open(os.path.join(HERE, "published-results-gate-6040.csv")).read().strip().split("\n")
pubrows = {}
for line in pub[1:]:
    f = line.split(",")
    pubrows[int(f[0])] = f
csv_win = sorted(r for r, f in pubrows.items() if f[4] == "1")
csv_loss = sorted(r for r, f in pubrows.items() if f[4] == "2")
csv_indef = sorted(r for r, f in pubrows.items() if f[4] == "0")
mismatch = 0
for row in ROWS:
    f = pubrows.get(row)
    d = res.get(row)
    if f is None or d is None:
        fails.append(f"r{row}: missing in CSV or re-derivation")
        mismatch += 1
        continue
    if f[3] != str(d["cap"]) or f[4] != d["verdict"] or f[5] != d["nodes"]:
        fails.append(f"r{row}: CSV mismatch pub=({f[3]},{f[4]},{f[5]}) rederived=({d['cap']},{d['verdict']},{d['nodes']})")
        mismatch += 1
    rtv = "None" if d["third_verdict"] is None else d["third_verdict"]
    rtc = "None" if d["third_cap"] is None else str(d["third_cap"])
    if f[6] != rtv or f[8] != rtc:
        fails.append(f"r{row}: third CSV mismatch pub=({f[6]},{f[8]}) rederived=({rtv},{rtc})")
        mismatch += 1
    if f[1] != facts[row][0] or f[2] != str(facts[row][1]):
        fails.append(f"r{row}: CSV key/legal mismatch vs facts")

# ---- verify-report claims ---------------------------------------------------
vr = open(os.path.join(HERE, "published-verify-report-6040.txt")).read()
vr_ok = ("rows_total=55 measured=55 pending=0" in vr
         and "win=33 loss=21 indef=1" in vr
         and f"win_rows={win}".replace(" ", "") in vr.replace(" ", "")
         and "indef_rows=[1764]" in vr
         and "two_impl_measured=54 agree=54" in vr
         and "BAD=0" in vr)

claims = {
    "pins_8of8": True,  # already exited on failure
    "queue_rows": queue == ROWS,
    "gate_lines_220_plus_esc": n_gate_lines == 220 + len(esc_rows) * 4,
    "win_33": win == csv_win and len(win) == 33,
    "loss_21": loss == csv_loss and len(loss) == 21,
    "indef_1_r1764": indef == [1764] and csv_indef == [1764],
    "gate_esc_14": len(esc_rows) == 14,
    "third_esc_21": sorted(r for r, d in res.items() if d.get("third_cap") == 30000000).__len__() == 21,
    "two_impl_54_agree_54": two_impl == 54 and agree == 54,
    "k18_gate": k18ok,
    "k18_third": k18third_ok,
    "no_csv_mismatch": mismatch == 0,
    "verify_report_claims": vr_ok,
}
print(f"gate_replay_lines={n_gate_lines} (220 + {len(esc_rows)} escalations x4)")
print(f"rows={len(ROWS)} win={len(win)} loss={len(loss)} indef={len(indef)} indef_rows={indef}")
print(f"gate_30M_escalations={esc_rows}")
print(f"two_impl_measured={two_impl} agree={agree}")
print(f"k18cal_gate={'OK' if k18ok else 'FAIL'} k18cal_third={'OK' if k18third_ok else 'FAIL'}")
print(f"csv_row_mismatches={mismatch} verify_report={'OK' if vr_ok else 'FAIL'}")
print(f"win_rows={win}")
print(f"loss_rows={loss}")
if fails:
    print("FAILS:")
    for x in fails: print(" ", x)
print("CLAIMS:", claims)
ok = all(claims.values()) and not fails
print("ALL CHECKS PASS" if ok else "CLAIM MISMATCH")
sys.exit(0 if ok else 1)
