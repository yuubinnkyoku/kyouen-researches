#!/usr/bin/env python3
"""n11 117th-host kit 5: second-host verification of the 116th host's
kit 5 (cross-class per-row transfer second-host verification).

Host context: 117th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 input git blob sha1s the 116th kit-5 verified
      at current HEAD (16 unique), plus the 116th kit-5 script/output/
      audit-log blobs (19 checks, 19 unique), and the 116th script/
      output md5 self-claims with the 46-line output claim;
  [1] re-executes the 116th kit-5 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds all four fits with a FIFTEENTH structural variant:
      exact-rational fractions.Fraction arithmetic end-to-end
      (hand-written quote-aware state-machine CSV splitter, raw-moment
      normal equations by one-step Gaussian elimination,
      statistics.median, Decimal.ln() at prec 60 as the only
      transcendental ingress converted to an exact rational; plain
      history refit, transfer-anchored refit, 1/third-weighted refit);
  [3] regex-parses the 116th published output and verifies its fit
      lines, cross-class line (worst |rel| and the four per-row
      margins), 20-cell matrix count and boundary-distance line
      under print-convention string equality against the exact-rational
      recomputation;
  [4] re-fires the domain anchors under the exact-rational fit: the
      transfer-anchored r574 re-score (pred 15617269, band
      [15260568, 15973971], gate 15412011 -> INSIDE), the 4/4
      cross-class INSIDE verdicts under the history refit and the
      per-row critical margins;
  [5] adds three NEW layers: (a) EXACT hat-matrix + PRESS identities
      for BOTH the anchored refit (26 rows) and the 1/third-weighted
      WLS refit - over the rationals the diagonal sums equal 2
      EXACTLY (dev 0) and the leave-one-out refit residual equals
      resid_i/(1-h_ii) EXACTLY for every row of both designs (dev 0);
      (b) a 24-cell estimator-by-row verdict matrix adding the FULL
      36-pair OLS as a SIXTH estimator (24/24 INSIDE) with an
      extended min-slack audit (0.3590 for the full-fit pool);
      (c) the 116th's 20-cell minimum-slack value (0.3913) re-derived
      exactly over the rationals plus a rounding-boundary audit of
      every string anchor;
  [6] re-fires negative control A and adds four published-text
      controls B/C/D/E (tampering the 116th per-row margin line, its
      weighted-refit slope, its 20/20 matrix count and its
      minimum-slack value must be detected).

Usage: crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT116 = E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host"
SCR116 = KIT116 + "/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py"
OUT116 = KIT116 + "/output/second-host-verification.txt"
LOG116 = KIT116 + "/output/audit-logs.txt"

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
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py", "8ec67e4b2b9b1c71251a3cc9c1caf7b4a8367ebd"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "8d11ca986e2b07aec20c350987c8fbb743878569"),
    ("research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "a3ba91621cfa555675e5d39d60f867e81a09d44d"),
    (SCR116, "90c02b02a19e8e3b88dd1ee7d99030faef567a45"),
    (OUT116, "3858f757b4e3f70169c8ba0d9e18b9c84eb122dd"),
    (LOG116, "0f496305bdb2e79fd033e5ac6757952baa654987"),
]
NBLOBS = 19
NUNIQ = 19
import hashlib
import os
import re
import statistics
import subprocess
import sys
from decimal import Decimal as Dec, getcontext
from fractions import Fraction as F

getcontext().prec = 60

CAP = 15000000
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


# --- fifteenth structural variant: exact-rational (Fraction) core ------------
# Hand-written quote-aware state-machine CSV splitter (no csv module,
# no regex), raw-moment normal equations by one-step Gaussian
# elimination, statistics.median, Decimal.ln() at prec 60 as the only
# transcendental ingress, converted to an exact rational.

def split_csv_line(line):
    """State-machine quote-aware CSV splitter (char loop, no csv module)."""
    fields = []
    cur = []
    inq = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if inq:
            if c == '"':
                if i + 1 < n and line[i + 1] == '"':
                    cur.append('"')
                    i += 2
                    continue
                inq = False
            else:
                cur.append(c)
        else:
            if c == '"':
                inq = True
            elif c == ",":
                fields.append("".join(cur))
                cur = []
            else:
                cur.append(c)
        i += 1
    fields.append("".join(cur))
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
    """stdlib statistics.median (sorted-midpoint route)."""
    return statistics.median(vals)


def ols(xs, ys):
    """Raw-moment normal equations [[n,Sx],[Sx,Sxx]] solved by one-step
    Gaussian elimination, exact rational."""
    n = F(len(xs))
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    f = Sx / n
    b = (Sxy - f * Sy) / (Sxx - f * Sx)
    a = (Sy - Sx * b) / n
    return a, b


def wols(xs, ys, ws):
    """Raw-moment weighted (WLS) normal equations, exact rational."""
    S1 = sum(ws)
    Sxw = sum(w * x for w, x in zip(ws, xs))
    Syw = sum(w * y for w, y in zip(ws, ys))
    Sxxw = sum(w * x * x for w, x in zip(ws, xs))
    Sxyw = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    f = Sxw / S1
    b = (Sxyw - f * Syw) / (Sxxw - f * Sxw)
    a = (Syw - Sxw * b) / S1
    return a, b


def loo_env(xs, ys):
    """Exact-rational leave-one-out envelope (n refits)."""
    out = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        out.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return max(out)


LNCACHE = {}


def lnF(t):
    """Decimal.ln() at prec 60 (the only transcendental ingress) -> exact rational."""
    t = int(t)
    if t not in LNCACHE:
        LNCACHE[t] = F(Dec(t).ln())
    return LNCACHE[t]


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (fifteenth-variant parsing)."""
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
    log116 = open(j(root, LOG116)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log116)
    check(m is not None, "116th audit-log carries script/output md5 + line self-claims")
    MD5_SCR116, LINES116, MD5_OUT116 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR116), "rb").read()).hexdigest() == MD5_SCR116,
          "116th kit-5 script carries its audit-log md5 claim")
    pub116 = open(j(root, OUT116), "rb").read()
    check(hashlib.md5(pub116).hexdigest() == MD5_OUT116,
          "116th kit-5 output carries the audit-log md5 claim")
    check(len(pub116.decode().splitlines()) == LINES116,
          "116th kit-5 output has the claimed %d lines" % LINES116)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 116th kit-5 script/output md5 claims + %d-line claim" % (NUNIQ, LINES116))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 116th kit-5 script, twice ----------
    script = j(root, SCR116)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT116,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 116th kit-5 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] fifteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [lnF(third[k]) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
    a, b = ols(xs, ys)
    env = loo_env(xs, ys)
    histkeys = sorted(k for k in range(492, 520) if third[k] < CAP)
    check(len(histkeys) == 23, "23 clean history rows (got %d)" % len(histkeys))
    hx = [lnF(third[k]) for k in histkeys]
    hy = [F(gate[k], third[k]) for k in histkeys]
    ha, hb = ols(hx, hy)
    henv = loo_env(hx, hy)
    anch = histkeys + [580, 582, 585]
    ax = [lnF(third[k]) for k in anch]
    ay = [F(gate[k], third[k]) for k in anch]
    aa, ab = ols(ax, ay)
    aenv = loo_env(ax, ay)
    wts = [F(1, third[k]) for k in histkeys]
    wa, wb = wols(hx, hy, wts)
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4),
               ("anch a", aa, 4), ("anch b", ab, 5), ("anch env", aenv, 4),
               ("wOLS a", wa, 4), ("wOLS b", wb, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] fifteenth structural variant (exact-rational core): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f;"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))
    print("    anchored refit %.4f %+.5f env %.4f; weighted refit %.4f %+.5f"
          % (float(aa), float(ab), float(aenv), float(wa), float(wb)))

    # ---------- [3] regex-parse the 116th published output ----------
    pubtext = pub116.decode()
    m = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                  r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+);\s+anchored refit"
                  r" ([\d.]+) ([+-][\d.]+) env ([\d.]+); weighted refit"
                  r"\s+([\d.]+) ([+-][\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env)
          and m.group(4) == "%.4f" % float(ha) and m.group(5) == "%+.5f" % float(hb)
          and m.group(6) == "%.4f" % float(henv)
          and m.group(7) == "%.4f" % float(aa) and m.group(8) == "%+.5f" % float(ab)
          and m.group(9) == "%.4f" % float(aenv)
          and m.group(10) == "%.4f" % float(wa) and m.group(11) == "%+.5f" % float(wb),
          "116th fit lines match the exact-rational recomputation (string equality)")
    rels = {k: abs(F(gate[k], third[k]) - (ha + hb * lnF(third[k]))) for k in XC}
    m = re.search(r"worst \|rel\| ([\d.]+) = (\d+)% of envelope_h, per-row margins"
                  r"\s+r574 ([\d.]+)x / r582 ([\d.]+)x / r585 ([\d.]+)x / r580 ([\d.]+)x", pubtext)
    check(m and m.group(1) == "%.4f" % float(max(rels.values()))
          and int(m.group(2)) == round(100 * float(max(rels.values())) / float(henv))
          and m.group(3) == "%.2f" % (float(rels[574]) / float(henv))
          and m.group(4) == "%.2f" % (float(rels[582]) / float(henv))
          and m.group(5) == "%.2f" % (float(rels[585]) / float(henv))
          and m.group(6) == "%.2f" % (float(rels[580]) / float(henv)),
          "116th cross-class line matches the exact-rational recomputation (string equality)")
    m = re.search(r"(\d+)/20 INSIDE", pubtext)
    check(m and int(m.group(1)) == 20,
          "116th 20-cell matrix line carries 20/20 INSIDE")
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"boundary-\s+distance audit: min ([\d.]+e-06) over 11 anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "116th boundary-distance min matches the exact-rational recomputation (%.2e)" % mind)
    print("[3] 116th published output regex-parsed: fit lines, cross-class line")
    print("    (worst |rel| + per-row margins), 20-cell matrix count and")
    print("    boundary-distance line all match the exact-rational recomputation")

    # ---------- [4] domain anchors under the exact-rational fit ----------
    t574 = third[574]
    pred = (aa + ab * lnF(t574)) * t574
    arel = abs(F(gate[574], t574) - (aa + ab * lnF(t574)))
    check(round(float(pred)) == 15617269
          and round(float(pred - aenv * t574)) == 15260568
          and round(float(pred + aenv * t574)) == 15973971
          and gate[574] == 15412011
          and pred - aenv * t574 <= gate[574] <= pred + aenv * t574
          and "%.4f" % float(arel) == "0.0111"
          and round(100 * float(arel) / float(aenv)) == 58,
          "transfer-anchored r574 re-score matches (pred 15617269, band INSIDE, |rel| 0.0111 = 58%)")

    def inside(k, a_, b_, env_):
        t = third[k]
        pt = (a_ + b_ * lnF(t)) * t
        return pt - env_ * t <= gate[k] <= pt + env_ * t

    ins_hist = sum(1 for k in XC if inside(k, ha, hb, henv))
    check(ins_hist == 4, "cross-class rows 4/4 INSIDE under the exact-rational history refit")
    check("%.4f" % float(max(rels.values())) == "0.0109"
          and round(100 * float(max(rels.values())) / float(henv)) == 57,
          "worst |rel| 0.0109 = 57% of envelope_h under the exact-rational refit")
    print("[4] domain anchors under the exact-rational fit: transfer-anchored r574 re-score")
    print("    (pred %d, band [%d, %d], gate %d -> INSIDE, |rel| %.4f = %d%% of the"
          % (round(float(pred)), round(float(pred - aenv * t574)),
             round(float(pred + aenv * t574)), gate[574], float(arel),
             round(100 * float(arel) / float(aenv))))
    print("    anchored envelope); cross-class 4/4 INSIDE under the history refit,")
    print("    worst |rel| %.4f = %d%% of envelope_h, per-row margins"
          % (float(max(rels.values())), round(100 * float(max(rels.values())) / float(henv))))
    print("    r574 %.2fx / r582 %.2fx / r585 %.2fx / r580 %.2fx"
          % tuple(float(rels[k]) / float(henv) for k in (574, 582, 585, 580)))

    # ---------- [5] new layers ----------
    # (a) EXACT hat-matrix + PRESS identities for the anchored and weighted refits
    na = len(ax)
    Sa = sum(ax)
    Saa = sum(x * x for x in ax)
    deta = na * Saa - Sa * Sa
    hii_a = [(Saa - 2 * x * Sa + na * x * x) / deta for x in ax]
    check(sum(hii_a) == 2,
          "anchored-fit hat-matrix trace re-derived EXACTLY over the rationals: 26-term sum == 2 (dev 0)")
    press_a = F(0)
    for i in range(na):
        keep = [k for k in range(na) if k != i]
        a2, b2 = ols([ax[k] for k in keep], [ay[k] for k in keep])
        loo_res = ay[i] - (a2 + b2 * ax[i])
        press_res = (ay[i] - (aa + ab * ax[i])) / (1 - hii_a[i])
        press_a = max(press_a, abs(loo_res - press_res))
    check(press_a == 0,
          "anchored-fit PRESS identity EXACT over the rationals (26 rows, max dev 0)")
    S1 = sum(wts)
    Sxw = sum(w * x for w, x in zip(wts, hx))
    Sxxw = sum(w * x * x for w, x in zip(wts, hx))
    detw = S1 * Sxxw - Sxw * Sxw
    hii_w = [wts[i] * ((Sxxw - 2 * x * Sxw + S1 * x * x) / detw) for i, x in enumerate(hx)]
    check(sum(hii_w) == 2,
          "weighted-fit hat-matrix trace re-derived EXACTLY over the rationals: 23-term sum == 2 (dev 0)")
    press_w = F(0)
    for i in range(len(hx)):
        keep = [k for k in range(len(hx)) if k != i]
        a2, b2 = wols([hx[k] for k in keep], [hy[k] for k in keep], [wts[k] for k in keep])
        loo_res = hy[i] - (a2 + b2 * hx[i])
        press_res = (hy[i] - (wa + wb * hx[i])) / (1 - hii_w[i])
        press_w = max(press_w, abs(loo_res - press_res))
    check(press_w == 0,
          "weighted-fit PRESS identity EXACT over the rationals (23 rows, max dev 0)")
    print("[5] new layers: (a) exact hat-matrix + PRESS identities for BOTH the anchored")
    print("    refit (26 rows, trace == 2 EXACTLY, PRESS dev 0) and the 1/third-weighted")
    print("    WLS refit (23 rows, trace == 2 EXACTLY, PRESS dev 0) - the identities close")
    print("    exactly over the rationals, not just within a tolerance")
    # (b) 24-cell matrix with the FULL 36-pair OLS as a sixth estimator
    n = len(hx)
    hs = [(hy[k] - hy[i]) / (hx[k] - hx[i])
          for i in range(n) for k in range(i + 1, n)]
    hb_ts = med(hs)
    ha_ts = med([y - hb_ts * x for x, y in zip(hx, hy)])
    per_i = [med([(hy[k] - hy[i]) / (hx[k] - hx[i])
                  for k in range(n) if k != i]) for i in range(n)]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(hx, hy)])
    ests5 = [("history", ha, hb, henv), ("anchored", aa, ab, aenv),
             ("weighted", wa, wb, henv), ("Theil-Sen", ha_ts, hb_ts, henv),
             ("Siegel RM", a_rm, b_rm, henv)]
    cells24 = [(nm, k, inside(k, a_, b_, e_))
               for nm, a_, b_, e_ in ests5 + [("full OLS", a, b, env)] for k in XC]
    n_in = sum(1 for _, _, v in cells24 if v)
    check(n_in == 24, "24-cell estimator-by-row verdict matrix: 24/24 INSIDE (got %d)" % n_in)

    def slack(k, a_, b_, env_):
        t = third[k]
        pt = (a_ + b_ * lnF(t)) * t
        return min(gate[k] - (pt - env_ * t), (pt + env_ * t) - gate[k]) / (env_ * t)

    min_slack20 = min(slack(k, a_, b_, e_) for _, a_, b_, e_ in ests5 for k in XC)
    check("%.4f" % float(min_slack20) == "0.3913",
          "116th 20-cell minimum-slack value 0.3913 re-derived exactly over the rationals")
    min_slack24 = min(min_slack20, min(slack(k, a, b, env) for k in XC))
    check(min_slack24 > 0, "extended 24-cell minimum-slack audit: min %.4f > 0" % float(min_slack24))
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    (b) 24-cell estimator-by-row verdict matrix (adding the FULL 36-pair OLS")
    print("    as a sixth estimator): %d/24 INSIDE; (c) the 116th 20-cell minimum-slack" % n_in)
    print("    value 0.3913 re-derived exactly, extended 24-cell min-slack %.4f,"
          % float(min_slack24))
    print("    boundary-distance audit min %.2e over %d anchors" % (mind, len(anchors)))

    # ---------- [6] negative controls ----------
    t_tam = dict(third)
    t_tam[574] = third[574] * 2
    pt_tam = (ha + hb * lnF(t_tam[574])) * t_tam[574]
    check(not (pt_tam - 2 * henv * t_tam[574] <= gate[574] <= pt_tam + 2 * henv * t_tam[574]),
          "control A re-fires (x2 tampered r574 third escapes the falsification band)")

    def reverify(text):
        errs = []
        mm = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                       r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+);\s+anchored refit"
                       r" ([\d.]+) ([+-][\d.]+) env ([\d.]+); weighted refit"
                       r"\s+([\d.]+) ([+-][\d.]+)", text)
        if not mm or mm.group(10) != "%.4f" % float(wa) or mm.group(11) != "%+.5f" % float(wb):
            errs.append("weighted-refit line")
        mm = re.search(r"per-row margins\s+r574 ([\d.]+)x / r582 ([\d.]+)x"
                       r" / r585 ([\d.]+)x / r580 ([\d.]+)x", text)
        if not mm or mm.group(1) != "%.2f" % (float(rels[574]) / float(henv)) \
                or mm.group(2) != "%.2f" % (float(rels[582]) / float(henv)) \
                or mm.group(3) != "%.2f" % (float(rels[585]) / float(henv)) \
                or mm.group(4) != "%.2f" % (float(rels[580]) / float(henv)):
            errs.append("per-row margins line")
        mm = re.search(r"(\d+)/20 INSIDE", text)
        if not mm or int(mm.group(1)) != 20:
            errs.append("20-cell matrix count")
        mm = re.search(r"retains ([\d.]+) of its half-width", text)
        if not mm or mm.group(1) != "%.4f" % float(min_slack20):
            errs.append("minimum-slack value")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 116th text")
    tam_b = pubtext.replace("r574 0.57x", "r574 0.67x")
    check(tam_b != pubtext, "control B: per-row margin tamper applied (no-op replace guard)")
    check(len(reverify(tam_b)) > 0, "control B fires (116th r574 margin tamper detected)")
    tam_c = pubtext.replace("weighted refit 1.1452 -0.01802", "weighted refit 1.1452 -0.01902")
    check(tam_c != pubtext, "control C: weighted-refit slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (116th weighted slope tamper detected)")
    tam_d = pubtext.replace("20/20 INSIDE", "19/20 INSIDE")
    check(tam_d != pubtext, "control D: matrix-count tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (116th 20/20 matrix-count tamper detected)")
    tam_e = pubtext.replace("retains 0.3913 of its half-width", "retains 0.4913 of its half-width")
    check(tam_e != pubtext, "control E: minimum-slack tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (116th minimum-slack tamper detected)")
    print("[6] negative control A re-fired under the exact-rational variant; new published-text")
    print("    controls B (r574 margin 0.57x -> 0.67x), C (weighted slope -0.01802 ->")
    print("    -0.01902), D (matrix 20/20 -> 19/20) and E (min-slack 0.3913 -> 0.4913) all")
    print("    detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 116th kit 5 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("fifteenth structural variant (exact-rational core), and three new layers")
    print("(exact anchored/WLS hat-matrix + PRESS identities at dev 0, a 24-cell")
    print("six-estimator matrix, exact minimum-slack re-derivation) leave the")
    print("cross-class 4/4 transfer verdict intact - including r574, the only pure")
    print("out-of-pool target.")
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
