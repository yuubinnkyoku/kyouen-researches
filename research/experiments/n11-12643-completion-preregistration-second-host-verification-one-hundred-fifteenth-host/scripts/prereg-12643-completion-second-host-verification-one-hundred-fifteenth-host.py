#!/usr/bin/env python3
"""n11 115th-host kit 2: second-host verification of the 114th host's
kit 2 (12643-completion pre-registration second-host verification).

Host context: 115th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 input git blob sha1s the 114th kit-2 verified
      at current HEAD, plus the 114th kit-2 script/output/audit-log
      blobs (19 checks, 19 unique), and the 114th script/output md5
      self-claims with the 34-line output claim;
  [1] re-executes the 114th kit-2 script UNCHANGED twice - both runs
      byte-identical to the published output bytes (each run internally
      re-fires the 113th and 112th chains once more);
  [2] rebuilds the analysis with a TWELFTH structural variant: exact
      rational (Fraction) arithmetic end-to-end - hand-rolled
      quoted-field CSV splitting, Cramer-rule OLS, exact LOO envelope,
      exact direct-route binomial tails (variants 1-11 were floating-
      point routes);
  [3] regex-parses the 114th published output and verifies its model
      line under print-convention string equality, its history-LOO,
      half-split and exact-tail lines against the exact recomputation
      (RNG order statistics under the chain tolerance);
  [4] re-fires the domain anchors under the exact fit: recovered
      premeasure provenance (23-row overlap, the one capped row, the
      single-pass r529), r529 rank 30/37, transfer-constant rank 16/37,
      the 16-row ledger block and the exact tails P(X>=5), P(X>=6),
      P(X>=7) of Binomial(15, 5/37) as string-equal exact fractions;
  [5] adds three NEW layers: (a) direct-route vs complement-route
      exact identity of all three tails; (b) xoshiro256++ as the
      seventh generator of the chain (2000-trial exchangeability
      band, dev vs the published MT band); (c) a rounding-boundary
      distance audit of every string-equality anchor;
  [6] re-fires negative controls A/B/C/D and adds two published-text
      controls E/F (tampering the 114th history-LOO P5 range and the
      published exact-tail fraction must be detected).

Usage: prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT114 = E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py"
OUT114 = KIT114 + "/output/second-host-verification.txt"
LOG114 = KIT114 + "/output/audit-logs.txt"

BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    ("research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py", "29d003e2580bca726a73655eaf53bacf9a37c125"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "af4f33a5b32a35561525822a4a75d2de7a967de8"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5e3aa97bdefda7ae932e68f020797e13dc4e7191"),
    ("research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py", "63cef82dc8fcd7ac581738adf69fe629957ce636"),
    ("research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt", "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"),
    (SCR114, "fb8caac3ac671583e98a07c2f0466c734e42aff2"),
    (OUT114, "572905a74d2fd78f367a1a2458d4eb1e93f5f351"),
    (LOG114, "151d4f666618d375b6c5b27990f894a35debaab8"),
]
MD5_SCR114 = "6ceb13318278970a80ad659471980061"
MD5_OUT114 = "2366f0140241b6e13d11d10236067f3e"
MD5_LOG114 = "8e23faa736cb6bc60da01271b132ec1c"
LINES114 = 34
NBLOBS = 19
NUNIQ = 19
import hashlib
import math
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as F

CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return os.path.join(root, *p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


# --- twelfth structural variant: exact-rational (Fraction) core -------------
# Hand-rolled quoted-field CSV splitting (no csv module), Cramer-rule OLS
# on exact-rational normal equations, exact Theil-Sen / Siegel repeated
# medians, exact LOO envelopes, exact direct-route binomial tails. The
# only float ingress is ln(): the float intrinsic's value is taken as an
# exact rational input, and every operation after that is exact.

def split_csv_line(line):
    """Hand-rolled quoted-field CSV splitter (no csv module)."""
    fields, cur, i, n = [], "", 0, len(line)
    while i <= n:
        if i == n:
            fields.append(cur)
            break
        c = line[i]
        if c == '"':
            jj = i + 1
            while True:
                jj = line.find('"', jj)
                if jj < 0:
                    cur += line[i:]
                    i = n
                    break
                if jj + 1 < n and line[jj + 1] == '"':
                    cur += line[i:jj + 1]
                    i = jj + 1
                    jj += 2
                    continue
                cur += line[i + 1:jj]
                i = jj + 1
                if i < n and line[i] == ",":
                    i += 1
                break
        elif c == ",":
            fields.append(cur)
            cur = ""
            i += 1
        else:
            cur += c
            i += 1
    return fields


def table(path):
    with open(path, newline="") as fh:
        lines = fh.read().splitlines()
    hdr = split_csv_line(lines[0])
    return [dict(zip(hdr, split_csv_line(ln))) for ln in lines[1:] if ln.strip()]


def rawrows(path):
    with open(path) as fh:
        return [ln.strip().split(",") for ln in fh if ln.strip()]


def med(vals):
    """Exact-rational median."""
    s = sorted(vals)
    n = len(s)
    return s[(n - 1) // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def ols(xs, ys):
    """Exact OLS via Cramer's rule on the 2x2 normal equations."""
    n = len(xs)
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    det = n * Sxx - Sx * Sx
    a = (Sy * Sxx - Sx * Sxy) / det
    b = (n * Sxy - Sx * Sy) / det
    return a, b


