#!/usr/bin/env python3
# verify_18683_obligations.py -- third-party pre-launch verification of the
# class-18683 lane's SEVEN dup obligations (partner side only; the lane is
# staged NOT STARTED), plus the pre-registered census expectations for the
# first post-18683-lane coverage census. Deterministic, stdlib only, no
# network, no mount (mount checks are OPTIONAL and skip with a NOTE).
#
# Verifies, from published/repo-side bytes only:
#   S1  partners-gather-18683.txt integrity: 24 files, expected names,
#       per-file sha256 == input/partners-sha256-pins.txt, blob sha256 pin.
#   S2  per-backward-obligation partner-side raw battery (from the
#       gather): gate .done == "v nodes budget"; pp1-pp4 replays all
#       node-exact (result+nodes+budget) and key-exact (key_lo:key_hi ==
#       the obligation's ledger_group_key); third.A/third.B nodes equal
#       (pair-identical) and key-exact; third.done == "v nodes budget
#       pair-identical" with nodes == third.A nodes; all values match the
#       obligations-18683.csv expectations.
#   S3  worklist-extract-18683.txt: 65 rows; the 58 class rows are exactly
#       6666..6723, all serving_class 18683; per obligation (backward AND
#       forward) the 18683-side row key == partner row key, partner
#       serving_class == the stated partner_class, and (backward) the
#       partner replay legal == both rows' worklist legal.
#   S4  forward obligations carry NO values (gate_expect/third_expect
#       "-"): no premature node registration; forward partners are the
#       19299/20418/20423/20417 block classes per the 0415z census.
#   S5  census-expectations-18683.csv arithmetic: baseline == the
#       published 0415z post-drain census stage-4 row (hardcoded pins);
#       full58: +58 raw rows / ledger-only -2 / +55 keys / closed 64+3
#       (== the 3 backward obligations) / secured +1/+1; reduced56:
#       +56 raw rows / ledger-only unchanged / +55 keys / closed 64+1;
#       new keys 55 == 58 rows - 3 backward-dup rows in both scenarios.
#   S6  OPTIONAL (knowledge mount): the staged 180th lane README pins
#       for OB2/OB3 (r860/r888, carried there since 2026-12-08) match
#       the obligations verbatim, and the lane facts file keys/legals
#       == the worklist extract for all 58 rows; the lane output/ is
#       still EMPTY (pre-launch state). Skipped with a NOTE otherwise.
#
# Epistemic: no verdict is consumed; WIN/LOSS adjudication is
# chain-owner only; nodes are df-pn ledger counts, not distances;
# 11x11 empty board UNKNOWN; check.py/build.py not run (no repo checkout).

import hashlib
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(BASE, "input")

GATHER = os.path.join(IN, "partners-gather-18683.txt")
PINS = os.path.join(IN, "partners-sha256-pins.txt")
OBLIG = os.path.join(IN, "obligations-18683.csv")
WL = os.path.join(IN, "worklist-extract-18683.txt")
CSV = os.path.join(IN, "census-expectations-18683.csv")

GATHER_SHA256 = "5fb3225543abcbea2e4356bf1e8310186964698dbcd063afdbc65ecf6731de15"
WL_SHA256 = "fd1eacc60e2b6ed07f1e94c9d6fad652d6a6d02360b1cbc9bd4d1c28f8fb046c"
WORKLIST_SHA256 = ("202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b"
                   "0cd9811fdb0aa")

PARTNER_ROWS = ["1964", "860", "888"]
BUDGET = "15000000"

# 0415z post-drain census published stage-4 row (commit 069cc6a8)
BASELINE = {"raw_gate": 2418, "raw_third": 2285, "ledger_only": 674,
            "measured_rows": 3092, "measured_keys": 2882,
            "row_secured": 55, "key_secured": 55, "closed": 64}

LANE_DIR = os.path.join(os.path.dirname(BASE), "_n11-180th-class18683-lane")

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
    files = {}
    i = 0
    n = len(blob)
    while i < n:
        if blob[i:i + len(ARROW)].decode("utf-8", "replace") != ARROW:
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


def load_worklist():
    rows = {}
    with open(WL) as f:
        header = f.readline().strip().split(",")
        for line in f:
            p = line.rstrip("\n").split(",")
            rows[int(p[0])] = dict(zip(header, p))
    return rows


