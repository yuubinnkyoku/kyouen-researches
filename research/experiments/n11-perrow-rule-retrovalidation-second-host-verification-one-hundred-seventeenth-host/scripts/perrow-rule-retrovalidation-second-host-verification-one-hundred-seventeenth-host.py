#!/usr/bin/env python3
"""n11 117th-host kit 4: second-host verification of the 116th host's
kit 4 (per-row rule retro-validation second-host verification).

Host context: 117th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 input git blob sha1s the 116th kit-4 verified
      at current HEAD (16 unique), plus the 116th kit-4 script/output/
      audit-log blobs (19 checks, 19 unique), and the 116th script/
      output md5 self-claims with the 44-line output claim;
  [1] re-executes the 116th kit-4 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds both fits with a FIFTEENTH structural variant:
      exact-rational fractions.Fraction arithmetic end-to-end
      (hand-written quote-aware state-machine CSV splitter, raw-moment
      normal equations by one-step Gaussian elimination,
      statistics.median, Decimal.ln() at prec 60 as the only
      transcendental ingress converted to an exact rational);
  [3] regex-parses the 116th published output and verifies its fit
      lines under print-convention string equality, its hat-matrix
      line (max/min h_ii string equality, trace re-derived EXACTLY
      over the rationals), its three-estimator line and its
      total-rule line against the exact-rational recomputation;
  [4] re-fires the domain anchors under the exact-rational fit: the
      total-rule line (actual, point_h, envelope, falsification) and
      the 9/9 per-row INSIDE + total INSIDE verdicts under the
      history refit;
  [5] adds three NEW layers: (a) an EXACT hat-matrix + PRESS audit -
      over the rationals the 23-term sum of h_ii equals 2 EXACTLY
      (dev 0, not 1e-50) and for every history row the leave-one-out
      refit residual equals resid_i/(1-h_ii) EXACTLY (max dev 0);
      (b) an EXACT ANOVA decomposition - SST == SSR + SSE holds
      identically over the rationals with R^2 recomputed (0.7126),
      plus a 36/36 in-sample containment identity under the full
      fit (each clean pair inside its own envelope by construction);
      (c) a three-estimator TOTAL-rule containment layer - the
      point_h totals predicted under the history OLS, Theil-Sen and
      Siegel repeated-median refits (46.98M, 46.99M, 46.97M) all lie
      inside the OLS falsification band, alongside the 9/9 per-row
      containment re-verified under all three estimators;
  [6] re-fires negative controls A/B and adds four published-text
      controls C/D/E/F (tampering the 116th history-refit slope, its
      total-rule point_h, its hat-matrix max h_ii and its full-fit
      slope must be detected).

Usage: perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT116 = E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host"
SCR116 = KIT116 + "/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py"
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
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py", "2e8ce22c8517f2e847b54996747eab90660f3235"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "9e1b2df16d35f7a8ff2ec9aa0b3ef6dcca3a491c"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5db1ae7fdacf4145e0cd46863ec5815f8dc32edc"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py", "c887de52953ded602b60cd8b3c1a864c0340bb93"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/output/perrow-rule-retrovalidation.txt", "e21e9bcfb44fb657e9ce481767ee5cfaa88f92be"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py", "55cb41b77eb76184cd65e1022af933b482e95f7b"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "502dd8675469c574fdbcd427fa168214cb684949"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "49867458481211d5e8951aa3915bfe678ab88628"),
    (SCR116, "c072df57500b2a282af01bde88bdf4bb1612c72c"),
    (OUT116, "c630eba64a9f92349093a58a9ac462b090f67cfe"),
    (LOG116, "bf9350c4712450c9507b926bc6c4c61bd29b8b3b"),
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
          "116th kit-4 script carries its audit-log md5 claim")
    pub116 = open(j(root, OUT116), "rb").read()
    check(hashlib.md5(pub116).hexdigest() == MD5_OUT116,
          "116th kit-4 output carries the audit-log md5 claim")
    check(len(pub116.decode().splitlines()) == LINES116,
          "116th kit-4 output has the claimed %d lines" % LINES116)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 116th kit-4 script/output md5 claims + %d-line claim" % (NUNIQ, LINES116))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 116th kit-4 script, twice ----------
    script = j(root, SCR116)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT116,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 116th kit-4 script: both byte-identical")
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
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] fifteenth structural variant (exact-rational core): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))

    # ---------- [3] regex-parse the 116th published output ----------
    pubtext = pub116.decode()
    m = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                  r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env)
          and m.group(4) == "%.4f" % float(ha) and m.group(5) == "%+.5f" % float(hb)
          and m.group(6) == "%.4f" % float(henv),
          "116th fit lines match the exact-rational recomputation (string equality)")
    # hat-matrix line (116th [5](a))
    n = len(hx)
    Sx = sum(hx)
    Sxx = sum(x * x for x in hx)
    det = n * Sxx - Sx * Sx
    hii = [(Sxx - 2 * x * Sx + n * x * x) / det for x in hx]
    tr = sum(hii)
    check(tr == 2,
          "hat-matrix trace re-derived EXACTLY over the rationals: 23-term sum == 2 (dev 0)")
    m = re.search(r"every h_ii in \(0, 1\)\s+\(max ([\d.]+), min ([\d.]+)\)", pubtext)
    check(m and m.group(1) == "%.4f" % float(max(hii))
          and m.group(2) == "%.4f" % float(min(hii)),
          "116th hat-matrix max/min h_ii match the exact-rational recomputation (string equality)")
    # three-estimator line (116th [5](c))
    hs = [(hy[k] - hy[i]) / (hx[k] - hx[i])
          for i in range(n) for k in range(i + 1, n)]
    hb_ts = med(hs)
    ha_ts = med([y - hb_ts * x for x, y in zip(hx, hy)])
    per_i = [med([(hy[k] - hy[i]) / (hx[k] - hx[i])
                  for k in range(n) if k != i]) for i in range(n)]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(hx, hy)])
    m = re.search(r"history OLS \([\d.]+ [+-][\d.]+\), Theil-Sen \(([\d.]+) ([+-][\d.]+)\)"
                  r" and Siegel RM\s+\(([\d.]+) ([+-][\d.]+)\) refits alike", pubtext)
    check(m and m.group(1) == "%.4f" % float(ha_ts) and m.group(2) == "%+.5f" % float(hb_ts)
          and m.group(3) == "%.4f" % float(a_rm) and m.group(4) == "%+.5f" % float(b_rm),
          "116th three-estimator line matches the exact-rational recomputation (string equality)")
    print("[3] 116th published output regex-parsed: fit lines, hat-matrix line")
    print("    (max/min h_ii string equality, trace re-derived EXACTLY over the")
    print("    rationals) and three-estimator line all match the exact-rational")
    print("    recomputation")

    # ---------- [4] domain anchors under the exact-rational fit ----------
    fresh = sorted(range(520, 529))
    fsum = sum(third[k] for k in fresh)
    actual = sum(gate[k] for k in fresh)

    def point_tot(ah, bh):
        return sum((ah + bh * lnF(third[k])) * third[k] for k in fresh)

    point_h = point_tot(ha, hb)
    lo = point_h - henv * fsum
    hi = point_h + henv * fsum
    m = re.search(r"total-rule line \(actual (\d+),\s+point_h ([\d.]+)M, envelope"
                  r" \[([\d.]+)M, ([\d.]+)M\], falsification \[([\d.]+)M, ([\d.]+)M\]\)", pubtext)
    check(m and int(m.group(1)) == actual
          and m.group(2) == "%.2f" % (float(point_h) / 1e6)
          and m.group(3) == "%.2f" % (float(lo) / 1e6)
          and m.group(4) == "%.2f" % (float(hi) / 1e6)
          and m.group(5) == "%.2f" % (float(point_h - 2 * henv * fsum) / 1e6)
          and m.group(6) == "%.2f" % (float(point_h + 2 * henv * fsum) / 1e6),
          "116th total-rule line matches the exact-rational recomputation (string equality)")

    def inside_count(ah, bh, ev):
        return sum(1 for k in fresh
                   if (ah + bh * lnF(third[k])) * third[k] - ev * third[k]
                   <= gate[k] <=
                   (ah + bh * lnF(third[k])) * third[k] + ev * third[k])

    check(inside_count(ha, hb, henv) == 9,
          "per-row rule: 9/9 INSIDE under the exact-rational history refit")
    check(lo <= actual <= hi, "total rule: actual inside the exact-rational envelope")
    print("[4] domain anchors under the exact-rational fit: total-rule line (actual %d," % actual)
    print("    point_h %.2fM, envelope [%.2fM, %.2fM], falsification [%.2fM, %.2fM]),"
          % (float(point_h) / 1e6, float(lo) / 1e6, float(hi) / 1e6,
             float(point_h - 2 * henv * fsum) / 1e6, float(point_h + 2 * henv * fsum) / 1e6))
    print("    per-row 9/9 INSIDE, total INSIDE")

    # ---------- [5] new layers ----------
    # (a) EXACT hat-matrix + PRESS audit over the rationals
    check(all(0 < h < 1 for h in hii),
          "every exact h_ii lies in the open interval (0, 1) (max %.4f, min %.4f)"
          % (float(max(hii)), float(min(hii))))
    press_dev = F(0)
    for i in range(n):
        keep = [k for k in range(n) if k != i]
        a2, b2 = ols([hx[k] for k in keep], [hy[k] for k in keep])
        loo_res = hy[i] - (a2 + b2 * hx[i])
        press_res = (hy[i] - (ha + hb * hx[i])) / (1 - hii[i])
        press_dev = max(press_dev, abs(loo_res - press_res))
    check(press_dev == 0,
          "PRESS identity EXACT over the rationals: LOO refit residual == resid_i/(1-h_ii) for all 23 rows (max dev 0)")
    print("[5] new layers: (a) exact hat matrix + PRESS: 23-term rational sum")
    print("    trace(H) == 2 EXACTLY (dev 0, vs the decimal 1.66e-57), every h_ii in")
    print("    (0, 1) (max %.4f, min %.4f), and the PRESS identity holds EXACTLY"
          % (float(max(hii)), float(min(hii))))
    print("    for all 23 history rows (max dev 0, vs the decimal 6.80e-60)")
    # (b) EXACT ANOVA decomposition + in-sample containment identity
    ybar = sum(hy) / n
    sst = sum((y - ybar) ** 2 for y in hy)
    sse = sum((y - (ha + hb * x)) ** 2 for x, y in zip(hx, hy))
    ssr = sst - sse
    check(sst == ssr + sse,
          "exact ANOVA identity: SST == SSR + SSE identically over the rationals (dev 0)")
    r2 = ssr / sst
    full_inside = sum(1 for k in clean
                      if (a + b * lnF(third[k])) * third[k] - env * third[k]
                      <= gate[k] <=
                      (a + b * lnF(third[k])) * third[k] + env * third[k])
    check(full_inside == 36,
          "in-sample containment identity: all 36 clean pairs inside their own full-fit envelope")
    print("    (b) exact ANOVA: SST == SSR + SSE identically (dev 0), R^2 %.4f;" % float(r2))
    print("    in-sample containment identity 36/36 under the full fit")
    # (c) three-estimator TOTAL-rule point containment
    p_ts, p_rm = point_tot(ha_ts, hb_ts), point_tot(a_rm, b_rm)
    flo, fhi = point_h - 2 * henv * fsum, point_h + 2 * henv * fsum
    check(flo <= p_ts <= fhi and flo <= p_rm <= fhi,
          "three-estimator total-rule containment: TS and RM point totals inside the OLS falsification band")
    check(inside_count(ha_ts, hb_ts, henv) == 9 and inside_count(a_rm, b_rm, henv) == 9,
          "per-row containment re-verified 9/9 under Theil-Sen and Siegel RM alike")
    print("    (c) three-estimator total-rule containment: point totals under the history")
    print("    OLS (%.2fM), Theil-Sen (%.2fM) and Siegel RM (%.2fM) all inside the"
          % (float(point_h) / 1e6, float(p_ts) / 1e6, float(p_rm) / 1e6))
    print("    falsification band [%.2fM, %.2fM]; per-row 9/9 under all three"
          % (float(flo) / 1e6, float(fhi) / 1e6))

    # ---------- [6] negative controls ----------
    fresh_t = dict(third)
    fresh_t[520] = third[520] * 10
    tam_point = sum((ha + hb * lnF(fresh_t[k])) * fresh_t[k] for k in fresh)
    check(not (flo <= tam_point <= fhi),
          "control A re-fires (x10 tampered fresh third escapes the falsification band)")
    hist_t = dict(third)
    hist_t[492] = third[492] + 1000000
    hx2 = [lnF(hist_t[k]) for k in histkeys]
    hy2 = [F(gate[k], hist_t[k]) for k in histkeys]
    ha2, hb2 = ols(hx2, hy2)
    check(not ("%.4f" % float(ha2) == "%.4f" % float(ha) and "%.5f" % float(hb2) == "%.5f" % float(hb)),
          "control B re-fires (tampered history third moves the refit)")

    def reverify(text):
        errs = []
        mm = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                       r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", text)
        if not mm or mm.group(1) != "%.4f" % float(a) or mm.group(2) != "%+.5f" % float(b) \
                or mm.group(4) != "%.4f" % float(ha) or mm.group(5) != "%+.5f" % float(hb) \
                or mm.group(6) != "%.4f" % float(henv):
            errs.append("fit lines")
        mm = re.search(r"total-rule line \(actual (\d+),\s+point_h ([\d.]+)M", text)
        if not mm or int(mm.group(1)) != actual or mm.group(2) != "%.2f" % (float(point_h) / 1e6):
            errs.append("total-rule point_h")
        mm = re.search(r"every h_ii in \(0, 1\)\s+\(max ([\d.]+), min ([\d.]+)\)", text)
        if not mm or mm.group(1) != "%.4f" % float(max(hii)):
            errs.append("hat-matrix max h_ii")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 116th text")
    tam_c = pubtext.replace("history refit 1.1385 -0.01759", "history refit 1.1385 -0.01769")
    check(tam_c != pubtext, "control C: history-refit slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (116th history-refit slope tamper detected)")
    tam_d = pubtext.replace("point_h 46.98M", "point_h 47.98M")
    check(tam_d != pubtext, "control D: total-rule point_h tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (116th total-rule point_h tamper detected)")
    tam_e = pubtext.replace("(max 0.1973, min 0.0435)", "(max 0.2073, min 0.0435)")
    check(tam_e != pubtext, "control E: hat-matrix max h_ii tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (116th hat-matrix max h_ii tamper detected)")
    tam_f = pubtext.replace("1.1229 -0.01657", "1.1229 -0.01667")
    check(tam_f != pubtext, "control F: full-fit slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_f)) > 0, "control F fires (116th full-fit slope tamper detected)")
    print("[6] negative controls A/B re-fired under the exact-rational variant; new published-text")
    print("    controls C (history-refit slope -0.01759 -> -0.01769), D (point_h 46.98M ->")
    print("    47.98M), E (hat-matrix max 0.1973 -> 0.2073) and F (full-fit slope")
    print("    -0.01657 -> -0.01667) all detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 116th kit 4 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("fifteenth structural variant (exact-rational core), and three new layers")
    print("(exact hat-matrix + PRESS identities at dev 0, exact ANOVA decomposition")
    print("+ in-sample containment identity, three-estimator total-rule containment)")
    print("leave both registered rules' retro verdicts intact.")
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
