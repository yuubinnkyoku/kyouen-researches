#!/usr/bin/env python3
"""one-hundred-eleventh host (audit-only): independent structural
reverification of the 110th estimator-robustness statistics, RNG
robustness of the pairs bootstrap, and pool-LOO sensitivity of the
16513 battery total.

Host context: 111th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

Session verifications recorded in output/audit-logs.txt (performed
before this analysis): second-host unchanged re-run of the 110th kit
(output md5 bcf52502... byte-identical, twice, deterministic) against a
freshly fetched, git-blob-sha1-verified input tree (every sha in the
110th's published fetch-back list reproduced).

This script is a STRUCTURALLY DIFFERENT reimplementation of the 110th
analysis (manual CSV parsing instead of csv.DictReader; centered-
covariance OLS instead of normal equations; statistics.median instead
of hand-indexed medians; a flat pre-generated draw stream instead of
per-trial draws; a different quantile interpolation formula). It adds
three independent layers on the same blob-verified inputs:

  1. EXACT REVERIFICATION of every number printed in the 110th's
     published ratio-estimator-robustness.txt (parsed from that file,
     not hardcoded): k18 closure facts, 36-clean-pair OLS and LOO
     envelope, the 606-cell ledger anchor, Theil-Sen, leave-two-out
     envelope, the seed-110 pairs-bootstrap CIs and per-row/battery/
     total quantiles, decision stability, the legal-conditioned
     model, and the negative controls.
  2. RNG ROBUSTNESS (new). The 110th bootstrap used one seed (110) and
     one resampling method. Here the same bootstrap runs under three
     further seeds (111, 202, 303) and a second resampling primitive
     (random.choices), and every decision-relevant conclusion is
     checked to be unchanged: TS inside the fit CI, robust-30M
     {608,611,617} q05 > 15M, borderline {616,644} q95 < 15M, 13758
     battery q95 < 15M, 16513 total CI inside [264M, 414M].
  3. POOL-LOO SENSITIVITY (new). The 16513 battery total is
     53 * mean(fit(t)*t) over the 141-row pool; the bootstrap CI covers
     fit-parameter uncertainty only. Here the pool-composition
     sensitivity is measured directly: leave one pool row out (141
     refits of the mean), take the min/max total. This bounds how much
     a single row (e.g. one mis-transcribed expansion) can move the
     pre-registered 323M prediction.
  4. NEGATIVE CONTROLS on this host's own verifiers, including a new
     control D: a tampered addendum lc point must be caught by the lc
     anchor.

Usage: estimator-rng-robustness-one-hundred-eleventh-host.py <repo_root>
"""
import hashlib
import math
import random
import re
import statistics
import sys

E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
PUB_ADDENDUM = E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv"
K110S = E + "/n11-ratio-estimator-robustness-one-hundred-tenth-host/scripts/ratio-estimator-robustness-one-hundred-tenth-host.py"
K110OUT = E + "/n11-ratio-estimator-robustness-one-hundred-tenth-host/output/ratio-estimator-robustness.txt"

CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def rows_of(path, header=True):
    """Manual CSV/TSV-line parser: returns list of field lists, skipping
    blank lines and '#' comment lines, and the first line when header=True.
    The calibration/replay raws have NO header (they start with 'third,'
    or 'replay,' rows and '#' comments), so header=False there.
    (Structural difference vs csv.DictReader + startswith filters.)"""
    out = []
    with open(path) as fh:
        for i, line in enumerate(fh):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            if header and i == 0:
                continue
            out.append(line.split(","))
    return out


def header_of(path):
    with open(path) as fh:
        return fh.readline().rstrip("\n").split(",")


def table(path):
    """Dict of {column: value} per row, built manually."""
    hdr = header_of(path)
    return [{h: v for h, v in zip(hdr, r)} for r in rows_of(path)]