def s1_gather():
    blob = open(GATHER, "rb").read()
    h = sha256(blob)
    if h == GATHER_SHA256:
        ok("S1 gather blob sha256 %s" % h[:16])
    else:
        bad("S1 gather blob sha256 %s != pin %s" % (h, GATHER_SHA256))
    files = parse_gather(blob)
    if len(files) == 24:
        ok("S1 gather has 24 files")
    else:
        bad("S1 gather has %d files, expected 24" % len(files))
    expected = set()
    for r in PARTNER_ROWS:
        for suf in ("15000000.pp1.out", "15000000.pp2.out",
                    "15000000.pp3.out", "15000000.pp4.out",
                    "done", "third.A.15000000", "third.B.15000000",
                    "third.done"):
            expected.add("r%s.%s" % (r, suf))
    if set(files) == expected:
        ok("S1 gather file-name set exact (3 rows x 8 files)")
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
    if len(pins) != 24:
        bad("S1 pins file has %d entries, expected 24" % len(pins))
    mismatch = [nm for nm in sorted(pins)
                if nm not in files or sha256(files[nm]) != pins[nm]]
    if not mismatch and len(pins) == 24:
        ok("S1 all 24 per-file sha256 match pins (byte-exact vs staged "
           "primary raws)")
    else:
        bad("S1 per-file sha256 mismatch: %s" % mismatch)
    return files


def parse_done(b):
    p = b.decode().strip().split()
    if len(p) == 3:
        return (p[0], p[1], p[2])
    return None


def parse_third_done(b):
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


def s2_backward(files, obs, wl):
    for ob in [o for o in obs if o["kind"] == "backward"]:
        r = ob["partner"]
        tag = "%s(r%s==r%s)" % (ob["id"], ob["row"], r)
        gate = parse_done(files["r%s.done" % r])
        want_gate = ob["gate"].split()
        if gate == tuple(want_gate):
            ok("%s gate done %s == expectation" % (tag, " ".join(want_gate)))
        else:
            bad("%s gate done %s != expectation %s" % (tag, gate, want_gate))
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
            if rp[3] != wl[int(r)]["legal"] or \
                    rp[3] != wl[int(ob["row"])]["legal"]:
                pp_bad.append("pp%d legal %s vs worklist %s/%s"
                              % (k, rp[3], wl[int(r)]["legal"],
                                 wl[int(ob["row"])]["legal"]))
        if pp_bad:
            bad("%s gate battery: %s" % (tag, pp_bad))
        else:
            ok("%s gate battery 4/4 node-exact, budget %s, key %s, "
               "legal %s == both worklist rows"
               % (tag, BUDGET, ob["key"], wl[int(r)]["legal"]))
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
            if ta[3] != ta[4]:
                errs.append("third legalA %s != legalB %s" % (ta[3], ta[4]))
        if td is None:
            errs.append("third.done malformed")
        elif [td[0], td[1], td[2]] != want_third[:3]:
            errs.append("third.done %s != expectation %s" % (td, want_third))
        elif ta is not None and td[1] != ta[6]:
            errs.append("third.done nodes %s != third.A nodes %s"
                        % (td[1], ta[6]))
        if errs:
            bad("%s third battery: %s" % (tag, errs))
        else:
            ok("%s third A/B pair-identical nodes %s == third.done, "
               "expectation %s" % (tag, want_third[1], " ".join(want_third)))


def s3_worklist(obs, wl):
    blob = open(WL, "rb").read()
    if sha256(blob) == WL_SHA256:
        ok("S3 worklist extract sha256 %s" % WL_SHA256[:16])
    else:
        bad("S3 worklist extract sha256 mismatch")
    if len(wl) != 65:
        bad("S3 worklist extract has %d rows, expected 65" % len(wl))
        return
    class_rows = [r for r in wl if 6666 <= r <= 6723]
    if len(class_rows) != 58 or \
            sorted(class_rows) != list(range(6666, 6724)):
        bad("S3 class rows are not exactly 6666..6723")
        return
    if all(wl[r]["serving_class"] == "18683" for r in class_rows):
        ok("S3 58/58 class rows serving_class 18683, rows 6666..6723 "
           "contiguous")
    else:
        bad("S3 class rows serving_class not uniform 18683")
    errs = []
    for ob in obs:
        row = int(ob["row"])
        partner = int(ob["partner"])
        for rid in (row, partner):
            if rid not in wl:
                errs.append("row %d absent from worklist extract" % rid)
                continue
        if row in wl and partner in wl:
            k1 = "%s:%s" % (wl[row]["lo"], wl[row]["hi"])
            k2 = "%s:%s" % (wl[partner]["lo"], wl[partner]["hi"])
            if k1 != ob["key"] or k2 != ob["key"]:
                errs.append("%s key mismatch row %s partner %s vs %s"
                            % (ob["id"], k1, k2, ob["key"]))
            if wl[partner]["serving_class"] != ob["pclass"]:
                errs.append("%s partner class %s != %s"
                            % (ob["id"], wl[partner]["serving_class"],
                               ob["pclass"]))
            if wl[row]["serving_class"] != "18683":
                errs.append("%s row serving_class %s"
                            % (ob["id"], wl[row]["serving_class"]))
            if wl[row]["legal"] != wl[partner]["legal"]:
                errs.append("%s legal %s != partner legal %s (same position "
                            "must share legal count)"
                            % (ob["id"], wl[row]["legal"],
                               wl[partner]["legal"]))
    if errs:
        bad("S3 obligation/worklist cross-check: %s" % errs)
    else:
        ok("S3 all 7 obligations: row key == partner key, partner class "
           "and legal consistent (58+7 rows)")
    # intra-class dup check: 58 distinct keys
    keys = ["%s:%s" % (wl[r]["lo"], wl[r]["hi"]) for r in class_rows]
    if len(set(keys)) == 58:
        ok("S3 58 class rows carry 58 distinct keys (0 intra-class dups)")
    else:
        bad("S3 class rows have %d distinct keys, expected 58"
            % len(set(keys)))


