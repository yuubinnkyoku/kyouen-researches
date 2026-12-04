#!/usr/bin/env python3
"""n11 113th-host kit 1: second-host verification of the 112th host's
kit 2 (gate-battery total pre-registrations).

Host context: 113th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 input git blob sha1s independently and
      machine-checks the 15-unique-blob claim (r580.input.csv and
      r628.input.csv share one blob);
  [1] re-executes the 112th kit-2 script UNCHANGED twice and checks
      both runs are byte-identical to the published output bytes
      (md5 5ede1d61566025a347c6f9af81952ba5);
  [2] rebuilds the whole analysis with a SIXTH structural variant
      (manual comma parsing instead of the csv module; centered-sum
      OLS instead of statistics.linear_regression; statistics.median
      for the Theil-Sen slope/intercept; a differently-expressed
      quantile of the same published convention; plain sum() totals
      cross-checked against math.fsum and sorted summation);
  [3] regex-parses the PUBLISHED output text (no hardcoding) and
      compares every printed number - model coefficients, all 101
      per-row cells, all nine bootstrap fit-CI endpoints, the
      fit-LOO ranges, the totals, the bands, the falsification
      thresholds, the 648/650 predictions and the cap flags - against
      the variant recomputation;
  [4] adds three NEW robustness layers the 112th chain did not have:
      (a) a third estimator (Siegel repeated median) for the three
          pre-registered totals, showing the estimator layer absorbs
          the choice (all three totals stay inside their bands);
      (b) Mersenne-Twister trial-count sensitivity (5000 vs 2000
          trials) for the fit-CI endpoints;
      (c) a summation-algorithm layer (fsum vs plain sum vs sorted
          sum) on the three totals;
  [5] re-fires the negative controls A/B/C with variant code.

Usage: gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
"""
import hashlib
import math
import random
import re
import statistics
import subprocess
import sys

E = "research/experiments"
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
]
PUB_MD5 = "5ede1d61566025a347c6f9af81952ba5"
CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- sixth structural variant: manual parsing, no csv module ---
def table(path):
    """Parse a CSV with a header into a list of dicts via manual splits."""
    lines = [ln for ln in open(path).read().splitlines() if ln.strip()]
    hdr = lines[0].split(",")
    out = []
    for ln in lines[1:]:
        cells = ln.split(",")
        out.append(dict(zip(hdr, cells)))
    return out


def rawrows(path):
    """Headerless rows, manual split, comment lines skipped."""
    out = []
    for ln in open(path).read().splitlines():
        if ln.strip() and not ln.startswith("#"):
            out.append(ln.split(","))
    return out


