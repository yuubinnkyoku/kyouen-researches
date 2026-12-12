#!/usr/bin/env python3
"""Forward value-pin verifier for the three forward rows of lane 19299.

Rows r6832 / r6837 / r6838 are the forward obligations of lane 19299
(the last three rows of the 58-row worklist).  Their battery values are
pinned here so that the future lanes 20418 / 20423 / 20417 can discharge
their OB-d obligations against r8232 / r6936 / r6876 without re-running
these batteries.

Raw formats (0-indexed comma fields):
  gate part-pair raw:  header comment lines, then exactly one line
      replay,<order>,<stones>,<legal>,<is_or>,<budget>,<result>,<nodes>,<wall_s>,<key_lo>,<key_hi>
    then trailer "# replay_done rows=1 wall_s=..".
  third raw: exactly one line
      third,<row>,<stones>,<lo>,<hi>,<result>,<nodes>,<n2>,<wallS>,<key_lo>,<key_hi>,clean,quads=..,ttOverwrites=..,memoPower=..

Checks per row:
  G1. gate .done marker == pinned triple "result nodes budget".
  G2. each of the 4 gate part-pair raws: legal, budget, result, nodes,
      key_lo, key_hi all == pin (node-exact part-pair reproduction).
  G3. each gate raw has the "# replay_done rows=1" trailer.
  T1. third .done marker == "result nodes budget pair-identical".
  T2. third A raw: lo==hi==legal, result, nodes, key == pin.
  T3. third B raw: identical to A on every field except wallS (field 8).
      (For r6838 the B raw is a regenerated copy after the duplicate-
      driver incident of 2026-12-12; fields other than wallS are
      node-identical to A, see README.  The verifier holds both A and B
      to the same standard, so the regenerated B passes only because it
      genuinely reproduces the pinned values.)

Exit 0 iff all checks pass for all three rows.  Deterministic: no
timestamps or randomness in output.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(os.path.dirname(HERE), "input")

# key (key_lo:key_hi), legal, gate pin (result, nodes, budget),
# third pin (result, nodes, budget), partner row, partner class, s5_index.
ROWS = {
    "6832": {
        "key": ("1153062242095203328", "67633152"),
        "legal": "100",
        "gate": ("2", "5752841", "15000000"),
        "third": ("2", "6767729", "15000000"),
        "partner": "r8232", "pclass": "20418", "s5": "645311",
    },
    "6837": {
        "key": ("1152921643119542272", "67109376"),
        "legal": "98",
        "gate": ("2", "5494263", "15000000"),
        "third": ("2", "6297139", "15000000"),
        "partner": "r6936", "pclass": "20423", "s5": "645316",
    },
    "6838": {
        "key": ("1152921643119542272", "66048"),
        "legal": "100",
        "gate": ("2", "5873953", "15000000"),
        "third": ("2", "6805505", "15000000"),
        "partner": "r6876", "pclass": "20417", "s5": "645318",
    },
}

BUDGET = "15000000"


class Bad(Exception):
    pass


def read(path):
    with open(os.path.join(INPUT, path)) as f:
        return [ln.rstrip("\n") for ln in f if ln.strip() != ""]


def check_gate(rid, spec):
    base = "r" + rid
    with open(os.path.join(INPUT, base + ".done")) as f:
        done = f.read().strip()
    if done != " ".join(spec["gate"]):
        raise Bad("%s: gate .done %r != pin %r" % (base, done, " ".join(spec["gate"])))
    for pp in ("1", "2", "3", "4"):
        lines = read("%s.%s.pp%s.out" % (base, BUDGET, pp))
        reps = [ln for ln in lines if ln.startswith("replay,")]
        if len(reps) != 1:
            raise Bad("%s pp%s: expected 1 replay line, got %d" % (base, pp, len(reps)))
        t = reps[0].split(",")
        # replay,order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        if len(t) != 11:
            raise Bad("%s pp%s: replay line has %d fields" % (base, pp, len(t)))
        if t[3] != spec["legal"]:
            raise Bad("%s pp%s: legal %s != %s" % (base, pp, t[3], spec["legal"]))
        if t[5] != spec["gate"][2]:
            raise Bad("%s pp%s: budget %s != %s" % (base, pp, t[5], spec["gate"][2]))
        if t[6] != spec["gate"][0] or t[7] != spec["gate"][1]:
            raise Bad("%s pp%s: result,nodes %s,%s != pin %s,%s"
                      % (base, pp, t[6], t[7], spec["gate"][0], spec["gate"][1]))
        if (t[9], t[10]) != spec["key"]:
            raise Bad("%s pp%s: key %s:%s != %s:%s"
                      % (base, pp, t[9], t[10], spec["key"][0], spec["key"][1]))
        if not any(ln.startswith("# replay_done rows=1") for ln in lines):
            raise Bad("%s pp%s: missing replay_done trailer" % (base, pp))


def check_third(rid, spec):
    base = "r" + rid
    with open(os.path.join(INPUT, base + ".third.done")) as f:
        tdone = f.read().strip()
    exp = "%s %s %s pair-identical" % spec["third"]
    if tdone != exp:
        raise Bad("%s: third .done %r != %r" % (base, tdone, exp))
    la = read(base + ".third.A." + BUDGET)
    lb = read(base + ".third.B." + BUDGET)
    for name, lines in (("A", la), ("B", lb)):
        tl = [ln for ln in lines if ln.startswith("third,")]
        if len(tl) != 1:
            raise Bad("%s third %s: expected 1 third line, got %d" % (base, name, len(tl)))
        t = tl[0].split(",")
        # third,row,stones,lo,hi,result,nodes,n2,wallS,key_lo,key_hi,clean,...
        if len(t) < 12:
            raise Bad("%s third %s: line has %d fields" % (base, name, len(t)))
        if t[3] != spec["legal"] or t[4] != spec["legal"]:
            raise Bad("%s third %s: lo,hi %s,%s != %s" % (base, name, t[3], t[4], spec["legal"]))
        if t[5] != spec["third"][0] or t[6] != spec["third"][1]:
            raise Bad("%s third %s: result,nodes %s,%s != pin %s,%s"
                      % (base, name, t[5], t[6], spec["third"][0], spec["third"][1]))
        if (t[9], t[10]) != spec["key"]:
            raise Bad("%s third %s: key %s:%s != %s:%s"
                      % (base, name, t[9], t[10], spec["key"][0], spec["key"][1]))
    # A/B identical except wallS (field 8)
    ta = [ln for ln in la if ln.startswith("third,")][0].split(",")
    tb = [ln for ln in lb if ln.startswith("third,")][0].split(",")
    for i in range(len(ta)):
        if i == 8:
            continue
        if ta[i] != tb[i]:
            raise Bad("%s: third A/B differ on field %d: %r vs %r" % (base, i, ta[i], tb[i]))


def main():
    bad = []
    for rid in sorted(ROWS):
        spec = ROWS[rid]
        try:
            check_gate(rid, spec)
            check_third(rid, spec)
        except Bad as e:
            bad.append(str(e))
    ok = not bad
    print("FORWARD19299PINS_OK=%d BAD=%d" % (len(ROWS) if ok else 0, len(bad)))
    for m in bad:
        print("BAD: " + m)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