def s4_forward(obs):
    fwd = [o for o in obs if o["kind"] == "forward"]
    errs = []
    for ob in fwd:
        if ob["gate"] != "-" or ob["third"] != "-":
            errs.append("%s carries premature values" % ob["id"])
        if ob["pclass"] not in ("19299", "20418", "20423", "20417"):
            errs.append("%s partner class %s outside the staged block"
                        % (ob["id"], ob["pclass"]))
    if errs:
        bad("S4 forward obligations: %s" % errs)
    else:
        ok("S4 4 forward obligations carry NO values (partners unmeasured "
           "at prereg; 19299/20418/20423/20417 block)")


def s5_census_expectations(obs):
    rows = {}
    with open(CSV) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            p = line.split(",")
            if p[0] == "scenario":
                continue
            rows[p[0]] = p
    errs = []
    b = rows.get("baseline")
    if b is None:
        bad("S5 baseline row missing")
        return
    if [int(x) for x in b[1:9]] != [BASELINE["raw_gate"], BASELINE["raw_third"],
                                    BASELINE["ledger_only"],
                                    BASELINE["measured_rows"],
                                    BASELINE["measured_keys"],
                                    BASELINE["row_secured"],
                                    BASELINE["key_secured"],
                                    BASELINE["closed"]]:
        errs.append("baseline != published 0415z stage-4 row")
    n_back = len([o for o in obs if o["kind"] == "backward"])
    for name, new_raw, ledger, closed_delta in (
            ("full58", 58, BASELINE["ledger_only"] - 2, n_back),
            ("reduced56", 56, BASELINE["ledger_only"], 1)):
        r = rows.get(name)
        if r is None:
            errs.append("%s row missing" % name)
            continue
        v = dict(zip(["gate", "third", "ledger", "rows", "keys", "rsec",
                      "ksec", "closed", "nraw", "nkeys", "cdelta"],
                     [int(x) for x in r[1:12]]))
        # previously-unmeasured rows gained: new_raw minus the rows that
        # were already counted via ledger coverage (2 in full58, 0 in
        # reduced56); identical to new_raw - (baseline ledger - ledger)
        gained = new_raw - (BASELINE["ledger_only"] - ledger)
        if v["gate"] != BASELINE["raw_gate"] + new_raw:
            errs.append("%s gate %d != %d+%d" % (name, v["gate"],
                        BASELINE["raw_gate"], new_raw))
        if v["third"] != BASELINE["raw_third"] + new_raw:
            errs.append("%s third chain" % name)
        if v["ledger"] != ledger:
            errs.append("%s ledger-only %d != %d" % (name, v["ledger"], ledger))
        if v["rows"] != BASELINE["measured_rows"] + gained:
            errs.append("%s rows chain %d != %d+%d"
                        % (name, v["rows"], BASELINE["measured_rows"], gained))
        if v["rows"] != v["gate"] + v["ledger"]:
            errs.append("%s rows != gate + ledger-only" % name)
        if v["nraw"] != new_raw:
            errs.append("%s new_raw_rows %d != %d" % (name, v["nraw"], new_raw))
        if v["nkeys"] != 58 - n_back:
            errs.append("%s new keys %d != 58-%d" % (name, v["nkeys"], n_back))
        if v["keys"] != BASELINE["measured_keys"] + v["nkeys"]:
            errs.append("%s keys chain" % name)
        if v["rsec"] != BASELINE["row_secured"] + 1 or \
                v["ksec"] != BASELINE["key_secured"] + 1:
            errs.append("%s secured delta != +1/+1" % name)
        if v["closed"] != BASELINE["closed"] + closed_delta or \
                v["cdelta"] != closed_delta:
            errs.append("%s closed delta %d/%d != %d"
                        % (name, v["cdelta"], v["closed"] - BASELINE["closed"],
                           closed_delta))
    if errs:
        bad("S5 census expectations arithmetic: %s" % errs)
    else:
        ok("S5 census expectations: baseline == 0415z stage-4; full58 "
           "+58 raws/ledger-2/keys+55/closed 64+3(==3 backward obs); "
           "reduced56 +56/ledger 674/keys+55/closed 64+1; secured +1/+1")


