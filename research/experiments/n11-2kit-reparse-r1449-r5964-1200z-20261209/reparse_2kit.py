#!/usr/bin/env python3
"""Independent second-session re-parse of the r1449 + r5964 third-60M battery
CLOSED kits (commits 8b37b7f7 / 5228ca2f, published 2026-12-09T11:40-41Z).

This verifier is an INDEPENDENT implementation: the kits' own verifiers
(verify-r1449-60m.py, verify-r5964-60m.py) are NOT imported or executed.
All verdicts are re-derived from primary raws (knowledge-mount battery
dirs + lane dirs + pinned worklist).

11x11 empty board remains UNKNOWN. Verdicts are NOT consumed; WIN/LOSS
adjudication is chain-owner only.
"""
import hashlib
import os
import sys

FETCH = "/home/user/work/reparse2kit/kitfetch"
K1449 = os.path.join(FETCH, "r1449kit")
K5964 = os.path.join(FETCH, "r5964kit")
B1449 = "/home/user/knowledge/kyouen-research/_n11-r1449-third60m-battery-20261209"
B5964 = "/home/user/knowledge/kyouen-research/_n11-r5964-third60m-battery-20261209"
L5160 = "/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane"
L14170 = "/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane"
WL = os.path.join(L14170, "input", "probe-worklist.csv")
CAP = 60000000

ok = 0
bad = 0
lines = []


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        lines.append("OK   %s %s" % (name, detail))
    else:
        bad += 1
        lines.append("BAD  %s %s" % (name, detail))


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def sha256(p):
    return hashlib.sha256(rd(p)).hexdigest()


def text(p):
    return rd(p).decode()


def third_fields(path):
    for ln in text(path).splitlines():
        if ln.startswith("third,"):
            return ln.split(",")
    return None


def manifest_pins(kitdir):
    man = {}
    for ln in text(os.path.join(kitdir, "MANIFEST-sha256")).splitlines():
        if ln.strip() and not ln.startswith("#"):
            h, fn = ln.split(None, 1)
            man[fn.strip()] = h
    return man


