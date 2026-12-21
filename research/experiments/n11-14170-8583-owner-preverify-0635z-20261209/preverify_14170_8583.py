#!/usr/bin/env python3
"""Owner in-flight preverify of the 14170 and 8583 lanes
(session owner per reclaim claim e4795f65, relaunch 06:02-06:03Z).

From-scratch re-derivation of EVERY closed row on both lane mounts
from primary raws (gate pass files, .done markers, third A/B files,
.third.done markers, pinned worklist). No lane script logic reused.
Read-only: writes nothing to the lane mounts. Run twice; outputs
must be byte-identical.

Row protocol (from the lane driver's on-disk artifacts):
- gate: 4 fresh-cold passes @15M node-exact on replay fields
  (id,stones,legal,is_or,budget,result,nodes - wall_s excluded);
  4/4 INDET -> 30M escalation (4 more passes).
- .done: "{result} {nodes} {cap}"; INDET rows record "0 {nodes} {cap} indef".
- third: A/B pair at the resolving cap, node-identical on fields
  0-7 + 9+ (wall_s = field 8 excluded); .third.done "{result} {nodes}
  {cap} pair-identical" or "0 30000001 30000000 indef".
- two-impl closure: gate decisive + third pair-identical, same result.
- "gate-decided, third-INDET" rows (r5919/r5931 on 14170) are a
  legitimate pending pattern, resolved externally by third-60M
  batteries (237th/239th kits); the lane raws keep the 30M INDET state.
"""
import hashlib, os, sys

PINS = {"host_bin": "36542394eb3f7ab0", "third_impl.js": "08ea958ff59c3234",
        "probe-worklist.csv": "202992f5434aeeaa", "k18.input.csv": "40a6aa78aa4eb769"}
K18_GATE = ["88", "0", "15000000", "2", "2794769"]

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond: ok += 1
    else: bad += 1

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def lines_of(p):
    return open(p).read().splitlines()

def replay_fields(p):
    """(legal,is_or,budget,result,nodes,key_lo,key_hi) of the single replay row."""
    for l in lines_of(p):
        if l.startswith("replay,"):
            f = l.strip().split(",")
            return f[3], f[4], f[5], f[6], f[7], f[9], f[10]
    return None

def third_fields(p):
    """Concatenated fields 0-7 + 9+ (wall_s field 8 excluded)."""
    f = lines_of(p)[0].split(",")
    return f[0:8] + f[9:]

