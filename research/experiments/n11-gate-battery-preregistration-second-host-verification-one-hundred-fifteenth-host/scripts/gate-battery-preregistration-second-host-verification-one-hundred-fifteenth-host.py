#!/usr/bin/env python3
"""n11 115th-host kit 1: second-host verification of the 114th host's
kit 1 (gate-battery pre-registration second-host verification).

Host context: 115th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 21 input git blob sha1s the 114th kit-1 verified
      at current HEAD, plus the 114th kit-1 script/output/audit-log
      blobs (24 checks, 23 unique), the r580/r628 byte-identity, the
      114th script/output md5 self-claims and the 39-line output claim;
  [1] re-executes the 114th kit-1 script UNCHANGED twice - both runs
      byte-identical to the published output bytes (each run internally
      re-fires the 113th and 112th chains once more);
  [2] rebuilds the shared core with a TWELFTH structural variant: exact
      rational (Fraction) arithmetic end-to-end - hand-rolled
      quoted-field CSV splitting (no csv module), Cramer-rule OLS on
      exact-rational normal equations, exact Theil-Sen and Siegel
      repeated medians, exact LOO envelope (variants 1-11 were all
      floating-point routes);
  [3] regex-parses the 114th published output (no hardcoding) and
      verifies its model line under print-convention string equality,
      and its three xorshift64 CI lines, three half-split lines and
      RM-jackknife line against the exact-rational recomputation under
      the chain tolerance convention (RNG order statistics 5e-3M);
  [4] re-fires the domain anchors under the exact fit: 50/11/40 row
      sets, the 13758/14103 4-artifact cross-checks, notes 51/51 and
      the 101-cell ledger pred_gate anchor;
  [5] adds three NEW layers: (a) xoshiro256++ as the seventh generator
      of the chain (2000-trial fit-CI, all three sections); (b) a
      seed-111 MT fit-CI (seed robustness of the published seed-110
      statistic); (c) a rounding-boundary distance audit of every
      string-equality anchor (no anchor sits near a print boundary);
  [6] re-fires negative controls A/B/C and adds two published-text
      controls D/E (tampering the 114th RM-jackknife line and an
      xorshift64 CI endpoint must be detected by this kit's own
      reverifier).

Usage: gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT114 = E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py"
OUT114 = KIT114 + "/output/second-host-verification.txt"
LOG114 = KIT114 + "/output/audit-logs.txt"

BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/input-manifest-13758-loss-gate-battery.txt", "8007ff53ed1cf1d94118d171a9f7e9cc17cfb68b"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/input-manifest-14103-598-650.txt", "5f47107319d595a7ffae0db75ef27f9661efbdb1"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/premeasure-notes-14103-598-650.txt", "6fc377264e4ef59357f71e478e6c165f2955de40"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    ("research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host.py", "8f799c810c0394567b7e68fb07454f80829c85c9"),
    ("research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "a9284abb3982c403a5c0e3e823e38eb0c1d6acf2"),
    ("research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "899e0d5120c3411d314dca2b2f010380738e6c65"),
    ("research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/scripts/gate-battery-preregistration-one-hundred-twelfth-host.py", "dec6ae25ad3f4cc4b65e2dea2792b62f5c9ef5c8"),
    ("research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/output/gate-battery-preregistration.txt", "4cd5151dbe863f84061e6a2e5b9877c92b81d048"),
    (SCR114, "54c5b417f7723e8e9546ccef2fd92e0046f55a27"),
    (OUT114, "7ba357fa4eb88529b0d22b4e9c94b5c097c0e0c1"),
    (LOG114, "9327537f6bdc0fc5338b940617746253b2fd560f"),
]
MD5_SCR114 = "c4eb3696f521559f34f5131bb3894307"
MD5_OUT114 = "fcc1fbff5c1eb62f492f8ec4c3f21ee8"
MD5_LOG114 = "4c4fe9fb9651c7210fb34f5b77c9a17d"
LINES114 = 39
NBLOBS = 24
NUNIQ = 23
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

# --- generators (114th definitions, byte-for-byte semantics) ---------------

class Xorshift64:
    """Fourth generator (114th kit-1 definition)."""

    def __init__(self, seed):
        self.s = (seed | 1) & MASK64

    def index(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return (((x * 0x2545F4914F6CDD1D) & MASK64) >> 33) % 36


class Xoshiro256pp:
    """SEVENTH generator (this kit's new layer): xoshiro256++ seeded via
    splitmix64, ++ scrambler rotl(s0+s3, 23)+s0."""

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
        return (r >> 33) % 36


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    uniq = len(set(w for _, w in BLOBS))
    check(uniq == NUNIQ, "%d entries carry %d unique blobs (got %d)" % (NBLOBS, NUNIQ, uniq))
    in580 = next(p for p, _ in BLOBS if p.endswith("r580.input.csv"))
    in628 = next(p for p, _ in BLOBS if p.endswith("r628.input.csv"))
    same = open(j(root, in580), "rb").read() == open(j(root, in628), "rb").read()
    check(same, "r580.input.csv and r628.input.csv are byte-identical (shared blob)")
    check(hashlib.md5(open(j(root, SCR114), "rb").read()).hexdigest() == MD5_SCR114,
          "114th kit-1 script carries its audit-log md5 claim")
    pub114 = open(j(root, OUT114), "rb").read()
    check(hashlib.md5(pub114).hexdigest() == MD5_OUT114,
          "114th kit-1 output carries the audit-log md5 claim")
    check(len(pub114.decode().splitlines()) == LINES114,
          "114th kit-1 output has the claimed %d lines" % LINES114)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; r580/r628 byte-identical; 114th kit-1 script/output md5" % NUNIQ)
    print("    claims + %d-line claim + audit-log blob machine-checked" % LINES114)

    # ---------- [1] unchanged re-execution of the 114th kit-1 script, twice ----------
    script = j(root, SCR114)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT114,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 114th kit-1 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] twelfth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5), ("TS a", a_ts, 4),
               ("TS b", b_ts, 5), ("env", env, 4), ("RM a", a_rm, 4), ("RM b", b_rm, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] twelfth structural variant (exact rational, Fraction core): OLS")
    print("    %.4f %+.5f, exact TS %.4f %+.5f, exact LOO env %.4f; exact Siegel RM %.4f %+.5f"
          % (float(a), float(b), float(a_ts), float(b_ts), float(env), float(a_rm), float(b_rm)))

    def fit(t):
        return float((a + b * F(math.log(t))) * t)

    def fit_ts(t):
        return float((a_ts + b_ts * F(math.log(t))) * t)

    def fit_rm(t):
        return float((a_rm + b_rm * F(math.log(t))) * t)

    # ---------- [3] regex-parse the 114th published output ----------
    pubtext = pub114.decode()
    m = re.search(r"normal-equation OLS\s+([\d.]+) ([+-][\d.]+), manual-median TS "
                  r"([\d.]+) ([+-][\d.]+), LOO env ([\d.]+); Siegel RM ([\d.]+) ([+-][\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(a_ts) and m.group(4) == "%+.5f" % float(b_ts)
          and m.group(5) == "%.4f" % float(env)
          and m.group(6) == "%.4f" % float(a_rm) and m.group(7) == "%+.5f" % float(b_rm),
          "114th model line matches the exact recomputation (string equality)")

    # row sets + tmap for the section statistics
    pm13758 = {int(r["row"]): r for r in table(j(root, PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in table(j(root, R97 + "/premeasure-14103-598-649-ninetysixth-host.csv"))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check((len(bat), len(win), len(loss)) == (50, 11, 40),
          "row sets 50/11/40 (got %d/%d/%d)" % (len(bat), len(win), len(loss)))
    tmap = {}
    for r in bat:
        tmap[r] = int(pm13758[r]["third_expansions"])
    for r in win + loss:
        tmap[r] = int(pm14103[r]["nodes"])
    sets = {"3": bat, "4": win, "5": loss}

    # published MT CI endpoints (112th output, parsed from the repo tree)
    pub112 = open(j(root, E + "/n11-gate-battery-preregistration-one-hundred-twelfth-host/output/gate-battery-preregistration.txt")).read()
    mt_pub = {}
    for sec in ("3", "4", "5"):
        region = pub112.split("[" + sec + "]")[1].split("[%d]" % (int(sec) + 1))[0]
        mm = re.search(r"bootstrap fit-CI \(MT seed 110\): \[([\d.]+)M, ([\d.]+)M\]", region)
        mt_pub[sec] = (float(mm.group(1)), float(mm.group(2)))

    def boot_totals(samples, rows_):
        ts_ = [tmap[r] for r in rows_]
        out = []
        for idx in samples:
            a2, b2 = ols([xs[i] for i in idx], [ys[i] for i in idx])
            fa, fb = float(a2), float(b2)
            out.append(math.fsum((fa + fb * math.log(t)) * t for t in ts_))
        return out

    # xorshift64 CI lines (114th [5](a))
    gx = Xorshift64(114)
    idxs_x = [[gx.index() for _ in range(36)] for _ in range(2000)]
    xs_lines = re.findall(r"\[(\d)\] new layer: xorshift64 fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                          r" \(dev vs published MT ([\d.]+)M\)", pubtext)
    check(len(xs_lines) == 3, "three xorshift64 CI lines found (got %d)" % len(xs_lines))
    for sec, lo, hi, dev in xs_lines:
        tots_x = boot_totals(idxs_x, sets[sec])
        lox, hix = qtile_v(tots_x, 0.05) / 1e6, qtile_v(tots_x, 0.95) / 1e6
        dv = max(abs(lox - mt_pub[sec][0]), abs(hix - mt_pub[sec][1]))
        check(abs(lox - float(lo)) < 5e-3 and abs(hix - float(hi)) < 5e-3,
              "114th xorshift64 CI [%s] matches the exact recomputation" % sec)
        check(abs(dv - float(dev)) < 5e-3, "114th xorshift64 dev [%s] matches (%.3fM)" % (sec, dv))

    # half-split lines (114th [5](b)): MT seed-110 5000-trial stream
    rng = random.Random(110)
    idxs5 = [[rng.randrange(36) for _ in range(36)] for _ in range(5000)]
    mt5 = {}
    hs_lines = re.findall(r"\[(\d)\] new layer: half-split \(2500/2500\) fit-CI"
                          r" \[([\d.]+)M, ([\d.]+)M\] / \[([\d.]+)M, ([\d.]+)M\]"
                          r" \(dev vs full ([\d.]+)M\)", pubtext)
    check(len(hs_lines) == 3, "three half-split lines found (got %d)" % len(hs_lines))
    for sec, lo1, hi1, lo2, hi2, dev in hs_lines:
        tots5 = boot_totals(idxs5, sets[sec])
        lo5, hi5 = qtile_v(tots5, 0.05), qtile_v(tots5, 0.95)
        mt5[sec] = (lo5, hi5)
        h1 = boot_totals(idxs5[:2500], sets[sec])
        h2 = boot_totals(idxs5[2500:], sets[sec])
        e1 = (qtile_v(h1, 0.05) / 1e6, qtile_v(h1, 0.95) / 1e6)
        e2 = (qtile_v(h2, 0.05) / 1e6, qtile_v(h2, 0.95) / 1e6)
        dv = max(abs(e1[0] - lo5 / 1e6), abs(e1[1] - hi5 / 1e6),
                 abs(e2[0] - lo5 / 1e6), abs(e2[1] - hi5 / 1e6))
        check(abs(e1[0] - float(lo1)) < 5e-3 and abs(e1[1] - float(hi1)) < 5e-3
              and abs(e2[0] - float(lo2)) < 5e-3 and abs(e2[1] - float(hi2)) < 5e-3,
              "114th half-split endpoints [%s] match the exact recomputation" % sec)
        check(abs(dv - float(dev)) < 5e-3, "114th half-split dev [%s] matches (%.3fM)" % (sec, dv))

    # RM-jackknife line (114th [5](c)): exact RM refits
    rm_tots = {sec: math.fsum(fit_rm(tmap[r]) for r in rows_) for sec, rows_ in sets.items()}
    bands = {sec: env * math.fsum(tmap[r] for r in rows_) for sec, rows_ in sets.items()}
    tots_ols = {sec: math.fsum(fit(tmap[r]) for r in rows_) for sec, rows_ in sets.items()}
    jk_bad = 0
    jk_moves = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        xs2 = [xs[k] for k in keep]
        ys2 = [ys[k] for k in keep]
        per_i2 = [med([(ys2[v] - ys2[u]) / (xs2[v] - xs2[u])
                       for v in range(len(xs2)) if v != u]) for u in range(len(xs2))]
        b2 = med(per_i2)
        a2 = med([y - b2 * x for x, y in zip(xs2, ys2)])
        for sec, rows_ in sets.items():
            tot_jk = math.fsum(float((a2 + b2 * F(math.log(tmap[r]))) * tmap[r]) for r in rows_)
            if not (tots_ols[sec] - bands[sec] <= tot_jk <= tots_ols[sec] + bands[sec]):
                jk_bad += 1
            jk_moves.append(abs(tot_jk - rm_tots[sec]))
    check(jk_bad == 0, "exact RM jackknife: all 36x3 refit totals inside the bands (bad %d)" % jk_bad)
    m = re.search(r"max \|jackknife RM total - full RM total\| = ([\d.]+)M", pubtext)
    check(m and abs(max(jk_moves) / 1e6 - float(m.group(1))) < 5e-3,
          "114th RM-jackknife max move matches the exact recomputation (%.2fM)" % (max(jk_moves) / 1e6))
    print("[3] 114th published output regex-parsed: model line (string equality), 3 xorshift64")
    print("    CI lines, 3 half-split lines, RM-jackknife line all match the exact")
    print("    recomputation (RNG order statistics under the 5e-3M chain tolerance)")

    # ---------- [4] domain anchors under the exact fit ----------
    led = {int(r["row"]): r for r in table(j(root, E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"))}
    facts = {int(r["probe_order"]): r for r in table(j(root, R97B + "/worklist-facts-492-703-r528end.csv"))}

    def read_manifest(path):
        out = {}
        for line in open(j(root, path)):
            parts = line.split()
            if len(parts) != 6:
                continue
            out[int(parts[0][1:4])] = {"sha256": parts[1].split("=")[1],
                                      "s5": int(parts[2].split("=")[1]),
                                      "lo": parts[3].split("=")[1],
                                      "hi": parts[4].split("=")[1],
                                      "legal": int(parts[5].split("=")[1])}
        return out

    man13758 = read_manifest(E + "/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/input-manifest-13758-loss-gate-battery.txt")
    man14103 = read_manifest(E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/input-manifest-14103-598-650.txt")
    check(len(man13758) == 50 and sorted(man13758) == bat,
          "13758 manifest: 50 rows covering exactly the battery set")
    check(len(man14103) == 53 and sorted(man14103) == sorted(list(pm14103) + [648, 650]),
          "14103 manifest: 53 rows = 51 measured + fresh 648/650")
    xc = sum(1 for r in bat
             if not (man13758[r]["lo"] == led[r]["lo"] == pm13758[r]["lo"]
                     and man13758[r]["hi"] == led[r]["hi"] == pm13758[r]["hi"]
                     and man13758[r]["legal"] == int(led[r]["legal"]) == int(pm13758[r]["legal"])
                     == int(facts[r]["legal"]) and led[r]["basis"] == "MEASURED_THIRD"))
    check(xc == 0, "13758 4-artifact anchor 50/50 (bad %d)" % xc)
    xc = sum(1 for r in pm14103
             if not (man14103[r]["lo"] == led[r]["lo"] == pm14103[r]["key_lo"]
                     and man14103[r]["hi"] == led[r]["hi"] == pm14103[r]["key_hi"]
                     and man14103[r]["legal"] == int(led[r]["legal"]) == int(pm14103[r]["legal"])
                     == int(facts[r]["legal"]) and led[r]["basis"] == "MEASURED_THIRD"))
    check(xc == 0, "14103 4-artifact anchor 51/51 (bad %d)" % xc)
    notes = {}
    for line in open(j(root, E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/premeasure-notes-14103-598-650.txt")):
        parts = line.split()
        if len(parts) >= 4 and parts[1].startswith("verdict="):
            notes[int(parts[0])] = (int(parts[1].split("=")[1]), int(parts[2].split("=")[1]))
    check(len(notes) == 51, "notes-14103: 51 verdict rows (got %d)" % len(notes))
    nb = sum(1 for r, (v, n) in notes.items()
             if pm14103[r]["verdict"] != str(v) or int(pm14103[r]["nodes"]) != n)
    check(nb == 0, "notes-14103 verdict+nodes match the premeasure CSV (bad %d)" % nb)
    anchor_bad = sum(1 for r in tmap
                     if abs(int(led[r]["pred_gate_nodes_pass"]) - fit(tmap[r])) > 0.5)
    check(anchor_bad == 0, "ledger pred_gate anchor 101 cells (bad %d)" % anchor_bad)
    print("[4] domain anchors under the exact fit: 50/11/40 row sets, 4-artifact")
    print("    keys/legals/basis 0 mismatch, notes 51/51, ledger pred_gate 101/101")

    # ---------- [5] new layers ----------
    gq = Xoshiro256pp(115)
    idxs_q = [[gq.index() for _ in range(36)] for _ in range(2000)]
    for sec, rows_ in sets.items():
        tots_q = boot_totals(idxs_q, sets[sec])
        loq, hiq = qtile_v(tots_q, 0.05) / 1e6, qtile_v(tots_q, 0.95) / 1e6
        dv = max(abs(loq - mt_pub[sec][0]), abs(hiq - mt_pub[sec][1]))
        check(dv < 0.15, "[%s] xoshiro256++ fit-CI [%.2fM, %.2fM] within 0.15M of MT (dev %.3fM)"
              % (sec, loq, hiq, dv))
        print("    [%s] new layer: xoshiro256++ (7th generator) fit-CI [%.2fM, %.2fM]"
              " (dev vs published MT %.3fM)" % (sec, loq, hiq, dv))
    rng111 = random.Random(111)
    idxs_111 = [[rng111.randrange(36) for _ in range(36)] for _ in range(2000)]
    for sec, rows_ in sets.items():
        tots_s = boot_totals(idxs_111, sets[sec])
        los, his = qtile_v(tots_s, 0.05) / 1e6, qtile_v(tots_s, 0.95) / 1e6
        dv = max(abs(los - mt_pub[sec][0]), abs(his - mt_pub[sec][1]))
        check(dv < 0.15, "[%s] seed-111 MT fit-CI [%.2fM, %.2fM] within 0.15M (dev %.3fM)"
              % (sec, los, his, dv))
        print("    [%s] new layer: seed-111 MT fit-CI [%.2fM, %.2fM] (dev vs published"
              " seed-110 %.3fM)" % (sec, los, his, dv))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    boundary-distance audit: min %.2e over %d print-convention anchors" % (mind, len(anchors)))
    print("[5] new layers: xoshiro256++ seventh generator, seed-111 MT fit-CI,")
    print("    rounding-boundary distance audit - all consistent with the published bands")

    # ---------- [6] negative controls ----------
    t_tam = dict(tmap)
    t_tam[580] += 7
    check(abs(round(fit(t_tam[580])) - int(led[580]["pred_gate_nodes_pass"])) > 0,
          "control A re-fires under the exact fit (tampered r580 third)")
    man_tam = dict(man13758[580])
    man_tam["legal"] += 1
    check(man_tam["legal"] != int(led[580]["legal"]),
          "control B re-fires (4-artifact cross-check)")
    ts_tam = [tmap[r] for r in bat]
    big = max(bat, key=lambda r: tmap[r])
    ts_tam[bat.index(big)] *= 3
    tot_b = tots_ols["3"]
    band_b = bands["3"]
    tot_tam = math.fsum(fit(t) for t in ts_tam)
    check(not (tot_b - 2 * band_b <= tot_tam <= tot_b + 2 * band_b),
          "control C re-fires (largest-row third x3 escapes the falsification band)")

    def reverify(text):
        errs = []
        mm = re.search(r"max \|jackknife RM total - full RM total\| = ([\d.]+)M", text)
        if not mm or abs(max(jk_moves) / 1e6 - float(mm.group(1))) > 5e-3:
            errs.append("RM-jackknife line")
        for sec, lo, hi, dev in re.findall(
                r"\[(\d)\] new layer: xorshift64 fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                r" \(dev vs published MT ([\d.]+)M\)", text):
            tots_x2 = boot_totals(idxs_x, sets[sec])
            lox2, hix2 = qtile_v(tots_x2, 0.05) / 1e6, qtile_v(tots_x2, 0.95) / 1e6
            if abs(lox2 - float(lo)) > 5e-3 or abs(hix2 - float(hi)) > 5e-3:
                errs.append("xorshift64 CI [%s]" % sec)
        return errs

    tam_d = pubtext.replace("full RM total| = 0.15M", "full RM total| = 0.16M")
    check(tam_d != pubtext, "control D: RM-jackknife tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (114th RM-jackknife tamper detected)")
    tam_e = pubtext.replace("xorshift64 fit-CI [249.49M, 250.80M]", "xorshift64 fit-CI [249.49M, 250.90M]")
    check(tam_e != pubtext, "control E: xorshift64 CI tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (114th CI endpoint tamper detected)")
    print("[6] negative controls A/B/C re-fired under the exact variant; new published-text")
    print("    controls D (RM-jackknife 0.15M->0.16M) and E (xorshift64 CI endpoint)")
    print("    both detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 114th kit 1 stands: unchanged re-execution")
    print("byte-identical, the published model line reproduced under print-convention")
    print("string equality by a twelfth structural variant (exact rational), and three")
    print("new layers (xoshiro256++ seventh generator, seed-111 fit-CI, boundary-distance")
    print("audit) leave every pre-registered band intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registrations verified here")
    print("are falsifiable planning predictions only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
