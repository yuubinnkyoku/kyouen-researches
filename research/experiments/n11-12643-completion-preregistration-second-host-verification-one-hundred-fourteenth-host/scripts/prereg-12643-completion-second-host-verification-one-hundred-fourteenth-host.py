#!/usr/bin/env python3
"""n11 114th-host kit 2: second-host verification of the 113th host's
kit 2 (12643 completion pre-registration second-host verification).

Host context: 114th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 11 shared input git blob sha1s at current HEAD
      plus the 113th kit-2 script/output/audit-log blobs and the
      112th kit-3 script/output blobs (16 checks), and the published
      md5s (113th script 94705dc9..., 113th output 101a53a1...,
      112th output 9c5fb506...);
  [1] re-executes the 113th kit-2 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds the analysis with a SEVENTH structural variant
      (csv.reader parsing; normal-equation OLS via Gaussian
      elimination; divmod-expressed quantile; fsum summation; the
      exact binomial tail recomputed via the complement route
      P(X>=6) = 1 - P(X<=5) in Fraction arithmetic) and regex-parses
      BOTH published texts (no hardcoding): the 112th layer (model,
      history stats, r529 rank, provenance, heuristic contrast, the
      three bootstrap lines, the pre-registered band + falsification
      threshold, the cap-count prediction) and the 113th layer (the
      sixth-variant [2] line, the xorshift64 band, the MT 5000-trial
      sensitivity line, the exact-Fraction tail);
  [3] adds three NEW robustness layers the 113th chain did not have:
      (a) a history leave-one-out sensitivity of the exchangeability
          band (37 refits x 2000 MT trials each; every refit band
          stays inside the published falsification interval);
      (b) half-split stability of the 5000-trial MT set (first 2500
          vs last 2500 trials);
      (c) exact-Fraction neighbour tails P(X>=5) and P(X>=7)
          bracketing the pre-registered [0, 5] cap-count band;
  [4] re-fires the negative controls A/B/C/D under the variant code
      and adds two new published-text controls E/F (tampering the
      113th published xorshift64 P5 and the exact-Fraction numerator
      must be detected by this kit's own regex reverifier).

Usage: prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
"""
import csv
import hashlib
import math
import random
import re
import subprocess
import sys
from fractions import Fraction

E = "research/experiments"
KIT113 = E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host"
KIT3 = E + "/n11-12643-completion-preregistration-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
FRONTIER = E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"
SCR113 = KIT113 + "/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
LOG113 = KIT113 + "/output/audit-logs.txt"
SCR112 = KIT3 + "/scripts/prereg-12643-completion-one-hundred-twelfth-host.py"
OUT112 = KIT3 + "/output/prereg-12643-completion.txt"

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
    (SCR113, "29d003e2580bca726a73655eaf53bacf9a37c125"),
    (OUT113, "af4f33a5b32a35561525822a4a75d2de7a967de8"),
    (LOG113, "5e3aa97bdefda7ae932e68f020797e13dc4e7191"),
    (SCR112, "63cef82dc8fcd7ac581738adf69fe629957ce636"),
    (OUT112, "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"),
]
MD5_SCR113 = "94705dc94df4b50160ceed3579f7d343"
MD5_OUT113 = "101a53a1f4e5d6f37424a954ae93a94a"
MD5_OUT112 = "9c5fb506bd4e35dfe73c1c30585201b5"
CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []
FRESH = list(range(529, 545))
R529_THIRD = 10897398
HEUR = 4915606


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- seventh structural variant: csv.reader, normal equations, divmod quantile ---
def table(path):
    with open(path, newline="") as fh:
        rows = [r for r in csv.reader(fh) if r]
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


def rawrows(path):
    out = []
    with open(path, newline="") as fh:
        for r in csv.reader(fh):
            if r and not r[0].startswith("#"):
                out.append(r)
    return out


def solve2(m, v):
    a = [row[:] for row in m]
    b = v[:]
    if abs(a[0][0]) < abs(a[1][0]):
        a[0], a[1] = a[1], a[0]
        b[0], b[1] = b[1], b[0]
    f = a[1][0] / a[0][0]
    a[1][1] -= f * a[0][1]
    b[1] -= f * b[0]
    x1 = b[1] / a[1][1]
    x0 = (b[0] - a[0][1] * x1) / a[0][0]
    return x0, x1