def verify_lane(lane_dir, label):
    lane_ok = lane_bad = 0
    out = lane_dir + "/output"
    wl_path = lane_dir + "/input/probe-worklist.csv"
    check(f"{label}-V0-pins",
          sha(lane_dir + "/bin/host_bin").startswith(PINS["host_bin"])
          and sha(lane_dir + "/third/third_impl.js").startswith(PINS["third_impl.js"])
          and sha(wl_path).startswith(PINS["probe-worklist.csv"])
          and sha(lane_dir + "/input/k18.input.csv").startswith(PINS["k18.input.csv"]),
          "4/4 fleet pins")
    k1, k2 = replay_fields(out + "/k18cal.pp1.out"), replay_fields(out + "/k18cal.pp2.out")
    check(f"{label}-V3-k18cal", k1[:5] == tuple(K18_GATE) and k2[:5] == tuple(K18_GATE)
          and k1[5] == k2[5] == "1152921504606848033",
          "gate 2-pass node-exact @2,794,769")
    kt = lines_of(out + "/k18cal.third.txt")[0].split(",")
    check(f"{label}-V3b-k18cal-third", kt[5] == "2" and kt[6] == "3206199" and kt[7] == "1825665",
          "third LOSS(2) @3,206,199")
    wl = {}
    for line in open(wl_path):
        f = line.strip().split(",")
        if f and f[0].isdigit():
            wl[int(f[0])] = f
    queue = [int(r) for r in lines_of(lane_dir + "/queue.txt") if r.strip()]
    check(f"{label}-V1-queue-vs-worklist", all(r in wl for r in queue),
          f"{len(queue)} rows all present in pinned worklist")
    keys = [":".join(wl[r][2:4]) for r in queue]
    check(f"{label}-V2-dup-intra", len(keys) == len(set(keys)),
          f"{len(set(keys))} distinct keys / {len(keys)} rows")
    wins = losses = indets = gate_dec_third_indet = 0
    closed = []
    for row in queue:
        dpath = f"{out}/r{row}.done"
        if not os.path.exists(dpath):
            continue
        closed.append(row)
        w = wl[row]
        key_lo, key_hi, legal, sclass = w[2], w[3], w[4], w[5]
        d = open(dpath).read().split()
        res, nodes, cap = d[0], d[1], d[2]
        indef = len(d) > 3 and d[3] == "indef"
        row_ok = True
        detail = ""
        if indef:
            for i in (1, 2, 3, 4):
                rf = replay_fields(f"{out}/r{row}.{cap}.pp{i}.out")
                if rf is None or rf[3] != "0" or rf[4] != cap:
                    row_ok = False
            if res != "0":
                row_ok = False
        else:
            for i in (1, 2, 3, 4):
                rf = replay_fields(f"{out}/r{row}.{cap}.pp{i}.out")
                if rf is None or rf[0] != legal or rf[3] != res or rf[4] != nodes \
                        or rf[5] != key_lo or rf[6] != key_hi:
                    row_ok = False
            if cap == "30000000":
                for i in (1, 2, 3, 4):
                    rf = replay_fields(f"{out}/r{row}.15000000.pp{i}.out")
                    if rf is None or rf[3] != "0" or rf[4] != "15000000":
                        row_ok = False
        tdpath = f"{out}/r{row}.third.done"
        if not os.path.exists(tdpath):
            check(f"{label}-r{row}", False, "third.done missing while done exists")
            continue
        td = open(tdpath).read().split()
        tres, tnodes, tcap = td[0], td[1], td[2]
        pair = len(td) > 3 and td[3] == "pair-identical"
        tindef = len(td) > 3 and td[3] == "indef"
        if pair:
            ta = third_fields(f"{out}/r{row}.third.A.{tcap}")
            tb = third_fields(f"{out}/r{row}.third.B.{tcap}")
            if ta != tb or ta[0] != "third" or ta[3] != legal or ta[5] != tres \
                    or ta[6] != tnodes or ta[8] != key_lo or ta[9] != key_hi \
                    or ta[10] != "clean":
                row_ok = False
            if tres != res:
                row_ok = False
            if cap == "30000000":
                ta15 = lines_of(f"{out}/r{row}.third.A.15000000")[0].split(",")
                if ta15[5] != "0" or ta15[6] != "15000001":
                    row_ok = False
            if tres == "1":
                wins += 1
            elif tres == "2":
                losses += 1
            detail = f"gate {res} @{nodes} cap={cap} third {tres} @{tnodes} cap={tcap} two-impl"
        elif tindef:
            ta = lines_of(f"{out}/r{row}.third.A.{tcap}")[0].split(",")
            if tres != "0" or ta[5] != "0" or ta[6] != "30000001" or tcap != "30000000":
                row_ok = False
            if indef:
                indets += 1
                detail = f"full-INDET row (gate 0 @{nodes} cap={cap} / third 0 @30000001 cap=30M) - escalation candidate"
            else:
                gate_dec_third_indet += 1
                detail = f"gate-decided {res} @{nodes} cap={cap} + third-INDET @30M (pending pattern; r5919/r5931 externally resolved by third-60M batteries)"
        else:
            row_ok = False
        check(f"{label}-r{row}", row_ok, detail)
        if row_ok:
            lane_ok += 1
        else:
            lane_bad += 1
    inflight = [r for r in queue if r not in closed]
    pending = []
    for r in inflight:
        has_gate = os.path.exists(f"{out}/r{r}.done")
        has_third = os.path.exists(f"{out}/r{r}.third.done")
        started = any(os.path.exists(f"{out}/r{r}.{c}.pp{i}.out")
                      for c in ("15000000", "30000000") for i in (1, 2, 3, 4)) \
                  or os.path.exists(f"{out}/r{r}.third.A.15000000") \
                  or os.path.exists(f"{out}/r{r}.third.A.30000000")
        if has_gate or has_third or started:
            pending.append(f"r{r}(gate={'done' if has_gate else 'in-flight'},"
                           f"third={'done' if has_third else ('in-flight' if started else 'not-started')})")
    print(f"{label}: closed rows total={len(closed)} PASS={lane_ok} FAIL={lane_bad} "
          f"verdicts W={wins} L={losses} full-INDET={indets} gate-decided-third-INDET={gate_dec_third_indet} "
          f"in-flight={';'.join(pending) if pending else 'none'}")
    return lane_bad

b1 = verify_lane("/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane", "14170")
b2 = verify_lane("/home/user/knowledge/kyouen-research/_n11-179th-class8583-lane", "8583")
print(f"SUMMARY ok={ok} bad={bad} lanes_bad={b1 + b2}")
sys.exit(1 if (bad or b1 + b2) else 0)