def verify_kit(tag, kitdir, batdir, row, lane, lane_dir, exp_result, exp_nodes,
               exp_visited, exp_tto, exp_walls, gate_done, key, legal,
               wl_expect, key_count_exp, starts_exp, all_complete_exp):
    # Q1: MANIFEST pins
    man = manifest_pins(kitdir)
    check("Q1.%s.manifest-count" % tag, len(man) == 10, "entries=%d" % len(man))
    for fn, h in sorted(man.items()):
        got = sha256(os.path.join(kitdir, fn))
        check("Q1.%s.sha256:%s" % (tag, fn), got == h, "" if got == h else "got=%s" % got)
    # Q2: kit copies vs mount originals
    pairs = [
        ("input/%s.input.csv" % row, os.path.join(batdir, "input", "%s.input.csv" % row)),
        ("output/%s.third.A.%d" % (row, CAP), os.path.join(batdir, "output", "%s.third.A.%d" % (row, CAP))),
        ("output/%s.third.A.%d.err" % (row, CAP), os.path.join(batdir, "output", "%s.third.A.%d.err" % (row, CAP))),
        ("output/%s.third.B.%d" % (row, CAP), os.path.join(batdir, "output", "%s.third.B.%d" % (row, CAP))),
        ("output/%s.third.B.%d.err" % (row, CAP), os.path.join(batdir, "output", "%s.third.B.%d.err" % (row, CAP))),
        ("output/third60m.log", os.path.join(batdir, "output", "third60m.log")),
        ("scripts/third60m_%s.sh" % row, os.path.join(batdir, "scripts", "third60m_%s.sh" % row)),
        ("scripts/third_impl.js", os.path.join(batdir, "third", "third_impl.js")),
    ]
    for fn, mp in pairs:
        check("Q2.%s.mount:%s" % (tag, fn), rd(os.path.join(kitdir, fn)) == rd(mp))
    # Q3: verdict re-derivation
    ta = third_fields(os.path.join(kitdir, "output", "%s.third.A.%d" % (row, CAP)))
    tb = third_fields(os.path.join(kitdir, "output", "%s.third.B.%d" % (row, CAP)))
    check("Q3.%s.A-parse" % tag, ta is not None and len(ta) >= 13)
    check("Q3.%s.B-parse" % tag, tb is not None and len(tb) >= 13)
    if ta and tb:
        check("Q3.%s.pair-node-identical" % tag,
              ",".join(ta[0:8] + ta[9:]) == ",".join(tb[0:8] + tb[9:]))
        check("Q3.%s.verdict" % tag,
              ta[5] == str(exp_result) and ta[6] == str(exp_nodes) and ta[7] == str(exp_visited),
              "result=%s nodes=%s visited=%s" % (ta[5], ta[6], ta[7]))
        check("Q3.%s.decisive" % tag, 0 < int(ta[6]) < CAP, "nodes=%s < cap=%d" % (ta[6], CAP))
        check("Q3.%s.status" % tag, ta[11] == "clean" and "quads=95670" in ",".join(ta[12:])
              and "ttOverwrites=%s" % exp_tto in ",".join(ta[12:]) and "memoPower=22" in ",".join(ta[12:]))
        check("Q3.%s.key-legal" % tag, ta[9] == key.split(":")[0] and ta[10] == key.split(":")[1]
              and ta[3] == str(legal) and ta[4] == str(legal))
        wa, wb = float(ta[8]), float(tb[8])
        check("Q3.%s.walls" % tag, abs(wa - exp_walls[0]) < 0.01 and abs(wb - exp_walls[1]) < 0.01,
              "walls=%.2f/%.2f" % (wa, wb))
    for s in ("A", "B"):
        err = text(os.path.join(kitdir, "output", "%s.third.%s.%d.err" % (row, s, CAP)))
        benign = all(("UNDICI" in ln or "trace-warnings" in ln or ln.strip() == "")
                     for ln in err.splitlines())
        check("Q3.%s.err-%s-benign" % (tag, s), benign, repr(err[:60]))
    # Q4: two-impl agreement with gate (lane raws)
    gd = text(os.path.join(lane_dir, "output", "%s.done" % row)).strip()
    check("Q4.%s.gate-done" % tag, gd == gate_done, repr(gd))
    if ta:
        gres = int(gd.split()[0])
        gnodes = int(gd.split()[1])
        check("Q4.%s.two-impl-agreement" % tag, int(ta[5]) == gres == exp_result,
              "gate=%d third=%d" % (gres, int(ta[5])))
        ratio = int(ta[6]) / gnodes
        check("Q4.%s.ratio-band" % tag, 1.15 <= ratio <= 1.25, "third/gate=%.4f" % ratio)
    # Q5: worklist facts
    wl_row = None
    key_count = 0
    with open(WL) as f:
        for ln in f:
            p = ln.strip().split(",")
            if len(p) >= 6 and p[0].isdigit():
                if p[0] == str(int(row[1:])):
                    wl_row = p
                if p[2] + ":" + p[3] == key:
                    key_count += 1
    check("Q5.%s.worklist-row" % tag, wl_row == wl_expect,
          ",".join(wl_row) if wl_row else "MISSING")
    check("Q5.%s.key-count" % tag, key_count == key_count_exp, "occurrences=%d" % key_count)
    # Q6: engine pins + script sanity
    check("Q6.%s.third_impl-pin" % tag,
          sha256(os.path.join(kitdir, "scripts", "third_impl.js")).startswith("08ea958ff59c3234"))
    sh = text(os.path.join(kitdir, "scripts", "third60m_%s.sh" % row))
    exec_lines = [ln for ln in sh.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    check("Q6.%s.script-no-nice" % tag,
          all("nice" not in ln for ln in exec_lines),
          "nice only allowed in comments")
    check("Q6.%s.script-cap" % tag, "CAP=60000000" in sh)
    # Q7: log history
    blog = text(os.path.join(kitdir, "output", "third60m.log"))
    starts = [ln for ln in blog.splitlines() if "START" in ln and "THIRD60M" in ln]
    check("Q7.%s.log-starts" % tag, len(starts) == len(starts_exp),
          "starts=%d expected=%d" % (len(starts), len(starts_exp)))
    for s_exp in starts_exp:
        check("Q7.%s.log-start:%s" % (tag, s_exp), s_exp in blog, "")
    check("Q7.%s.log-pair" % tag,
          "r%s third pair node-identical (fields 1-8,10-): %d,%d" % (row[1:], exp_result, exp_nodes) in blog)
    check("Q7.%s.log-all-complete" % tag, all_complete_exp in blog, "")
    # Q8: kit verify outputs byte-identical to each other (not executed here)
    check("Q8.%s.kit-verify-outputs-identical" % tag,
          rd(os.path.join(kitdir, "output", "verify-output.txt"))
          == rd(os.path.join(kitdir, "output", "verify-output-run2.txt")))


# r1449 kit (8b37b7f7): class 5160, WIN(1) closure
verify_kit(
    "r1449", K1449, B1449, "r1449", "5160", L5160,
    exp_result=1, exp_nodes=31830372, exp_visited=16259069, exp_tto=27636068,
    exp_walls=(409.84, 415.72),
    gate_done="1 26964405 30000000",
    key="1747396724139229184:65536", legal=102,
    wl_expect=["1449", "193767", "1747396724139229184", "65536", "102", "5160", "55", "36", "49", "3"],
    key_count_exp=1,
    starts_exp=["2026-12-09 11:25:02 THIRD60M_R1449_START"],
    all_complete_exp="11:38:54 THIRD60M_R1449_ALL_COMPLETE",
)

# r5964 kit (5228ca2f): class 14170, LOSS(2) closure, dupkey r5853
verify_kit(
    "r5964", K5964, B5964, "r5964", "14170", L14170,
    exp_result=2, exp_nodes=33381208, exp_visited=16627066, exp_tto=29186904,
    exp_walls=(453.24, 432.90),
    gate_done="2 28217209 30000000",
    key="1152921504606847008:68719542274", legal=104,
    wl_expect=["5964", "483946", "1152921504606847008", "68719542274", "104", "14170", "58", "5", "100", "2"],
    key_count_exp=2,
    starts_exp=["2026-12-09 11:17:32 THIRD60M_R5964_START",
                "2026-12-09 11:25:04 THIRD60M_R5964_START"],
    all_complete_exp="11:39:53 THIRD60M_R5964_ALL_COMPLETE",
)

# extra: 5160 lane third context for r1449 (runlimit @30M in-lane)
t30 = third_fields(os.path.join(L5160, "output", "r1449.third.A.30000000"))
check("X.r1449-lane-third-30M-runlimit", t30 and t30[5] == "0" and t30[6] == "30000001"
      and "runlimit:cap" in ",".join(t30[11:]))
check("X.r1449-lane-third-done", text(os.path.join(L5160, "output", "r1449.third.done")).strip()
      == "0 30000001 30000000 indef")
# extra: 14170 lane third context for r5964
t30b = third_fields(os.path.join(L14170, "output", "r5964.third.A.30000000"))
check("X.r5964-lane-third-30M-runlimit", t30b and t30b[5] == "0" and t30b[6] == "30000001"
      and "runlimit:cap" in ",".join(t30b[11:]))
check("X.r5964-lane-third-done", text(os.path.join(L14170, "output", "r5964.third.done")).strip()
      == "0 30000001 30000000 indef")

print("reparse_2kit: second-session independent re-parse of r1449 + r5964 third-60M CLOSED kits")
print("REPARSE_OK=%d BAD=%d" % (ok, bad))
for ln in lines:
    print(ln)
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