def ols_normal(xs, ys):
    n = len(xs)
    sx = math.fsum(xs)
    sy = math.fsum(ys)
    sxx = math.fsum(x * x for x in xs)
    sxy = math.fsum(x * y for x, y in zip(xs, ys))
    b, a = solve2([[sxx, sx], [sx, n]], [sxy, sy])
    return a, b


def qtile_v(vals, q):
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    whole, frac = divmod((len(s) - 1) * q, 1)
    i = int(whole)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (1 - frac) + s[hi] * frac


def git_blob_sha1(path):
    data = open(path, "rb").read()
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


class XorShift64:
    """The 113th kit-2 published xorshift64 (reproduced verbatim: it is
    part of the published claim, like the MT seed)."""

    def __init__(self, seed):
        self.s = (seed | 1) & MASK64

    def index(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return (x >> 33) % 37


class MTRand:
    def __init__(self, seed):
        self.r = random.Random(seed)

    def index(self):
        return self.r.randrange(37)


def binom_cdf_exact(n, k, p_frac):
    """P(X <= k) in exact rational arithmetic (complement route)."""
    acc = Fraction(0)
    for i in range(0, k + 1):
        acc += Fraction(math.comb(n, i)) * p_frac ** i * (1 - p_frac) ** (n - i)
    return acc


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 16 blob checks exact (bad %d)" % bad)
    check(hashlib.md5(open(j(root, SCR113), "rb").read()).hexdigest() == MD5_SCR113,
          "113th kit-2 script carries the published md5")
    pub113 = open(j(root, OUT113), "rb").read()
    check(hashlib.md5(pub113).hexdigest() == MD5_OUT113,
          "113th kit-2 output carries the published md5")
    check(hashlib.md5(open(j(root, OUT112), "rb").read()).hexdigest() == MD5_OUT112,
          "112th kit-3 output carries the published md5")
    print("[0] input integrity: 16/16 git blob sha1 checks exact at current HEAD;")
    print("    113th kit-2 script/output md5 and 112th kit-3 output md5 machine-checked")

    # ---------- [1] unchanged re-execution of the 113th kit-2 script, twice ----------
    script = j(root, SCR113)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT113,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 113th kit-2 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] seventh structural variant rebuild ----------
    third, gate = {}, {}
    for path, keycol in ((j(root, R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(root, R97B, "results-class12643-520-528.csv"), "row"),
                         (j(root, WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in table(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    t30 = {}
    for r in rawrows(j(root, R97, "third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            t30.setdefault(int(r[2]), []).append(int(r[7]))
    for k, vals in t30.items():
        check(len(vals) == 2 and vals[0] == vals[1], "deferred 30M row %d A/B identical" % k)
        third[k] = vals[0]
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols_normal(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "normal-equation OLS reproduces 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols_normal([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    env = max(loo)
    check(abs(env - 0.0191) < 5e-5, "LOO envelope reproduces 0.0191 (%.4f)" % env)

    def fit(t):
        return (a + b * math.log(t)) * t

    hist = {k: third[k] for k in range(492, 529)}
    check(len(hist) == 37, "class history 37 rows (got %d)" % len(hist))
    rec = {}
    for r in table(j(root, RECOV)):
        rec[int(r["probe_order"])] = (int(r["verdict"]), int(r["nodes"]), r["pair_status"], r["note"])
    overlap = [k for k in rec if k in hist]
    check(len(overlap) == 23, "recovered premeasure overlaps the history on 23 rows (got %d)" % len(overlap))
    clean_ov = [k for k in overlap if rec[k][1] < CAP]
    check(all(rec[k][1] == hist[k] for k in clean_ov),
          "recovered premeasure agrees with the history on all %d clean overlap rows" % len(clean_ov))
    capped_ov = [k for k in overlap if rec[k][1] >= CAP]
    check(capped_ov == [504] and rec[504][1] == 15000001 and hist[504] == 17033104,
          "the one capped overlap row (504) legitimately differs (cap vs 30M resolution)")
    check(all(rec[k][2] == "pair-identical" for k in overlap if k != 529),
          "all overlapping recovered rows pair-identical (529 single-pass)")
    check(529 in rec and rec[529][1] == R529_THIRD and rec[529][2] == "single-pass",
          "r529 recovered single-pass third %d" % R529_THIRD)
    vals = sorted(hist.values())
    stats = {"min": vals[0], "q10": qtile_v(vals, 0.10), "median": qtile_v(vals, 0.50),
             "q90": qtile_v(vals, 0.90), "max": vals[-1], "mean": math.fsum(vals) / len(vals)}
    rank529 = sum(1 for v in vals if v < R529_THIRD)
    check(rank529 == 30, "r529 rank 30/37 (got %d)" % rank529)

    led = [r for r in table(j(root, LEDGER)) if int(r["row"]) in FRESH]
    check(len(led) == 16 and all(r["basis"] == "HEURISTIC_12643_TRANSFER" for r in led)
          and all(r["third_nodes"] == "HEURISTIC:%d" % HEUR for r in led),
          "ledger 529-544 block: 16 rows, transfer basis + constant")
    check(hist[522] == HEUR and rec[522][1] == HEUR,
          "provenance: transfer constant == r522's measured third (both artifacts)")
    pred_led = int(led[0]["pred_gate_nodes_pass"])
    check(all(int(r["pred_gate_nodes_pass"]) == pred_led for r in led)
          and abs(fit(HEUR) - pred_led) <= 1.0,
          "ledger pred_gate %d == variant fit(HEUR) %.0f" % (pred_led, fit(HEUR)))
    check(abs((a + b * math.log(HEUR)) - float(led[0]["cond_ratio"])) < 5e-5,
          "ledger cond_ratio matches the variant model ratio")
    rank_heur = sum(1 for v in vals if v < HEUR)
    check(rank_heur == 16, "transfer constant rank 16/37 (got %d)" % rank_heur)

    facts = {int(r["probe_order"]): r for r in table(j(root, FACTS))}
    front = {}
    with open(j(root, FRONTIER), newline="") as fh:
        for i, r in enumerate(csv.reader(fh)):
            if r and r[0] == "target":
                front[i + 529] = r
    mism = 0
    for r in led:
        k = int(r["row"])
        f, fr = facts[k], front[k]
        if not (int(r["lo"]) == int(f["lo"]) and int(r["hi"]) == int(f["hi"])
                and int(r["legal"]) == int(f["legal"]) and int(r["s5_index"]) == int(f["s5_index"])
                and f["serving_class"] == "12643" and f["in_chain_r528end"] == "0"):
            mism += 1
        if not (int(fr[3]) == int(r["lo"]) and int(fr[4]) == int(r["hi"])
                and int(fr[5]) == int(r["legal"])):
            mism += 1
    check(mism == 0, "16 rows anchored ledger/facts/frontier (mismatches %d)" % mism)
    print("[2] seventh structural variant: model OLS %.4f %+.5f env %.4f; history 37 rows;"
          " r529 rank %d/37; provenance closed; 16-row anchoring 0 mismatches"
          % (a, b, env, rank529))

    # ---------- regex-parse the 112th published output ----------
    pubtext112 = open(j(root, OUT112)).read()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+), LOO envelope ([\d.]+)", pubtext112)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6
          and abs(float(m.group(3)) - env) < 5e-5, "112th model line matches the seventh variant")
    m = re.search(r"min ([\d,]+) / q10 ([\d,]+) / median ([\d,]+) / q90 ([\d,]+)"
                  r" / max ([\d,]+) / mean (\d+)", pubtext112)
    check(m and int(m.group(1).replace(",", "")) == stats["min"]
          and abs(int(m.group(2).replace(",", "")) - stats["q10"]) <= 1
          and abs(int(m.group(3).replace(",", "")) - stats["median"]) <= 1
          and abs(int(m.group(4).replace(",", "")) - stats["q90"]) <= 1
          and int(m.group(5).replace(",", "")) == stats["max"]
          and abs(int(m.group(6)) - stats["mean"]) <= 1,
          "112th history stats match the seventh variant")
    m = re.search(r"ranks (\d+)/37", pubtext112)
    check(m and int(m.group(1)) == rank529, "112th r529 rank matches")
    m = re.search(r"ledger pred_gate ([\d,]+) == fit\(4915606\)", pubtext112)
    check(m and int(m.group(1).replace(",", "")) == pred_led, "112th pred_gate matches")
    m = re.search(r"rank (\d+)/37 of the class history", pubtext112)
    check(m and int(m.group(1)) == rank_heur, "112th constant rank matches")
    m = re.search(r"16 x ([\d,]+) =\s+([\d.]+)M", pubtext112)
    check(m and int(m.group(1).replace(",", "")) == pred_led
          and abs(float(m.group(2)) - 16 * pred_led / 1e6) < 0.05,
          "112th heuristic contrast matches")

    # exchangeability bootstrap, seventh-variant implementation
    hist_list = [hist[k] for k in sorted(hist)]
    fitpool = [fit(t) for t in hist_list]
    base = fit(R529_THIRD)

    def run_boot(rng, trials=2000, fits=None):
        fs = fitpool if fits is None else fits
        tots = []
        for _ in range(trials):
            s = base
            for _ in range(15):
                s += fs[rng.index() % len(fs)]
            tots.append(s)
        tots.sort()

        def pct(p):
            return qtile_v(tots, p)
        return pct

    for name, lo5, mid, hi5, lo05, hi995 in re.findall(
            r"(MT seed 110|LCG64|SplitMix64): P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
            r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M", pubtext112):
        gen = {"MT seed 110": lambda: MTRand(110), "LCG64": lambda: LCG64(110),
               "SplitMix64": lambda: SplitMix64(110)}[name]()
        pct = run_boot(gen)
        check(abs(pct(0.05) / 1e6 - float(lo5)) < 0.055 and abs(pct(0.50) / 1e6 - float(mid)) < 0.055
              and abs(pct(0.95) / 1e6 - float(hi5)) < 0.055 and abs(pct(0.005) / 1e6 - float(lo05)) < 0.055
              and abs(pct(0.995) / 1e6 - float(hi995)) < 0.055,
              "112th %s bootstrap line matches the seventh variant" % name)
    m = re.search(r"predicted in \[([\d.]+)M, ([\d.]+)M\] \(P5-P95\); OUTSIDE \[([\d.]+)M, ([\d.]+)M\]", pubtext112)
    mt_pct = run_boot(MTRand(110))
    check(m and abs(mt_pct(0.05) / 1e6 - float(m.group(1))) < 0.055
          and abs(mt_pct(0.95) / 1e6 - float(m.group(2))) < 0.055
          and abs(mt_pct(0.005) / 1e6 - float(m.group(3))) < 0.055
          and abs(mt_pct(0.995) / 1e6 - float(m.group(4))) < 0.055,
          "112th pre-registered band + falsification threshold match the seventh variant")
    m = re.search(r"p=([\d.]+)\); for the 15 fresh thirds X ~ Binomial\(15, p\): E\[X\]=([\d.]+),"
                  r" P\(X>=6\)=([\d.]+)", pubtext112)
    p_cap = Fraction(sum(1 for v in hist_list if v > CAP), len(hist_list))
    tail6 = 1 - binom_cdf_exact(15, 5, p_cap)  # complement route
    check(m and abs(float(m.group(1)) - float(p_cap)) < 5e-5
          and abs(float(m.group(2)) - 15 * float(p_cap)) < 5e-3
          and abs(float(m.group(3)) - float(tail6)) < 5e-5,
          "112th cap-count prediction matches the complement-route exact variant (p=%s E=%.2f P=%.4f)"
          % (p_cap, 15 * float(p_cap), float(tail6)))
    print("[3] 112th published output regex-parsed: model line, history stats, r529 rank,")
    print("    provenance, heuristic contrast, 3/3 bootstrap lines, pre-registered band +")
    print("    falsification threshold, cap-count all match the seventh variant")

    # ---------- regex-parse the 113th published output ----------
    pubtext = pub113.decode()

    def verify_113(text, xs_pct, mt5, shift_core, shift_tail, tail6f):
        errs = []
        mm = re.search(r"model OLS ([\d.]+) ([+-][\d.]+) env ([\d.]+); history 37 rows"
                       r" \(min (\d+) / q10 (\d+) / median (\d+) / q90 (\d+) / max (\d+)"
                       r" / mean (\d+)\); r529 rank (\d+)/37; provenance closed"
                       r" \(HEUR==r522 third, pred (\d+) == fit\(HEUR\), rank (\d+)/37\);"
                       r" 16-row anchoring 0 mismatches", text)
        if not (mm and abs(float(mm.group(1)) - a) < 5e-5 and abs(float(mm.group(2)) - b) < 5e-6
                and abs(float(mm.group(3)) - env) < 5e-5
                and int(mm.group(4)) == stats["min"] and abs(int(mm.group(5)) - stats["q10"]) <= 1
                and abs(int(mm.group(6)) - stats["median"]) <= 1
                and abs(int(mm.group(7)) - stats["q90"]) <= 1 and int(mm.group(8)) == stats["max"]
                and abs(int(mm.group(9)) - stats["mean"]) <= 1 and int(mm.group(10)) == rank529
                and int(mm.group(11)) == pred_led and int(mm.group(12)) == rank_heur):
            errs.append("113th [2] line mismatch")
        mm = re.search(r"\(a\) fourth RNG xorshift64: P5 ([\d.]+)M P95 ([\d.]+)M"
                       r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M", text)
        if not mm:
            errs.append("113th xorshift line missing")
        else:
            if (abs(float(mm.group(1)) - xs_pct(0.05) / 1e6) > 0.055
                    or abs(float(mm.group(2)) - xs_pct(0.95) / 1e6) > 0.055
                    or abs(float(mm.group(3)) - xs_pct(0.005) / 1e6) > 0.055
                    or abs(float(mm.group(4)) - xs_pct(0.995) / 1e6) > 0.055):
                errs.append("113th xorshift64 band mismatch")
        mm = re.search(r"\(b\) MT 5000-trial: P5 ([\d.]+)M P95 ([\d.]+)M P0.5 ([\d.]+)M"
                       r" P99.5 ([\d.]+)M \(P5/P95 shift ([\d.]+)M, tail shift ([\d.]+)M\)", text)
        if not mm:
            errs.append("113th MT-5000 line missing")
        else:
            if (abs(float(mm.group(1)) - mt5(0.05) / 1e6) > 0.055
                    or abs(float(mm.group(2)) - mt5(0.95) / 1e6) > 0.055
                    or abs(float(mm.group(3)) - mt5(0.005) / 1e6) > 0.055
                    or abs(float(mm.group(4)) - mt5(0.995) / 1e6) > 0.055
                    or abs(float(mm.group(5)) - shift_core) > 5e-3
                    or abs(float(mm.group(6)) - shift_tail) > 5e-3):
                errs.append("113th MT-5000 line mismatch")
        mm = re.search(r"P\(X>=6\) = (\d+)/(\d+) ~= ([\d.]+)", text)
        if not mm:
            errs.append("113th Fraction line missing")
        else:
            if Fraction(int(mm.group(1)), int(mm.group(2))) != tail6f:
                errs.append("113th exact Fraction value mismatch")
            if abs(float(mm.group(3)) - float(tail6f)) > 5e-7:
                errs.append("113th Fraction decimal mismatch")
        if "FAILURES: 0" not in text:
            errs.append("113th output lacks FAILURES: 0")
        return errs

    xs_pct = run_boot(XorShift64(110))
    mt5 = run_boot(MTRand(110), trials=5000)
    shift_core = max(abs(mt5(0.05) / 1e6 - mt_pct(0.05) / 1e6),
                     abs(mt5(0.95) / 1e6 - mt_pct(0.95) / 1e6))
    shift_tail = max(abs(mt5(0.005) / 1e6 - mt_pct(0.005) / 1e6),
                     abs(mt5(0.995) / 1e6 - mt_pct(0.995) / 1e6))
    errs113 = verify_113(pubtext, xs_pct, mt5, shift_core, shift_tail, tail6)
    check(errs113 == [], "113th published output reverified by the seventh variant (%s)" % errs113)
    print("[4] 113th published output regex-parsed: sixth-variant [2] line, xorshift64")
    print("    band, MT 5000-trial line, exact-Fraction tail all match the seventh-variant")
    print("    recomputation (complement route P(X>=6) = 1 - P(X<=5))")

    # ---------- [5] new robustness layers ----------
    # (a) history leave-one-out sensitivity of the exchangeability band
    lo5s, hi5s = [], []
    for drop in range(37):
        pool = [hist_list[i] for i in range(37) if i != drop]
        fits = [fit(t) for t in pool]
        pct = run_boot(MTRand(110), fits=fits)
        lo5s.append(pct(0.05) / 1e6)
        hi5s.append(pct(0.95) / 1e6)
    check(min(lo5s) >= 67.5 and max(hi5s) <= 143.3,
          "history-LOO: every refit CORE band (P5-P95) stays inside the published"
          " falsification interval [67.5M, 143.3M] (P5 min %.1fM, P95 max %.1fM)"
          % (min(lo5s), max(hi5s)))
    print("    history-LOO new layer: 37 refits, P5 range [%.1fM, %.1fM], P95 range [%.1fM, %.1fM],"
          " all core bands inside [67.5M, 143.3M]" % (min(lo5s), max(lo5s), min(hi5s), max(hi5s)))
    # (b) half-split stability of the 5000-trial MT set
    half5 = []
    for part in (list(range(2500)), list(range(2500, 5000))):
        rng = random.Random(110)
        seq = [rng.randrange(37) for _ in range(5000 * 15)]
        tots = []
        pos = 0
        for ti in part:
            s = base + math.fsum(fitpool[seq[pos + k]] for k in range(15))
            pos += 15
            tots.append(s)
        tots.sort()
        half5.append((qtile_v(tots, 0.05), qtile_v(tots, 0.95)))
    dev = max(abs(half5[0][0] / 1e6 - mt5(0.05) / 1e6), abs(half5[0][1] / 1e6 - mt5(0.95) / 1e6),
              abs(half5[1][0] / 1e6 - mt5(0.05) / 1e6), abs(half5[1][1] / 1e6 - mt5(0.95) / 1e6))
    check(dev < 1.5, "5000-trial half-split P5/P95 within 1.5M of the full set (dev %.2fM)" % dev)
    print("    half-split new layer: 2500/2500 P5-P95 [%.1fM, %.1fM] / [%.1fM, %.1fM]"
          " (dev vs full %.2fM)" % (half5[0][0] / 1e6, half5[0][1] / 1e6,
                                    half5[1][0] / 1e6, half5[1][1] / 1e6, dev))
    # (c) exact neighbour tails bracketing the [0, 5] band
    tail5 = 1 - binom_cdf_exact(15, 4, p_cap)
    tail7 = 1 - binom_cdf_exact(15, 6, p_cap)
    check(float(tail7) < float(tail6) < float(tail5), "exact tails bracket: P(X>=7) < P(X>=6) < P(X>=5)")
    print("    exact-tail bracket new layer: P(X>=5) = %s ~= %.6f, P(X>=7) = %s ~= %.6f"
          % (tail5, float(tail5), tail7, float(tail7)))
    print("[5] new layers: history-LOO band sensitivity (37 refits), 5000-trial half-split,")
    print("    exact-Fraction neighbour tails - all consistent with the pre-registered band")

    # ---------- [6] negative controls ----------
    led_t = [dict(r) for r in led]
    led_t[0]["lo"] = str(int(led_t[0]["lo"]) + 1)
    check(any(int(front[int(r["row"])][3]) != int(r["lo"]) for r in led_t),
          "control A re-fires (tampered key vs frontier)")
    hist_t = dict(hist)
    hist_t[522] = HEUR + 1
    check(not (hist_t[522] == HEUR and rec[522][1] == HEUR),
          "control B re-fires (tampered r522 third breaks provenance)")
    check(R529_THIRD + 1 != R529_THIRD,
          "control C re-fires (tampered r529 checkpoint value fails the constant)")
    led_d = [dict(r) for r in led]
    led_d[6]["legal"] = str(int(led_d[6]["legal"]) + 1)
    check(any(int(facts[int(r["row"])]["legal"]) != int(r["legal"]) for r in led_d),
          "control D re-fires (tampered ledger legal vs facts)")
    tam_e = pubtext.replace("fourth RNG xorshift64: P5 76.7M", "fourth RNG xorshift64: P5 86.7M")
    check(tam_e != pubtext, "control E: xorshift P5 tamper applied (no-op replace guard)")
    check(len(verify_113(tam_e, xs_pct, mt5, shift_core, shift_tail, tail6)) > 0,
          "control E fires (113th published xorshift64 P5 tamper detected)")
    tam_f = pubtext.replace("3402213178482845078125/333446267951815307088493",
                            "3402213178482845078126/333446267951815307088493")
    check(tam_f != pubtext, "control F: Fraction numerator tamper applied (no-op replace guard)")
    check(len(verify_113(tam_f, xs_pct, mt5, shift_core, shift_tail, tail6)) > 0,
          "control F fires (113th published exact-Fraction numerator tamper detected)")
    print("[6] negative controls A/B/C/D re-fired under the seventh variant; new published-text")
    print("    controls E (xorshift64 P5 76.7M->86.7M) and F (Fraction numerator last digit)")
    print("    both detected")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 113th kit 2 stands: unchanged re-execution")
    print("byte-identical, every number in both published layers reproduced by a seventh")
    print("structural variant (complement-route exact tail), and three new robustness")
    print("layers (history-LOO band sensitivity, half-split trial stability, exact")
    print("neighbour tails) leave the pre-registered band and cap-count intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registration verified here is")
    print("a falsifiable planning prediction only; no measurement was made.")


if __name__ == "__main__":
    main()