def s6_mount_optional(obs):
    readme = os.path.join(LANE_DIR, "README.md")
    facts = os.path.join(LANE_DIR, "input", "rows6666-6723-facts.txt")
    outdir = os.path.join(LANE_DIR, "output")
    worklist = os.path.join(LANE_DIR, "input", "probe-worklist.csv")
    if not (os.path.isfile(readme) and os.path.isfile(facts)
            and os.path.isdir(outdir)):
        note("S6 knowledge mount not present; staged-lane cross-checks "
             "skipped (kit bytes S1-S5 already verified)")
        return
    raw_text = open(readme).read()
    # normalize: drop bold markers, collapse all whitespace (the README
    # wraps lines mid-sentence and bolds only the r860 WIN pin values)
    text = " ".join(raw_text.replace("**", "").split())
    errs = []
    for ob in [o for o in obs if o["id"] in ("OB2", "OB3")]:
        g = ob["gate"].split()
        t = ob["third"].split()
        want = ("gate 15M result=%s @%s"
                % (g[0], "{:,}".format(int(g[1]))))
        if want not in text:
            errs.append("%s README gate pin line not found" % ob["id"])
        want_third = ("third pair result=%s @%s @15M pair-identical"
                      % (t[0], "{:,}".format(int(t[1]))))
        if want_third not in text:
            errs.append("%s README third pin line not found" % ob["id"])
    if errs:
        bad("S6 staged-lane README pin transcription: %s" % errs)
    else:
        ok("S6 OB2/OB3 values == staged 180th lane README pins "
           "(carried there since 2026-12-08, before this kit)")
    # worklist pin
    h = sha256(open(worklist, "rb").read())
    if h == WORKLIST_SHA256:
        ok("S6 staged lane probe-worklist.csv sha256 == pin 202992f5...")
    else:
        bad("S6 staged lane worklist sha256 %s != pin" % h)
    # facts vs worklist extract
    wl = load_worklist()
    facts_rows = {}
    with open(facts) as f:
        for line in f:
            p = line.strip().split(",")
            if len(p) == 3 and p[0].isdigit():
                facts_rows[int(p[0])] = (p[1], p[2])
    fbad = []
    for r in range(6666, 6724):
        w = wl.get(r)
        if r not in facts_rows:
            fbad.append("r%d absent from facts" % r)
        elif w is None:
            fbad.append("r%d absent from worklist extract" % r)
        else:
            fk, fl = facts_rows[r]
            if fk != "%s:%s" % (w["lo"], w["hi"]) or fl != w["legal"]:
                fbad.append("r%d facts %s/%s != worklist %s:%s/%s"
                            % (r, fk, fl, w["lo"], w["hi"], w["legal"]))
    if fbad:
        bad("S6 facts-vs-worklist: %d bad rows: %s" % (len(fbad), fbad[:5]))
    else:
        ok("S6 staged lane facts file 58/58 == worklist extract keys+legals")
    # pre-launch state: output must be empty
    entries = sorted(os.listdir(outdir))
    if not entries:
        ok("S6 staged lane output/ is EMPTY (pre-launch state confirmed)")
    else:
        bad("S6 staged lane output/ is NOT empty (%d entries) -- lane "
            "already started, registration is NOT pre-launch" % len(entries))


def main():
    print("# verify_18683_obligations.py -- pre-launch partner-side "
          "verification")
    obs = load_obligations()
    if len(obs) != 7:
        bad("obligations table has %d rows, expected 7" % len(obs))
    else:
        ok("obligations table 7/7 rows loaded")
    kinds = sorted(o["kind"] for o in obs)
    if kinds == ["backward"] * 3 + ["forward"] * 4:
        ok("obligation kinds 3 backward + 4 forward")
    else:
        bad("obligation kinds %s" % kinds)
    wl = load_worklist()
    files = s1_gather()
    s2_backward(files, obs, wl)
    s3_worklist(obs, wl)
    s4_forward(obs)
    s5_census_expectations(obs)
    s6_mount_optional(obs)
    print("FINAL18683OBLIG_OK=%d BAD=%d NOTES=%d" % (OK, BAD, NOTES))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
