#!/usr/bin/env python3
"""n11 115th-host kit 5: second-host verification of the 114th host's
kit 5 (cross-class per-row transfer second-host verification).

Host context: 115th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 114th kit-5 verified
      at current HEAD, plus the 114th kit-5 script/output/audit-log
      blobs (16 checks, 16 unique), and the 114th script/output md5
      self-claims with the 43-line output claim;
  [1] re-executes the 114th kit-5 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds all three estimators with a TWELFTH structural variant:
      exact rational (Fraction) arithmetic end-to-end (plain history
      refit, transfer-anchored refit, 1/third-weighted refit);
  [3] regex-parses the 114th published output and verifies its fit
      lines, transfer-anchored r574 line (pred 15617269, band
      [15260568, 15973971], gate 15412011 -> INSIDE), critical-envelope
      line and weighted-OLS line under print-convention string
      equality against the exact recomputation;
  [4] re-fires the domain anchors under the exact fit: the 4/4
      cross-class INSIDE verdicts under the history refit (worst |rel|
      0.0109 = 57% of envelope_h) and the per-row critical margins
      (0.57x/0.09x/0.07x/0.00x);
  [5] adds two NEW layers: (a) an exact 12-cell estimator-by-row
      verdict matrix - all four cross-class rows under all three
      estimators (history, anchored, weighted) checked by exact
      rational interval containment, 12/12 INSIDE; (b) a
      rounding-boundary distance audit of every string anchor;
  [6] re-fires negative controls and adds two published-text controls
      (tampering the 114th r574 INSIDE verdict and its weighted-OLS
      slope must be detected).

Usage: crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT114 = E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py"
OUT114 = KIT114 + "/output/second-host-verification.txt"
LOG114 = KIT114 + "/output/audit-logs.txt"

BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py", "a6b8539ea1b193548c18385b8eb117776a8759ab"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "3ba8feafcb875e61d2912071ba3b4e8f3312a5ec"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "f612a0d37ae3963a29394b07ff08dba572a308b5"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/scripts/crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py", "9c874292681eae7010ba3a257720b0bdf3bcc051"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/output/crossclass-perrow-retrovalidation.txt", "6dea0ba82f4907bae06beaa62c4abfa9a266cbbd"),
    (SCR114, "0c967e755cc9bd6e691b62ae7a569cc958428470"),
    (OUT114, "6e7cd77d2068fc7f14bff0fb777a8e713c25084c"),
    (LOG114, "749edcee1866e256a3574a0c403433d0c20b7206"),
]
MD5_SCR114 = "dd10e26ec4aad6df82617898bbb8069b"
MD5_OUT114 = "1932675b29bb643604a64d97fb74d986"
MD5_LOG114 = "96d85b09b969493ccd1a2579efb025b9"
LINES114 = 43
NBLOBS = 16
NUNIQ = 16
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

def main():
    root = sys.argv[1]
    XC = [574, 580, 582, 585]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    check(hashlib.md5(open(j(root, SCR114), "rb").read()).hexdigest() == MD5_SCR114,
          "114th kit-5 script carries its audit-log md5 claim")
    pub114 = open(j(root, OUT114), "rb").read()
    check(hashlib.md5(pub114).hexdigest() == MD5_OUT114,
          "114th kit-5 output carries the audit-log md5 claim")
    check(len(pub114.decode().splitlines()) == LINES114,
          "114th kit-5 output has the claimed %d lines" % LINES114)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 114th kit-5 script/output md5 claims + %d-line claim" % (NUNIQ, LINES114))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 114th kit-5 script, twice ----------
    script = j(root, SCR114)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT114,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 114th kit-5 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] twelfth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    histkeys = sorted(k for k in range(492, 520) if third[k] < CAP)
    check(len(histkeys) == 23, "23 clean history rows (got %d)" % len(histkeys))
    hx = [F(math.log(third[k])) for k in histkeys]
    hy = [F(gate[k], third[k]) for k in histkeys]
    ha, hb = ols(hx, hy)
    henv = loo_env(hx, hy)
    anch = histkeys + [580, 582, 585]
    ax = [F(math.log(third[k])) for k in anch]
    ay = [F(gate[k], third[k]) for k in anch]
    aa, ab = ols(ax, ay)
    aenv = loo_env(ax, ay)
    wa, wb = wols(hx, hy, [F(1, third[k]) for k in histkeys])
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4),
               ("anch a", aa, 4), ("anch b", ab, 5), ("anch env", aenv, 4),
               ("wOLS a", wa, 4), ("wOLS b", wb, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] twelfth structural variant (exact rational): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f;"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))
    print("    anchored refit %.4f %+.5f env %.4f; weighted refit %.4f %+.5f"
          % (float(aa), float(ab), float(aenv), float(wa), float(wb)))

    # ---------- [3] regex-parse the 114th published output ----------
    pubtext = pub114.decode()
    m = re.search(r"full fit ([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                  r" ([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env)
          and m.group(4) == "%.4f" % float(ha) and m.group(5) == "%+.5f" % float(hb)
          and m.group(6) == "%.4f" % float(henv),
          "114th fit lines match the exact recomputation (string equality)")
    # transfer-anchored r574 line (114th [4](a))
    t574 = third[574]
    pred = (aa + ab * F(math.log(t574))) * t574
    arel = abs(F(gate[574], t574) - (aa + ab * F(math.log(t574))))
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+) env ([\d.]+); r574 re-scored"
                  r" out-of-sample: pred (\d+), band \[(\d+), (\d+)\], gate (\d+)"
                  r" -> (INSIDE|OUTSIDE) \(\|rel\| ([\d.]+) = (\d+)% of the anchored"
                  r" envelope\)", pubtext)
    check(m and m.group(1) == "%.4f" % float(aa) and m.group(2) == "%+.5f" % float(ab)
          and m.group(3) == "%.4f" % float(aenv)
          and int(m.group(4)) == round(float(pred))
          and int(m.group(5)) == round(float(pred - aenv * t574))
          and int(m.group(6)) == round(float(pred + aenv * t574))
          and int(m.group(7)) == gate[574] and m.group(8) == "INSIDE"
          and m.group(9) == "%.4f" % float(arel)
          and int(m.group(10)) == round(100 * float(arel) / float(aenv)),
          "114th transfer-anchored r574 line matches the exact recomputation")
    # critical-envelope line (114th [4](b))
    rels = {k: abs(F(gate[k], third[k]) - (ha + hb * F(math.log(third[k])))) for k in XC}
    caught = sum(1 for k in XC if float(rels[k]) > 0.5 * float(henv))
    m = re.search(r"per-row rule holds down\s+to ([\d.]+)x envelope_h on r574"
                  r" \(worst \|rel\| = (\d+)%\), ([\d.]+)x on r582, ([\d.]+)x on r585,"
                  r" ([\d.]+)x on r580; at 0.5x envelope_h the rule already catches"
                  r" (\d)/4 rows", pubtext)
    check(m and abs(float(m.group(1)) - float(rels[574]) / float(henv)) < 0.005
          and int(m.group(2)) == round(100 * float(rels[574]) / float(henv))
          and abs(float(m.group(3)) - float(rels[582]) / float(henv)) < 0.005
          and abs(float(m.group(4)) - float(rels[585]) / float(henv)) < 0.005
          and abs(float(m.group(5)) - float(rels[580]) / float(henv)) < 0.005
          and int(m.group(6)) == caught,
          "114th critical-envelope line matches the exact recomputation")
    # weighted-OLS line (114th [4](c))
    wrels = {k: abs(F(gate[k], third[k]) - (wa + wb * F(math.log(third[k])))) for k in XC}
    m = re.search(r"weighted-OLS history refit \(weights 1/third,"
                  r" variance-stabilizing\): ([\d.]+) ([+-][\d.]+); (\d)/(\d) INSIDE,"
                  r" worst \|rel\| ([\d.]+) = (\d+)% of envelope_h", pubtext)
    check(m and m.group(1) == "%.4f" % float(wa) and m.group(2) == "%+.5f" % float(wb)
          and int(m.group(3)) == 4 and int(m.group(4)) == 4
          and m.group(5) == "%.4f" % float(max(wrels.values()))
          and int(m.group(6)) == round(100 * float(max(wrels.values())) / float(henv)),
          "114th weighted-OLS line matches the exact recomputation (string equality)")
    print("[3] 114th published output regex-parsed: fit lines, transfer-anchored")
    print("    r574 line (pred/band/gate/INSIDE), critical-envelope line,")
    print("    weighted-OLS line all match the exact recomputation")

    # ---------- [4] domain anchors under the exact fit ----------
    def inside(k, a_, b_, env_):
        t = third[k]
        pt = (a_ + b_ * F(math.log(t))) * t
        return pt - env_ * t <= gate[k] <= pt + env_ * t

    ins_hist = sum(1 for k in XC if inside(k, ha, hb, henv))
    check(ins_hist == 4, "cross-class rows 4/4 INSIDE under the exact history refit")
    worst = max(rels.values())
    check("%.4f" % float(worst) == "0.0109"
          and round(100 * float(worst) / float(henv)) == 57,
          "worst |rel| 0.0109 = 57% of envelope_h under the exact refit")
    print("[4] domain anchors under the exact fit: cross-class 4/4 INSIDE under the")
    print("    history refit, worst |rel| %.4f = %d%% of envelope_h, per-row margins"
          % (float(worst), round(100 * float(worst) / float(henv))))
    print("    r574 %.2fx / r582 %.2fx / r585 %.2fx / r580 %.2fx"
          % tuple(float(rels[k]) / float(henv) for k in (574, 582, 585, 580)))

    # ---------- [5] new layers ----------
    ests = [("history", ha, hb, henv), ("anchored", aa, ab, aenv), ("weighted", wa, wb, henv)]
    cells = []
    for name, a_, b_, e_ in ests:
        for k in XC:
            cells.append((name, k, inside(k, a_, b_, e_)))
    n_in = sum(1 for _, _, v in cells if v)
    check(n_in == 12, "exact 12-cell estimator-by-row verdict matrix: 12/12 INSIDE (got %d)" % n_in)
    print("[5] new layers: (a) exact 12-cell estimator-by-row verdict matrix")
    print("    (history/anchored/weighted x r574/580/582/585, exact rational interval")
    print("    containment): %d/12 INSIDE - the transfer verdicts do not depend on"
          % n_in)
    print("    the estimator; (b) boundary-distance audit: min %.2e over %d anchors"
          % (min(bd(v, dg) for _, v, dg in anchors), len(anchors)))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e" % mind)

    # ---------- [6] negative controls ----------
    t_tam = dict(third)
    t_tam[574] = third[574] * 2
    pt_tam = (ha + hb * F(math.log(t_tam[574]))) * t_tam[574]
    check(not (pt_tam - 2 * henv * t_tam[574] <= gate[574] <= pt_tam + 2 * henv * t_tam[574]),
          "control A re-fires (x2 tampered r574 third escapes the falsification band)")

    def reverify(text):
        errs = []
        mm = re.search(r"pred (\d+), band \[(\d+), (\d+)\], gate (\d+) -> (INSIDE|OUTSIDE)", text)
        if not mm or int(mm.group(1)) != round(float(pred)) or mm.group(5) != "INSIDE":
            errs.append("r574 line")
        mm = re.search(r"weighted-OLS history refit \(weights 1/third,"
                       r" variance-stabilizing\): ([\d.]+) ([+-][\d.]+)", text)
        if not mm or mm.group(1) != "%.4f" % float(wa) or mm.group(2) != "%+.5f" % float(wb):
            errs.append("weighted-OLS line")
        return errs

    tam_b = pubtext.replace("gate 15412011 -> INSIDE", "gate 15412011 -> OUTSIDE")
    check(tam_b != pubtext, "control B: r574 verdict tamper applied (no-op replace guard)")
    check(len(reverify(tam_b)) > 0, "control B fires (114th r574 IN->OUT detected)")
    tam_c = pubtext.replace("variance-stabilizing): 1.1452 -0.01802",
                           "variance-stabilizing): 1.1452 -0.01902")
    check(tam_c != pubtext, "control C: weighted-OLS slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (114th weighted slope tamper detected)")
    print("[6] negative control A re-fired under the exact variant; new published-text")
    print("    controls B (r574 INSIDE->OUTSIDE) and C (weighted slope -0.01802->-0.01902)")
    print("    both detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 114th kit 5 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("twelfth structural variant (exact rational), and the exact 12-cell")
    print("estimator-by-row matrix (12/12 INSIDE) leaves the cross-class 4/4 transfer")
    print("verdict intact - including r574, the only pure out-of-pool target.")
    print()
    print("Cross-class TRANSFER validation of the per-row rule on published bytes only;")
    print("no measurement was made and no verdict is consumed. Four rows is a small")
    print("sample; r574 is a single above-cap-third test point; the rules' misfire")
    print("probability on the battery is not bounded by this kit.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. No measurement has been made on this")
    print("host.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
