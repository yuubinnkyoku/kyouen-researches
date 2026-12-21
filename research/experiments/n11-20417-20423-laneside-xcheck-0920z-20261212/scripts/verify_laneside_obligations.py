#!/usr/bin/env python3
"""Mid-flight laneside obligation xcheck for the in-flight class-20417
and class-20423 lanes (2026-12-12, 0850z session).

For every pinned obligation row of the two running lanes, checks the
row's battery artifacts (as soon as they exist on the lane output dir)
against the pre-registered node-exact pins:

  20417 lane (rows 6840-6897):
    r6849 == r842  (153rd class-16901 lane)
    r6869 == r6723 (18683 lane, 0700z valuepin kit)
    r6876 == r6838 (19299 lane, 0835z forward valuepin kit)
    r6884 == r912  (153rd class-19749 lane)
  20423 lane (rows 6898-6955):
    r6907 == r835  (153rd class-16901 lane)
    r6927 == r6717 (18683 lane, 0700z valuepin kit)
    r6936 == r6837 (19299 lane, 0835z forward valuepin kit)
    r6942 == r914  (153rd class-19749 lane)
  mutual pair (no pin yet, r1717 mechanism):
    r6896 (20417) == r6951 (20423) -- reported, not pinned

Per row: gate .done == pin; 4 gate pp raws node-exact vs pin with
key/legal echo; third .done == pin summary; third A/B identical except
wallS with values == pin. Rows whose artifacts are not yet complete are
PENDING (not BAD). Exit 0 iff no BAD.

Deterministic: no timestamps/randomness in output.
"""
import os
import sys

BUDGET = "15000000"

# row -> (key_lo, key_hi, legal, gate(result,nodes), third(result,nodes), pin source)
OBLIGATIONS = {
    "20417": {
        "6849": ("1152921642045800448", "66112", "86", ("2", "6115460"), ("2", "7010880"), "r842@153rd-16901"),
        "6869": ("1152921642046849024", "66048", "98", ("2", "4719242"), ("2", "5449443"), "r6723@18683-0700z"),
        "6876": ("1152921643119542272", "66048", "100", ("2", "5873953"), ("2", "6805505"), "r6838@19299-0835z"),
        "6884": ("1152922741557428224", "66048", "84", ("2", "2448637"), ("2", "2748333"), "r912@153rd-19749"),
    },
    "20423": {
        "6907": ("1155454779414020096", "131072", "90", ("2", "5755092"), ("2", "6623275"), "r835@153rd-16901"),
        "6927": ("1152921642046849024", "67109376", "100", ("2", "12132825"), ("2", "14301147"), "r6717@18683-0700z"),
        "6936": ("1152921643119542272", "67109376", "98", ("2", "5494263"), ("2", "6297139"), "r6837@19299-0835z"),
        "6942": ("1153062243168944128", "589824", "82", ("2", "2731189"), ("2", "3078646"), "r914@153rd-19749"),
    },
}

LANE_DIRS = {
    "20417": "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane/output",
    "20423": "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane/output",
}

MUTUAL = {  # row -> (lane, key_lo, key_hi, legal)
    "6896": ("20417", "1155173373156786176", "131072", "100"),
    "6951": ("20423", "1155173373156786176", "131072", "100"),
}


class Bad(Exception):
    pass


def read(path):
    with open(path) as f:
        return [ln.rstrip("\n") for ln in f if ln.strip() != ""]


