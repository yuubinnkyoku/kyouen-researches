#!/usr/bin/env python3
# verify_11779_obligations.py -- third-party pre-launch verification of the
# class-11779 lane's SIX dup obligations (partner side only; the lane is
# staged NOT STARTED), plus the stage-4 census arithmetic of the
# closeout-queue drain. Deterministic, stdlib only, no network, no mount.
#
# Verifies, from published/repo-side bytes only:
#   S1  partners-gather-11779.txt integrity: 48 files, expected names,
#       per-file sha256 == input/partners-sha256-pins.txt, blob sha256 pin.
#   S2  per-obligation partner-side raw battery (from the gather):
#       gate .done == "v nodes budget"; pp1-pp4 replays all node-exact
#       (result+nodes+budget) and key-exact (key_lo:key_hi == the
#       obligation's ledger_group_key); third.A/third.B nodes equal
#       (pair-identical) and key-exact; third.done == "v nodes budget
#       pair-identical" with nodes == third.A nodes; all values match the
#       obligations-11779.csv expectations.
#   S3  ranks3-5-backward-dup-pins.txt 11779 rows == obligations OB1-OB4
#       (cross-source transcription check: pins authored 2026-12-09 from
#       repo data vs primary raws staged 2026-12-12).
#   S4  dup-partner-predictions-11779.txt: 4 backward lines == OB1-OB4;
#       2 cross-pair pairing lines == OB5/OB6 pairings (row, partner,
#       class, key); the prediction pin correctly carried NO values for
#       the cross-pairs (both sides unmeasured at its 2026-12-09 pin time).
#   S5  stage arithmetic on queue-drain-expectations.corrected.csv:
#       ledger_only constant 674; baseline measured_rows == gate+ledger;
#       per stage: raw_gate/raw_third/measured_rows += new_raw_rows;
#       measured_keys += new_measured_keys; stage-3 new keys == 59-5,
#       stage-4 new keys == 59-6 (dup rows add no new key, 2100z erratum);
#       closed groups 49 -> 53 -> 58 -> 64 (stage-4 +4 backward +2
#       cross-pairs == the 6 obligations).
#   S6  published-bytes cross-checks: r7679 (pair A) values re-derived from
#       raw-done-9001.txt (published in the 9001 closeout and the 11426
#       final-census kit) must equal OB5 -- the NEW pair-A value
#       registration is grounded in published bytes, not just the gather;
#       OPTIONAL: if input/lane-output-gather-11426.txt (external pin,
#       sha256 8bcee315...) is present, r7822's 8 files must be
#       byte-identical to the gather entries (pair C partner side ==
#       published 11426 lane bytes).
#
# Epistemic: no verdict is consumed; WIN/LOSS adjudication is
# chain-owner only; nodes are df-pn ledger counts, not distances;
# 11x11 empty board UNKNOWN; check.py/build.py not run (no repo checkout).

import hashlib
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(BASE, "input")

GATHER = os.path.join(IN, "partners-gather-11779.txt")
PINS = os.path.join(IN, "partners-sha256-pins.txt")
OBLIG = os.path.join(IN, "obligations-11779.csv")
RANKS = os.path.join(IN, "ranks3-5-backward-dup-pins.txt")
PRED = os.path.join(IN, "dup-partner-predictions-11779.txt")
CSV = os.path.join(IN, "queue-drain-expectations.corrected.csv")
RAW9001 = os.path.join(IN, "raw-done-9001.txt")
LANE_GATHER_11426 = os.path.join(IN, "lane-output-gather-11426.txt")

GATHER_SHA256 = "74f49774b75c77db1557d9b16e595da3316c9bd7bb00beb76561644f780fac55"
LANE_GATHER_11426_SHA256 = ("8bcee31558d56fcbd1a437635ef9e9f89f171d1c6f"
                            "e90b96ab77e9c88446b08a")

PARTNER_ROWS = ["1738", "1697", "6416", "1899", "7679", "7822"]
BUDGET = "15000000"

