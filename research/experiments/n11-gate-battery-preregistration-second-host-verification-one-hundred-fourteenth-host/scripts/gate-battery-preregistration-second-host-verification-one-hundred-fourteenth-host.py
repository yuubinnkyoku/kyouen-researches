#!/usr/bin/env python3
"""n11 114th-host kit 1: second-host verification of the 113th host's
kit 1 (gate-battery pre-registration second-host verification).

Host context: 114th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 shared input git blob sha1s at current HEAD,
      the 15-unique-blob claim and the r580/r628 byte-identity, plus
      the 113th kit-1 script/output/audit-log blobs and the 112th
      kit-2 script/output blobs (21 blob checks total), and the
      published md5s (113th script 38ec9da8..., 113th output
      6182609a... = 28 lines, 112th output 5ede1d61...);
  [1] re-executes the 113th kit-1 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds the whole analysis with a SEVENTH structural variant
      (csv.reader quoted-field parsing instead of manual comma
      splits; OLS via 2x2 normal equations solved by Gaussian
      elimination with partial pivoting instead of centered sums or
      statistics.linear_regression; Theil-Sen medians via the
      (s[(n-1)//2]+s[n//2])/2 expression instead of statistics.median;
      a divmod-expressed quantile of the same published i/j/w
      convention; math.fsum as the primary summator);
  [3] regex-parses BOTH published outputs (the 112th kit-2 text and
      the 113th kit-1 text; no hardcoding) and compares every printed
      number against the seventh-variant recomputation: the model
      line, all 101 per-row cells, all nine bootstrap fit-CI
      endpoints, the three fit-LOO ranges, the three totals, the
      three pre-registered bands and falsification thresholds, the
      648/650 predictions, the Siegel-RM layer (model, three totals,
      three OLS-RM layers, three inside-band booleans) and the MT
      5000-trial sensitivity layer (three CI pairs, three shifts);
  [4] adds three NEW robustness layers the 113th chain did not have:
      (a) xorshift64 as a fourth generator for the 2000-trial
          bootstrap fit-CI of all three sections;
      (b) half-split stability of the 5000-trial MT sensitivity set
          (first 2500 vs last 2500 trials);
      (c) a Siegel-RM jackknife (36 leave-one-out refits; all three
          RM totals stay inside the pre-registered envelope bands
          for every refit);
  [5] re-fires the negative controls A/B/C under the variant code and
      adds two new published-text controls D/E (tampering the 113th
      published RM total and MT-5000 shift must be detected by this
      kit's own regex reverifier).

Usage: gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
"""
import csv
import hashlib
import math
import random
import re
import subprocess
import sys