def check_row(lane, rid, spec, msgs, status):
    base = "r" + rid
    out = LANE_DIRS[lane]
    klo, khi, legal, gate, third, src = spec
    done_p = os.path.join(out, base + ".done")
    tdone_p = os.path.join(out, base + ".third.done")
    pp_paths = [os.path.join(out, "%s.%s.pp%s.out" % (base, BUDGET, i)) for i in (1, 2, 3, 4)]
    ta_p = os.path.join(out, base + ".third.A." + BUDGET)
    tb_p = os.path.join(out, base + ".third.B." + BUDGET)
    needed = [done_p, tdone_p, ta_p, tb_p] + pp_paths
    if not all(os.path.exists(p) and os.path.getsize(p) > 0 for p in needed):
        status[base] = "PENDING"
        return
    # gate .done
    with open(done_p) as f:
        done = f.read().strip()
    if done != "%s %s %s" % (gate[0], gate[1], BUDGET):
        raise Bad("%s: gate .done %r != pin" % (base, done))
    # gate pp raws
    for p in pp_paths:
        reps = [ln for ln in read(p) if ln.startswith("replay,")]
        if len(reps) != 1:
            raise Bad("%s: expected 1 replay line in %s" % (base, os.path.basename(p)))
        t = reps[0].split(",")
        if len(t) != 11:
            raise Bad("%s: replay field count" % base)
        if t[3] != legal or t[5] != BUDGET or t[6] != gate[0] or t[7] != gate[1]:
            raise Bad("%s: pp raw %r != pin" % (base, ",".join(t[3:8])))
        if (t[9], t[10]) != (klo, khi):
            raise Bad("%s: pp raw key %s:%s != %s:%s" % (base, t[9], t[10], klo, khi))
    # third .done
    with open(tdone_p) as f:
        tdone = f.read().strip()
    if tdone != "%s %s %s pair-identical" % (third[0], third[1], BUDGET):
        raise Bad("%s: third .done %r != pin" % (base, tdone))
    # third A/B
    lines_a = read(ta_p)
    lines_b = read(tb_p)
    for name, lines in (("A", lines_a), ("B", lines_b)):
        tl = [ln for ln in lines if ln.startswith("third,")]
        if len(tl) != 1:
            raise Bad("%s: third %s line count" % (base, name))
        t = tl[0].split(",")
        if t[3] != legal or t[4] != legal:
            raise Bad("%s: third %s lo/hi != legal %s" % (base, name, legal))
        if t[5] != third[0] or t[6] != third[1]:
            raise Bad("%s: third %s %s,%s != pin" % (base, name, t[5], t[6]))
        if (t[9], t[10]) != (klo, khi):
            raise Bad("%s: third %s key mismatch" % (base, name))
    ta = [ln for ln in lines_a if ln.startswith("third,")][0].split(",")
    tb = [ln for ln in lines_b if ln.startswith("third,")][0].split(",")
    for i in range(len(ta)):
        if i == 8:
            continue
        if ta[i] != tb[i]:
            raise Bad("%s: third A/B differ on field %d" % (base, i))
    status[base] = "OK"


def check_mutual(status, msgs):
    vals = {}
    for rid, (lane, klo, khi, legal) in MUTUAL.items():
        out = LANE_DIRS[lane]
        done_p = os.path.join(out, "r" + rid + ".done")
        tdone_p = os.path.join(out, "r" + rid + ".third.done")
        if not (os.path.exists(done_p) and os.path.exists(tdone_p)):
            status["r" + rid] = "PENDING"
            continue
        with open(done_p) as f:
            d = f.read().strip()
        with open(tdone_p) as f:
            td = f.read().strip()
        # key/legal echo from pp1
        pp1 = os.path.join(out, "r%s.%s.pp1.out" % (rid, BUDGET))
        reps = [ln for ln in read(pp1) if ln.startswith("replay,")]
        t = reps[0].split(",")
        if (t[9], t[10]) != (klo, khi) or t[3] != legal:
            status["r" + rid] = "BAD (key/legal echo)"
            continue
        vals[rid] = (d, td)
        status["r" + rid] = "MEASURED"
    if len(vals) == 2:
        a, b = vals["6896"], vals["6951"]
        if a == b:
            status["r6896"] = "MUTUAL-PAIR-IDENTICAL"
            status["r6951"] = "MUTUAL-PAIR-IDENTICAL"
        else:
            status["r6896"] = "MUTUAL-PAIR-MISMATCH gate[%s|%s] third[%s|%s]" % (a[0], b[0], a[1], b[1])
            status["r6951"] = status["r6896"]


def main():
    msgs = []
    status = {}
    bad = 0
    for lane in sorted(OBLIGATIONS):
        for rid in sorted(OBLIGATIONS[lane]):
            base = "r" + rid
            try:
                check_row(lane, rid, OBLIGATIONS[lane][rid], msgs, status)
                if status.get(base) == "OK":
                    msgs.append("OK   %s == %s (gate %s %s, third %s %s, pair-identical)"
                                % (base, OBLIGATIONS[lane][rid][5],
                                   OBLIGATIONS[lane][rid][3][0], OBLIGATIONS[lane][rid][3][1],
                                   OBLIGATIONS[lane][rid][4][0], OBLIGATIONS[lane][rid][4][1]))
            except Bad as e:
                bad += 1
                status[base] = "BAD"
                msgs.append("BAD  %s: %s" % (base, e))
    check_mutual(status, msgs)
    for m in msgs:
        print(m)
    n_ok = sum(1 for v in status.values() if v == "OK")
    n_pend = sum(1 for v in status.values() if v == "PENDING")
    print("LANESIDE2041720423_OK=%d BAD=%d PENDING=%d" % (n_ok, bad, n_pend))
    for k in sorted(status):
        if status[k] not in ("OK",):
            print("STATUS %s %s" % (k, status[k]))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