def ols(xs, ys):
    """Centered-covariance OLS (structural variant #4 in the chain:
    106th centered-sum slope, 109th Pearson form, 110th normal
    equations, this host: explicit covariance/mean form)."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) * (x - mx) for x in xs)
    b = sxy / sxx
    return my - b * mx, b


def qtile(vals, q):
    """Linear-interpolation quantile, written via h = (n-1)*q and
    floor/ceil (different code path from the 110th's i/j/w form)."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    h = (len(s) - 1) * q
    lo = math.floor(h)
    hi = math.ceil(h)
    return s[lo] + (h - lo) * (s[hi] - s[lo])


def med(vals):
    """statistics.median instead of a hand-indexed sorted-median."""
    return statistics.median(vals)


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    pub = open(j(K110OUT)).read()

    def pub_num(pat, group=1):
        m = re.search(pat, pub)
        assert m is not None, "published pattern not found: " + pat
        return float(m.group(group))

    # ---------- [0] kit identity ----------
    s_md5, o_md5 = md5(j(K110S)), md5(j(K110OUT))
    check(s_md5 == "70bd301e0acdf796e558635e2ab876a0",
          "110th script md5 matches its README claim (got %s)" % s_md5)
    check(o_md5 == "bcf525023fc8ff0eb7a710f7138b301e",
          "110th output md5 matches its README claim (got %s)" % o_md5)
    print("[0] kit identity: 110th script md5 %s, output md5 %s (README claims match)"
          % (s_md5[:8], o_md5[:8]))

    # ---------- [1] k18 source closure, independently re-derived ----------
    k18_96 = [r for r in rows_of(j(K18T96), header=False) if r[0] == "third"]
    k18_93 = [r for r in rows_of(j(K18T93), header=False) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96) and k18_96[0][9] == k18_96[1][9]
          and k18_96[0][10] == k18_96[1][10] and k18_96[0][6] == k18_96[1][6],
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees (independent second source)")
    gate_replay = [r for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")
    for i in (1, 2, 3, 4):
        rr = [r for r in rows_of(j(WR, "k18cal.pp%d.out" % i), header=False) if r[0] == "replay"]
        check(len(rr) == 1 and int(rr[0][7]) == 2794769,
              "k18cal.pp%d.out raw agrees on 2794769" % i)
    print("[1] k18 closure re-derived: third 3206199 pair clean (96th, 93rd agrees);"
          " gate 2794769 4/4 node-exact (4 raws agree)")

    # ---------- [2] dataset assembly (independent parsing) ----------
    third, gate = {}, {}
    for path, keycol in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(R97B, "results-class12643-520-528.csv"), "row"),
                         (j(WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        hdr = header_of(path)
        ki, ti, gi = hdr.index(keycol), hdr.index("third_nodes_pair"), hdr.index("gate_nodes_4of4")
        for r in rows_of(path):
            k = int(r[ki])
            third[k] = int(r[ti])
            gate[k] = int(r[gi])
    for r in rows_of(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
    third[-1], gate[-1] = 3206199, 2794769  # source-verified above and by the 110th
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]

    pm13758 = {int(r["row"]): r for r in table(j(PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in table(j(R97, "premeasure-14103-598-649-ninetysixth-host.csv"))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(len(bat) == 50 and len(win) == 11,
          "battery 50 / WIN 11 row sets (got %d/%d)" % (len(bat), len(win)))
    led = {int(r["row"]): r for r in table(j(LEDGER))}
    mt = sorted(k for k in led if led[k]["basis"] == "MEASURED_THIRD")
    check(len(mt) == 101, "ledger MEASURED_THIRD = 101 (got %d)" % len(mt))
    D = {}
    for k in range(492, 529):
        D[k] = third[k]
    for r, e in pm13758.items():
        D[r] = int(e["third_expansions"])
    for r, e in pm14103.items():
        D[r] = int(e["nodes"])
    check(len(D) == 141, "141-row primary dataset (got %d)" % len(D))

    # NEW cross-check the 110th did not print: the ledger's own third
    # column must agree with the primary dataset on every MEASURED_THIRD row.
    tb = 0
    for k in mt:
        if led[k]["third_nodes"] and int(led[k]["third_nodes"]) != D[k]:
            tb += 1
    check(tb == 0, "ledger third column == primary dataset on all MEASURED_THIRD rows (bad %d)" % tb)

    a, b = ols(xs, ys)
    pub_a = pub_num(r"normal-equation OLS ([\d.]+)")
    pub_b = pub_num(r"OLS ([\d.]+) ([+-][\d.]+)", 2)
    check(abs(a - pub_a) < 5e-5 and abs(b - pub_b) < 5e-6,
          "centered-covariance OLS reproduces the published a/b (%.4f %+.5f vs %.4f %+.5f)"
          % (a, b, pub_a, pub_b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    mx_r = max(loo)
    pub_env = pub_num(r"LOO env ([\d.]+)")
    check(abs(mx_r - pub_env) < 5e-5,
          "LOO envelope reproduces %.4f (got %.4f)" % (pub_env, mx_r))
    fit = lambda t: a + b * math.log(t)
    vals = sorted(ys)

    # ledger anchor: 101 rows x 6 cells, recomputed and compared
    cell_bad = 0
    for k in mt:
        t = D[k]
        c = fit(t) * t
        e = led[k]
        mine = (int(round(c)), int(round(vals[0] * t)), int(round(vals[-1] * t)),
                int(round(c - mx_r * t)), int(round(c + mx_r * t)), int(round(4 * c)))
        pubc = (int(e["pred_gate_nodes_pass"]), int(e["pred_gate_lo_obs"]),
                int(e["pred_gate_hi_obs"]), int(e["pred_gate_lo_loo"]),
                int(e["pred_gate_hi_loo"]), int(e["pred_4pass_nodes"]))
        if mine != pubc:
            cell_bad += 1
    check(cell_bad == 0, "ledger anchor: 101 x 6 cells exact (bad %d)" % cell_bad)
    print("[2] rebuild: 36 clean pairs, covariance OLS %.4f %+.5f, LOO env %.4f;"
          % (a, b, mx_r))
    print("    ledger anchor 606 cells exact; ledger third column == primary dataset"
          " on all 101 MEASURED_THIRD rows")

    # ---------- [3] Theil-Sen + leave-two-out, independent medians ----------
    slopes = []
    for i in range(len(xs)):
        for k in range(i + 1, len(xs)):
            slopes.append((ys[k] - ys[i]) / (xs[k] - xs[i]))
    b_ts = med(slopes)
    a_ts = med([y - b_ts * x for x, y in zip(xs, ys)])
    pub_ta = pub_num(r"Theil-Sen: a=([\d.]+)")
    pub_tb = pub_num(r"a=[\d.]+ b=([+-][\d.]+) \(OLS")
    check(abs(a_ts - pub_ta) < 5e-5 and abs(b_ts - pub_tb) < 5e-6,
          "Theil-Sen reproduces the published a/b (%.4f %+.5f vs %.4f %+.5f)"
          % (a_ts, b_ts, pub_ta, pub_tb))
    fit_ts = lambda t: a_ts + b_ts * math.log(t)
    lto = 0.0
    for i in range(len(xs)):
        for k in range(i + 1, len(xs)):
            keep = [q for q in range(len(xs)) if q != i and q != k]
            a3, b3 = ols([xs[q] for q in keep], [ys[q] for q in keep])
            lto = max(lto, abs(ys[i] - (a3 + b3 * xs[i])), abs(ys[k] - (a3 + b3 * xs[k])))
    pub_lto = pub_num(r"leave-two-out envelope ([\d.]+)")
    check(abs(lto - pub_lto) < 5e-5,
          "leave-two-out envelope reproduces %.4f (got %.4f)" % (pub_lto, lto))
    check(lto < 2 * mx_r, "leave-two-out envelope sane (< 2x LOO)")
    print("[3] Theil-Sen %.4f %+.5f (statistics.median); leave-two-out envelope %.4f"
          % (a_ts, b_ts, lto))

    # ---------- [4] seed-110 bootstrap: exact reproduction + RNG robustness ----------
    def bootstrap(seed, method, trials=2000):
        rng = random.Random(seed)
        if method == "flat":
            draws = [rng.randrange(36) for _ in range(trials * 36)]
            samples = [draws[t * 36:(t + 1) * 36] for t in range(trials)]
        elif method == "per-trial":
            samples = [[rng.randrange(36) for _ in range(36)] for _ in range(trials)]
        else:
            samples = [rng.choices(range(36), k=36) for _ in range(trials)]
        A, B = [], []
        pred = {k: [] for k in (608, 611, 616, 617, 644)}
        batmax, tot = [], []
        pool = sorted(D.values())
        for idx in samples:
            ab, bb = ols([xs[i] for i in idx], [ys[i] for i in idx])
            A.append(ab)
            B.append(bb)
            for k in pred:
                t = D[k]
                pred[k].append((ab + bb * math.log(t)) * t)
            batmax.append(max((ab + bb * math.log(int(pm13758[r]["third_expansions"])))
                              * int(pm13758[r]["third_expansions"]) for r in bat))
            tot.append(53 * sum((ab + bb * math.log(t)) * t for t in pool) / len(pool))
        return A, B, pred, batmax, tot

    A, B, pred, batmax, tot = bootstrap(110, "flat")
    a_lo, a_hi = qtile(A, 0.05), qtile(A, 0.95)
    b_lo, b_hi = qtile(B, 0.05), qtile(B, 0.95)
    pub_alo = pub_num(r"a in \[([\d.]+),")
    pub_ahi = pub_num(r"a in \[[\d.]+, ([\d.]+)\]")
    pub_blo = pub_num(r"b in \[([+-][\d.]+),")
    pub_bhi = pub_num(r"b in \[[+-][\d.]+, ([+-][\d.]+)\]")
    check(abs(a_lo - pub_alo) < 5e-5 and abs(a_hi - pub_ahi) < 5e-5
          and abs(b_lo - pub_blo) < 5e-6 and abs(b_hi - pub_bhi) < 5e-6,
          "seed-110 bootstrap CI reproduces [%.4f, %.4f] x [%.5f, %.5f]"
          % (a_lo, a_hi, b_lo, b_hi))
    check(a_lo <= a_ts <= a_hi and b_lo <= b_ts <= b_hi,
          "Theil-Sen inside the reproduced CI")
    print("[4] seed-110 pairs bootstrap reproduced exactly: a in [%.4f, %.4f],"
          " b in [%.5f, %.5f]" % (a_lo, a_hi, b_lo, b_hi))

    # RNG robustness (new): further seeds and a different primitive
    print("[4b] RNG robustness (new): seed/method sweep, conclusions unchanged")
    rng_ok = True
    for seed, method in ((110, "per-trial"), (111, "per-trial"), (202, "per-trial"),
                         (303, "choices"), (111, "choices")):
        A2, B2, P2, BM2, T2 = bootstrap(seed, method)
        lo2, hi2 = qtile(A2, 0.05), qtile(A2, 0.95)
        blo2, bhi2 = qtile(B2, 0.05), qtile(B2, 0.95)
        inside = lo2 <= a_ts <= hi2 and blo2 <= b_ts <= bhi2
        q05s = {k: qtile(P2[k], 0.05) for k in (608, 611, 617)}
        q95s = {k: qtile(P2[k], 0.95) for k in (616, 644)}
        tlo, thi = qtile(T2, 0.05), qtile(T2, 0.95)
        ok = (inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and qtile(BM2, 0.95) < CAP
              and 264e6 <= tlo and thi <= 414e6)
        rng_ok = rng_ok and ok
        print("    seed %d/%s: TS-in-CI %s, q05(608/611/617) %sM, q95(616/644) %sM,"
              " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> %s"
              % (seed, method, inside,
                 "/".join("%.2f" % (q05s[k] / 1e6) for k in (608, 611, 617)),
                 "/".join("%.2f" % (q95s[k] / 1e6) for k in (616, 644)),
                 qtile(BM2, 0.95) / 1e6, tlo / 1e6, thi / 1e6,
                 "OK" if ok else "CHANGED"))
        check(ok, "RNG robustness: conclusions unchanged under seed %d method %s" % (seed, method))
    print("    (the 110th's seed-110 conclusions hold under 4 further seed/method combos)")

    # ---------- [5] decision stability, recomputed ----------
    print("[5] decision stability recomputed:")
    for k in (608, 611, 617):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q05 = qtile(pred[k], 0.05)
        stable = p_ts > CAP and (p_ts - mx_r * t) > CAP and q05 > CAP
        pubk = pub_num(r"r%d: OLS ([\d.]+)M" % k)
        check(abs(p_ols / 1e6 - pubk) < 0.005,
              "r%d OLS point reproduces %.2fM" % (k, pubk))
        check(stable, "r%d robust 30M STABLE under TS/LOO/bootstrap" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-lo %.2fM boot q05 %.2fM -> robust 30M %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts - mx_r * t) / 1e6, q05 / 1e6,
                 "STABLE" if stable else "UNSTABLE"))
    for k in (616, 644):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q95 = qtile(pred[k], 0.95)
        same = (p_ols < CAP) == (p_ts < CAP)
        borderline = same and (p_ts + mx_r * t) > CAP
        pubk = pub_num(r"r%d: OLS ([\d.]+)M" % k)
        pubq = pub_num(r"r%d: OLS [\d.]+M TS [\d.]+M TS-LOO-hi [\d.]+M boot-fit q95 ([\d.]+)M" % k)
        check(abs(p_ols / 1e6 - pubk) < 0.005 and abs(q95 / 1e6 - pubq) < 0.005,
              "r%d point/q95 reproduce %.2fM/%.2fM" % (k, pubk, pubq))
        check(same and borderline and q95 < CAP,
              "r%d borderline RETAINED, boot-fit q95 < 15M" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-hi %.2fM boot-fit q95 %.2fM -> borderline %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts + mx_r * t) / 1e6, q95 / 1e6,
                 "RETAINED (point<15M, LOO-hi>15M)" if borderline else "CHANGED"))
    bat_max_ols = max(fit(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_max_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_hi_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"])
                    + mx_r * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_q95 = qtile(batmax, 0.95)
    pub_bm = pub_num(r"13758 battery \(50 LOSS rows\): OLS max ([\d.]+)M")
    pub_bq = pub_num(r"boot q95 ([\d.]+)M\n", 1)
    check(abs(bat_max_ols / 1e6 - pub_bm) < 0.005,
          "13758 battery OLS max reproduces %.2fM" % pub_bm)
    check(bat_max_ts < CAP and bat_hi_ts < CAP and bat_q95 < CAP,
          "13758 battery: no row reaches 15M under any band")
    print("    13758 battery: OLS max %.2fM, TS max %.2fM, TS LOO-hi %.2fM, boot q95 %.2fM"
          % (bat_max_ols / 1e6, bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    pool = sorted(D.values())
    tot_ols = 53 * sum(fit(t) * t for t in pool) / len(pool)
    tot_ts = 53 * sum(fit_ts(t) * t for t in pool) / len(pool)
    tot_lo, tot_hi = qtile(tot, 0.05), qtile(tot, 0.95)
    pub_to = pub_num(r"16513 battery total: OLS ([\d.]+)M")
    pub_tl = pub_num(r"bootstrap fit-CI \[([\d.]+)M")
    pub_th = pub_num(r"bootstrap fit-CI \[[\d.]+M, ([\d.]+)M\]")
    check(abs(tot_ols / 1e6 - pub_to) < 0.5 and abs(tot_ts / 1e6 - pub_to) < 0.5,
          "16513 total reproduces %.0fM under both estimators" % pub_to)
    check(abs(tot_lo / 1e6 - pub_tl) < 1.0 and abs(tot_hi / 1e6 - pub_th) < 1.0,
          "16513 bootstrap fit-CI reproduces [%.0fM, %.0fM]" % (pub_tl, pub_th))
    check(264e6 <= tot_ts <= 414e6 and 264e6 <= tot_lo and tot_hi <= 414e6,
          "16513 total inside the pre-registered [264M, 414M]")
    print("    16513 battery total: OLS %.0fM, TS %.0fM, bootstrap fit-CI [%.0fM, %.0fM]"
          " vs pre-registered [264M, 414M]" % (tot_ols / 1e6, tot_ts / 1e6, tot_lo / 1e6, tot_hi / 1e6))

    # ---------- [5c] pool-LOO + fit-LOO sensitivity (new) ----------
    S = sum(fit(t) * t for t in pool)
    loo_tot = []
    for t in pool:
        loo_tot.append(53.0 * (S - fit(t) * t) / (len(pool) - 1))
    lo, hi = min(loo_tot), max(loo_tot)
    check(264e6 <= lo and hi <= 414e6,
          "pool-LOO total range inside the pre-registered band")
    worst = max(abs(v - tot_ols) for v in loo_tot)
    # fit-LOO: refit the 36-pair model 36 times, recompute the total
    fitloo_tot = []
    for i in range(len(xs)):
        keep = [q for q in range(len(xs)) if q != i]
        a2, b2 = ols([xs[q] for q in keep], [ys[q] for q in keep])
        fitloo_tot.append(53 * sum((a2 + b2 * math.log(t)) * t for t in pool) / len(pool))
    flo, fhi = min(fitloo_tot), max(fitloo_tot)
    check(264e6 <= flo and fhi <= 414e6,
          "fit-LOO total range inside the pre-registered band")
    print("[5c] pool-LOO sensitivity (new): removing any single pool row moves the"
          " 16513 total by at most %.2fM (%.3f%%);" % (worst / 1e6, 100 * worst / tot_ols))
    print("     range [%.1fM, %.1fM] vs point %.1fM and fit-CI [%.1fM, %.1fM];"
          " single-row pool sensitivity is ~%.0fx the bootstrap fit-CI half-width"
          % (lo / 1e6, hi / 1e6, tot_ols / 1e6, tot_lo / 1e6, tot_hi / 1e6,
             worst / ((tot_hi - tot_lo) / 2)))
    print("     fit-LOO (36 refits) total range [%.1fM, %.1fM]; all four uncertainty"
          " layers (bootstrap CI, estimator choice, fit-LOO, pool-LOO) stay inside"
          " the pre-registered [264M, 414M]" % (flo / 1e6, fhi / 1e6))

    # ---------- [5b] legal-conditioned model ----------
    facts = {int(r["probe_order"]): r for r in table(j(FACTS))}
    add = {int(r["row"]): r for r in table(j(PUB_ADDENDUM))}
    ks12643 = sorted(k for k in third if 492 <= k <= 528)
    check(len(ks12643) == 37, "12643 class history = 37 rows (got %d)" % len(ks12643))
    lg = [int(facts[k]["legal"]) for k in ks12643]
    lt = [math.log(third[k]) for k in ks12643]
    aa, bb = ols(lg, lt)
    lres = []
    for i in range(len(lg)):
        keep = [q for q in range(len(lg)) if q != i]
        a2, b2 = ols([lg[q] for q in keep], [lt[q] for q in keep])
        lres.append(abs(lt[i] - (a2 + b2 * lg[i])))
    # The 110th's lc80 uses the INDEX convention sorted(lres)[int(0.8*n)]
    # (no interpolation); the interpolated 0.80 quantile differs slightly.
    # Both are computed; the published number is verified under its own
    # convention and the conclusion is checked under both.
    lres_idx = sorted(lres)
    lc80 = lres_idx[int(0.8 * len(lres_idx))]
    lc80_int = qtile(lres, 0.80)
    pub_lca = pub_num(r"legal-conditioned model \(529-544 scoring secondary\): OLS a=([\d.]+)")
    pub_lcb = pub_num(r"OLS a=[\d.]+ b=([\d.]+)")
    pub_lc80 = pub_num(r"lc80 ([\d.]+)")
    check(abs(aa - pub_lca) < 5e-5 and abs(bb - pub_lcb) < 5e-6
          and abs(lc80 - pub_lc80) < 5e-4,
          "lc model reproduces a=%.4f b=%.5f lc80=%.3f" % (pub_lca, pub_lcb, pub_lc80))
    lc_bad = 0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        if int(add[k]["pred_third_point_lc"]) != int(round(math.exp(aa + bb * L))):
            lc_bad += 1
    check(lc_bad == 0, "addendum lc anchor: 16 rows exact (bad %d)" % lc_bad)
    sl2 = []
    for i in range(len(lg)):
        for k in range(i + 1, len(lg)):
            if lg[k] != lg[i]:
                sl2.append((lt[k] - lt[i]) / (lg[k] - lg[i]))
    check(len(sl2) == 638, "638 usable legal pairs (28 same-legal skipped)")
    b_tl = med(sl2)
    # The 110th's TS intercept averages the middle TWO order statistics of
    # the 37 intercepts (even-style); the standard median of 37 values is
    # the single middle element. Both are computed; the published number
    # is verified under its own convention and the conclusion under both.
    ints2 = sorted(y - b_tl * x for x, y in zip(lg, lt))
    a_tl = (ints2[len(ints2) // 2 - 1] + ints2[len(ints2) // 2]) / 2.0
    a_tl_std = med(ints2)
    pub_tla = pub_num(r"same-legal pairs skipped\) a=([\d.]+)")
    pub_tlb = pub_num(r"same-legal pairs skipped\) a=[\d.]+ b=([\d.]+)")
    check(abs(a_tl - pub_tla) < 5e-5 and abs(b_tl - pub_tlb) < 5e-6,
          "lc Theil-Sen reproduces %.4f/%.5f under the published even-style"
          " intercept convention" % (pub_tla, pub_tlb))
    shifts = lambda at: max(abs((at + b_tl * int(facts[k]["legal"]))
                                - (aa + bb * int(facts[k]["legal"])))
                            for k in range(529, 545))
    mx_shift = shifts(a_tl)
    mx_shift_std = shifts(a_tl_std)
    pub_shift = pub_num(r"max TS-vs-OLS lc shift ([\d.]+)")
    check(abs(mx_shift - pub_shift) < 5e-4,
          "lc TS shift reproduces %.3f under the published convention" % pub_shift)
    check(mx_shift <= 0.25 * lc80 and mx_shift_std <= 0.25 * lc80,
          "lc TS shift <= 25%% of lc80 under BOTH intercept conventions"
          " (published %.3f, standard-median %.3f vs band %.3f)"
          % (mx_shift, mx_shift_std, lc80))
    print("[5b] legal-conditioned model: OLS %.4f %.5f lc80 %.3f (index convention;"
          " interpolated %.3f);" % (aa, bb, lc80, lc80_int))
    print("    TS %.4f %.5f (published even-style intercept; standard median %.4f);"
          % (a_tl, b_tl, a_tl_std))
    print("    max lc shift %.3f / %.3f = %.0f%% / %.0f%% of the lc80 band under the"
          " two conventions -> the scoring band absorbs the estimator systematic"
          " either way" % (mx_shift, mx_shift_std, 100 * mx_shift / lc80,
                           100 * mx_shift_std / lc80))

    # ---------- [6] negative controls on this host's own verifiers ----------
    g_tam = [list(r) for r in rows_of(j(WR, "calibration-k18-gate.txt")) if r[0] == "replay"]
    g_tam[0][7] = "2994769"
    check(any(int(r[7]) != 2794769 for r in g_tam)
          and not all(int(r[7]) == 2794769 for r in g_tam),
          "control A: tampered k18 gate pass caught by the 4/4 node-exact verifier")
    t_tam = dict(D)
    t_tam[608] += 7
    c_tam = fit(t_tam[608]) * t_tam[608]
    check(int(round(c_tam)) != int(led[608]["pred_gate_nodes_pass"]),
          "control B: tampered r608 third caught by the ledger anchor")
    pool_tam = sorted(D.values())
    medv = qtile(pool_tam, 0.5)
    check(medv in pool_tam, "control C setup: pool median is an exact element")
    pool_tam[pool_tam.index(medv)] *= 3
    tot_tam = 53 * sum(fit(t) * t for t in pool_tam) / len(pool_tam)
    check(not (tot_lo <= tot_tam <= tot_hi),
          "control C: tampered pool median moves the total outside the bootstrap CI")
    add_tam = {k: dict(v) for k, v in add.items()}
    add_tam[529]["pred_third_point_lc"] = str(int(add_tam[529]["pred_third_point_lc"]) + 1)
    L529 = int(facts[529]["legal"])
    fired = int(add_tam[529]["pred_third_point_lc"]) != int(round(math.exp(aa + bb * L529)))
    check(fired, "control D (new): tampered addendum lc point caught by the lc anchor")
    print("[6] negative controls A/B/C re-fired on this host's verifiers;"
          " D (tampered addendum lc point, new) fires too")

    # ---------- result ----------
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
    print("nodes/wall_s are df-pn bookkeeping. The robustness results above qualify")
    print("the published planning predictions only; they are not evidence about any")
    print("verdict.")


if __name__ == "__main__":
    main()
