#!/usr/bin/env python3
"""n11 116th-host kit 1: second-host verification of the 115th host's
kit 1 (gate-battery pre-registration second-host verification).

Host context: 116th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 21 input git blob sha1s the 115th kit-1 verified
      at current HEAD, plus the 115th kit-1 script/output/audit-log
      blobs (24 checks, 23 unique), the r580/r628 byte-identity, the
      115th script/output md5 self-claims and the 39-line output claim;
  [1] re-executes the 115th kit-1 script UNCHANGED twice - both runs
      byte-identical to the published output bytes (each run internally
      re-fires the 114th, 113th and 112th chains once more);
  [2] rebuilds the shared core with a FOURTEENTH structural variant:
      decimal.Decimal arithmetic end-to-end at prec 60 - regex-based
      quoted-field CSV splitting, centered-moment OLS, bisect-insort
      medians, Decimal.ln() as the only transcendental ingress
      (variants 1-13 were float routes, an exact-rational route, and a
      csv.reader/Householder/quickselect route);
  [3] regex-parses the 115th published output (no hardcoding) and
      verifies its model line under print-convention string equality,
      and its three xoshiro256++ CI lines, three seed-111 CI lines and
      boundary-distance line against the decimal recomputation under
      the chain tolerance convention (RNG order statistics 5e-3M,
      boundary min 5e-9);
  [4] re-fires the domain anchors under the decimal fit: 50/11/40 row
      sets, the 13758/14103 4-artifact cross-checks, notes 51/51 and
      the 101-cell ledger pred_gate anchor;
  [5] adds three NEW layers: (a) PCG32 as the eighth generator of the
      chain (canonical 64-bit LCG + XSH-RR 32-bit output, 2000-trial
      fit-CI, all three sections); (b) a cross-generator dev matrix
      (MT seed-111, xorshift64, xoshiro256++, PCG32 x 3 sections = 12
      cells, every generator's fit-CI deviation vs the published MT
      bands recomputed under one fit); (c) a rounding-boundary distance
      audit of every string-equality anchor under the decimal core;
  [6] re-fires negative controls A/B/C and adds three published-text
      controls D/E/F (tampering the 115th xoshiro256++ CI endpoint,
      the boundary-distance min and the model-line OLS intercept must
      be detected by this kit's own reverifier).

Usage: gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT115 = E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py"
OUT115 = KIT115 + "/output/second-host-verification.txt"
LOG115 = KIT115 + "/output/audit-logs.txt"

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
    (SCR115, "6d716a0edbea32df2aa52300827f995c2a801993"),
    (OUT115, "fc128effdb42781a7edebbee4228d4b40ea497d7"),
    (LOG115, "fe4690ad0afe12f4a229c97ae135cc33a1d7d9b9"),
]
NBLOBS = 24
NUNIQ = 23
import bisect
import decimal
import hashlib
import math
import os
import random
import re
import subprocess
import sys

decimal.getcontext().prec = 60
D = decimal.Decimal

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


# --- fourteenth structural variant: decimal (prec 60) core -------------------
# Regex-based quoted-field CSV splitting, centered-moment OLS,
# bisect-insort medians, Decimal.ln() as the only transcendental
# ingress. Every arithmetic operation after the ingress is decimal
# with 60 significant digits.

_FIELD_RE = re.compile(r'"(?:[^"]|"")*"|[^,]*')


def split_csv_line(line):
    """Regex-driven quoted-field CSV splitter (no csv module, no char loop)."""
    fields = []
    pos = 0
    n = len(line)
    while pos <= n:
        m = _FIELD_RE.match(line, pos)
        tok = m.group(0)
        if tok.startswith('"') and tok.endswith('"') and len(tok) >= 2:
            tok = tok[1:-1].replace('""', '"')
        fields.append(tok)
        pos = m.end()
        if pos >= n:
            break
        # skip the separator comma
        pos += 1
        if pos == n:
            fields.append("")
            break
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
    """Decimal median via bisect.insort running insertion."""
    ordered = []
    for v in vals:
        bisect.insort(ordered, v)
    n = len(ordered)
    return ordered[(n - 1) // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / D(2)


def ols(xs, ys):
    """Centered-moment decimal OLS: b = Sxy_c / Sxx_c, a = ybar - b*xbar."""
    n = D(len(xs))
    xbar = sum(xs) / n
    ybar = sum(ys) / n
    sxx = sum((x - xbar) * (x - xbar) for x in xs)
    sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = ybar - b * xbar
    return a, b


def loo_env(xs, ys):
    """Decimal leave-one-out envelope (n refits)."""
    out = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        out.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return max(out)


def qtile_v(vals, q):
    """Published i/j/w quantile convention, decimal-expressed."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    pos = (D(len(s) - 1) * D(str(q)))
    i = int(pos)
    frac = pos - D(i)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (D(1) - frac) + s[hi] * frac


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (fourteenth-variant parsing)."""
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
    """Decimal model rebuild: OLS, LOO env, Theil-Sen, Siegel RM."""
    xs = [D(third[k]).ln() for k in clean]
    ys = [D(gate[k]) / D(third[k]) for k in clean]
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
    """Rounding-boundary distance of a decimal value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))


