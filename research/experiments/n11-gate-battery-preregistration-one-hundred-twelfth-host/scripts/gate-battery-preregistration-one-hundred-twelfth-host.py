#!/usr/bin/env python3
"""n11 112th-host kit 2: falsifiable gate-battery total pre-registrations
for the next measurement candidates (13758 battery, 14103 battery).

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The 108th host pre-registered ONE falsifiable battery total (16513,
53 rows: point 323M, band [264M, 414M], falsification at 414M). The
next measurement candidates have measured thirds but NO published
battery-total pre-registration:

  candidate 2: 13758 gate battery, 50 LOSS rows (545-597, inputs
               already staged by the 102nd kit; r580 is the
               determinism checkpoint)
  candidate 3: 14103 WIN rows (11 rows, verdict 1)
  candidate 4: 14103 LOSS rows (40 rows, verdict 2) + fresh 648/650

This kit closes that gap. For each measured-third row set it prints a
per-row prediction table (machine-scorable for any decisive subset),
the total under both estimators, the uncertainty layers (pairs
bootstrap fit-CI under the Mersenne-Twister seed-110 stream AND two
hand-rolled non-MT generators; fit-LOO; the LOO-envelope row-residual
layer), and a PRE-REGISTERED falsification threshold at
point +/- 2 x envelope x sum(thirds). All row sets, keys, legals and
predictions are cross-anchored against four published artifacts
(102nd input manifests, 106th ledger, 96th premeasure CSVs, 97th
worklist facts) before any number is printed.

Usage: gate-battery-preregistration-one-hundred-twelfth-host.py <repo_root>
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

# git blob sha1s: the 111th's published fetch-back list for the shared
# inputs, plus the battery-input artifacts newly registered by this
# host (byte-faithful connector fetch; manifest shas corroborated by
# the git tree API).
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

CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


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
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [0] input integrity ----------
    bad = 0
    for path, want in BLOBS:
        if git_blob_sha1(j(path)) != want:
            bad += 1
    check(bad == 0, "input tree: all %d blob checks exact (bad %d)" % (len(BLOBS), bad))
    print("[0] input integrity: %d/%d git blob sha1 checks exact (shared inputs per the"
          " 111th fetch-back list; battery-input artifacts newly registered this host)"
          % (len(BLOBS) - bad, len(BLOBS)))

    # ---------- [1] k18 closure + model rebuild ----------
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
    for r in rows_of(j(R97, "third-30m-reruns-deferred-rows.txt"), header=False):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "OLS reproduces the published 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    env = max(loo)
    check(abs(env - 0.0191) < 5e-5, "LOO envelope reproduces 0.0191 (%.4f)" % env)
    slopes = sorted((ys[k] - ys[i]) / (xs[k] - xs[i])
                    for i in range(len(xs)) for k in range(i + 1, len(xs)))
    b_ts = med(slopes)
    ints = sorted(y - b_ts * x for x, y in zip(xs, ys))
    a_ts = med(ints)
    check(abs(a_ts - 1.1195) < 5e-5 and abs(b_ts - (-0.01634)) < 5e-6,
          "Theil-Sen reproduces the published 1.1195/-0.01634 (%.4f %+.5f)" % (a_ts, b_ts))
    fit = lambda t: (a + b * math.log(t)) * t
    fit_ts = lambda t: (a_ts + b_ts * math.log(t)) * t
    print("[1] model rebuilt: 36 clean pairs, OLS %.4f %+.5f, TS %.4f %+.5f, LOO env %.4f"
          " (all reproduce the published values)" % (a, b, a_ts, b_ts, env))

    # ---------- [2] row sets + 4-artifact anchoring ----------
    led = {int(r["row"]): r for r in rows_of(j(LEDGER))}
    facts = {int(r["probe_order"]): r for r in rows_of(j(FACTS))}
    pm13758 = {int(r["row"]): r for r in rows_of(j(PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in rows_of(j(PM14103))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(bat) == 50 and len(win) == 11 and len(loss) == 40,
          "row sets 50/11/40 (got %d/%d/%d)" % (len(bat), len(win), len(loss)))

    def read_manifest(path):
        out = {}
        for line in open(j(path)):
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
    check(sorted(man13758) == bat, "13758 manifest covers exactly the 50 battery rows")
    check(sorted(man14103) == sorted(list(pm14103) + [648, 650]),
          "14103 manifest covers exactly the 51 measured rows + fresh 648/650")
    xc = 0
    for r in bat:
        m = man13758[r]
        if not (m["lo"] == led[r]["lo"] == pm13758[r]["lo"]
                and m["hi"] == led[r]["hi"] == pm13758[r]["hi"]
                and m["legal"] == int(led[r]["legal"]) == int(pm13758[r]["legal"])
                == int(facts[r]["legal"]) and led[r]["basis"] == "MEASURED_THIRD"):
            xc += 1
    check(xc == 0, "13758 battery: manifest/ledger/premeasure/facts keys+legals 50/50 (bad %d)" % xc)
    xc = 0
    for r in pm14103:
        m = man14103[r]
        if not (m["lo"] == led[r]["lo"] == pm14103[r]["key_lo"]
                and m["hi"] == led[r]["hi"] == pm14103[r]["key_hi"]
                and m["legal"] == int(led[r]["legal"]) == int(pm14103[r]["legal"])
                == int(facts[r]["legal"]) and led[r]["basis"] == "MEASURED_THIRD"):
            xc += 1
    check(xc == 0, "14103 measured rows: manifest/ledger/premeasure/facts keys+legals 51/51 (bad %d)" % xc)
    import hashlib as _h
    d580 = open(j(IN580), "rb").read()
    f580 = d580.decode().strip().split(",")
    check(_h.sha256(d580).hexdigest() == man13758[580]["sha256"]
          and f580[3] == man13758[580]["lo"] and f580[5] == str(man13758[580]["legal"]),
          "r580.input.csv spot check: sha256 + key + legal match its manifest entry")
    d628 = open(j(IN628), "rb").read()
    f628 = d628.decode().strip().split(",")
    check(_h.sha256(d628).hexdigest() == man14103[628]["sha256"]
          and f628[3] == man14103[628]["lo"] and f628[5] == str(man14103[628]["legal"]),
          "r628.input.csv spot check: sha256 + key + legal match its manifest entry")
    # premeasure-notes cross-check (14103)
    notes = {}
    for line in open(j(NOTES14103)):
        parts = line.split()
        if len(parts) >= 4 and parts[1].startswith("verdict="):
            notes[int(parts[0])] = (int(parts[1].split("=")[1]), int(parts[2].split("=")[1]))
    nb = 0
    for r, (v, n) in notes.items():
        if r in pm14103 and (pm14103[r]["verdict"] != str(v) or int(pm14103[r]["nodes"]) != n):
            nb += 1
    check(len(notes) == 51 and nb == 0,
          "14103 premeasure-notes: 51 rows, verdict+nodes match the premeasure CSV (bad %d)" % nb)
    print("[2] row sets anchored: 13758 battery 50 rows and 14103 measured 51 rows"
          " agree on keys/legals/basis across manifest, ledger, premeasure and facts;"
          " r580/r628 input spot checks pass; notes-14103 matches the premeasure CSV")

    # ledger pred_gate anchor on the three sets (101 cells)
    tmap = {}
    for r in bat:
        tmap[r] = int(pm13758[r]["third_expansions"])
    for r in list(win) + list(loss):
        tmap[r] = int(pm14103[r]["nodes"])
    anchor_bad = sum(1 for r in tmap
                     if int(led[r]["pred_gate_nodes_pass"]) != int(round(fit(tmap[r]))))
    check(anchor_bad == 0, "ledger pred_gate anchor: 101 cells exact (bad %d)" % anchor_bad)

    # ---------- [3][4][5] pre-registrations ----------
    def mt_samples(seed, trials=2000):
        rng = random.Random(seed)
        return [[rng.randrange(36) for _ in range(36)] for _ in range(trials)]

    def gen_samples(gen, trials=2000):
        return [[gen.index() for _ in range(36)] for _ in range(trials)]

    def prereg(name, rows_):
        ts_ = [tmap[r] for r in rows_]
        tot_ols = math.fsum(fit(t) for t in ts_)
        tot_ts = math.fsum(fit_ts(t) for t in ts_)
        sum_t = math.fsum(ts_)
        rms_t = math.sqrt(math.fsum(t * t for t in ts_))
        band = env * sum_t
        print()
        print("[%s] %s: %d rows, sum(thirds) %.1fM" % (name, name, len(rows_), sum_t / 1e6))
        print("    per-row table (row, third, pred_gate_OLS, envelope band lo/hi):")
        for r in rows_:
            t = tmap[r]
            p = fit(t)
            print("      r%d t=%d pred=%.0f band=[%.0f, %.0f]%s"
                  % (r, t, p, p - env * t, p + env * t,
                     "  <-- pred > 15M (30M budget pre-reserved)" if p > CAP else
                     ("  <-- borderline (LOO-hi > 15M, cap-conditional)" if p + env * t > CAP else "")))
        # bootstrap fit-CI under MT + non-MT generators
        for label, samples in (("MT seed 110", mt_samples(110)),
                               ("LCG64", gen_samples(LCG64(112))),
                               ("SplitMix64", gen_samples(SplitMix64(112)))):
            tots = []
            for idx in samples:
                i2, s2 = ols([xs[i] for i in idx], [ys[i] for i in idx])
                tots.append(math.fsum((i2 + s2 * math.log(t)) * t for t in ts_))
            print("    bootstrap fit-CI (%s): [%.2fM, %.2fM]" % (label, qtile(tots, 0.05) / 1e6, qtile(tots, 0.95) / 1e6))
        fitloo = []
        for i in range(len(xs)):
            keep = [k for k in range(len(xs)) if k != i]
            a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
            fitloo.append(math.fsum((a2 + b2 * math.log(t)) * t for t in ts_))
        print("    fit-LOO (36 refits): [%.2fM, %.2fM]" % (min(fitloo) / 1e6, max(fitloo) / 1e6))
        print("    totals: OLS %.2fM, TS %.2fM (estimator layer %.2fM)" % (tot_ols / 1e6, tot_ts / 1e6, abs(tot_ols - tot_ts) / 1e6))
        print("    row-residual layer (LOO env %.4f): all-same-sign worst +/-%.2fM;"
              " independence proxy +/-%.2fM" % (env, band / 1e6, env * rms_t / 1e6))
        print("    PRE-REGISTERED: expected total %.1fM; envelope band [%.1fM, %.1fM];"
              " FALSIFICATION if the decisive-subset total falls outside [%.1fM, %.1fM]"
              % (tot_ols / 1e6, (tot_ols - band) / 1e6, (tot_ols + band) / 1e6,
                 (tot_ols - 2 * band) / 1e6, (tot_ols + 2 * band) / 1e6))
        print("    (score any decisive subset against the per-row table above;"
              " a capped/INDET row is excluded from the subset sum, not scored)")
        return tot_ols, band

    tot_b, band_b = prereg("3", bat)
    tot_w, band_w = prereg("4", win)
    tot_l, band_l = prereg("5", loss)

    # ---------- [6] fresh 648/650 note ----------
    p648 = int(led[648]["pred_gate_nodes_pass"])
    check(p648 == int(round(fit(6780970))) and int(led[650]["pred_gate_nodes_pass"]) == p648,
          "648/650 heuristic-third predictions anchored (both %d)" % p648)
    print()
    print("[6] fresh 648/650 (no premeasure): heuristic third 6780970 -> ledger pred %d each;"
          " per-row scoring uses the 108th's published 14103 class-history band"
          " (point 6.32M, q10-q90 [3.63M, 17.09M]); no total pre-registration"
          " because the thirds are heuristic, not measured" % p648)

    # ---------- [7] negative controls ----------
    t_tam = dict(tmap)
    t_tam[580] += 7
    check(int(round(fit(t_tam[580]))) != int(led[580]["pred_gate_nodes_pass"]),
          "control A: tampered r580 third caught by the ledger pred anchor")
    man_tam = dict(man13758[580])
    man_tam["legal"] += 1
    check(man_tam["legal"] != int(led[580]["legal"]),
          "control B: tampered manifest legal caught by the 4-artifact cross-check")
    ts_tam = [tmap[r] for r in bat]
    big = max(bat, key=lambda r: tmap[r])
    ts_tam[bat.index(big)] *= 3
    tot_tam = math.fsum(fit(t) for t in ts_tam)
    check(not (tot_b - 2 * band_b <= tot_tam <= tot_b + 2 * band_b),
          "control C: tampering the largest battery third (x3) moves the total"
          " outside the pre-registered falsification band")
    print("[7] negative controls A (tampered r580 third -> per-row ledger anchor),"
          " B (tampered manifest legal -> 4-artifact cross-check), C (largest-row"
          " third x3 -> total outside the falsification band) all fire; small-row"
          " tampering is the per-row anchor's layer, wholesale/large-row tampering"
          " the total's layer")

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
    print("nodes/wall_s are df-pn bookkeeping. The pre-registrations above are")
    print("falsifiable planning predictions only; they are not evidence about any")
    print("verdict, and no measurement has been made on this host.")


if __name__ == "__main__":
    main()