ARROW = chr(61) + chr(61) + chr(62) + " "

OK = 0
BAD = 0
NOTES = 0


def ok(msg):
    global OK
    OK += 1
    print("OK   %s" % msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD  %s" % msg)


def note(msg):
    global NOTES
    NOTES += 1
    print("NOTE %s" % msg)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def parse_gather(blob):
    """Parse '==> name size\\n<bytes>' chunks; return dict name->bytes."""
    files = {}
    i = 0
    n = len(blob)
    while i < n:
        if not blob[i:i + len(ARROW)].decode("utf-8", "replace") == ARROW:
            raise ValueError("gather desync at byte %d" % i)
        j = blob.index(b"\n", i)
        header = blob[i:j].decode()
        parts = header.split(" ")
        name, size = parts[1], int(parts[2])
        content = blob[j + 1:j + 1 + size]
        if len(content) != size:
            raise ValueError("short chunk %s" % name)
        files[name] = content
        i = j + 1 + size
    return files


def load_obligations():
    obs = []
    with open(OBLIG) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            p = line.split(",")
            if p[0] == "id":
                continue
            obs.append({
                "id": p[0], "row": p[1], "kind": p[2], "key": p[3],
                "partner": p[4], "pclass": p[5], "plane": p[6],
                "gate": p[7], "third": p[8], "source": p[9],
            })
    return obs


def s1_gather():
    blob = open(GATHER, "rb").read()
    h = sha256(blob)
    if h == GATHER_SHA256:
        ok("S1 gather blob sha256 %s" % h[:16])
    else:
        bad("S1 gather blob sha256 %s != pin %s" % (h, GATHER_SHA256))
    files = parse_gather(blob)
    if len(files) == 48:
        ok("S1 gather has 48 files")
    else:
        bad("S1 gather has %d files, expected 48" % len(files))
    expected = set()
    for r in PARTNER_ROWS:
        for suf in ("15000000.pp1.out", "15000000.pp2.out",
                    "15000000.pp3.out", "15000000.pp4.out",
                    "done", "third.A.15000000", "third.B.15000000",
                    "third.done"):
            expected.add("r%s.%s" % (r, suf))
    if set(files) == expected:
        ok("S1 gather file-name set exact (6 rows x 8 files)")
    else:
        bad("S1 gather name set mismatch: missing=%s extra=%s"
            % (sorted(expected - set(files)), sorted(set(files) - expected)))
    pins = {}
    with open(PINS) as f:
        for line in f:
            line = line.strip()
            if line:
                p = line.split(None, 1)
                pins[p[1]] = p[0]
    if len(pins) != 48:
        bad("S1 pins file has %d entries, expected 48" % len(pins))
    mismatch = [nm for nm in sorted(pins)
                if nm not in files or sha256(files[nm]) != pins[nm]]
    if not mismatch and len(pins) == 48:
        ok("S1 all 48 per-file sha256 match pins (byte-exact vs staged "
           "primary raws)")
    else:
        bad("S1 per-file sha256 mismatch: %s" % mismatch)
    return files


def parse_done(b):
    """'v nodes budget' -> (v, nodes, budget) or None."""
    p = b.decode().strip().split()
    if len(p) == 3:
        return (p[0], p[1], p[2])
    return None


def parse_third_done(b):
    """'v nodes budget pair-identical' -> (v, nodes, budget) or None."""
    p = b.decode().strip().split()
    if len(p) == 4 and p[3] == "pair-identical":
        return (p[0], p[1], p[2])
    return None


def replay_line(b):
    for line in b.decode().splitlines():
        if line.startswith("replay,"):
            return line.split(",")
    return None


def third_line(b):
    for line in b.decode().splitlines():
        if line.startswith("third,"):
            return line.split(",")
    return None


def s2_obligations(files, obs):
    for ob in obs:
        r = ob["partner"]
        tag = "%s(%s %s)" % (ob["id"], ob["row"], ob["kind"])
        gate = parse_done(files["r%s.done" % r])
        want_gate = ob["gate"].split()
        if gate == tuple(want_gate):
            ok("%s gate done %s == expectation" % (tag, " ".join(want_gate)))
        else:
            bad("%s gate done %s != expectation %s" % (tag, gate, want_gate))
        # pp1-pp4 battery
        pp_bad = []
        for k in (1, 2, 3, 4):
            rp = replay_line(files["r%s.15000000.pp%d.out" % (r, k)])
            if rp is None:
                pp_bad.append("pp%d no replay line" % k)
                continue
            if rp[5] != BUDGET:
                pp_bad.append("pp%d budget %s" % (k, rp[5]))
            if rp[6] != gate[0] or rp[7] != gate[1]:
                pp_bad.append("pp%d result/nodes %s/%s" % (k, rp[6], rp[7]))
            if "%s:%s" % (rp[9], rp[10]) != ob["key"]:
                pp_bad.append("pp%d key %s:%s" % (k, rp[9], rp[10]))
        if pp_bad:
            bad("%s gate battery: %s" % (tag, pp_bad))
        else:
            ok("%s gate battery 4/4 node-exact, budget %s, key %s"
               % (tag, BUDGET, ob["key"]))
        # third A/B
        ta = third_line(files["r%s.third.A.15000000" % r])
        tb = third_line(files["r%s.third.B.15000000" % r])
        td = parse_third_done(files["r%s.third.done" % r])
        want_third = ob["third"].split()
        errs = []
        if ta is None or tb is None:
            errs.append("third.A/B line missing")
        else:
            if ta[6] != tb[6]:
                errs.append("third A nodes %s != B %s" % (ta[6], tb[6]))
            if ta[5] != gate[0] or tb[5] != gate[0]:
                errs.append("third result != gate result")
            if "%s:%s" % (ta[9], ta[10]) != ob["key"]:
                errs.append("third key %s:%s" % (ta[9], ta[10]))
        if td is None:
            errs.append("third.done malformed")
        elif [td[0], td[1], td[2]] != want_third[:3]:
            errs.append("third.done %s != expectation %s"
                        % (td, want_third))
        elif ta is not None and td[1] != ta[6]:
            errs.append("third.done nodes %s != third.A nodes %s"
                        % (td[1], ta[6]))
        if errs:
            bad("%s third battery: %s" % (tag, errs))
        else:
            ok("%s third A/B pair-identical nodes %s == third.done, "
               "expectation %s" % (tag, want_third[1], " ".join(want_third)))


def s3_ranks(obs):
    got = {}
    with open(RANKS) as f:
        for line in f:
            if line.startswith("11779,"):
                p = line.strip().split(",")
                got[p[1]] = p  # row -> fields
    errs = []
    for ob in [o for o in obs if o["kind"] == "backward"]:
        g = got.get(ob["row"])
        if g is None:
            errs.append("row %s absent from ranks pins" % ob["row"])
            continue
        if g[2] != ob["key"] or g[3] != ob["partner"] or g[4] != ob["plane"]:
            errs.append("row %s meta mismatch %s" % (ob["row"], g))
        if g[5] != ob["gate"] or g[6] != ob["third"]:
            errs.append("row %s value mismatch pins %s/%s vs oblig %s/%s"
                        % (ob["row"], g[5], g[6], ob["gate"], ob["third"]))
    if errs:
        bad("S3 ranks pins cross-check: %s" % errs)
    else:
        ok("S3 ranks3-5 pins 11779 rows == obligations OB1-OB4 (4/4, "
           "values and keys)")


def s4_predictions(obs):
    text = open(PRED).read()
    errs = []
    backward = [o for o in obs if o["kind"] == "backward"]
    cross = [o for o in obs if o["kind"] == "crosspair"]
    for ob in backward:
        want = ("r%s: gate %s + third %s (partner r%s class %s, key %s)"
                % (ob["row"], ob["gate"], ob["third"], ob["partner"],
                   ob["pclass"], ob["key"]))
        if want not in text:
            errs.append("backward line for r%s not found verbatim" % ob["row"])
    for ob in cross:
        if ("r%s = r%s (class %s), key %s"
                % (ob["row"], ob["partner"], ob["pclass"], ob["key"])) \
                not in text:
            errs.append("cross-pair line for r%s not found" % ob["row"])
    # the prediction pin must NOT carry values for the cross-pairs
    for ob in cross:
        for line in text.splitlines():
            if line.startswith("r%s = " % ob["row"]):
                if ob["gate"].split()[1] in line:
                    errs.append("cross-pair line r%s carries a node count "
                                "(pin predates both measurements)" % ob["row"])
    if errs:
        bad("S4 predictions cross-check: %s" % errs)
    else:
        ok("S4 dup-partner-predictions-11779.txt == obligations "
           "(4 backward values + 2 cross-pair pairings, no premature "
           "values)")


def s5_stage_arithmetic(obs):
    rows = {}
    order = []
    with open(CSV) as f:
        header = None
        for line in f:
            p = next(csv_reader_line(line))
            if p is None:
                continue
            if header is None:
                header = p
                continue
            rows[p[0]] = dict(zip(header, p))
            order.append(p[0])
    errs = []
    for st in order:
        r = rows[st]
        if st != "baseline":
            prev = order[order.index(st) - 1]
            pv = rows[prev]
            new = int(r["new_raw_rows"])
            if int(r["raw_gate_after"]) != int(pv["raw_gate_after"]) + new:
                errs.append("%s raw_gate chain" % st)
            if int(r["raw_third_after"]) != int(pv["raw_third_after"]) + new:
                errs.append("%s raw_third chain" % st)
            if int(r["measured_rows_after"]) != \
                    int(pv["measured_rows_after"]) + new:
                errs.append("%s measured_rows chain" % st)
            if int(r["measured_keys_after"]) != \
                    int(pv["measured_keys_after"]) + \
                    int(r["new_measured_keys"]):
                errs.append("%s measured_keys chain" % st)
            if int(r["ledger_only_after"]) != 674:
                errs.append("%s ledger_only != 674" % st)
        if int(r["measured_rows_after"]) != \
                int(r["raw_gate_after"]) + int(r["ledger_only_after"]):
            errs.append("%s measured_rows != gate + ledger-only" % st)
    b = rows["baseline"]
    if int(b["measured_rows_after"]) != \
            int(b["raw_gate_after"]) + int(b["ledger_only_after"]):
        errs.append("baseline measured_rows != gate + ledger-only")
    # stage 3: 59 rows, 5 dup rows -> 54 new keys; stage 4: 6 dup rows -> 53
    if int(rows["3"]["new_measured_keys"]) != 59 - 5:
        errs.append("stage-3 new keys %s != 59-5"
                    % rows["3"]["new_measured_keys"])
    if int(rows["4"]["new_measured_keys"]) != 59 - len(obs):
        errs.append("stage-4 new keys %s != 59-%d"
                    % (rows["4"]["new_measured_keys"], len(obs)))
    closed = [int(rows[k]["closed_groups_after"]) for k in order]
    if closed != [49, 49, 53, 58, 64]:
        errs.append("closed groups chain %s != [49,49,53,58,64] "
                    "(baseline 49, stage-1 closes 0 per its notes)" % closed)
    if int(rows["4"]["closed_groups_after"]) != \
            int(rows["3"]["closed_groups_after"]) + 4 + 2:
        errs.append("stage-4 closed delta != 4 backward + 2 cross-pairs")
    if int(rows["4"]["row_secured_after"]) != \
            int(rows["3"]["row_secured_after"]) + 1 or \
            int(rows["4"]["key_secured_after"]) != \
            int(rows["3"]["key_secured_after"]) + 1:
        errs.append("stage-4 secured delta != +1/+1")
    if errs:
        bad("S5 stage arithmetic: %s" % errs)
    else:
        ok("S5 stage arithmetic: ledger-only 674 constant, +59 chains, "
           "stage-3 keys 59-5, stage-4 keys 59-6 == 6 obligations, closed "
           "49->49->53->58->64 (stage-4 = +4 backward +2 cross-pairs), "
           "secured +1/+1")


def csv_reader_line(line):
    """Minimal single-line CSV reader honoring double-quoted fields."""
    def gen():
        line_r = line.rstrip("\n")
        if not line_r:
            yield None
            return
        fields = []
        cur = ""
        in_q = False
        i = 0
        while i < len(line_r):
            c = line_r[i]
            if in_q:
                if c == '"':
                    if i + 1 < len(line_r) and line_r[i + 1] == '"':
                        cur += '"'
                        i += 1
                    else:
                        in_q = False
                else:
                    cur += c
            else:
                if c == '"':
                    in_q = True
                elif c == ",":
                    fields.append(cur)
                    cur = ""
                else:
                    cur += c
            i += 1
        fields.append(cur)
        yield fields
    yield from gen()


def s6_published_crosschecks(files, obs):
    ob5 = [o for o in obs if o["id"] == "OB5"][0]
    text = open(RAW9001).read()
    want_done = "==> r%s.done <==\n%s\n" % (ob5["partner"],
                                            ob5["gate"])
    want_third = "==> r%s.third.done <==\n%s\n" % (ob5["partner"],
                                                  ob5["third"])
    if want_done in text and want_third in text:
        ok("S6 pair A (r7679) values == published raw-done-9001.txt "
           "entries (registration grounded in published 9001 bytes)")
    else:
        bad("S6 pair A values not found verbatim in raw-done-9001.txt")
    if os.path.exists(LANE_GATHER_11426):
        blob = open(LANE_GATHER_11426, "rb").read()
        h = sha256(blob)
        if h != LANE_GATHER_11426_SHA256:
            bad("S6 optional lane-output-gather-11426.txt sha256 %s != "
                "pin" % h[:16])
            return
        g11426 = parse_gather(blob)
        errs = []
        for suf in ("15000000.pp1.out", "15000000.pp2.out",
                    "15000000.pp3.out", "15000000.pp4.out",
                    "done", "third.A.15000000", "third.B.15000000",
                    "third.done"):
            nm = "r7822.%s" % suf
            if nm not in g11426:
                errs.append("%s absent from 11426 gather" % nm)
            elif g11426[nm] != files[nm]:
                errs.append("%s bytes differ from partners gather" % nm)
        if errs:
            bad("S6 pair C r7822 vs published 11426 gather: %s" % errs)
        else:
            ok("S6 pair C r7822 8/8 files byte-identical to published "
               "11426 lane gather (sha256 %s...)" % h[:16])
    else:
        note("S6 optional input lane-output-gather-11426.txt "
             "(external pin 8bcee315...) not present; pair-C "
             "published-bytes cross-check skipped (values already "
             "registered in commit 2ef51a4a and the 0030z final-census "
             "kit)")


def main():
    print("# verify_11779_obligations.py -- pre-launch partner-side "
          "verification")
    obs = load_obligations()
    if len(obs) != 6:
        bad("obligations table has %d rows, expected 6" % len(obs))
    else:
        ok("obligations table 6/6 rows loaded")
    kinds = sorted(o["kind"] for o in obs)
    if kinds == ["backward"] * 4 + ["crosspair"] * 2:
        ok("obligation kinds 4 backward + 2 cross-pair")
    else:
        bad("obligation kinds %s" % kinds)
    files = s1_gather()
    s2_obligations(files, obs)
    s3_ranks(obs)
    s4_predictions(obs)
    s5_stage_arithmetic(obs)
    s6_published_crosschecks(files, obs)
    print("FINAL11779OBLIG_OK=%d BAD=%d NOTES=%d" % (OK, BAD, NOTES))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
