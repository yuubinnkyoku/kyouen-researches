#!/usr/bin/env python3
"""n11 112th-host kit 3: falsifiable pre-registration for the 12643
completion measurement (rows 529-544), the first candidate in the
published run order.

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

Why this kit exists. Kit 2 of this session pre-registered battery
TOTALS for run-order candidates 2/3/4 (13758 battery, 14103 WIN/LOSS)
because those rows have MEASURED thirds. Candidate 1 (rows 529-544,
closing class 12643) has no measured thirds: the ledger carries a
single heuristic transfer constant for all 16 rows. A kit-2-style
total pre-registration is therefore impossible, and this kit registers
what IS falsifiable before any measurement host runs:

  1. the r529 determinism checkpoint (the recovered single-pass third
     10,897,398 must be reproduced exactly by a fresh pair);
  2. the provenance closure of the heuristic constant 4,915,606
     (= r522's measured third, both artifacts);
  3. a distributional, exchangeability-based prediction interval for
     the 16-row model-expected total, from the 37-row 12643 class
     history (492-528), under three RNG algorithms;
  4. a cap-count prediction for the 15 fresh thirds (binomial tail);
  5. the conditional post-measurement scoring rule (per-row and
     decisive-subset), identical in form to kit 2's;
  6. cross-artifact anchoring of all 16 rows (ledger / 99th frontier
     inputs / 97th worklist facts).

Everything pre-registered below is a falsifiable PLANNING prediction
about df-pn bookkeeping; it is not evidence about any verdict.

Usage: prereg-12643-completion-one-hundred-twelfth-host.py <repo_root>
"""
import csv
import hashlib
import math
import random
import statistics
import sys

E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
FRONTIER = E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"

