#!/usr/bin/env python3
"""one-hundred-ninth host (audit-only): second-host verification of the
108th kit + an INDEPENDENT reimplementation of its statistics.

The 108th published the whole-class holdout validation of the
class-transfer predictions and the 16513 battery pre-registration
(transfer-holdout-report.txt + prediction-addendum-529-703.csv) from a
single host. This host adds two independent layers on top of the plain
unchanged re-run (which was also performed here and was byte-identical;
see audit-logs.txt):

  1. SECOND-HOST byte verification: the 108th script (blob 291f9f62)
     re-run unchanged on this host reproduces the published report and
     addendum byte-for-byte (md5 629f761c... / 76f83610...), twice in a
     row. The 108th kit is now second-host-verified.
  2. INDEPENDENT REIMPLEMENTATION: every statistic the 108th published
     is recomputed here from the same primary CSVs by structurally
     different code (Pearson-form OLS instead of centered-sum slope,
     bisect-based ECDF KS instead of the 108th's full rescan, a
     random.Random-subset bootstrap instead of the LCG shuffle, regex
     parsing of the published report). The published report numbers and
     ALL 71 addendum rows' numeric cells are then checked against the
     independently recomputed values.
  3. NEW SOURCE CHECKS the 108th left implicit:
     - the r529 watch-flag value 10,897,398 is hardcoded in the 108th
       script; here it is verified against its actual source, the
       recovered premeasure CSV (single-pass, B pass missing).
     - the 106th ledger's basis partition (101 MEASURED_THIRD + 3
       ALREADY_GATE_MEASURED + 16 HEURISTIC_12643_TRANSFER + 2
       HEURISTIC_14103_HIGHLEGAL + 53 BOUND_ONLY = 175) and the fact
       that the addendum's 71 rows are EXACTLY the 16+2+53 non-measured
       rows, with legal agreeing across facts/ledger/addendum on every
       one of the 175 rows.
     - the 108th script's FRONT constant is defined but never read in
       main() (recorded as an observation, not a defect).
  4. NEGATIVE CONTROLS re-fired independently: a tampered addendum cell,
     a tampered ledger third, and a tampered report number must each be
     caught by this host's own verifiers.

Everything is arithmetic on published bytes only. No measurements, no
verdict consumed; all rows adoption-pending; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s are df-pn bookkeeping.
Standard 11x11 empty board: UNKNOWN.

Usage: independent-recheck-one-hundred-ninth-host.py <repo_root>
"""
import bisect
import csv
import math
import random
import re
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
PM12643 = R97 + "/premeasure-12643-492-529-recovered.csv"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = "research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
K108 = "research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit"
PUB_REPORT = K108 + "/output/transfer-holdout-report.txt"
PUB_ADDENDUM = K108 + "/output/prediction-addendum-529-703.csv"
PUB_SCRIPT = K108 + "/scripts/class-transfer-holdout-one-hundred-eighth-host.py"

CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def rows_of(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def q_lin(vals, q):
    """Linear-interpolation quantile, written via index weights."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    x = q * (len(s) - 1)
    i = int(x)
    w = x - i
    j = i + 1 if i + 1 < len(s) else i
    return s[i] * (1.0 - w) + s[j] * w


def ols(x, y):
    """OLS slope/intercept via the Pearson formulation."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sx = math.sqrt(sum((v - mx) ** 2 for v in x))
    sy = math.sqrt(sum((v - my) ** 2 for v in y))
    r = sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)
    b = r * sy / sx
    return my - b * mx, b


