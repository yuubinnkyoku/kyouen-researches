#!/usr/bin/env python3
"""xcheck_5rows.py <kit-dir> <reference-dir> -- independent third-party
re-verification of the class-4137 residue 5-row 60M esc kit
(n11-4137-residue-5rows-60m-esc-1215z-20261214).

Written from scratch for the 1230z cross-lane xcheck session; does NOT
reuse verify_esc_5rows.py code. Extra coverage beyond the published
verifier: git-blob-sha1 identification of the 1002z esc_one.sh original,
mechanical derivation of the published variant from the original
(comment-stripped, BIN-mapped, path-canonicalized byte-identity), facts
cross-check against the 1105z lane-completion kit's facts file, stones/
is_or/wall_s/replay_done/row-id checks on every raw, and bin= pin checks
on every esc.log START line.

Exit 0 iff BAD == 0. Deterministic.
"""
import hashlib
import sys

OK = 0
BAD = 0


def chk(cond, label):
    global OK, BAD
    if cond:
        OK += 1
        print("PASS " + label)
    else:
        BAD += 1
        print("BAD  " + label)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def git_blob_sha1(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def rb(p):
    with open(p, "rb") as f:
        return f.read()


def rt(p):
    return rb(p).decode()


def replay(p):
    """Return list of comma-fields of the single replay line, or None."""
    for ln in rt(p).splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    return None


def third(p):
    for ln in rt(p).splitlines():
        if ln.startswith("third,"):
            return ln.split(",")
    return None


def main():
    kit = sys.argv[1].rstrip("/")
    ref = sys.argv[2].rstrip("/")

    ROWS = [2319, 2321, 2324, 2325, 2331]
    FULL = [2319, 2321, 2324, 2325]

    print("== T0 transport: every MANIFEST file sha256 ==")
    man = rt(kit + "/MANIFEST-sha256").splitlines()
    nman = 0
    for ln in man:
        ln = ln.strip()
        if not ln:
            continue
        h, p = ln.split(None, 1)
        nman += 1
        chk(sha256(rb(kit + "/" + p)) == h, "transport sha256 " + p)
    chk(nman == 110, "MANIFEST lists 110 files (got %d)" % nman)

    print("== T1 esc_one.sh variant derivation from the 1002z original ==")
    orig = rb(ref + "/esc_one_1002z_original.sh")
    vari = rb(kit + "/scripts/esc_one.sh")
    chk(git_blob_sha1(orig) == "a3e70325a9da92558f28642fe89523a0b9f00510",
        "1002z original git blob sha1 == a3e70325a9da92558f28642fe89523a0b9f00510")
    chk(sha256(vari) == "d50bd9dd33479bdcd01485874a8ea32f880bf67262626bf0fd490c4449041ae7",
        "published variant sha256 == d50bd9dd... (documented pin)")
    # mechanical derivation: strip comments, drop the BIN= assignment,
    # map the staged-BIN token and the bank W path back to the original.
    def canon(b):
        out = []
        for ln in b.decode().split("\n"):
            if ln.lstrip().startswith("#"):
                continue
            if ln.startswith("BIN="):
                continue
            ln = ln.replace("$BIN", "$W")
            ln = ln.replace(
                "/home/user/knowledge/kyouen-research/"
                "_n11-4137-residue-5rows-esc-1115z-20261214-bank/esc4137/r$row",
                "/home/user/kwork/esc4137/r$row")
            out.append(ln)
        return "\n".join(out)
    chk(canon(orig) == canon(vari),
        "comment-stripped, BIN-mapped, path-canonicalized variant == original "
        "(byte-identical; only W=/BIN= plumbing differs)")

    print("== T2 facts (1105z lane-completion kit) ==")
    facts = {}
    for ln in rt(ref + "/rows2276-2331-facts.txt").splitlines():
        f = ln.split(",")
        facts[int(f[0])] = (f[1].split(":")[0], f[1].split(":")[1], f[2])
    F = {r: facts[r] for r in ROWS}
    chk(set(F) == set(ROWS), "facts rows present for all 5 rows")

    print("== T3 input CSVs vs facts ==")
    for r in ROWS:
        t = rt("%s/r%d/input/r%d.input.csv" % (kit, r, r)).strip().split(",")
        chk(t[0] == "target" and t[2] == "5" and t[3] == F[r][0]
            and t[4] == F[r][1] and t[5] == F[r][2],
            "r%d input.csv target/stones/lo/hi/legal == facts" % r)

    print("== T4 lane-side gate batteries (15M, 30M) ==")
    lane_res = {r: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")}
                for r in ROWS}
    lane_res[2331][30000000] = ("2", "26347125")
    for r in ROWS:
        for cap in (15000000, 30000000):
            sigs = []
            for i in (1, 2, 3, 4):
                p = "%s/r%d/lane/r%d.%d.pp%d.out" % (kit, r, r, cap, i)
                f = replay(p)
                chk(f is not None, "r%d lane %dM pp%d replay line" % (r, cap, i))
                sigs.append(tuple(f))
                if f is None:
                    continue
                chk(f[2] == "5" and f[4] == "0" and f[5] == str(cap),
                    "r%d lane %dM pp%d stones=5 is_or=0 budget" % (r, cap, i))
                chk(f[9] == F[r][0] and f[10] == F[r][1] and f[3] == F[r][2],
                    "r%d lane %dM pp%d key/legal == facts" % (r, cap, i))
                chk("# replay_done" in rt(p), "r%d lane %dM pp%d replay_done" % (r, cap, i))
                try:
                    chk(float(f[8]) > 0, "r%d lane %dM pp%d wall_s>0" % (r, cap, i))
                except ValueError:
                    chk(False, "r%d lane %dM pp%d wall_s numeric" % (r, cap, i))
            core = [tuple(s[3:8]) for s in sigs]
            chk(len(set(core)) == 1,
                "r%d lane %dM 4/4 node-exact %s" % (r, cap, ",".join(core[0])))
            exp = lane_res[r][cap]
            chk(core[0][3] == exp[0] and core[0][4] == exp[1],
                "r%d lane %dM result/nodes == %s/%s" % (r, cap, exp[0], exp[1]))
        dn = rt("%s/r%d/lane/r%d.done" % (kit, r, r)).split()
        top = lane_res[r][30000000]
        chk(dn[0] == top[0] and dn[1] == top[1] and dn[2] == "30000000",
            "r%d lane .done == %s %s 30000000" % (r, top[0], top[1]))

    print("== T5 lane-side third INDET ladder ==")
    for r in ROWS:
        for cap in (15000000, 30000000):
            p = "%s/r%d/lane/r%d.third.A.%d" % (kit, r, r, cap)
            f = third(p)
            chk(f is not None, "r%d lane third A@%d line" % (r, cap))
            if f is None:
                continue
            chk(f[1] == str(r), "r%d lane third A@%d row id" % (r, cap))
            chk(f[5] == "0" and f[6] == str(cap + 1) and f[11] == "runlimit:cap",
                "r%d lane third A@%d INDET runlimit nodes=%d" % (r, cap, cap + 1))
            chk(f[9] == F[r][0] and f[10] == F[r][1] and f[3] == F[r][2],
                "r%d lane third A@%d key/legal == facts" % (r, cap))
        td = rt("%s/r%d/lane/r%d.third.done" % (kit, r, r)).split()
        chk(td[0] == "0" and td[1] == "30000001" and td[2] == "30000000"
            and td[3] == "indef", "r%d lane third.done INDET at 30M" % r)

    print("== T6 esc-side gate battery (60M, full rows) ==")
    esc_gate = {2319: ("2", "32300440"), 2321: ("1", "30290031"),
                2324: ("2", "40075253"), 2325: ("2", "32636727")}
    for r in FULL:
        sigs = []
        for i in (1, 2, 3, 4):
            p = "%s/r%d/esc/r%d.60000000.pp%d.out" % (kit, r, r, i)
            f = replay(p)
            chk(f is not None, "r%d esc 60M pp%d replay line" % (r, i))
            sigs.append(tuple(f) if f else None)
            if f is None:
                continue
            chk(f[2] == "5" and f[4] == "0" and f[5] == "60000000",
                "r%d esc 60M pp%d stones=5 is_or=0 budget" % (r, i))
            chk(f[9] == F[r][0] and f[10] == F[r][1] and f[3] == F[r][2],
                "r%d esc 60M pp%d key/legal == facts" % (r, i))
            chk("# replay_done" in rt(p), "r%d esc 60M pp%d replay_done" % (r, i))
        core = [tuple(s[3:8]) for s in sigs if s]
        chk(len(set(core)) == 1 and len(core) == 4,
            "r%d esc 60M 4/4 node-exact %s" % (r, ",".join(core[0])))
        exp = esc_gate[r]
        chk(core[0][3] == exp[0] and core[0][4] == exp[1],
            "r%d esc 60M result/nodes == %s/%s" % (r, exp[0], exp[1]))
        g = rt("%s/r%d/esc/r%d.esc.gate" % (kit, r, r)).split()
        chk(g[0] == exp[0] and g[1] == exp[1] and g[2] == "60000000" and g[3] == "esc",
            "r%d .esc.gate marker" % r)

    print("== T7 esc-side third pairs (60M) ==")
    esc_third = {2319: ("2", "38412286"), 2321: ("1", "36529729"),
                 2324: ("2", "47428870"), 2325: ("2", "38927061"),
                 2331: ("2", "31465090")}
    for r in ROWS:
        fa = third("%s/r%d/esc/r%d.third.A.60000000" % (kit, r, r))
        fb = third("%s/r%d/esc/r%d.third.B.60000000" % (kit, r, r))
        chk(fa is not None and fb is not None, "r%d esc third A/B lines" % r)
        if fa is None or fb is None:
            continue
        chk(fa[1] == str(r) and fb[1] == str(r), "r%d esc third row ids" % r)
        chk(fa[0:8] == fb[0:8] and fa[9:] == fb[9:],
            "r%d esc third pair identical (wallS excluded)" % r)
        exp = esc_third[r]
        chk(fa[5] == exp[0] and fa[6] == exp[1] and fa[11] == "clean",
            "r%d esc third result=%s nodes=%s clean" % (r, exp[0], exp[1]))
        chk(fa[2] == "5" and fa[3] == F[r][2] and fa[4] == F[r][2]
            and fa[9] == F[r][0] and fa[10] == F[r][1],
            "r%d esc third stones/legal/key == facts" % r)

    print("== T8 two-impl agreement + esc.done ==")
    gate_of = dict(esc_gate)
    gate_of[2331] = ("2", "26347125")  # lane 30M, thirdonly row
    for r in ROWS:
        chk(esc_third[r][0] == gate_of[r][0],
            "r%d two-impl agreement gate=%s third=%s" % (r, gate_of[r][0], esc_third[r][0]))
        dn = rt("%s/r%d/esc/r%d.esc.done" % (kit, r, r)).strip()
        exp = "%s %s 60000000 esc (gate %s/%s)" % (esc_third[r][0], esc_third[r][1],
                                                  gate_of[r][0], gate_of[r][1])
        chk(dn == exp, "r%d .esc.done == '%s'" % (r, exp))

    print("== T9 esc.log consistency ==")
    for r in ROWS:
        log = rt("%s/r%d/esc/esc.log" % (kit, r))
        starts = [i for i in range(len(log)) if log.startswith("R%dESC_START" % r, i)]
        chk(len(starts) > 0, "r%d esc.log START present" % r)
        tail = log[starts[-1]:]
        chk("mode=%s" % ("thirdonly" if r == 2331 else "full") in tail.splitlines()[0],
            "r%d last START mode" % r)
        chk("bin=36542394eb3f7ab0" in tail.splitlines()[0],
            "r%d last START bin pin 36542394eb3f7ab0" % r)
        chk("key=%s:%s" % (F[r][0], F[r][1]) in tail.splitlines()[0]
            and "legal=%s" % F[r][2] in tail.splitlines()[0],
            "r%d last START key/legal == facts" % r)
        if r == 2331:
            # thirdonly mode: the gate verdict comes from the lane log line,
            # there is no esc-side gate battery / gate result line.
            chk("lane gate verdict: result=2 nodes=26347125" in tail,
                "r2331 thirdonly lane gate verdict line")
        else:
            chk("R%dESC gate result=%s nodes=%s" % (r, gate_of[r][0], gate_of[r][1]) in tail,
                "r%d gate result line after last START" % r)
        chk("R%dESC_DONE result=%s agrees with gate %s" % (r, esc_third[r][0], gate_of[r][0]) in tail,
            "r%d DONE agrees-with-gate after last START" % r)
        chk("CONFLICT" not in tail and "empty output" not in tail
            and "NOT_NODE_EXACT" not in tail,
            "r%d tail free of CONFLICT/empty/not-node-exact" % r)

    print("== T10 node ratio (third/gate, observation) ==")
    for r in ROWS:
        ratio = int(esc_third[r][1]) / int(gate_of[r][1])
        chk(1.15 <= ratio <= 1.21,
            "r%d ratio %.4f inside historical band" % (r, ratio))

    print("XCHECK5ROWS_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