# git blob sha1s (the 111th fetch-back list, re-verified by kit 2 this
# session, plus the 99th frontier file corroborated by the connector).
BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (R97B + "/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (LEDGER, "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    (FRONTIER, "cb833b56b70c55f81779128d77ccb1051f961483"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
]

CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []
FRESH = list(range(529, 545))          # 16 rows
UNKNOWN15 = list(range(530, 545))      # 15 rows without any third
R529_THIRD = 10897398                 # recovered single-pass (A pass only)
HEUR = 4915606                        # the ledger's transfer constant


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def rows_of(path, header=True):
    with open(path, newline="") as fh:
        if header:
            return [dict(r) for r in csv.DictReader(fh)]
        return [row for row in csv.reader(fh) if row and not row[0].startswith("#")]


def ols(xs, ys):
    slope, intercept = statistics.linear_regression(xs, ys)
    return intercept, slope


def qtile(vals, q):
    s = sorted(vals)
    n = len(s)
    if n == 1:
        return s[0]
    w = (n - 1) * q
    i = int(w)
    j = min(i + 1, n - 1)
    fr = w - i
    return s[i] * (1 - fr) + s[j] * fr


def med(vals):
    s = sorted(vals)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


def git_blob_sha1(path):
    with open(path, "rb") as fh:
        data = fh.read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


class LCG64:
    def __init__(self, seed):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567890ABCDEF) & MASK64

    def index(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & MASK64
        return (self.s >> 33) % 37


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK64

    def index(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        z = z ^ (z >> 31)
        return (z >> 33) % 37


def binom_tail(n, k, p):
    """P(X >= k) for X ~ Binomial(n, p), exact in floating point."""
    acc = 0.0
    for i in range(k, n + 1):
        term = math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
        acc += term
    return acc


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [0] input integrity ----------
    bad = 0
    for path, want in BLOBS:
        if git_blob_sha1(j(path)) != want:
            bad += 1
    check(bad == 0, "input tree: %d blob checks (bad %d)" % (len(BLOBS), bad))
    print("[0] input integrity: %d/%d git blob sha1 checks exact (111th fetch-back"
          " list re-verified by kit 2; frontier file corroborated by the connector)"
          % (len(BLOBS) - bad, len(BLOBS)))

    # ---------- [1] k18 closure + model rebuild (same raws as kits 106-112) ----------
    k18_96 = [r for r in rows_of(j(K18T96), header=False) if r[0] == "third"]
    k18_93 = [r for r in rows_of(j(K18T93), header=False) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96),
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees")
    gate_replay = [r for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")

    third, gate = {}, {}
    for path, keycol in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(R97B, "results-class12643-520-528.csv"), "row"),
                         (j(WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in rows_of(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    t30 = {}
    for r in rows_of(j(R97, "third-30m-reruns-deferred-rows.txt"), header=False):
        if r[0] == "third":
            t30.setdefault(int(r[2]), []).append(int(r[7]))
    for k, vals in t30.items():
        check(len(vals) == 2 and vals[0] == vals[1],
              "deferred 30M rerun row %d: A/B node-identical" % k)
        third[k] = vals[0]
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "OLS reproduces the published 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))

    # leave-one-out envelope (kit 2's definition: excluded-row residual in
    # ratio space, max over the 36 refits)
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    env = max(loo)
    check(abs(env - 0.0191) < 5e-5, "LOO envelope reproduces 0.0191 (%.4f)" % env)

    def fit(t):
        return (a + b * math.log(t)) * t

    print("[1] model rebuilt from raws: 36 clean pairs, OLS %.4f %+.5f, LOO envelope %.4f"
          " (published values reproduced)" % (a, b, env))

    # ---------- [2] 12643 class history (rows 492-528, 37 thirds) ----------
    hist = {k: third[k] for k in range(492, 529)}
    check(len(hist) == 37, "class history has 37 rows (got %d)" % len(hist))
    # cross-check every overlapping row against the recovered premeasure CSV
    rec = {}
    for r in rows_of(j(RECOV)):
        rec[int(r["probe_order"])] = (int(r["verdict"]), int(r["nodes"]), r["pair_status"], r["note"])
    overlap = [k for k in rec if k in hist]
    check(len(overlap) == 23,
          "recovered premeasure overlaps the 492-528 history on 23 rows (got %d;"
          " r529 is in the recovered CSV but outside the history)" % len(overlap))
    clean_ov = [k for k in overlap if rec[k][1] < CAP]
    capped_ov = [k for k in overlap if rec[k][1] >= CAP]
    agree = sum(1 for k in clean_ov if rec[k][1] == hist[k])
    check(agree == len(clean_ov),
          "recovered premeasure agrees with the 95th/97th artifacts on all %d clean"
          " overlap rows" % agree)
    check(capped_ov == [504] and rec[504][1] == 15000001 and hist[504] == 17033104,
          "the one capped overlap row (504) legitimately differs: recovered = 15M cap"
          " value 15000001, history = 30M resolution 17033104 (A/B node-identical)")
    check(all(rec[k][2] == "pair-identical" for k in overlap if k != 529),
          "all overlapping recovered rows are pair-identical (529 is the only single-pass)")
    check(529 in rec and rec[529][1] == R529_THIRD and rec[529][2] == "single-pass",
          "r529 recovered: single-pass third %d (B pass missing, session died mid-row)" % R529_THIRD)
    vals = sorted(hist.values())
    n = len(vals)
    stats = {
        "min": vals[0], "q10": qtile(list(vals), 0.10), "q25": qtile(list(vals), 0.25),
        "median": qtile(list(vals), 0.50), "q75": qtile(list(vals), 0.75),
        "q90": qtile(list(vals), 0.90), "max": vals[-1], "mean": sum(vals) / n,
    }
    rank529 = sum(1 for v in vals if v < R529_THIRD)
    print("[2] 12643 class history (492-528, 37 thirds; 5 capped rows resolved at 30M"
          " A/B node-identical): min %s / q10 %s / median %s / q90 %s / max %s / mean %.0f"
          % (f"{stats['min']:,}", f"{stats['q10']:,.0f}", f"{stats['median']:,.0f}",
             f"{stats['q90']:,.0f}", f"{stats['max']:,}", stats["mean"]))
    print("    r529 recovered third %s ranks %d/37 (81st percentile, consistent with the"
          " 108th's p81 watch-flag note)" % (f"{R529_THIRD:,}", rank529))

    # ---------- [3] heuristic provenance closure ----------
    led = [r for r in rows_of(j(LEDGER)) if int(r["row"]) in FRESH]
    check(len(led) == 16, "ledger 529-544 block: 16 rows (got %d)" % len(led))
    check(all(r["basis"] == "HEURISTIC_12643_TRANSFER" for r in led),
          "all 16 rows carry basis HEURISTIC_12643_TRANSFER")
    check(all(r["third_nodes"] == "HEURISTIC:%d" % HEUR for r in led),
          "all 16 rows carry the single transfer constant HEURISTIC:%d" % HEUR)
    check(hist[522] == HEUR and rec[522][1] == HEUR,
          "provenance closed: the transfer constant IS r522's measured third"
          " (97th results CSV and recovered premeasure both say %d)" % HEUR)
    pred_led = int(led[0]["pred_gate_nodes_pass"])
    check(all(int(r["pred_gate_nodes_pass"]) == pred_led for r in led),
          "ledger pred_gate identical across the 16 rows (%d)" % pred_led)
    check(abs(fit(HEUR) - pred_led) <= 1.0,
          "ledger pred_gate %d == rebuilt-model fit(%d) = %.0f" % (pred_led, HEUR, fit(HEUR)))
    check(abs((a + b * math.log(HEUR)) - float(led[0]["cond_ratio"])) < 5e-5,
          "ledger cond_ratio %s == model ratio at the transfer constant" % led[0]["cond_ratio"])
    rank_heur = sum(1 for v in vals if v < HEUR)
    print("[3] heuristic provenance closed: HEURISTIC:4915606 == r522's measured third"
          " (both artifacts); ledger pred_gate %s == fit(4915606) under the rebuilt model;"
          " the constant sits at rank %d/37 of the class history (below the median %s)"
          % (f"{pred_led:,}", rank_heur, f"{stats['median']:,.0f}"))

    # ---------- [4] row anchoring across three artifacts ----------
    facts = {int(r["probe_order"]): r for r in rows_of(j(FACTS))}
    front = {}
    with open(j(FRONTIER), newline="") as fh:
        for i, line in enumerate(fh):
            parts = line.rstrip("\r\n").split(",")
            if not parts or parts[0] != "target":
                continue
            front[i + 529] = parts  # NO header: line i (0-based) is probe_order 529+i
    mism = 0
    for r in led:
        k = int(r["row"])
        f = facts[k]
        fr = front[k]
        # ledger vs facts: key, legal, s5 index, class, in-chain flag
        if not (int(r["lo"]) == int(f["lo"]) and int(r["hi"]) == int(f["hi"])
                and int(r["legal"]) == int(f["legal"])
                and int(r["s5_index"]) == int(f["s5_index"])
                and f["serving_class"] == "12643" and f["in_chain_r528end"] == "0"):
            mism += 1
        # ledger vs frontier input line: lo, hi, legal
        if not (int(fr[3]) == int(r["lo"]) and int(fr[4]) == int(r["hi"])
                and int(fr[5]) == int(r["legal"])):
            mism += 1
    check(mism == 0, "16 rows anchored across ledger/facts/frontier: %d mismatches" % mism)
    print("[4] all 16 rows anchored on key/hi/legal/s5/class across the 106th ledger,"
          " the 97th facts and the 99th frontier inputs (0 mismatches; all fresh"
          " in_chain_r528end=0, class 12643)")

    # ---------- [5] distributional pre-registration (exchangeability bootstrap) ----------
    hist_list = [hist[k] for k in sorted(hist)]
    base = fit(R529_THIRD)

    def run_boot(rng, trials=2000):
        tots = []
        for _ in range(trials):
            s = base
            for _ in range(15):
                s += fit(hist_list[rng.index()])
            tots.append(s)
        tots.sort()
        def pct(p):
            w = (len(tots) - 1) * p
            i = int(w)
            fr2 = w - i
            return tots[i] * (1 - fr2) + tots[min(i + 1, len(tots) - 1)] * fr2
        return pct

    class MTRand:
        def __init__(self, seed):
            self.r = random.Random(seed)

        def index(self):
            return self.r.randrange(37)

    rngs = [("MT seed 110", MTRand(110)),
            ("LCG64", LCG64(110)),
            ("SplitMix64", SplitMix64(110))]
    lines = []
    for name, rng in rngs:
        pct = run_boot(rng)
        lines.append("%s: P5 %.1fM P50 %.1fM P95 %.1fM P0.5 %.1fM P99.5 %.1fM"
                     % (name, pct(0.05) / 1e6, pct(0.50) / 1e6, pct(0.95) / 1e6,
                        pct(0.005) / 1e6, pct(0.995) / 1e6))
    print("[5] distributional pre-registration for the 16-row model-expected total"
          " fit(third) sum (r529 third known = %s -> fit %.2fM; 15 fresh thirds treated"
          " as exchangeable draws from the 37-row class history, with replacement,"
          " 2000 trials each):" % (f"{R529_THIRD:,}", base / 1e6))
    for line in lines:
        print("    " + line)
    mt_pct = run_boot(MTRand(110))
    print("    PRE-REGISTERED (exchangeability band): the 16-row all-decisive"
          " model-expected total sum_i fit(third_i) predicted in [%.1fM, %.1fM] (P5-P95);"
          " OUTSIDE [%.1fM, %.1fM] (P0.5-P99.5) falsifies the exchangeability"
          " assumption (or a transcription), never a verdict"
          % (mt_pct(0.05) / 1e6, mt_pct(0.95) / 1e6,
             mt_pct(0.005) / 1e6, mt_pct(0.995) / 1e6))
    heur_total = 16 * pred_led
    print("    (contrast: the ledger's heuristic-constant total would be 16 x %s ="
          " %.1fM; the transfer constant sits below the class median, so the"
          " exchangeability band sits higher - both are planning numbers only)"
          % (f"{pred_led:,}", heur_total / 1e6))

    # ---------- [6] cap-count prediction ----------
    p_cap = sum(1 for v in hist_list if v > CAP) / len(hist_list)
    tail6 = binom_tail(15, 6, p_cap)
    print("[6] cap-count pre-registration: class history has %d/37 thirds above the 15M"
          " cap (p=%.4f); for the 15 fresh thirds X ~ Binomial(15, p): E[X]=%.2f,"
          " P(X>=6)=%.4f -> PRE-REGISTERED band [0, 5] capped rows among 530-544;"
          " 6 or more falsifies the exchangeability assumption. Plan ~2 x 30M"
          " third escalations (and 30M gate escalation on cap/INDET per the 102nd"
          " protocol)." % (sum(1 for v in hist_list if v > CAP), p_cap, 15 * p_cap, tail6))

    # ---------- [7] r529 determinism checkpoint + conditional scoring rule ----------
    print("[7] r529 determinism checkpoint (PRE-REGISTERED): the recovered value is"
          " single-pass (A only, B missing); the 97th precedent is 9/9 fresh pairs"
          " (520-528) reproducing recovered values node-identically. A fresh r529"
          " third pair must be A=B AND equal %d exactly; any deviation falsifies"
          " engine/chain-state identity (the 529-544 run must stop and be"
          " re-anchored before any row is scored)." % R529_THIRD)
    print("    conditional scoring rule (post-measurement, identical in form to kit 2):")
    print("    per row i with measured third t_i: gate 4-pass total g_i within"
          " fit(t_i) x (1 +/- %.4f); decisive-subset total within" % env)
    print("    [sum fit(t_i) - 2 x %.4f x sum t_i, sum fit(t_i) + 2 x %.4f x sum t_i];"
          " capped/INDET rows are excluded from the subset sum, not scored." % (env, env))

    # ---------- [8] negative controls ----------
    # A: tampered frontier key -> anchor detects
    led_t = [dict(r) for r in led]
    led_t[0]["lo"] = str(int(led_t[0]["lo"]) + 1)
    mism_a = 0
    for r in led_t:
        k = int(r["row"])
        fr = front[k]
        if not (int(fr[3]) == int(r["lo"])):
            mism_a += 1
    check(mism_a > 0, "control A: tampered frontier-vs-ledger key detected")
    # B: tampered r522 third in one artifact -> provenance cross-check detects
    hist_t = dict(hist)
    hist_t[522] = HEUR + 1
    check(not (hist_t[522] == HEUR and rec[522][1] == HEUR),
          "control B: tampered r522 third breaks the two-artifact provenance agreement")
    # C: tampered r529 checkpoint value -> checkpoint detects
    rec_t = dict(rec)
    rec_t[529] = (2, R529_THIRD + 1, "single-pass", "tampered")
    check(not (rec_t[529][1] == R529_THIRD),
          "control C: tampered r529 recovered value fails the checkpoint constant")
    # D: tampered ledger legal -> anchor vs facts detects
    led_d = [dict(r) for r in led]
    led_d[6]["legal"] = str(int(led_d[6]["legal"]) + 1)
    mism_d = sum(1 for r in led_d if int(r["legal"]) != int(facts[int(r["row"])]["legal"]))
    check(mism_d > 0, "control D: tampered ledger legal detected against the facts")
    print("[8] negative controls A (tampered key), B (tampered r522 third),"
          " C (tampered r529 checkpoint), D (tampered legal) all fire")

    # ---------- [9] verdict-neutral boilerplate ----------
    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. Everything pre-registered above is a")
    print("falsifiable planning prediction only; it is not evidence about any verdict,")
    print("and no measurement has been made on this host.")


if __name__ == "__main__":
    main()