E = "research/experiments"
KIT113 = E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host"
KIT2 = E + "/n11-gate-battery-preregistration-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
PM14103 = R97 + "/premeasure-14103-598-649-ninetysixth-host.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
MAN13758 = E + "/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/input-manifest-13758-loss-gate-battery.txt"
MAN14103 = E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/input-manifest-14103-598-650.txt"
NOTES14103 = E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/premeasure-notes-14103-598-650.txt"
IN580 = E + "/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv"
IN628 = E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv"
SCR113 = KIT113 + "/scripts/gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
LOG113 = KIT113 + "/output/audit-logs.txt"
SCR112 = KIT2 + "/scripts/gate-battery-preregistration-one-hundred-twelfth-host.py"
OUT112 = KIT2 + "/output/gate-battery-preregistration.txt"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97 + "/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (R97B + "/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (PM13758, "cbc68cfc801e820471798162faefaf28407e6c43"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (LEDGER, "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    (MAN13758, "8007ff53ed1cf1d94118d171a9f7e9cc17cfb68b"),
    (MAN14103, "5f47107319d595a7ffae0db75ef27f9661efbdb1"),
    (NOTES14103, "6fc377264e4ef59357f71e478e6c165f2955de40"),
    (IN580, "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (IN628, "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (SCR113, "8f799c810c0394567b7e68fb07454f80829c85c9"),
    (OUT113, "a9284abb3982c403a5c0e3e823e38eb0c1d6acf2"),
    (LOG113, "899e0d5120c3411d314dca2b2f010380738e6c65"),
    (SCR112, "dec6ae25ad3f4cc4b65e2dea2792b62f5c9ef5c8"),
    (OUT112, "4cd5151dbe863f84061e6a2e5b9877c92b81d048"),
]
MD5_SCR113 = "38ec9da8e5bc69bdb2e4f64b8c33113b"
MD5_OUT113 = "6182609a3680f424f597177ac6619640"
MD5_OUT112 = "5ede1d61566025a347c6f9af81952ba5"
CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- seventh structural variant: csv.reader parsing, normal-equation OLS ---
def table(path):
    """Parse a CSV with a header into a list of dicts via csv.reader."""
    with open(path, newline="") as fh:
        rows = list(csv.reader(fh))
    rows = [r for r in rows if r]
    hdr = rows[0]
    out = []
    for r in rows[1:]:
        out.append(dict(zip(hdr, r)))
    return out


def rawrows(path):
    """Headerless rows, csv.reader, comment lines skipped."""
    out = []
    with open(path, newline="") as fh:
        for r in csv.reader(fh):
            if r and not r[0].startswith("#"):
                out.append(r)
    return out


def solve2(m, v):
    """Solve a 2x2 positive-definite system by Gaussian elimination with
    partial pivoting (algebraically distinct from centered sums)."""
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
    """OLS via normal equations [[sxx, sx],[sx, n]] . [b, a] = [sxy, sy]."""
    n = len(xs)
    sx = math.fsum(xs)
    sy = math.fsum(ys)
    sxx = math.fsum(x * x for x in xs)
    sxy = math.fsum(x * y for x, y in zip(xs, ys))
    b, a = solve2([[sxx, sx], [sx, n]], [sxy, sy])
    return a, b


def med_v(vals):
    """Median via the (s[(n-1)//2]+s[n//2])/2 expression (no statistics.median)."""
    s = sorted(vals)
    n = len(s)
    return (s[(n - 1) // 2] + s[n // 2]) / 2


def qtile_v(vals, q):
    """Same i/j/w convention as the published kits, divmod-expressed."""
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
        return (self.s >> 33) % 36


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK64

    def index(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        z = z ^ (z >> 31)
        return (z >> 33) % 36


class Xorshift64:
    """Fourth generator (new layer): Marsaglia xorshift64 with an output mix."""
    def __init__(self, seed):
        self.s = (seed | 1) & MASK64

    def index(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return (((x * 0x2545F4914F6CDD1D) & MASK64) >> 33) % 36


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 21 blob checks exact (bad %d)" % bad)
    uniq = len(set(w for _, w in BLOBS))
    check(uniq == 20, "21 entries carry 20 unique blobs (got %d)" % uniq)
    same = open(j(root, IN580), "rb").read() == open(j(root, IN628), "rb").read()
    check(same, "r580.input.csv and r628.input.csv are byte-identical (shared blob)")
    check(hashlib.md5(open(j(root, SCR113), "rb").read()).hexdigest() == MD5_SCR113,
          "113th kit-1 script carries the published md5")
    pub113 = open(j(root, OUT113), "rb").read()
    check(hashlib.md5(pub113).hexdigest() == MD5_OUT113,
          "113th kit-1 output carries the published md5")
    check(len(pub113.decode().splitlines()) == 28,
          "113th kit-1 output has the audit-log's claimed 28 lines")
    check(hashlib.md5(open(j(root, OUT112), "rb").read()).hexdigest() == MD5_OUT112,
          "112th kit-2 output carries the published md5")
    print("[0] input integrity: 21/21 git blob sha1 checks exact at current HEAD;")
    print("    20 unique blobs; r580/r628 byte-identical; 113th script/output md5 + 28-line")
    print("    claim and 112th output md5 all machine-checked")

    # ---------- [1] unchanged re-execution of the 113th kit-1 script, twice ----------
    script = j(root, SCR113)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT113,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 113th kit-1 script: both byte-identical")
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
    for r in rawrows(j(root, R97, "third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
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
    slopes = [(ys[k] - ys[i]) / (xs[k] - xs[i])
              for i in range(len(xs)) for k in range(i + 1, len(xs))]
    b_ts = med_v(slopes)
    a_ts = med_v([y - b_ts * x for x, y in zip(xs, ys)])
    check(abs(a_ts - 1.1195) < 5e-5 and abs(b_ts - (-0.01634)) < 5e-6,
          "manual-median Theil-Sen reproduces 1.1195/-0.01634 (%.4f %+.5f)" % (a_ts, b_ts))
    # Siegel repeated median (verifying the 113th's new layer)
    per_i = []
    for i in range(len(xs)):
        per_i.append(med_v([(ys[k] - ys[i]) / (xs[k] - xs[i])
                            for k in range(len(xs)) if k != i]))
    b_rm = med_v(per_i)
    a_rm = med_v([y - b_rm * x for x, y in zip(xs, ys)])
    fit = lambda t: (a + b * math.log(t)) * t
    fit_ts = lambda t: (a_ts + b_ts * math.log(t)) * t
    fit_rm = lambda t: (a_rm + b_rm * math.log(t)) * t
    print("[2] seventh structural variant: csv.reader parsing, normal-equation OLS")
    print("    %.4f %+.5f, manual-median TS %.4f %+.5f, LOO env %.4f; Siegel RM %.4f %+.5f"
          % (a, b, a_ts, b_ts, env, a_rm, b_rm))

    # ---------- [3] row sets + anchors (variant parsing) ----------
    led = {int(r["row"]): r for r in table(j(root, LEDGER))}
    facts = {int(r["probe_order"]): r for r in table(j(root, FACTS))}
    pm13758 = {int(r["row"]): r for r in table(j(root, PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in table(j(root, PM14103))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check((len(bat), len(win), len(loss)) == (50, 11, 40),
          "row sets 50/11/40 (got %d/%d/%d)" % (len(bat), len(win), len(loss)))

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

    man13758 = read_manifest(MAN13758)
    man14103 = read_manifest(MAN14103)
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
    for line in open(j(root, NOTES14103)):
        parts = line.split()
        if len(parts) >= 4 and parts[1].startswith("verdict="):
            notes[int(parts[0])] = (int(parts[1].split("=")[1]), int(parts[2].split("=")[1]))
    check(len(notes) == 51, "notes-14103: 51 verdict rows (got %d)" % len(notes))
    nb = sum(1 for r, (v, n) in notes.items()
             if pm14103[r]["verdict"] != str(v) or int(pm14103[r]["nodes"]) != n)
    check(nb == 0, "notes-14103 verdict+nodes match the premeasure CSV (bad %d)" % nb)
    tmap = {}
    for r in bat:
        tmap[r] = int(pm13758[r]["third_expansions"])
    for r in win + loss:
        tmap[r] = int(pm14103[r]["nodes"])
    anchor_bad = sum(1 for r in tmap
                     if abs(int(led[r]["pred_gate_nodes_pass"]) - fit(tmap[r])) > 0.5)
    check(anchor_bad == 0, "ledger pred_gate anchor 101 cells (bad %d)" % anchor_bad)
    print("[3] variant anchoring: 50/11/40 row sets, 4-artifact keys/legals/basis 0 mismatch,")
    print("    notes 51/51, ledger pred_gate anchor 101/101 under the seventh-variant fit")

    # ---------- [4] regex-parse BOTH published outputs ----------
    pub112 = open(j(root, OUT112)).read()
    pubtext = pub113.decode()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+), TS ([\d.]+) ([+-][\d.]+), LOO env ([\d.]+)", pub112)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6
          and abs(float(m.group(3)) - a_ts) < 5e-5 and abs(float(m.group(4)) - b_ts) < 5e-6
          and abs(float(m.group(5)) - env) < 5e-5,
          "112th published model line matches the seventh variant")
    rows_re = re.compile(r"r(\d+) t=(\d+) pred=(\d+) band=\[(\d+), (\d+)\](.*?)(?=\n      r|\n    bootstrap|\n    fit-LOO|$)")
    cells = rows_re.findall(pub112)
    check(len(cells) == 101, "112th published per-row table has 101 rows (got %d)" % len(cells))
    bad_cells = 0
    for rs, ts, ps, los, his, flag in cells:
        r, t, p = int(rs), int(ts), int(ps)
        if r not in tmap or tmap[r] != t:
            bad_cells += 1
            continue
        pv, lov, hiv = fit(t), fit(t) - env * t, fit(t) + env * t
        if abs(pv - p) > 1 or abs(lov - int(los)) > 1 or abs(hiv - int(his)) > 1:
            bad_cells += 1
            continue
        want_flag = ("30M budget" if p > CAP else
                     ("borderline" if p + env * t > CAP else ""))
        if want_flag not in flag:
            bad_cells += 1
    check(bad_cells == 0, "all 101 published per-row cells match the seventh variant (bad %d)" % bad_cells)
    sets = {"3": bat, "4": win, "5": loss}
    nxt = {"3": "4", "4": "5", "5": "6"}
    tots_ols, tots_ts, bands = {}, {}, {}
    for sec, rows_ in sets.items():
        region = pub112.split("[" + sec + "]")[1].split("[" + nxt[sec] + "]")[0]
        ts_ = [tmap[r] for r in rows_]
        tot = math.fsum(fit(t) for t in ts_)
        tot_ts = math.fsum(fit_ts(t) for t in ts_)
        tot_rm = math.fsum(fit_rm(t) for t in ts_)
        band = env * math.fsum(ts_)
        tots_ols[sec], tots_ts[sec], bands[sec] = tot, tot_ts, band
        m = re.search(r"\[%s\] %s: (\d+) rows, sum\(thirds\) ([\d.]+)M" % (sec, sec), pub112)
        check(m and int(m.group(1)) == len(rows_)
              and abs(float(m.group(2)) * 1e6 - math.fsum(ts_)) < 5e4,
              "[%s] row count and sum(thirds) match" % sec)
        for label, lo, hi in re.findall(r"bootstrap fit-CI \(([^)]+)\): \[([\d.]+)M, ([\d.]+)M\]", region):
            if label == "MT seed 110":
                rng = random.Random(110)
                idxs = [[rng.randrange(36) for _ in range(36)] for _ in range(2000)]
            elif label == "LCG64":
                g = LCG64(112)
                idxs = [[g.index() for _ in range(36)] for _ in range(2000)]
            else:
                g = SplitMix64(112)
                idxs = [[g.index() for _ in range(36)] for _ in range(2000)]
            btots = []
            for idx in idxs:
                i2, s2 = ols_normal([xs[i] for i in idx], [ys[i] for i in idx])
                btots.append(math.fsum((i2 + s2 * math.log(t)) * t for t in ts_))
            check(abs(qtile_v(btots, 0.05) / 1e6 - float(lo)) < 5e-3
                  and abs(qtile_v(btots, 0.95) / 1e6 - float(hi)) < 5e-3,
                  "[%s] fit-CI (%s) endpoints match the seventh variant" % (sec, label))
        m = re.search(r"fit-LOO \(36 refits\): \[([\d.]+)M, ([\d.]+)M\]", region)
        fitloo = []
        for i in range(len(xs)):
            keep = [k for k in range(len(xs)) if k != i]
            a2, b2 = ols_normal([xs[k] for k in keep], [ys[k] for k in keep])
            fitloo.append(math.fsum((a2 + b2 * math.log(t)) * t for t in ts_))
        check(m and abs(min(fitloo) / 1e6 - float(m.group(1))) < 5e-3
              and abs(max(fitloo) / 1e6 - float(m.group(2))) < 5e-3,
              "[%s] fit-LOO range matches the seventh variant" % sec)
        m = re.search(r"totals: OLS ([\d.]+)M, TS ([\d.]+)M \(estimator layer ([\d.]+)M\)", region)
        check(m and abs(tot / 1e6 - float(m.group(1))) < 5e-3
              and abs(tot_ts / 1e6 - float(m.group(2))) < 5e-3
              and abs(abs(tot - tot_ts) / 1e6 - float(m.group(3))) < 5e-3,
              "[%s] totals + estimator layer match the seventh variant" % sec)
        m = re.search(r"PRE-REGISTERED: expected total ([\d.]+)M; envelope band \[([\d.]+)M, ([\d.]+)M\];"
                      r"\s+FALSIFICATION if the decisive-subset total falls outside \[([\d.]+)M, ([\d.]+)M\]",
                      region)
        check(m and abs(tot / 1e6 - float(m.group(1))) < 5e-2
              and abs((tot - band) / 1e6 - float(m.group(2))) < 5e-2
              and abs((tot + band) / 1e6 - float(m.group(3))) < 5e-2
              and abs((tot - 2 * band) / 1e6 - float(m.group(4))) < 5e-2
              and abs((tot + 2 * band) / 1e6 - float(m.group(5))) < 5e-2,
              "[%s] pre-registered band and falsification threshold match" % sec)
    m = re.search(r"heuristic third 6780970 -> ledger pred (\d+) each", pub112)
    p648 = int(led[648]["pred_gate_nodes_pass"])
    check(m and int(m.group(1)) == p648 == int(led[650]["pred_gate_nodes_pass"])
          and abs(fit(6780970) - p648) <= 1,
          "648/650 ledger predictions match the seventh-variant fit (both %d)" % p648)

    # --- 113th published output reverification (RM + MT-5000 layers) ---
    def verify_113(text, rm_tots, rm_layers, mt5):
        errs = []
        mm = re.search(r"OLS ([\d.]+) ([+-][\d.]+), statistics\.median TS ([\d.]+) ([+-][\d.]+),"
                       r" LOO env ([\d.]+); Siegel RM ([\d.]+) ([+-][\d.]+)", text)
        if not (mm and abs(float(mm.group(1)) - a) < 5e-5 and abs(float(mm.group(2)) - b) < 5e-6
                and abs(float(mm.group(3)) - a_ts) < 5e-5 and abs(float(mm.group(4)) - b_ts) < 5e-6
                and abs(float(mm.group(5)) - env) < 5e-5
                and abs(float(mm.group(6)) - a_rm) < 5e-5 and abs(float(mm.group(7)) - b_rm) < 5e-6):
            errs.append("113th [2] model line mismatch")
        for sec in ("3", "4", "5"):
            mm = re.search(r"\[%s\] new layers: Siegel RM total ([\d.]+)M \(OLS-RM layer ([\d.]+)M,"
                           r" inside band: (True|False)\)" % sec, text)
            if not mm:
                errs.append("113th RM line [%s] missing" % sec)
                continue
            if abs(float(mm.group(1)) - rm_tots[sec] / 1e6) > 5e-3:
                errs.append("113th RM total [%s] mismatch" % sec)
            if abs(float(mm.group(2)) - rm_layers[sec] / 1e6) > 5e-3:
                errs.append("113th OLS-RM layer [%s] mismatch" % sec)
            if mm.group(3) != "True":
                errs.append("113th inside-band [%s] not True" % sec)
            mm = re.search(r"\[%s\] MT 5000-trial fit-CI \[([\d.]+)M, ([\d.]+)M\]"
                           r" \(shift vs published 2000: ([\d.]+)M\)" % sec, text)
            if not mm:
                errs.append("113th MT-5000 line [%s] missing" % sec)
                continue
            lo5, hi5, sh = mt5[sec]
            if abs(float(mm.group(1)) - lo5 / 1e6) > 5e-3 or abs(float(mm.group(2)) - hi5 / 1e6) > 5e-3:
                errs.append("113th MT-5000 CI [%s] mismatch" % sec)
            if abs(float(mm.group(3)) - sh) > 5e-3:
                errs.append("113th MT-5000 shift [%s] mismatch" % sec)
        if "FAILURES: 0" not in text:
            errs.append("113th output lacks FAILURES: 0")
        return errs

    rm_tots, rm_layers = {}, {}
    for sec, rows_ in sets.items():
        ts_ = [tmap[r] for r in rows_]
        rm_tots[sec] = math.fsum(fit_rm(t) for t in ts_)
        rm_layers[sec] = abs(tots_ols[sec] - rm_tots[sec])
        check(tots_ols[sec] - bands[sec] <= rm_tots[sec] <= tots_ols[sec] + bands[sec],
              "[%s] RM total stays inside the pre-registered envelope band" % sec)
    rng = random.Random(110)
    idxs5 = [[rng.randrange(36) for _ in range(36)] for _ in range(5000)]
    mt5 = {}
    for sec, rows_ in sets.items():
        ts_ = [tmap[r] for r in rows_]
        region = pub112.split("[" + sec + "]")[1].split("[" + nxt[sec] + "]")[0]
        m = re.search(r"bootstrap fit-CI \(MT seed 110\): \[([\d.]+)M, ([\d.]+)M\]", region)
        tots5 = []
        for idx in idxs5:
            i2, s2 = ols_normal([xs[i] for i in idx], [ys[i] for i in idx])
            tots5.append(math.fsum((i2 + s2 * math.log(t)) * t for t in ts_))
        lo5, hi5 = qtile_v(tots5, 0.05), qtile_v(tots5, 0.95)
        shift = max(abs(lo5 / 1e6 - float(m.group(1))), abs(hi5 / 1e6 - float(m.group(2))))
        mt5[sec] = (lo5, hi5, shift)
        check(shift < 0.1, "[%s] MT 5000-trial shift %.3fM < 0.1M (seventh variant)" % (sec, shift))
    errs113 = verify_113(pubtext, rm_tots, rm_layers, mt5)
    check(errs113 == [], "113th published output reverified by the seventh variant (%s)" % errs113)
    print("[4] both published outputs regex-parsed: 112th model line, 101/101 per-row cells,")
    print("    9/9 fit-CI endpoints, 3 fit-LOO ranges, 3 totals + estimator layers, 3 bands +")
    print("    falsification thresholds, 648/650; 113th RM model/totals/layers/inside-band and")
    print("    MT-5000 CI/shift lines all match the seventh-variant recomputation")

    # ---------- [5] new robustness layers ----------
    # (a) xorshift64 fourth generator, 2000 trials, all three sections
    g = Xorshift64(114)
    idxs_x = [[g.index() for _ in range(36)] for _ in range(2000)]
    for sec, rows_ in sets.items():
        ts_ = [tmap[r] for r in rows_]
        region = pub112.split("[" + sec + "]")[1].split("[" + nxt[sec] + "]")[0]
        m = re.search(r"bootstrap fit-CI \(MT seed 110\): \[([\d.]+)M, ([\d.]+)M\]", region)
        tots_x = []
        for idx in idxs_x:
            i2, s2 = ols_normal([xs[i] for i in idx], [ys[i] for i in idx])
            tots_x.append(math.fsum((i2 + s2 * math.log(t)) * t for t in ts_))
        lox, hix = qtile_v(tots_x, 0.05) / 1e6, qtile_v(tots_x, 0.95) / 1e6
        dev = max(abs(lox - float(m.group(1))), abs(hix - float(m.group(2))))
        check(dev < 0.15, "[%s] xorshift64 fit-CI [%.2fM, %.2fM] within 0.15M of MT (dev %.3fM)"
              % (sec, lox, hix, dev))
        print("    [%s] new layer: xorshift64 fit-CI [%.2fM, %.2fM] (dev vs published MT %.3fM)"
              % (sec, lox, hix, dev))
    # (b) half-split stability of the 5000-trial MT set
    for sec, rows_ in sets.items():
        ts_ = [tmap[r] for r in rows_]
        halves = []
        for part in (idxs5[:2500], idxs5[2500:]):
            tots_h = []
            for idx in part:
                i2, s2 = ols_normal([xs[i] for i in idx], [ys[i] for i in idx])
                tots_h.append(math.fsum((i2 + s2 * math.log(t)) * t for t in ts_))
            halves.append((qtile_v(tots_h, 0.05), qtile_v(tots_h, 0.95)))
        lo5, hi5, _ = mt5[sec]
        dev = max(abs(halves[0][0] - lo5), abs(halves[0][1] - hi5),
                  abs(halves[1][0] - lo5), abs(halves[1][1] - hi5))
        check(dev < 0.1e6, "[%s] 5000-trial half-split endpoints within 0.1M (dev %.3fM)"
              % (sec, dev / 1e6))
        print("    [%s] new layer: half-split (2500/2500) fit-CI [%.2fM, %.2fM] / [%.2fM, %.2fM]"
              " (dev vs full %.3fM)" % (sec, halves[0][0] / 1e6, halves[0][1] / 1e6,
                                        halves[1][0] / 1e6, halves[1][1] / 1e6, dev / 1e6))
    # (c) Siegel RM jackknife: 36 leave-one-out refits
    jk_moves = []
    jk_bad = 0
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        xs2 = [xs[k] for k in keep]
        ys2 = [ys[k] for k in keep]
        per_i2 = []
        for u in range(len(xs2)):
            per_i2.append(med_v([(ys2[v] - ys2[u]) / (xs2[v] - xs2[u])
                                 for v in range(len(xs2)) if v != u]))
        b2 = med_v(per_i2)
        a2 = med_v([y - b2 * x for x, y in zip(xs2, ys2)])
        for sec, rows_ in sets.items():
            ts_ = [tmap[r] for r in rows_]
            tot_jk = math.fsum((a2 + b2 * math.log(t)) * t for t in ts_)
            if not (tots_ols[sec] - bands[sec] <= tot_jk <= tots_ols[sec] + bands[sec]):
                jk_bad += 1
            jk_moves.append(abs(tot_jk - rm_tots[sec]))
    check(jk_bad == 0, "RM jackknife: all 36x3 refit totals inside the envelope bands (bad %d)" % jk_bad)
    print("    RM-jackknife new layer: 36 refits x 3 totals all inside the envelope bands;")
    print("    max |jackknife RM total - full RM total| = %.2fM" % (max(jk_moves) / 1e6))
    print("[5] new layers: xorshift64 fourth generator, 5000-trial half-split stability,")
    print("    Siegel-RM jackknife (36 refits) - all inside the pre-registered bands")

    # ---------- [6] negative controls ----------
    t_tam = dict(tmap)
    t_tam[580] += 7
    check(abs(round(fit(t_tam[580])) - int(led[580]["pred_gate_nodes_pass"])) > 0,
          "control A re-fires under the seventh-variant fit")
    man_tam = dict(man13758[580])
    man_tam["legal"] += 1
    check(man_tam["legal"] != int(led[580]["legal"]),
          "control B re-fires (4-artifact cross-check)")
    ts_tam = [tmap[r] for r in bat]
    big = max(bat, key=lambda r: tmap[r])
    ts_tam[bat.index(big)] *= 3
    tot_b = math.fsum(fit(t) for t in [tmap[r] for r in bat])
    band_b = env * math.fsum(tmap[r] for r in bat)
    tot_tam = math.fsum(fit(t) for t in ts_tam)
    check(not (tot_b - 2 * band_b <= tot_tam <= tot_b + 2 * band_b),
          "control C re-fires (largest-row third x3 escapes the falsification band)")
    tam_d = pubtext.replace("Siegel RM total 250.10M", "Siegel RM total 250.11M")
    check(tam_d != pubtext, "control D: RM-total tamper applied (no-op replace guard)")
    check(len(verify_113(tam_d, rm_tots, rm_layers, mt5)) > 0,
          "control D fires (113th published RM total tamper detected)")
    tam_e = pubtext.replace("shift vs published 2000: 0.018M", "shift vs published 2000: 0.081M")
    check(tam_e != pubtext, "control E: MT-5000 shift tamper applied (no-op replace guard)")
    check(len(verify_113(tam_e, rm_tots, rm_layers, mt5)) > 0,
          "control E fires (113th published shift tamper detected)")
    print("[6] negative controls A/B/C re-fired under the seventh variant; new published-text")
    print("    controls D (RM total 250.10M->250.11M) and E (shift 0.018M->0.081M) both detected")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 113th kit 1 stands: unchanged re-execution")
    print("byte-identical, every number in both published layers reproduced by a seventh")
    print("structural variant, three new robustness layers (xorshift64 generator,")
    print("half-split trial stability, RM jackknife) leave every pre-registered band intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registrations verified here")
    print("are falsifiable planning predictions only; no measurement was made.")


if __name__ == "__main__":
    main()
