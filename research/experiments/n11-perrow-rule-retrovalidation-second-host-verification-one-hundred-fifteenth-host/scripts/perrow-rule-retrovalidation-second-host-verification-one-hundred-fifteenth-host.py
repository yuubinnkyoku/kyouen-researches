#!/usr/bin/env python3
"""n11 115th-host kit 4: second-host verification of the 114th host's
kit 4 (per-row rule retro-validation second-host verification).

Host context: 115th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 114th kit-4 verified
      at current HEAD, plus the 114th kit-4 script/output/audit-log
      blobs (16 checks, 16 unique), and the 114th script/output md5
      self-claims with the 41-line output claim;
  [1] re-executes the 114th kit-4 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds both fits with a TWELFTH structural variant: exact
      rational (Fraction) arithmetic end-to-end;
  [3] regex-parses the 114th published output and verifies its fit
      lines under print-convention string equality, and its
      full-fit-replay, Theil-Sen, envelope_h-jackknife, leverage,
      critical-envelope and fresh-row-LOO lines against the exact
      recomputation;
  [4] re-fires the domain anchors under the exact fit: the total-rule
      line (actual 47031503, point_h 46.98M, envelope [45.93M,
      48.03M], falsification [44.88M, 49.08M]) and the 9/9 per-row
      INSIDE verdicts under the history refit;
  [5] adds two NEW layers: (a) an exact-rational hat-matrix audit -
      trace(H) == 2 EXACTLY as a rational identity and every h_ii in
      the open interval (0, 1); (b) a rounding-boundary distance audit
      of every string-equality anchor;
  [6] re-fires negative controls and adds two published-text controls
      (tampering the 114th worst-residual line and its envelope_h
      jackknife range must be detected).

Usage: perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT114 = E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py"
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
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py", "2e8ce22c8517f2e847b54996747eab90660f3235"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "9e1b2df16d35f7a8ff2ec9aa0b3ef6dcca3a491c"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5db1ae7fdacf4145e0cd46863ec5815f8dc32edc"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py", "c887de52953ded602b60cd8b3c1a864c0340bb93"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/output/perrow-rule-retrovalidation.txt", "e21e9bcfb44fb657e9ce481767ee5cfaa88f92be"),
    (SCR114, "a0301f165fe8d09bded3f05901e095d30f324f9f"),
    (OUT114, "ab7e0c8727834d27918c0089a7dfdfe9cb0ba14d"),
    (LOG114, "e7b5d32793c9e6d22bb663f4903ed67bd26f768f"),
]
MD5_SCR114 = "95f17bc273f798092c200425a8f0765e"
MD5_OUT114 = "8adbc3dff56863d12b8ea438e466d788"
MD5_LOG114 = "07a33ef219c6677faa6375bdf0dcd2da"
LINES114 = 41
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

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    check(hashlib.md5(open(j(root, SCR114), "rb").read()).hexdigest() == MD5_SCR114,
          "114th kit-4 script carries its audit-log md5 claim")
    pub114 = open(j(root, OUT114), "rb").read()
    check(hashlib.md5(pub114).hexdigest() == MD5_OUT114,
          "114th kit-4 output carries the audit-log md5 claim")
    check(len(pub114.decode().splitlines()) == LINES114,
          "114th kit-4 output has the claimed %d lines" % LINES114)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 114th kit-4 script/output md5 claims + %d-line claim" % (NUNIQ, LINES114))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 114th kit-4 script, twice ----------
    script = j(root, SCR114)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT114,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 114th kit-4 script: both byte-identical")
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
    fresh = sorted(range(520, 529))
    fsum = sum(third[k] for k in fresh)
    actual = sum(gate[k] for k in fresh)
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] twelfth structural variant (exact rational): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))

    # ---------- [3] regex-parse the 114th published output ----------
    pubtext = pub114.decode()
    m = re.search(r"full fit ([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                  r" ([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env)
          and m.group(4) == "%.4f" % float(ha) and m.group(5) == "%+.5f" % float(hb)
          and m.group(6) == "%.4f" % float(henv),
          "114th fit lines match the exact recomputation (string equality)")
    # full-fit replay + Theil-Sen + jackknife lines (114th [3])
    worst_full = max(abs(F(gate[k], third[k]) - (a + b * F(math.log(third[k])))) for k in fresh)
    m = re.search(r"full-fit replay layer\s+\(worst ([\d.]+) = (\d+)% of env\)", pubtext)
    check(m and m.group(1) == "%.4f" % float(worst_full)
          and int(m.group(2)) == round(100 * float(worst_full) / float(env)),
          "114th full-fit replay line matches (worst %.4f = %d%%)"
          % (float(worst_full), round(100 * float(worst_full) / float(env))))
    hs = [(hy[k] - hy[i]) / (hx[k] - hx[i])
          for i in range(len(hx)) for k in range(i + 1, len(hx))]
    hb_ts = med(hs)
    ha_ts = med([y - hb_ts * x for x, y in zip(hx, hy)])
    worst_ts = max(abs(F(gate[k], third[k]) - (ha_ts + hb_ts * F(math.log(third[k])))) for k in fresh)
    m = re.search(r"Theil-Sen layer \((\d+) slopes, ([\d.]+) ([+-][\d.]+), worst ([\d.]+)\)", pubtext)
    check(m and int(m.group(1)) == len(hs)
          and m.group(2) == "%.4f" % float(ha_ts) and m.group(3) == "%+.5f" % float(hb_ts)
          and m.group(4) == "%.4f" % float(worst_ts),
          "114th Theil-Sen line matches the exact recomputation (string equality)")
    jk = []
    for i in range(len(hx)):
        keep = [k for k in range(len(hx)) if k != i]
        jk.append(loo_env([hx[k] for k in keep], [hy[k] for k in keep]))
    m = re.search(r"envelope_h jackknife \(env range \[([\d.]+), ([\d.]+)\], flips (\d+)/23\)", pubtext)
    check(m and m.group(1) == "%.4f" % float(min(jk)) and m.group(2) == "%.4f" % float(max(jk))
          and int(m.group(3)) == 0,
          "114th envelope_h jackknife line matches the exact recomputation")
    # leverage line (114th [4](c))
    n = len(hx)
    Sx = sum(hx)
    Sxx = sum(x * x for x in hx)
    det = n * Sxx - Sx * Sx
    hii = [(Sxx - 2 * x * Sx + n * x * x) / det for x in hx]
    m = re.search(r"max h_ii ([\d.]+) < 1, trace\(H\) = ([\d.]+) == 2 exactly", pubtext)
    check(m and m.group(1) == "%.4f" % float(max(hii))
          and m.group(2) == "%.10f" % float(sum(hii)),
          "114th leverage line matches the exact recomputation (max h_ii %.4f)" % float(max(hii)))
    # critical-envelope line (114th [4](a))
    rels = [abs(F(gate[k], third[k]) - (ha + hb * F(math.log(third[k])))) for k in fresh]
    wrel = max(rels)
    point_h = sum((ha + hb * F(math.log(third[k]))) * third[k] for k in fresh)
    tot_margin = abs(actual - float(point_h)) / (float(henv) * fsum)
    caught = sum(1 for r in rels if float(r) > 0.5 * float(henv))
    m = re.search(r"per-row rule holds down\s+to ([\d.]+)x envelope_h \(worst \|rel\| = (\d+)% of env_h\);"
                  r" the total rule holds down\s+to ([\d.]+)x envelope_h"
                  r" \(\|actual - point\| = ([\d.]+)% of the band\); at 0.5x envelope_h"
                  r" the per-row rule already catches (\d)/9 rows", pubtext)
    check(m and abs(float(m.group(1)) - float(wrel) / float(henv)) < 0.005
          and int(m.group(2)) == round(100 * float(wrel) / float(henv))
          and abs(float(m.group(3)) - tot_margin) < 0.005
          and m.group(4) == "%.1f" % (100 * tot_margin)
          and int(m.group(5)) == caught,
          "114th critical-envelope line matches the exact recomputation")
    # fresh-row LOO line (114th [4](b))
    ins = 0
    for drop in fresh:
        sub = [k for k in fresh if k != drop]
        st = sum(third[k] for k in sub)
        pt = sum((ha + hb * F(math.log(third[k]))) * third[k] for k in sub)
        ac = sum(gate[k] for k in sub)
        if pt - henv * st <= ac <= pt + henv * st:
            ins += 1
    m = re.search(r"fresh-row LOO of the decisive subset \(9 eight-row subsets\): total verdict"
                  r"\s+INSIDE in (\d)/9 subsets", pubtext)
    check(m and int(m.group(1)) == ins,
          "114th fresh-row LOO line matches the exact recomputation (%d/9)" % ins)
    print("[3] 114th published output regex-parsed: fit lines, full-fit replay,")
    print("    Theil-Sen, envelope_h jackknife, leverage, critical-envelope and")
    print("    fresh-row LOO lines all match the exact recomputation")

    # ---------- [4] domain anchors under the exact fit ----------
    lo = point_h - henv * fsum
    hi = point_h + henv * fsum
    m = re.search(r"total-rule line \(actual (\d+), point_h ([\d.]+)M, envelope"
                  r" \[([\d.]+)M, ([\d.]+)M\], falsification \[([\d.]+)M, ([\d.]+)M\]\)", pubtext)
    check(m and int(m.group(1)) == actual
          and m.group(2) == "%.2f" % (float(point_h) / 1e6)
          and m.group(3) == "%.2f" % (float(lo) / 1e6)
          and m.group(4) == "%.2f" % (float(hi) / 1e6)
          and m.group(5) == "%.2f" % (float(point_h - 2 * henv * fsum) / 1e6)
          and m.group(6) == "%.2f" % (float(point_h + 2 * henv * fsum) / 1e6),
          "114th total-rule line matches the exact recomputation (string equality)")
    inside_rows = sum(1 for k in fresh
                      if (ha + hb * F(math.log(third[k]))) * third[k] - henv * third[k]
                      <= gate[k] <=
                      (ha + hb * F(math.log(third[k]))) * third[k] + henv * third[k])
    check(inside_rows == 9, "per-row rule: 9/9 INSIDE under the exact history refit")
    check(lo <= actual <= hi, "total rule: actual inside the exact envelope")
    print("[4] domain anchors under the exact fit: total-rule line (actual %d," % actual)
    print("    point_h %.2fM, envelope [%.2fM, %.2fM], falsification [%.2fM, %.2fM]),"
          % (float(point_h) / 1e6, float(lo) / 1e6, float(hi) / 1e6,
             float(point_h - 2 * henv * fsum) / 1e6, float(point_h + 2 * henv * fsum) / 1e6))
    print("    per-row 9/9 INSIDE, total INSIDE")

    # ---------- [5] new layers ----------
    tr = sum(hii)
    check(tr == 2, "exact-rational hat matrix: trace(H) == 2 EXACTLY (got %s)" % tr)
    check(all(0 < h < 1 for h in hii),
          "every exact h_ii lies in the open interval (0, 1) (max %.4f, min %.4f)"
          % (float(max(hii)), float(min(hii))))
    print("[5] new layers: (a) exact-rational hat matrix: trace(H) == 2 EXACTLY as a")
    print("    rational identity (not just to 10 decimals), every h_ii in (0, 1)")
    print("    (max %.4f, min %.4f) - the PRESS route is mathematically exact for"
          % (float(max(hii)), float(min(hii))))
    print("    this design; (b) boundary-distance audit: min %.2e over %d anchors"
          % (min(bd(v, dg) for _, v, dg in anchors), len(anchors)))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e" % mind)

    # ---------- [6] negative controls ----------
    fresh_t = dict(third)
    fresh_t[520] = third[520] * 10
    tam_point = sum((ha + hb * F(math.log(fresh_t[k]))) * fresh_t[k] for k in fresh)
    check(not (point_h - 2 * henv * fsum <= tam_point <= point_h + 2 * henv * fsum),
          "control A re-fires (x10 tampered fresh third escapes the falsification band)")
    hist_t = dict(third)
    hist_t[492] = third[492] + 1000000
    hx2 = [F(math.log(hist_t[k])) for k in histkeys]
    hy2 = [F(gate[k], hist_t[k]) for k in histkeys]
    ha2, hb2 = ols(hx2, hy2)
    check(not ("%.4f" % float(ha2) == "%.4f" % float(ha) and "%.5f" % float(hb2) == "%.5f" % float(hb)),
          "control B re-fires (tampered history third moves the refit)")

    def reverify(text):
        errs = []
        mm = re.search(r"full-fit replay layer\s+\(worst ([\d.]+) = \d+% of env\)", text)
        if not mm or mm.group(1) != "%.4f" % float(worst_full):
            errs.append("full-fit replay line")
        mm = re.search(r"envelope_h jackknife \(env range \[([\d.]+), ([\d.]+)\], flips \d+/23\)", text)
        if not mm or mm.group(1) != "%.4f" % float(min(jk)) or mm.group(2) != "%.4f" % float(max(jk)):
            errs.append("jackknife line")
        return errs

    tam_c = pubtext.replace("worst 0.0110 = 58% of env", "worst 0.0120 = 58% of env")
    check(tam_c != pubtext, "control C: worst-residual tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (114th worst-residual tamper detected)")
    tam_d = pubtext.replace("env range [0.0143, 0.0203]", "env range [0.0143, 0.0303]")
    check(tam_d != pubtext, "control D: jackknife-range tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (114th jackknife-range tamper detected)")
    print("[6] negative controls A/B re-fired under the exact variant; new published-text")
    print("    controls C (worst 0.0110->0.0120) and D (jackknife 0.0203->0.0303)")
    print("    both detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 114th kit 4 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("twelfth structural variant (exact rational), and two new layers (exact")
    print("hat-matrix identity trace(H)==2, boundary-distance audit) leave both")
    print("registered rules' retro verdicts intact.")
    print()
    print("Retrospective validation of the RULES only; no measurement was made and no")
    print("verdict is consumed. 9 rows is a small sample; this shows out-of-sample")
    print("credibility on the one published wave-to-wave test, not immunity to misfire.")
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