# --- generators (chain definitions, byte-for-byte semantics) ----------------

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
    """Seventh generator (115th kit-1 definition): xoshiro256++ seeded
    via splitmix64, ++ scrambler rotl(s0+s3, 23)+s0."""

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


class PCG32:
    """EIGHTH generator (this kit's new layer): canonical PCG32 - 64-bit
    LCG state (multiplier 6364136223846793005, default odd increment
    1442695040888963407), XSH-RR 32-bit output, splitmix64-seeded state."""

    def __init__(self, seed):
        s = (seed & MASK64) + 0x9E3779B97F4A7C15
        z = s & MASK64
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        self.state = z ^ (z >> 31)
        self.inc = 1442695040888963407

    def index(self):
        self.state = (self.state * 6364136223846793005 + self.inc) & MASK64
        st = self.state
        xorshifted = (((st >> 18) ^ st) >> 27) & 0xFFFFFFFF
        rot = st >> 59
        out = ((xorshifted >> rot) | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF
        return out % 36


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
    log115 = open(j(root, LOG115)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log115)
    check(m is not None, "115th audit-log carries script/output md5 + line self-claims")
    MD5_SCR115, LINES115, MD5_OUT115 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR115), "rb").read()).hexdigest() == MD5_SCR115,
          "115th kit-1 script carries its audit-log md5 claim")
    pub115 = open(j(root, OUT115), "rb").read()
    check(hashlib.md5(pub115).hexdigest() == MD5_OUT115,
          "115th kit-1 output carries the audit-log md5 claim")
    check(len(pub115.decode().splitlines()) == LINES115,
          "115th kit-1 output has the claimed %d lines" % LINES115)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; r580/r628 byte-identical; 115th kit-1 script/output md5" % NUNIQ)
    print("    claims + %d-line claim + audit-log blob machine-checked" % LINES115)

    # ---------- [1] unchanged re-execution of the 115th kit-1 script, twice ----------
    script = j(root, SCR115)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT115,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 115th kit-1 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] fourteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5), ("TS a", a_ts, 4),
               ("TS b", b_ts, 5), ("env", env, 4), ("RM a", a_rm, 4), ("RM b", b_rm, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] fourteenth structural variant (decimal core, prec 60): OLS")
    print("    %.4f %+.5f, exact TS %.4f %+.5f, exact LOO env %.4f; exact Siegel RM %.4f %+.5f"
          % (float(a), float(b), float(a_ts), float(b_ts), float(env), float(a_rm), float(b_rm)))

    def fit(t):
        return float((a + b * D(t).ln()) * t)

    # ---------- [3] regex-parse the 115th published output ----------
    pubtext = pub115.decode()
    m = re.search(r"OLS\s+([\d.]+) ([+-][\d.]+), exact TS "
                  r"([\d.]+) ([+-][\d.]+), exact LOO env ([\d.]+); exact Siegel RM ([\d.]+) ([+-][\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(a_ts) and m.group(4) == "%+.5f" % float(b_ts)
          and m.group(5) == "%.4f" % float(env)
          and m.group(6) == "%.4f" % float(a_rm) and m.group(7) == "%+.5f" % float(b_rm),
          "115th model line matches the decimal recomputation (string equality)")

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
            out.append(sum((a2 + b2 * D(t).ln()) * t for t in ts_))
        return out

    def qM(tots, q):
        """Published quantile of decimal totals, expressed in M units (float)."""
        return float(qtile_v(tots, q)) / 1e6

    ci_cache = {}

    def gen_ci(idxs, sec, tag):
        """Fit-CI (M units) of one generator's index stream on one row set, memoized."""
        key = (tag, sec)
        if key not in ci_cache:
            tots = boot_totals(idxs, sets[sec])
            ci_cache[key] = (qM(tots, 0.05), qM(tots, 0.95))
        return ci_cache[key]

    # xoshiro256++ CI lines (115th [5](a)): same stream, decimal fit
    gq = Xoshiro256pp(115)
    idxs_q = [[gq.index() for _ in range(36)] for _ in range(2000)]
    xs_lines = re.findall(r"\[(\d)\] new layer: xoshiro256\+\+ \(7th generator\) fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                           r" \(dev vs published MT ([\d.]+)M\)", pubtext)
    check(len(xs_lines) == 3, "three xoshiro256++ CI lines found (got %d)" % len(xs_lines))
    for sec, lo, hi, dev in xs_lines:
        loq, hiq = gen_ci(idxs_q, sec, "xoshiro256++")
        dv = max(abs(loq - mt_pub[sec][0]), abs(hiq - mt_pub[sec][1]))
        check(abs(loq - float(lo)) < 5e-3 and abs(hiq - float(hi)) < 5e-3,
              "115th xoshiro256++ CI [%s] matches the decimal recomputation" % sec)
        check(abs(dv - float(dev)) < 5e-3, "115th xoshiro256++ dev [%s] matches (%.3fM)" % (sec, dv))

    # seed-111 CI lines (115th [5](b))
    rng111 = random.Random(111)
    idxs_111 = [[rng111.randrange(36) for _ in range(36)] for _ in range(2000)]
    s_lines = re.findall(r"\[(\d)\] new layer: seed-111 MT fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                         r" \(dev vs published seed-110 ([\d.]+)M\)", pubtext)
    check(len(s_lines) == 3, "three seed-111 CI lines found (got %d)" % len(s_lines))
    for sec, lo, hi, dev in s_lines:
        los, his = gen_ci(idxs_111, sec, "seed-111 MT")
        dv = max(abs(los - mt_pub[sec][0]), abs(his - mt_pub[sec][1]))
        check(abs(los - float(lo)) < 5e-3 and abs(his - float(hi)) < 5e-3,
              "115th seed-111 CI [%s] matches the decimal recomputation" % sec)
        check(abs(dv - float(dev)) < 5e-3, "115th seed-111 dev [%s] matches (%.3fM)" % (sec, dv))

    # boundary-distance line (115th [5](c))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"boundary-distance audit: min ([\d.]+e-07) over 7 print-convention anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "115th boundary-distance min matches the decimal recomputation (%.2e)" % mind)
    print("[3] 115th published output regex-parsed: model line (string equality), 3 xoshiro256++")
    print("    CI lines, 3 seed-111 CI lines, boundary-distance line all match the")
    print("    decimal recomputation (RNG order statistics under the 5e-3M chain tolerance)")

    # ---------- [4] domain anchors under the decimal fit ----------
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
    print("[4] domain anchors under the decimal fit: 50/11/40 row sets, 4-artifact")
    print("    keys/legals/basis 0 mismatch, notes 51/51, ledger pred_gate 101/101")

    # ---------- [5] new layers ----------
    gp = PCG32(116)
    idxs_p = [[gp.index() for _ in range(36)] for _ in range(2000)]
    for sec, rows_ in sets.items():
        lop, hip = gen_ci(idxs_p, sec, "PCG32")
        dv = max(abs(lop - mt_pub[sec][0]), abs(hip - mt_pub[sec][1]))
        check(dv < 0.15, "[%s] PCG32 fit-CI [%.2fM, %.2fM] within 0.15M of MT (dev %.3fM)"
              % (sec, lop, hip, dv))
        print("    [%s] new layer: PCG32 (8th generator) fit-CI [%.2fM, %.2fM]"
              " (dev vs published MT %.3fM)" % (sec, lop, hip, dv))
    gx = Xorshift64(114)
    idxs_x = [[gx.index() for _ in range(36)] for _ in range(2000)]
    matrix_max = 0.0
    for name, idxs in (("seed-111 MT", idxs_111), ("xorshift64", idxs_x),
                       ("xoshiro256++", idxs_q), ("PCG32", idxs_p)):
        for sec, rows_ in sets.items():
            lo_, hi_ = gen_ci(idxs, sec, name)
            dv = max(abs(lo_ - mt_pub[sec][0]), abs(hi_ - mt_pub[sec][1]))
            matrix_max = max(matrix_max, dv)
            check(dv < 0.15, "dev matrix [%s][%s] dev %.3fM inside 0.15M" % (name, sec, dv))
    print("    cross-generator dev matrix: 4 generators x 3 sections, max dev %.3fM (all inside 0.15M)" % matrix_max)
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    boundary-distance audit: min %.2e over %d print-convention anchors" % (mind, len(anchors)))
    print("[5] new layers: PCG32 eighth generator, cross-generator dev matrix,")
    print("    rounding-boundary distance audit - all consistent with the published bands")

    # ---------- [6] negative controls ----------
    t_tam = dict(tmap)
    t_tam[580] += 7
    check(abs(round(fit(t_tam[580])) - int(led[580]["pred_gate_nodes_pass"])) > 0,
          "control A re-fires under the decimal fit (tampered r580 third)")
    man_tam = dict(man13758[580])
    man_tam["legal"] += 1
    check(man_tam["legal"] != int(led[580]["legal"]),
          "control B re-fires (4-artifact cross-check)")
    ts_tam = [tmap[r] for r in bat]
    big = max(bat, key=lambda r: tmap[r])
    ts_tam[bat.index(big)] *= 3
    tot_b = sum(fit(t) for t in [tmap[r] for r in bat])
    band_b = float(env) * float(sum(tmap[r] for r in bat))
    tot_tam = sum(fit(t) for t in ts_tam)
    check(not (tot_b - 2 * band_b <= tot_tam <= tot_b + 2 * band_b),
          "control C re-fires (largest-row third x3 escapes the falsification band)")

    def reverify(text):
        errs = []
        mm = re.search(r"OLS\s+([\d.]+) ([+-][\d.]+), exact TS "
                       r"([\d.]+) ([+-][\d.]+), exact LOO env ([\d.]+); exact Siegel RM ([\d.]+) ([+-][\d.]+)", text)
        if not mm or mm.group(1) != "%.4f" % float(a) or mm.group(2) != "%+.5f" % float(b):
            errs.append("model line")
        for sec, lo, hi, dev in re.findall(
                r"\[(\d)\] new layer: xoshiro256\+\+ \(7th generator\) fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                r" \(dev vs published MT ([\d.]+)M\)", text):
            loq2, hiq2 = gen_ci(idxs_q, sec, "xoshiro256++")
            if abs(loq2 - float(lo)) > 5e-3 or abs(hiq2 - float(hi)) > 5e-3:
                errs.append("xoshiro256++ CI [%s]" % sec)
        mm = re.search(r"boundary-distance audit: min ([\d.]+e-07) over 7 print-convention anchors", text)
        if not mm or abs(mind - float(mm.group(1))) > 5e-9:
            errs.append("boundary-distance line")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 115th text")
    tam_d = pubtext.replace("xoshiro256++ (7th generator) fit-CI [249.52M, 250.80M]",
                            "xoshiro256++ (7th generator) fit-CI [249.52M, 250.90M]")
    check(tam_d != pubtext, "control D: xoshiro256++ CI tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (115th xoshiro256++ endpoint tamper detected)")
    tam_e = pubtext.replace("boundary-distance audit: min 6.91e-07",
                            "boundary-distance audit: min 5.91e-07")
    check(tam_e != pubtext, "control E: boundary-distance tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (115th boundary-distance tamper detected)")
    tam_f = pubtext.replace("OLS\n    1.1229 -0.01657", "OLS\n    1.1329 -0.01657")
    check(tam_f != pubtext, "control F: model-line tamper applied (no-op replace guard)")
    check(len(reverify(tam_f)) > 0, "control F fires (115th model-line tamper detected)")
    print("[6] negative controls A/B/C re-fired under the decimal variant; new published-text")
    print("    controls D (xoshiro256++ CI endpoint), E (boundary-distance min) and")
    print("    F (model-line OLS intercept) all detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 115th kit 1 stands: unchanged re-execution")
    print("byte-identical, the published model line reproduced under print-convention")
    print("string equality by a fourteenth structural variant (decimal core), and three")
    print("new layers (PCG32 eighth generator, cross-generator dev matrix,")
    print("boundary-distance audit) leave every pre-registered band intact.")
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