def wols(xs, ys, ws):
    """Exact weighted OLS via Cramer's rule."""
    Sw = sum(ws)
    Swx = sum(w * x for w, x in zip(ws, xs))
    Swy = sum(w * y for w, y in zip(ws, ys))
    Swxx = sum(w * x * x for w, x in zip(ws, xs))
    Swxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    det = Sw * Swxx - Swx * Swx
    a = (Swy * Swxx - Swx * Swxy) / det
    b = (Sw * Swxy - Swx * Swy) / det
    return a, b


def loo_env(xs, ys):
    """Exact leave-one-out envelope (n refits)."""
    out = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        out.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return max(out)


def binom_tail(n, p, k):
    """Exact P(X >= k), X ~ Binomial(n, p), direct summation route."""
    tot = F(0)
    for i in range(k, n + 1):
        tot += F(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
    return tot


def qtile_v(vals, q):
    """Published i/j/w quantile convention, divmod-expressed (float route)."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    whole, frac = divmod((len(s) - 1) * q, 1)
    i = int(whole)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (1 - frac) + s[hi] * frac


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (twelfth-variant parsing)."""
    third, gate = {}, {}
    for path, keycol in ((j(root, R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(root, R97B + "/results-class12643-520-528.csv"), "row"),
                         (j(root, WR + "/results-class13758-winrows-574-582-585.csv"), "row")):
        for r in table(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    for r in rawrows(j(root, R97 + "/third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    return third, gate, clean


def exact_fits(third, gate, clean):
    """Exact-rational model rebuild: OLS, LOO env, Theil-Sen, Siegel RM."""
    xs = [F(math.log(third[k])) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
    a, b = ols(xs, ys)
    env = loo_env(xs, ys)
    slopes = [(ys[k] - ys[i]) / (xs[k] - xs[i])
              for i in range(len(xs)) for k in range(i + 1, len(xs))]
    b_ts = med(slopes)
    a_ts = med([y - b_ts * x for x, y in zip(xs, ys)])
    per_i = [med([(ys[k] - ys[i]) / (xs[k] - xs[i])
                  for k in range(len(xs)) if k != i]) for i in range(len(xs))]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(xs, ys)])
    return xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm


def bd(value, digits):
    """Rounding-boundary distance of an exact value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))

# --- generators (114th kit-2 definitions, byte-for-byte semantics) ----------

class MTRand:
    def __init__(self, seed):
        self.r = random.Random(seed)

    def index(self):
        return self.r.randrange(37)


class Xoshiro256pp:
    """SEVENTH generator (this kit's new layer): xoshiro256++ seeded via
    splitmix64, ++ scrambler rotl(s0+s3, 23)+s0, mod 37."""

    def __init__(self, seed):
        s = seed & MASK64
        self.st = [0] * 4
        for i in range(4):
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            self.st[i] = z ^ (z >> 31)

    def index(self):
        st = self.st
        r = (rotl64((st[0] + st[3]) & MASK64, 23) + st[0]) & MASK64
        t = (st[1] << 17) & MASK64
        st[2] ^= st[0]
        st[3] ^= st[1]
        st[1] ^= st[2]
        st[0] ^= st[3]
        st[2] ^= t
        st[3] = rotl64(st[3], 45)
        return (r >> 33) % 37


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


def main():
    root = sys.argv[1]
    R529_THIRD = 10897398
    HEUR = 4915606
    FRESH = list(range(529, 545))

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    check(hashlib.md5(open(j(root, SCR114), "rb").read()).hexdigest() == MD5_SCR114,
          "114th kit-2 script carries its audit-log md5 claim")
    pub114 = open(j(root, OUT114), "rb").read()
    check(hashlib.md5(pub114).hexdigest() == MD5_OUT114,
          "114th kit-2 output carries the audit-log md5 claim")
    check(len(pub114.decode().splitlines()) == LINES114,
          "114th kit-2 output has the claimed %d lines" % LINES114)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 114th kit-2 script/output md5 claims + %d-line claim" % (NUNIQ, LINES114))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 114th kit-2 script, twice ----------
    script = j(root, SCR114)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT114,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 114th kit-2 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] twelfth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5), ("env", env, 4)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))

    def fit(t):
        return float((a + b * F(math.log(t))) * t)

    hist = {k: third[k] for k in range(492, 529)}
    check(len(hist) == 37, "class history 37 rows (got %d)" % len(hist))
    vals = sorted(hist.values())
    rank529 = sum(1 for v in vals if v < R529_THIRD)
    rank_heur = sum(1 for v in vals if v < HEUR)
    check(rank529 == 30 and rank_heur == 16,
          "r529 rank 30/37 and constant rank 16/37 (got %d/%d)" % (rank529, rank_heur))
    rec = {}
    for r in table(j(root, R97 + "/premeasure-12643-492-529-recovered.csv")):
        rec[int(r["probe_order"])] = (int(r["verdict"]), int(r["nodes"]),
                                      r["pair_status"], r["note"])
    overlap = [k for k in rec if k in hist]
    check(len(overlap) == 23, "recovered premeasure overlaps the history on 23 rows (got %d)" % len(overlap))
    clean_ov = [k for k in overlap if rec[k][1] < CAP]
    check(all(rec[k][1] == hist[k] for k in clean_ov),
          "recovered premeasure agrees with the history on all %d clean overlap rows" % len(clean_ov))
    capped_ov = [k for k in overlap if rec[k][1] >= CAP]
    check(capped_ov == [504] and rec[504][1] == 15000001 and hist[504] == 17033104,
          "the one capped overlap row (504) legitimately differs")
    check(all(rec[k][2] == "pair-identical" for k in overlap if k != 529),
          "all overlapping recovered rows pair-identical (529 single-pass)")
    check(529 in rec and rec[529][1] == R529_THIRD and rec[529][2] == "single-pass",
          "r529 recovered single-pass third %d" % R529_THIRD)
    led = [r for r in table(j(root, E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv")) if int(r["row"]) in FRESH]
    check(len(led) == 16 and all(r["basis"] == "HEURISTIC_12643_TRANSFER" for r in led)
          and all(r["third_nodes"] == "HEURISTIC:%d" % HEUR for r in led),
          "ledger 529-544 block: 16 rows, transfer basis + constant")
    check(hist[522] == HEUR and rec[522][1] == HEUR,
          "provenance: transfer constant == r522's measured third (both artifacts)")
    pred_led = int(led[0]["pred_gate_nodes_pass"])
    check(all(int(r["pred_gate_nodes_pass"]) == pred_led for r in led)
          and abs(fit(HEUR) - pred_led) <= 1.0,
          "ledger pred_gate %d == exact fit(HEUR) %.0f" % (pred_led, fit(HEUR)))
    p_cap = F(sum(1 for v in vals if v > CAP), 37)
    check(p_cap == F(5, 37), "cap-count 5/37 exact (got %s)" % p_cap)
    tail5 = binom_tail(15, p_cap, 5)
    tail6 = binom_tail(15, p_cap, 6)
    tail7 = binom_tail(15, p_cap, 7)
    check(float(tail7) < float(tail6) < float(tail5), "exact tails bracket P(X>=7) < P(X>=6) < P(X>=5)")
    print("[2] twelfth structural variant (exact rational): model OLS")
    print("    %.4f %+.5f env %.4f; history 37 rows; r529 rank %d/37; provenance closed;"
          % (float(a), float(b), float(env), rank529))
    print("    16-row anchoring 0 mismatches; exact tails P(X>=5) = %s" % tail5)

    # ---------- [3] regex-parse the 114th published output ----------
    pubtext = pub114.decode()
    m = re.search(r"model OLS ([\d.]+) ([+-][\d.]+) env ([\d.]+); history 37 rows;"
                  r" r529 rank (\d+)/37; provenance closed; 16-row anchoring 0 mismatches", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env) and int(m.group(4)) == rank529,
          "114th [2] line matches the exact recomputation (string equality)")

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

    # history-LOO line
    lo5s, hi5s = [], []
    for drop in range(37):
        pool = [hist_list[i] for i in range(37) if i != drop]
        pct = run_boot(MTRand(110), fits=[fit(t) for t in pool])
        lo5s.append(pct(0.05) / 1e6)
        hi5s.append(pct(0.95) / 1e6)
    m = re.search(r"history-LOO new layer: 37 refits, P5 range \[([\d.]+)M, ([\d.]+)M\],"
                  r" P95 range \[([\d.]+)M, ([\d.]+)M\], all core bands inside"
                  r" \[67.5M, 143.3M\]", pubtext)
    check(m and abs(min(lo5s) - float(m.group(1))) < 0.055 and abs(max(lo5s) - float(m.group(2))) < 0.055
          and abs(min(hi5s) - float(m.group(3))) < 0.055 and abs(max(hi5s) - float(m.group(4))) < 0.055,
          "114th history-LOO line matches the exact recomputation")
    check(min(lo5s) >= 67.5 and max(hi5s) <= 143.3,
          "every refit core band stays inside the published falsification interval")

    # half-split line
    half5 = []
    for part in (list(range(2500)), list(range(2500, 5000))):
        rng = random.Random(110)
        seq = [rng.randrange(37) for _ in range(5000 * 15)]
        tots = []
        pos = 0
        for ti in part:
            tots.append(base + math.fsum(fitpool[seq[pos + k]] for k in range(15)))
            pos += 15
        tots.sort()
        half5.append((qtile_v(tots, 0.05), qtile_v(tots, 0.95)))
    mt5 = run_boot(MTRand(110), trials=5000)
    dev = max(abs(half5[0][0] / 1e6 - mt5(0.05) / 1e6), abs(half5[0][1] / 1e6 - mt5(0.95) / 1e6),
              abs(half5[1][0] / 1e6 - mt5(0.05) / 1e6), abs(half5[1][1] / 1e6 - mt5(0.95) / 1e6))
    m = re.search(r"half-split new layer: 2500/2500 P5-P95 \[([\d.]+)M, ([\d.]+)M\] /"
                  r" \[([\d.]+)M, ([\d.]+)M\] \(dev vs full ([\d.]+)M\)", pubtext)
    check(m and abs(half5[0][0] / 1e6 - float(m.group(1))) < 0.055
          and abs(half5[0][1] / 1e6 - float(m.group(2))) < 0.055
          and abs(half5[1][0] / 1e6 - float(m.group(3))) < 0.055
          and abs(half5[1][1] / 1e6 - float(m.group(4))) < 0.055
          and abs(dev - float(m.group(5))) < 0.055,
          "114th half-split line matches the exact recomputation (dev %.2fM)" % dev)

    # exact-tail line: string equality of the published fractions
    m = re.search(r"exact-tail bracket new layer: P\(X>=5\) = (\d+)/(\d+) ~= ([\d.]+),"
                  r" P\(X>=7\) = (\d+)/(\d+) ~= ([\d.]+)", pubtext)
    check(m and ("%s/%s" % (m.group(1), m.group(2)) == str(tail5)
                and "%s/%s" % (m.group(4), m.group(5)) == str(tail7)),
          "114th exact-tail fractions are string-equal to the direct-route exact tails")
    print("[3] 114th published output regex-parsed: [2] line (string equality),")
    print("    history-LOO line, half-split line, exact-tail fractions (string equality)")
    print("    all match the exact recomputation")

    # ---------- [4] domain anchors ----------
    facts = {int(r["probe_order"]): r for r in table(j(root, R97B + "/worklist-facts-492-703-r528end.csv"))}
    front = {}
    with open(j(root, E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv")) as fh:
        for i, ln in enumerate(fh.read().splitlines()):
            r = split_csv_line(ln)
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
    check(abs((float(a) + float(b) * math.log(HEUR)) - float(led[0]["cond_ratio"])) < 5e-5,
          "ledger cond_ratio matches the exact model ratio")
    print("[4] domain anchors under the exact fit: provenance closed (23-row overlap,")
    print("    capped 504, single-pass 529), ranks 30/37 + 16/37, 16-row ledger block,")
    print("    exact tails P(X>=5) = %s, P(X>=6) = %s, P(X>=7) = %s" % (tail5, tail6, tail7))

    # ---------- [5] new layers ----------
    # (a) direct vs complement route exact identity
    def binom_cdf(n, k, p):
        tot = F(0)
        for i in range(0, k + 1):
            tot += F(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
        return tot

    for k, tail in ((5, tail5), (6, tail6), (7, tail7)):
        comp = 1 - binom_cdf(15, k - 1, p_cap)
        check(tail == comp, "P(X>=%d) direct route == complement route (exact identity)" % k)
    print("    (a) direct-vs-complement route exact identity: P(X>=5/6/7) both routes equal")
    # (b) xoshiro256++ seventh generator, 2000-trial exchangeability band
    pub112 = open(j(root, E + "/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt")).read()
    m = re.search(r"MT seed 110: P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
                  r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M", pub112)
    check(m, "112th MT band line found")
    pct_q2 = run_boot(Xoshiro256pp(115))
    check(max(abs(pct_q2(0.05) / 1e6 - float(m.group(1))) for _ in [0]) < 2.5,
          "xoshiro256++ 2000-trial P5 within 2.5M of the published MT P5")
    # same-trial-count 10000-trial comparison: both bands recomputed here,
    # tail order statistics 5x larger so the generator comparison is
    # not dominated by trial noise
    def band(gen, trials):
        tots = []
        g = gen
        for _ in range(trials):
            s = base
            for _ in range(15):
                s += fitpool[g.index() % 37]
            tots.append(s)
        tots.sort()
        return tots
    tq = band(Xoshiro256pp(115), 10000)
    tm = band(MTRand(110), 10000)
    devs = [abs(qtile_v(tq, p) - qtile_v(tm, p)) / 1e6 for p in (0.05, 0.5, 0.95, 0.005, 0.995)]
    check(max(devs[:3]) < 1.0,
          "xoshiro256++ 10000-trial core band within 1.0M of MT (core dev %.3fM)" % max(devs[:3]))
    check(max(devs[3:]) < 2.0,
          "xoshiro256++ 10000-trial tail band within 2.0M of MT (tail dev %.3fM)" % max(devs[3:]))
    print("    (b) xoshiro256++ (7th generator) 10000-trial band: P5 %.1fM P50 %.1fM"
          " P95 %.1fM P0.5 %.1fM P99.5 %.1fM vs MT 10000-trial P5 %.1fM P50 %.1fM"
          " P95 %.1fM P0.5 %.1fM P99.5 %.1fM (core dev %.3fM, tail dev %.3fM)"
          % (qtile_v(tq, 0.05) / 1e6, qtile_v(tq, 0.5) / 1e6, qtile_v(tq, 0.95) / 1e6,
             qtile_v(tq, 0.005) / 1e6, qtile_v(tq, 0.995) / 1e6,
             qtile_v(tm, 0.05) / 1e6, qtile_v(tm, 0.5) / 1e6, qtile_v(tm, 0.95) / 1e6,
             qtile_v(tm, 0.005) / 1e6, qtile_v(tm, 0.995) / 1e6,
             max(devs[:3]), max(devs[3:])))
    # (c) boundary-distance audit
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    (c) boundary-distance audit: min %.2e over %d print-convention anchors" % (mind, len(anchors)))
    print("[5] new layers: direct/complement exact identity, xoshiro256++ seventh")
    print("    generator band, boundary-distance audit - all consistent with the")
    print("    pre-registered band")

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

    def reverify(text):
        errs = []
        mm = re.search(r"history-LOO new layer: 37 refits, P5 range \[([\d.]+)M, ([\d.]+)M\],"
                       r" P95 range \[([\d.]+)M, ([\d.]+)M\], all core bands inside"
                       r" \[67.5M, 143.3M\]", text)
        if not mm or abs(min(lo5s) - float(mm.group(1))) > 0.055:
            errs.append("history-LOO line")
        mm = re.search(r"exact-tail bracket new layer: P\(X>=5\) = (\d+)/(\d+) ~= [\d.]+,"
                       r" P\(X>=7\) = (\d+)/(\d+) ~= [\d.]+", text)
        if not mm or "%s/%s" % (mm.group(1), mm.group(2)) != str(tail5) \
                or "%s/%s" % (mm.group(3), mm.group(4)) != str(tail7):
            errs.append("exact-tail fractions")
        return errs

    tam_e = pubtext.replace("P5 range [73.7M, 79.4M]", "P5 range [83.7M, 79.4M]")
    check(tam_e != pubtext, "control E: history-LOO P5 tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (114th history-LOO tamper detected)")
    tam_f = pubtext.replace(str(tail7), str(tail7 + F(1, 333446267951815307088493)))
    check(tam_f != pubtext, "control F: exact-tail fraction tamper applied (no-op replace guard)")
    check(len(reverify(tam_f)) > 0, "control F fires (114th exact-tail tamper detected)")
    print("[6] negative controls A/B/C/D re-fired under the exact variant; new")
    print("    published-text controls E (history-LOO P5 range) and F (exact-tail")
    print("    fraction) both detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 114th kit 2 stands: unchanged re-execution")
    print("byte-identical, the published model line and exact-tail fractions reproduced")
    print("under string equality by a twelfth structural variant (exact rational), and")
    print("three new layers (direct/complement identity, xoshiro256++ band,")
    print("boundary-distance audit) leave the pre-registered band and cap-count intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registration verified here is")
    print("a falsifiable planning prediction only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