def ks2(a, b):
    """Two-sample KS via bisect ECDF lookups."""
    sa, sb = sorted(a), sorted(b)
    worst = 0.0
    for v in sorted(set(sa) | set(sb)):
        d = abs(bisect.bisect_right(sa, v) / len(sa) - bisect.bisect_right(sb, v) / len(sb))
        worst = max(worst, d)
    return worst


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [1] independent rebuild of the primary dataset ----------
    third, gate, legal_of = {}, {}, {}
    for src, rk, gk in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order", None),
                        (j(R97B, "results-class12643-520-528.csv"), "row", None),
                        (j(WR, "results-class13758-winrows-574-582-585.csv"), "row", None)):
        for r in rows_of(src):
            k = int(r[rk])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
            legal_of[k] = int(r["legal"])
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        f = line.rstrip("\n").split(",")
        if f[0] == "third":
            third[int(f[2])] = int(f[7])
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "independent rebuild: 36 clean pairs (got %d)" % len(clean))
    a, b = ols([math.log(third[k]) for k in clean], [gate[k] / third[k] for k in clean])
    check(abs(a - 1.1229) < 0.00005 and abs(b + 0.01657) < 0.000005,
          "independent fit replicates a=1.1229 b=-0.01657 (got %.4f %+.5f)" % (a, b))
    fit = lambda t: a + b * math.log(t)
    loo_env = 0.0
    for i, k in enumerate(clean):
        rest = [x for x in clean if x != k]
        a2, b2 = ols([math.log(third[x]) for x in rest], [gate[x] / third[x] for x in rest])
        loo_env = max(loo_env, abs(gate[k] / third[k] - (a2 + b2 * math.log(third[k]))))
    check(abs(loo_env - 0.0191) < 0.00005, "independent LOO envelope 0.0191 (got %.4f)" % loo_env)

    facts = {int(r["probe_order"]): r for r in rows_of(j(FACTS))}
    D = {}
    for k in range(492, 529):
        D[k] = ("12643", int(facts[k]["legal"]), third[k])
    for r in rows_of(j(PM13758)):
        D[int(r["row"])] = ("13758", int(r["legal"]), int(r["third_expansions"]))
    pm14103 = {int(r["probe_order"]): r for r in rows_of(j(R97, "premeasure-14103-598-649-ninetysixth-host.csv"))}
    check(sorted(pm14103) == list(range(598, 648)) + [649], "14103 premeasure = 598-647+649 (648 skipped)")
    for k, r in pm14103.items():
        D[k] = ("14103", int(r["legal"]), int(r["nodes"]))
    check(len(D) == 141 and [sum(1 for v in D.values() if v[0] == c) for c in ("12643", "13758", "14103")] == [37, 53, 51],
          "independent dataset: 141 rows = 37/53/51")

    led = {int(r["row"]): r for r in rows_of(j(LEDGER))}
    mt = [k for k in led if led[k]["basis"] == "MEASURED_THIRD"]
    check(len(mt) == 101, "ledger MEASURED_THIRD = 101")
    bad = [k for k in mt if int(led[k]["third_nodes"]) != D[k][2]]
    check(not bad, "ledger thirds match primary CSVs (bad: %s)" % bad)
    basis_count = {}
    for k in led:
        basis_count[led[k]["basis"]] = basis_count.get(led[k]["basis"], 0) + 1
    check(basis_count == {"MEASURED_THIRD": 101, "ALREADY_GATE_MEASURED": 3,
                          "HEURISTIC_12643_TRANSFER": 16, "HEURISTIC_14103_HIGHLEGAL": 2,
                          "BOUND_ONLY": 53},
          "ledger basis partition 101+3+16+2+53=175 (got %s)" % sorted(basis_count.items()))
    agm = sorted(k for k in led if led[k]["basis"] == "ALREADY_GATE_MEASURED")
    check(agm == [574, 582, 585], "ALREADY_GATE_MEASURED rows are 574/582/585 (got %s)" % agm)
    check(all(int(led[k]["legal"]) == int(facts[k]["legal"]) for k in led),
          "ledger legal == facts legal on all 175 rows")

    hist = {c: sorted(v[2] for v in D.values() if v[0] == c) for c in ("12643", "13758", "14103")}
    pool_all = sorted(v[2] for v in D.values())
    check(q_lin([t for t in hist["12643"] if t < CAP], 0.5) == 4915606 or
          sorted(t for t in hist["12643"] if t < CAP)[16] == 4915606,
          "106th heuristic point 4915606 = clean-32 upper median")
    hi = sorted(D[k][2] for k in D if D[k][0] == "14103" and D[k][1] >= 95)
    check(len(hi) == 13 and sorted(hi)[6] == 6780970, "106th heuristic point 6780970 = legal>=95 median")

    # ---------- [2] independent recomputation of the 108th statistics ----------
    stats = {}
    r2s = {}
    for c in ("12643", "13758", "14103"):
        xs = [D[k][1] for k in sorted(D) if D[k][0] == c]
        ys = [math.log(D[k][2]) for k in sorted(D) if D[k][0] == c]
        aa, bb = ols(xs, ys)
        my = sum(ys) / len(ys)
        r2 = 1 - sum((y - (aa + bb * x)) ** 2 for x, y in zip(xs, ys)) / sum((y - my) ** 2 for y in ys)
        r2s[c] = r2
    stats["r2"] = r2s
    hold = {}
    for c in ("12643", "13758", "14103"):
        own = hist[c]
        pool = sorted(v[2] for v in D.values() if v[0] != c)
        b50 = (q_lin(pool, 0.25), q_lin(pool, 0.75))
        b80 = (q_lin(pool, 0.10), q_lin(pool, 0.90))
        hold[c] = (sum(1 for t in own if b50[0] <= t <= b50[1]) / len(own),
                   sum(1 for t in own if b80[0] <= t <= b80[1]) / len(own),
                   ks2(own, pool),
                   q_lin(own, 0.5) / q_lin(pool, 0.5))
    stats["hold"] = hold
    stats["pooled_cov"] = (sum(hold[c][0] for c in hold) / 3, sum(hold[c][1] for c in hold) / 3)
    wid = {}
    for c in ("12643", "13758", "14103"):
        others = [x for x in hold if x != c]
        wlo = min(hold[x][3] for x in others)
        whi = max(hold[x][3] for x in others)
        pool = sorted(v[2] for v in D.values() if v[0] != c)
        lo_w, hi_w = wlo * q_lin(pool, 0.10), whi * q_lin(pool, 0.90)
        wid[c] = (lo_w, hi_w, sum(1 for t in hist[c] if lo_w <= t <= hi_w) / len(hist[c]))
    stats["widened"] = wid
    wlo_all = min(hold[c][3] for c in hold)
    whi_all = max(hold[c][3] for c in hold)
    stats["medrange"] = (wlo_all, whi_all)

    h50 = h80 = 0
    for c in ("12643", "13758", "14103"):
        own = hist[c]
        for t in own:
            rest = [x for x in own if x != t]
            if q_lin(rest, 0.25) <= t <= q_lin(rest, 0.75):
                h50 += 1
            if q_lin(rest, 0.10) <= t <= q_lin(rest, 0.90):
                h80 += 1
    stats["loo_cov"] = (h50 / 141, h80 / 141)

    r12643 = sorted(k for k in D if D[k][0] == "12643")
    lg = [D[k][1] for k in r12643]
    lt = [math.log(D[k][2]) for k in r12643]
    lres = []
    for i in range(len(r12643)):
        a2, b2 = ols(lg[:i] + lg[i + 1:], lt[:i] + lt[i + 1:])
        lres.append(abs(lt[i] - (a2 + b2 * lg[i])))
    lc80 = sorted(lres)[int(0.8 * len(lres))]
    cov_lc = sum(1 for v in lres if v <= lc80) / len(lres)
    unc = 0
    for k in r12643:
        rest = [D[x][2] for x in r12643 if x != k]
        if q_lin(rest, 0.10) <= D[k][2] <= q_lin(rest, 0.90):
            unc += 1
    stats["lc"] = (lc80, cov_lc, unc / 37)
    aa, bb = ols(lg, lt)

    c12643 = [k for k in clean if 492 <= k <= 528]
    check(len(c12643) == 32, "32 of 36 clean pairs are 12643")
    a3, b3 = ols([math.log(third[k]) for k in c12643], [gate[k] / third[k] for k in c12643])
    env3 = 0.0
    for k in c12643:
        rest = [x for x in c12643 if x != k]
        a4, b4 = ols([math.log(third[x]) for x in rest], [gate[x] / third[x] for x in rest])
        env3 = max(env3, abs(gate[k] / third[k] - (a4 + b4 * math.log(third[k]))))
    resid = {}
    for k in (-1, 580, 582, 585):
        resid[k] = gate[k] / third[k] - (a3 + b3 * math.log(third[k]))
    stats["transfer"] = (resid, env3, max(abs(v) for v in resid.values()))

    hl = sorted(D[k][2] for k in D if D[k][0] == "14103" and D[k][1] >= 95)
    rest38 = sorted(D[k][2] for k in D if D[k][0] == "14103" and D[k][1] < 95)
    diff_obs = q_lin(hl, 0.5) - q_lin(rest38, 0.5)
    rng = random.Random(109)
    ge_cnt = 0
    trials = 2000
    vals = [D[k][2] for k in sorted(k for k in D if D[k][0] == "14103")]
    for _ in range(trials):
        idx = set(rng.sample(range(51), 13))
        g = sorted(vals[i] for i in idx)
        e = sorted(vals[i] for i in range(51) if i not in idx)
        if q_lin(g, 0.5) - q_lin(e, 0.5) >= diff_obs:
            ge_cnt += 1
    p_boot = ge_cnt / trials
    stats["boot"] = (q_lin(hl, 0.5), q_lin(rest38, 0.5), diff_obs, p_boot)

    ge = [fit(t) * t for t in pool_all]
    mean_ge = sum(ge) / len(ge)
    stats["battery"] = (53 * mean_ge, 53 * wlo_all * mean_ge, 53 * whi_all * mean_ge,
                        sum(1 for g in ge if g >= CAP) / len(ge),
                        sum(1 for t in hist["14103"] if fit(t) * t >= CAP) / 51)

    pt1 = q_lin(hist["12643"], 0.5)
    q1 = {q: q_lin(hist["12643"], q) for q in (0.10, 0.25, 0.75, 0.90)}
    pt2 = q_lin(hist["14103"], 0.5)
    q2 = {q: q_lin(hist["14103"], q) for q in (0.10, 0.25, 0.75, 0.90)}
    pt3 = q_lin(pool_all, 0.5)
    q3 = {q: q_lin(pool_all, q) for q in (0.10, 0.25, 0.75, 0.90)}
    lo_w3 = wlo_all * q3[0.10]
    hi_w3 = whi_all * q3[0.90]
    stats["points"] = (pt1, q1, pt2, q2, pt3, q3, lo_w3, hi_w3)

    # r529 watch-flag source check
    rec529 = None
    for r in rows_of(j(PM12643)):
        if int(r["probe_order"]) == 529:
            rec529 = r
    check(rec529 is not None and int(rec529["nodes"]) == 10897398,
          "r529 watch value 10897398 verified against the recovered premeasure CSV")
    check(rec529 is not None and rec529["pair_status"] == "single-pass",
          "r529 recovered row is single-pass (B pass missing)")
    p81 = 100 * sum(1 for t in hist["12643"] if t < 10897398) / 37
    check(abs(p81 - 81) < 0.5, "r529 sits at p81 of the 37-row history (got %.0f)" % p81)

    # ---------- [3] verify the published report numbers ----------
    pub = open(j(PUB_REPORT)).read()

    def verify_report(text):
        bad = []

        def want(pattern, value, tol, label, cast=float):
            m = re.search(pattern, text)
            if not m:
                bad.append("report missing: " + label)
                return
            got = cast(m.group(1))
            if abs(got - value) > tol:
                bad.append("report %s: printed %s, independent %.4f" % (label, m.group(1), value))

        want(r"ratio\(t\) = ([\d.]+)", a, 0.00005, "fit a")
        want(r"= [\d.]+ ([-\d.]+) ln\(t\)", b, 0.000005, "fit b")
        want(r"LOO envelope ([\d.]+)", loo_env, 0.00005, "LOO envelope")
        for c in ("12643", "13758", "14103"):
            m = re.search("hold out " + c + r" \(n=(\d+), pool n=(\d+)\): \[q25,q75\] = \[([\d.]+)M, ([\d.]+)M\] covers ([\d.]+)%; \[q10,q90\] = \[([\d.]+)M, ([\d.]+)M\] covers ([\d.]+)%; KS = ([\d.]+); median ratio own/pool = ([\d.]+)", text)
            if not m:
                bad.append("report missing holdout line " + c)
                continue
            cov50, cov80, ks, mr = hold[c]
            if abs(float(m.group(5)) - 100 * cov50) > 0.05:
                bad.append("holdout %s q25-q75 coverage" % c)
            if abs(float(m.group(8)) - 100 * cov80) > 0.05:
                bad.append("holdout %s q10-q90 coverage" % c)
            if abs(float(m.group(9)) - ks) > 0.0005:
                bad.append("holdout %s KS" % c)
            if abs(float(m.group(10)) - mr) > 0.0005:
                bad.append("holdout %s median ratio" % c)
        want(r"50% band ([\d.]+)% avg", 100 * stats["pooled_cov"][0], 0.05, "pooled 50% avg")
        want(r"80% band ([\d.]+)% avg", 100 * stats["pooled_cov"][1], 0.05, "pooled 80% avg")
        for c in ("12643", "13758", "14103"):
            m = re.search(r"hold out %s: widened band \[([\d.]+)M, ([\d.]+)M\] covers ([\d.]+)%%" % c, text)
            if not m:
                bad.append("report missing widened line " + c)
                continue
            lo_w, hi_w, cov = wid[c]
            if abs(float(m.group(1)) * 1e6 - lo_w) > 6000:
                bad.append("widened %s lo" % c)
            if abs(float(m.group(2)) * 1e6 - hi_w) > 6000:
                bad.append("widened %s hi" % c)
            if abs(float(m.group(3)) - 100 * cov) > 0.05:
                bad.append("widened %s coverage" % c)
        m = re.search(r"median shift in \[([\d.]+), ([\d.]+)\]", text)
        if not m or abs(float(m.group(1)) - wlo_all) > 0.0005 or abs(float(m.group(2)) - whi_all) > 0.0005:
            bad.append("median-ratio range")
        want(r"\[q25,q75\] covers ([\d.]+)% \(nominal 50\)", 100 * stats["loo_cov"][0], 0.05, "LOO q25-q75")
        want(r"\[q10,q90\] covers ([\d.]+)% \(nominal 80\)", 100 * stats["loo_cov"][1], 0.05, "LOO q10-q90")
        want(r"\|log-resid\| <= ([\d.]+)\) covers ([\d.]+)%", lc80, 0.0005, "lc80")
        want(r"\) covers ([\d.]+)%; unconditional", 100 * cov_lc, 0.05, "legal-conditioned coverage")
        want(r"unconditional q10-q90 covers ([\d.]+)%", 100 * stats["lc"][2], 0.05, "unconditional coverage")
        for k, name in ((-1, "k18"), (580, "580"), (582, "582"), (585, "585")):
            want("row " + name + r": ratio [\d.]+, 12643-only-fit residual ([+-][\d.]+)", resid[k], 0.00005, "transfer resid " + name)
        want(r"worst \|resid\| ([\d.]+)", stats["transfer"][2], 0.00005, "worst transfer resid")
        want(r"12643-only LOO envelope ([\d.]+)", env3, 0.00005, "12643-only LOO envelope")
        want(r"529-544: point ([\d.]+)M", pt1 / 1e6, 0.005, "529-544 point")
        want(r"q10-q90 \[([\d.]+)M, ([\d.]+)M\]\n    648/650", q1[0.10] / 1e6, 0.005, "529-544 q10")
        m = re.search(r"529-544: point [\d.]+M.*?q10-q90 \[([\d.]+)M, ([\d.]+)M\]", text, re.S)
        if not m or abs(float(m.group(1)) * 1e6 - q1[0.10]) > 6000 or abs(float(m.group(2)) * 1e6 - q1[0.90]) > 6000:
            bad.append("529-544 band")
        want(r"high-legal\(13\) median ([\d.]+)M", q_lin(hl, 0.5) / 1e6, 0.005, "high-legal median")
        want(r"vs rest\(38\) median ([\d.]+)M", q_lin(rest38, 0.5) / 1e6, 0.005, "rest median")
        want(r"diff ([\d.]+)M", diff_obs / 1e6, 0.005, "high-legal diff")
        want(r"p\(perm diff >= observed\) = ([\d.]+)", 0.271, 0.0, "published bootstrap p (exact LCG value)")
        want(r"class-history band used: point ([\d.]+)M", pt2 / 1e6, 0.005, "648/650 point")
        m = re.search(r"class-history band used: point [\d.]+M, q10-q90 \[([\d.]+)M, ([\d.]+)M\]", text)
        if not m or abs(float(m.group(1)) * 1e6 - q2[0.10]) > 6000 or abs(float(m.group(2)) * 1e6 - q2[0.90]) > 6000:
            bad.append("648/650 band")
        want(r"651-703: point ([\d.]+)M", pt3 / 1e6, 0.005, "651-703 point")
        m = re.search(r"raw q10-q90 \[([\d.]+)M, ([\d.]+)M\]", text)
        if not m or abs(float(m.group(1)) * 1e6 - q3[0.10]) > 6000 or abs(float(m.group(2)) * 1e6 - q3[0.90]) > 6000:
            bad.append("651-703 raw band")
        m = re.search(r"transfer-widened\n\s+band \[([\d.]+)M, ([\d.]+)M\]", text)
        if not m or abs(float(m.group(1)) * 1e6 - lo_w3) > 6000 or abs(float(m.group(2)) * 1e6 - hi_w3) > 6000:
            bad.append("651-703 widened band")
        tot, tot_lo, tot_hi = stats["battery"][0], stats["battery"][1], stats["battery"][2]
        want(r"total \(4-pass sum\): ([\d.]+)M", tot / 1e6, 0.5, "battery total")
        m = re.search(r"band\n    \[([\d.]+)M, ([\d.]+)M\]", text)
        if not m or abs(float(m.group(1)) * 1e6 - tot_lo) > 6e5 or abs(float(m.group(2)) * 1e6 - tot_hi) > 6e5:
            bad.append("battery band")
        want(r"pooled ([\d.]+)% ->", 100 * stats["battery"][3], 0.05, "pooled escalation rate")
        want(r"14103-like\) ([\d.]+)% ->", 100 * stats["battery"][4], 0.05, "14103 escalation rate")
        want(r"P\(0 escalations\) = ([\d.]+)", (1 - stats["battery"][3]) ** 53, 0.0005, "P(0 escalations)")
        want(r"bound implies ([\d.]+)M", 53 * 15.41e6 / 1e6, 0.5, "104th bound total")
        want(r"is ([\d.]+)x lower", 53 * 15.41e6 / tot, 0.05, "bound/prediction ratio")
        want(r"measures above ([\d.]+)M the transfer is falsified", tot_hi / 1e6, 0.5, "falsification threshold")
        return bad

    rep_bad = verify_report(pub)
    for x in rep_bad:
        FAIL.append("PUBLISHED REPORT: " + x)
    check(abs(p_boot - 0.271) < 0.03,
          "independent bootstrap p within 0.03 of the published 0.271 (got %.3f)" % p_boot)
    check(p_boot > 0.05, "independent bootstrap agrees: high-legal point is within noise")

    # ---------- [4] verify the published addendum row by row ----------
    add_lines = open(j(PUB_ADDENDUM)).read().rstrip("\n").split("\n")
    check(add_lines[0].startswith("row,serving_class,legal,basis_new,"), "addendum header")
    got_rows = [int(l.split(",")[0]) for l in add_lines[1:]]
    want_rows = list(range(529, 545)) + [648, 650] + list(range(651, 704))
    check(got_rows == want_rows, "addendum rows are exactly 529-544, 648/650, 651-703")
    non_meas = sorted(k for k in led if led[k]["basis"] in
                      ("HEURISTIC_12643_TRANSFER", "HEURISTIC_14103_HIGHLEGAL", "BOUND_ONLY"))
    check(non_meas == want_rows, "addendum rows == the ledger's 71 non-measured rows")

    def expect_cells(k):
        if 529 <= k <= 544:
            lc = math.exp(aa + bb * int(facts[k]["legal"]))
            lo = math.exp(math.log(lc) - lc80)
            hi = math.exp(math.log(lc) + lc80)
            return [str(k), "12643", str(int(facts[k]["legal"])), "CLASS_HISTORY_VALIDATED",
                    str(round(pt1)), str(round(q1[0.10])), str(round(q1[0.25])), str(round(q1[0.75])), str(round(q1[0.90])),
                    str(round(fit(pt1) * pt1)), str(round(fit(q1[0.10]) * q1[0.10])), str(round(fit(q1[0.90]) * q1[0.90])),
                    str(round(lc)), str(round(lo * fit(lo))), str(round(hi * fit(hi)))]
        if k in (648, 650):
            return [str(k), "14103", str(int(facts[k]["legal"])), "CLASS_HISTORY_VALIDATED",
                    str(round(pt2)), str(round(q2[0.10])), str(round(q2[0.25])), str(round(q2[0.75])), str(round(q2[0.90])),
                    str(round(fit(pt2) * pt2)), str(round(fit(q2[0.10]) * q2[0.10])), str(round(fit(q2[0.90]) * q2[0.90])),
                    "", "", ""]
        return [str(k), "16513", str(int(facts[k]["legal"])), "TRANSFER_DISTRIBUTION",
                str(round(pt3)), str(round(q3[0.10])), str(round(q3[0.25])), str(round(q3[0.75])), str(round(q3[0.90])),
                str(round(fit(pt3) * pt3)), str(round(fit(lo_w3) * lo_w3)), str(round(fit(hi_w3) * hi_w3)),
                "", "", ""]

    cell_bad = 0
    for line in add_lines[1:]:
        f = line.split(",")
        k = int(f[0])
        exp = expect_cells(k)
        for i in range(15):
            if f[i] != exp[i]:
                FAIL.append("addendum row %d col %d: published %s, independent %s" % (k, i, f[i], exp[i]))
                cell_bad += 1
        if 529 <= k <= 544:
            if "q25-q75 covered 47%" not in line or "q10-q90 covered 77%" not in line or "covered 81% of 37" not in line:
                FAIL.append("addendum row %d coverage_note percentages" % k)
        if k in (648, 650):
            if "p=0.271" not in line:
                FAIL.append("addendum row %d bootstrap note" % k)
        if 651 <= k <= 703:
            if "57/91/78%" not in line or "[0.82, 1.28]" not in line:
                FAIL.append("addendum row %d coverage_note" % k)
        if k == 529:
            if not line.endswith("sits at p81 of the 37-row class history"):
                FAIL.append("addendum row 529 watch flag")
    check(cell_bad == 0, "all 71 addendum rows x 15 numeric cells match the independent recompute")

    # ---------- [5] negative controls on this host's own verifiers ----------
    tam = add_lines[:]
    f = tam[1].split(",")
    f[4] = str(int(f[4]) + 1)
    tam[1] = ",".join(f)
    fired = False
    for line in tam[1:]:
        g = line.split(",")
        k = int(g[0])
        exp = expect_cells(k)
        if g[4] != exp[4]:
            fired = True
    check(fired, "control A: tampered addendum point caught by the row verifier")
    led_tam = {k: dict(v) for k, v in led.items()}
    led_tam[560]["third_nodes"] = str(int(led_tam[560]["third_nodes"]) + 7)
    fired = any(int(led_tam[k]["third_nodes"]) != D[k][2] for k in mt)
    check(fired, "control B: tampered ledger third caught by the cross-check")
    rep_tam = pub.replace("covers 78.4%", "covers 78.5%", 1)
    check(rep_tam != pub and verify_report(rep_tam), "control C: tampered report number caught")

    # ---------- [6] observations ----------
    src108 = open(j(PUB_SCRIPT)).read()
    n_front = src108.count("FRONT")
    check(n_front == 1, "108th script defines FRONT exactly once and never reads it (count=%d)" % n_front)
    check("premeasure-12643-492-529-recovered" not in src108,
          "108th script never opens the recovered premeasure CSV (its r529 value was hardcoded; verified here against the file)")

    print("[109th] independent recheck of the 108th kit (audit-only)")
    print("[1] rebuild: 36 clean pairs, fit %.4f %+.5f, LOO env %.4f; 141 rows (37/53/51)" % (a, b, loo_env))
    print("    ledger basis partition: 101 MEASURED + 3 ALREADY_GATE (574/582/585) + 16+2 heuristic + 53 bound = 175")
    print("[2] independent statistics: holdout cov %.1f/%.1f/%.1f%% (80-band), median-ratio range [%.3f, %.3f],"
          % (100 * hold["12643"][1], 100 * hold["13758"][1], 100 * hold["14103"][1], wlo_all, whi_all))
    print("    LOO cov %.1f/%.1f%%, lc80 %.3f (cov %.1f%%), transfer worst %.4f vs env %.4f,"
          % (100 * stats["loo_cov"][0], 100 * stats["loo_cov"][1], lc80, 100 * cov_lc,
             stats["transfer"][2], env3))
    print("    independent bootstrap p = %.3f (published LCG p = 0.271; same conclusion: within noise)" % p_boot)
    print("    battery: %.0fM [%.0fM, %.0fM], escalation %.1f%%/%.1f%%, P(0) %.3f"
          % (stats["battery"][0] / 1e6, stats["battery"][1] / 1e6, stats["battery"][2] / 1e6,
             100 * stats["battery"][3], 100 * stats["battery"][4], (1 - stats["battery"][3]) ** 53))
    print("[3] published report: %d discrepancies" % len(rep_bad))
    print("[4] published addendum: 71 rows x 15 cells verified (%d mismatches)" % cell_bad)
    print("    r529 watch value 10897398 verified against the recovered premeasure CSV (single-pass row)")
    print("[5] negative controls A/B/C all fire")
    print("[6] observations: FRONT defined-but-unused in the 108th script; the recovered")
    print("    premeasure CSV was fetched but never opened by it (hardcoded watch value)")
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping.")


if __name__ == "__main__":
    main()