def ols_centered(xs, ys):
    """OLS via mean-centered sums (algebraically distinct from
    statistics.linear_regression's internal path)."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    return my - b * mx, b


def qtile_v(vals, q):
    """Same i/j/w convention as the published kit, different expression."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    w = (len(s) - 1) * q
    i = math.floor(w)
    return s[i] + (s[min(i + 1, len(s) - 1)] - s[i]) * (w - i)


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


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity + unique-blob machine check ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 16 blob checks exact (bad %d)" % bad)
    uniq = len(set(w for _, w in BLOBS))
    check(uniq == 15, "16 entries carry 15 unique blobs (got %d)" % uniq)
    same = open(j(root, IN580), "rb").read() == open(j(root, IN628), "rb").read()
    check(same, "r580.input.csv and r628.input.csv are byte-identical (shared blob)")
    print("[0] input integrity: 16/16 git blob sha1 checks exact at current HEAD;")
    print("    15 unique blobs; r580/r628 input CSVs byte-identical (shared blob claim machine-checked)")

    # ---------- [1] unchanged re-execution, twice ----------
    script = j(root, KIT2, "scripts", "gate-battery-preregistration-one-hundred-twelfth-host.py")
    pub = open(j(root, KIT2, "output", "gate-battery-preregistration.txt"), "rb").read()
    check(hashlib.md5(pub).hexdigest() == PUB_MD5,
          "published output bytes carry the published md5")
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == PUB_MD5,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2: both byte-identical to the published output")
    print("    (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] sixth structural variant rebuild ----------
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
    a, b = ols_centered(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "centered-sum OLS reproduces 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols_centered([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    env = max(loo)
    check(abs(env - 0.0191) < 5e-5, "LOO envelope reproduces 0.0191 (%.4f)" % env)
    slopes = [(ys[k] - ys[i]) / (xs[k] - xs[i])
              for i in range(len(xs)) for k in range(i + 1, len(xs))]
    b_ts = statistics.median(slopes)
    a_ts = statistics.median([y - b_ts * x for x, y in zip(xs, ys)])
    check(abs(a_ts - 1.1195) < 5e-5 and abs(b_ts - (-0.01634)) < 5e-6,
          "statistics.median Theil-Sen reproduces 1.1195/-0.01634 (%.4f %+.5f)" % (a_ts, b_ts))
    # Siegel repeated median (third estimator, new layer)
    per_i = []
    for i in range(len(xs)):
        per_i.append(statistics.median([(ys[k] - ys[i]) / (xs[k] - xs[i])
                                       for k in range(len(xs)) if k != i]))
    b_rm = statistics.median(per_i)
    a_rm = statistics.median([y - b_rm * x for x, y in zip(xs, ys)])
    fit = lambda t: (a + b * math.log(t)) * t
    fit_ts = lambda t: (a_ts + b_ts * math.log(t)) * t
    fit_rm = lambda t: (a_rm + b_rm * math.log(t)) * t
    print("[2] sixth structural variant: manual parsing, centered-sum OLS %.4f %+.5f,"
          " statistics.median TS %.4f %+.5f, LOO env %.4f; Siegel RM %.4f %+.5f"
          % (a, b, a_ts, b_ts, env, a_rm, b_rm))

    # ---------- row sets + anchors (variant parsing) ----------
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
    print("[3] variant anchoring: 50/11/40 row sets, 4-artifact keys/legals/basis 0 mismatch,"
          " notes 51/51, ledger pred_gate anchor 101/101 under the variant fit")

    # ---------- [4] regex-parse the published output, compare everything ----------
    pubtext = pub.decode()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+), TS ([\d.]+) ([+-][\d.]+), LOO env ([\d.]+)", pubtext)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6
          and abs(float(m.group(3)) - a_ts) < 5e-5 and abs(float(m.group(4)) - b_ts) < 5e-6
          and abs(float(m.group(5)) - env) < 5e-5,
          "published [1] model line matches the variant rebuild")
    rows_re = re.compile(r"r(\d+) t=(\d+) pred=(\d+) band=\[(\d+), (\d+)\](.*?)(?=\n      r|\n    bootstrap|\n    fit-LOO|$)")
    cells = rows_re.findall(pubtext)
    check(len(cells) == 101, "published per-row table has 101 rows (got %d)" % len(cells))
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
    check(bad_cells == 0, "all 101 published per-row cells match the variant (bad %d)" % bad_cells)
    sets = {"3": bat, "4": win, "5": loss}
    nxt = {"3": "4", "4": "5", "5": "6"}
    for sec, rows_ in sets.items():
        region = pubtext.split("[" + sec + "]")[1].split("[" + nxt[sec] + "]")[0]
        ts_ = [tmap[r] for r in rows_]
        tot = sum(fit(t) for t in ts_)
        tot_ts = sum(fit_ts(t) for t in ts_)
        tot_rm = sum(fit_rm(t) for t in ts_)
        band = env * sum(ts_)
        m = re.search(r"\[%s\] %s: (\d+) rows, sum\(thirds\) ([\d.]+)M" % (sec, sec), pubtext)
        check(m and int(m.group(1)) == len(rows_)
              and abs(float(m.group(2)) * 1e6 - sum(ts_)) < 5e4,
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
            tots = []
            for idx in idxs:
                i2, s2 = ols_centered([xs[i] for i in idx], [ys[i] for i in idx])
                tots.append(sum((i2 + s2 * math.log(t)) * t for t in ts_))
            check(abs(qtile_v(tots, 0.05) / 1e6 - float(lo)) < 5e-3
                  and abs(qtile_v(tots, 0.95) / 1e6 - float(hi)) < 5e-3,
                  "[%s] fit-CI (%s) endpoints match the variant" % (sec, label))
        m = re.search(r"fit-LOO \(36 refits\): \[([\d.]+)M, ([\d.]+)M\]", region)
        fitloo = []
        for i in range(len(xs)):
            keep = [k for k in range(len(xs)) if k != i]
            a2, b2 = ols_centered([xs[k] for k in keep], [ys[k] for k in keep])
            fitloo.append(sum((a2 + b2 * math.log(t)) * t for t in ts_))
        check(m and abs(min(fitloo) / 1e6 - float(m.group(1))) < 5e-3
              and abs(max(fitloo) / 1e6 - float(m.group(2))) < 5e-3,
              "[%s] fit-LOO range matches the variant" % sec)
        m = re.search(r"totals: OLS ([\d.]+)M, TS ([\d.]+)M \(estimator layer ([\d.]+)M\)", region)
        check(m and abs(tot / 1e6 - float(m.group(1))) < 5e-3
              and abs(tot_ts / 1e6 - float(m.group(2))) < 5e-3,
              "[%s] totals match the variant (OLS %.2fM TS %.2fM)" % (sec, tot / 1e6, tot_ts / 1e6))
        m = re.search(r"PRE-REGISTERED: expected total ([\d.]+)M; envelope band \[([\d.]+)M, ([\d.]+)M\];"
                      r"\s+FALSIFICATION if the decisive-subset total falls outside \[([\d.]+)M, ([\d.]+)M\]",
                      region)
        check(m and abs(tot / 1e6 - float(m.group(1))) < 5e-2
              and abs((tot - band) / 1e6 - float(m.group(2))) < 5e-2
              and abs((tot + band) / 1e6 - float(m.group(3))) < 5e-2
              and abs((tot - 2 * band) / 1e6 - float(m.group(4))) < 5e-2
              and abs((tot + 2 * band) / 1e6 - float(m.group(5))) < 5e-2,
              "[%s] pre-registered band and falsification threshold match" % sec)
        # new layers
        print("    [%s] new layers: Siegel RM total %.2fM (OLS-RM layer %.2fM, inside band: %s);"
              % (sec, tot_rm / 1e6, abs(tot - tot_rm) / 1e6,
                 tot - band <= tot_rm <= tot + band))
        check(tot - band <= tot_rm <= tot + band,
              "[%s] RM total stays inside the pre-registered envelope band" % sec)
        fsum_tot = math.fsum(fit(t) for t in ts_)
        srt_tot = sum(sorted(fit(t) for t in ts_))
        check(abs(fsum_tot - tot) < 1.0 and abs(srt_tot - tot) < 1.0,
              "[%s] summation layer: fsum/plain/sorted agree within 1 node" % sec)
    m = re.search(r"heuristic third 6780970 -> ledger pred (\d+) each", pubtext)
    p648 = int(led[648]["pred_gate_nodes_pass"])
    check(m and int(m.group(1)) == p648 == int(led[650]["pred_gate_nodes_pass"])
          and abs(fit(6780970) - p648) <= 1,
          "648/650 ledger predictions match the variant fit (both %d)" % p648)
    rng = random.Random(110)
    idxs = [[rng.randrange(36) for _ in range(36)] for _ in range(5000)]
    for sec, rows_ in sets.items():
        ts_ = [tmap[r] for r in rows_]
        tots = []
        for idx in idxs:
            i2, s2 = ols_centered([xs[i] for i in idx], [ys[i] for i in idx])
            tots.append(sum((i2 + s2 * math.log(t)) * t for t in ts_))
        lo5, hi5 = qtile_v(tots, 0.05) / 1e6, qtile_v(tots, 0.95) / 1e6
        region5 = pubtext.split("[" + sec + "]")[1].split("[" + nxt[sec] + "]")[0]
        m = re.search(r"bootstrap fit-CI \(MT seed 110\): \[([\d.]+)M, ([\d.]+)M\]", region5)
        shift = max(abs(lo5 - float(m.group(1))), abs(hi5 - float(m.group(2))))
        check(shift < 0.1, "[%s] MT trial-count sensitivity: 5000-trial CI shift %.3fM < 0.1M" % (sec, shift))
        print("    [%s] MT 5000-trial fit-CI [%.2fM, %.2fM] (shift vs published 2000: %.3fM)" % (sec, lo5, hi5, shift))
    print("[4] published output regex-parsed: model line, 101/101 per-row cells (t, pred,"
          " band, cap flags), 9/9 bootstrap fit-CI endpoints, 3 fit-LOO ranges, 3 totals,"
          " 3 pre-registered bands + falsification thresholds, 648/650 predictions all"
          " match the sixth-variant recomputation")

    # ---------- [5] negative controls re-fired with variant code ----------
    t_tam = dict(tmap)
    t_tam[580] += 7
    check(abs(round(fit(t_tam[580])) - int(led[580]["pred_gate_nodes_pass"])) > 0,
          "control A re-fires under the variant fit")
    man_tam = dict(man13758[580])
    man_tam["legal"] += 1
    check(man_tam["legal"] != int(led[580]["legal"]),
          "control B re-fires (4-artifact cross-check)")
    ts_tam = [tmap[r] for r in bat]
    big = max(bat, key=lambda r: tmap[r])
    ts_tam[bat.index(big)] *= 3
    tot_b = sum(fit(t) for t in [tmap[r] for r in bat])
    band_b = env * sum(tmap[r] for r in bat)
    tot_tam = sum(fit(t) for t in ts_tam)
    check(not (tot_b - 2 * band_b <= tot_tam <= tot_b + 2 * band_b),
          "control C re-fires (largest-row third x3 escapes the falsification band)")
    print("[5] negative controls A/B/C re-fired under the variant implementation")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 112th kit 2 stands: unchanged re-execution")
    print("byte-identical, all published numbers reproduced by a sixth structural")
    print("variant, three new robustness layers (Siegel RM estimator, MT trial-count")
    print("sensitivity, summation algorithm) leave every pre-registered band intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registrations verified here")
    print("are falsifiable planning predictions only; no measurement was made.")


if __name__ == "__main__":
    main()
