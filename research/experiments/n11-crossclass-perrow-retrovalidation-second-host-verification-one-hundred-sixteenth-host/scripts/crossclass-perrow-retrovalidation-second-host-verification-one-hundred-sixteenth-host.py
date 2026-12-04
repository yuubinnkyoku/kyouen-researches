#!/usr/bin/env python3
"""n11 116th-host kit 5: second-host verification of the 115th host's
kit 5 (cross-class per-row transfer second-host verification).

Host context: 116th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 115th kit-5 verified
      at current HEAD, plus the 115th kit-5 script/output/audit-log
      blobs (16 checks, 16 unique), and the 115th script/output md5
      self-claims with the 41-line output claim;
  [1] re-executes the 115th kit-5 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds all three estimators with a FOURTEENTH structural
      variant: decimal.Decimal arithmetic at prec 60 (regex-based CSV
      splitting, centered-moment OLS, bisect-insort medians,
      Decimal.ln() ingress; plain history refit, transfer-anchored
      refit, 1/third-weighted refit);
  [3] regex-parses the 115th published output and verifies its fit
      lines, cross-class line (worst |rel| and the four per-row
      margins), 12-cell matrix line and boundary-distance line
      under print-convention string equality against the decimal
      recomputation;
  [4] re-fires the domain anchors under the decimal fit: the
      transfer-anchored r574 re-score (pred 15617269, band
      [15260568, 15973971], gate 15412011 -> INSIDE), the 4/4
      cross-class INSIDE verdicts under the history refit and the
      per-row critical margins;
  [5] adds three NEW layers: (a) a 20-cell estimator-by-row verdict
      matrix - all four cross-class rows under FIVE estimators
      (history, anchored, weighted, Theil-Sen, Siegel repeated
      median) checked by decimal interval containment, 20/20
      INSIDE; (b) a minimum-slack audit - the normalized distance
      from every cell's gate value to the nearer band edge, min
      over all 20 cells, quantifying how far the transfer verdicts
      are from flipping; (c) a rounding-boundary distance audit of
      every string anchor under the decimal core;
  [6] re-fires negative control A and adds three published-text
      controls B/C/D (tampering the 115th per-row margin line, its
      weighted-refit slope and its 12/12 matrix count must be
      detected).

Usage: crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT115 = E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py"
OUT115 = KIT115 + "/output/second-host-verification.txt"
LOG115 = KIT115 + "/output/audit-logs.txt"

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
    (SCR115, "8ec67e4b2b9b1c71251a3cc9c1caf7b4a8367ebd"),
    (OUT115, "8d11ca986e2b07aec20c350987c8fbb743878569"),
    (LOG115, "a3ba91621cfa555675e5d39d60f867e81a09d44d"),
]
NBLOBS = 16
NUNIQ = 16
import bisect
import decimal
import hashlib
import math
import os
import re
import subprocess
import sys

decimal.getcontext().prec = 60
D = decimal.Decimal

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


# --- fourteenth structural variant: decimal (prec 60) core -------------------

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


def wols(xs, ys, ws):
    """Centered-moment decimal weighted OLS."""
    Sw = sum(ws)
    xbar = sum(w * x for w, x in zip(ws, xs)) / Sw
    ybar = sum(w * y for w, y in zip(ws, ys)) / Sw
    sxx = sum(w * (x - xbar) * (x - xbar) for w, x in zip(ws, xs))
    sxy = sum(w * (x - xbar) * (y - ybar) for w, x, y in zip(ws, xs, ys))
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


def bd(value, digits):
    """Rounding-boundary distance of a decimal value at a print precision."""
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
    log115 = open(j(root, LOG115)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log115)
    check(m is not None, "115th audit-log carries script/output md5 + line self-claims")
    MD5_SCR115, LINES115, MD5_OUT115 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR115), "rb").read()).hexdigest() == MD5_SCR115,
          "115th kit-5 script carries its audit-log md5 claim")
    pub115 = open(j(root, OUT115), "rb").read()
    check(hashlib.md5(pub115).hexdigest() == MD5_OUT115,
          "115th kit-5 output carries the audit-log md5 claim")
    check(len(pub115.decode().splitlines()) == LINES115,
          "115th kit-5 output has the claimed %d lines" % LINES115)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 115th kit-5 script/output md5 claims + %d-line claim" % (NUNIQ, LINES115))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 115th kit-5 script, twice ----------
    script = j(root, SCR115)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT115,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 115th kit-5 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] fourteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [D(third[k]).ln() for k in clean]
    ys = [D(gate[k]) / D(third[k]) for k in clean]
    a, b = ols(xs, ys)
    env = loo_env(xs, ys)
    histkeys = sorted(k for k in range(492, 520) if third[k] < CAP)
    check(len(histkeys) == 23, "23 clean history rows (got %d)" % len(histkeys))
    hx = [D(third[k]).ln() for k in histkeys]
    hy = [D(gate[k]) / D(third[k]) for k in histkeys]
    ha, hb = ols(hx, hy)
    henv = loo_env(hx, hy)
    anch = histkeys + [580, 582, 585]
    ax = [D(third[k]).ln() for k in anch]
    ay = [D(gate[k]) / D(third[k]) for k in anch]
    aa, ab = ols(ax, ay)
    aenv = loo_env(ax, ay)
    wa, wb = wols(hx, hy, [D(1) / D(third[k]) for k in histkeys])
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4),
               ("anch a", aa, 4), ("anch b", ab, 5), ("anch env", aenv, 4),
               ("wOLS a", wa, 4), ("wOLS b", wb, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] fourteenth structural variant (decimal core): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f;"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))
    print("    anchored refit %.4f %+.5f env %.4f; weighted refit %.4f %+.5f"
          % (float(aa), float(ab), float(aenv), float(wa), float(wb)))

    # ---------- [3] regex-parse the 115th published output ----------
    pubtext = pub115.decode()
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
          "115th fit lines match the decimal recomputation (string equality)")
    rels = {k: abs(D(gate[k]) / D(third[k]) - (ha + hb * D(third[k]).ln())) for k in XC}
    m = re.search(r"worst \|rel\| ([\d.]+) = (\d+)% of envelope_h, per-row margins"
                  r"\s+r574 ([\d.]+)x / r582 ([\d.]+)x / r585 ([\d.]+)x / r580 ([\d.]+)x", pubtext)
    check(m and m.group(1) == "%.4f" % float(max(rels.values()))
          and int(m.group(2)) == round(100 * float(max(rels.values())) / float(henv))
          and m.group(3) == "%.2f" % (float(rels[574]) / float(henv))
          and m.group(4) == "%.2f" % (float(rels[582]) / float(henv))
          and m.group(5) == "%.2f" % (float(rels[585]) / float(henv))
          and m.group(6) == "%.2f" % (float(rels[580]) / float(henv)),
          "115th cross-class line matches the decimal recomputation (string equality)")
    m = re.search(r"containment\): (\d+)/12 INSIDE", pubtext)
    check(m and int(m.group(1)) == 12,
          "115th 12-cell matrix line carries 12/12 INSIDE")
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"\(b\) boundary-distance audit: min ([\d.]+e-06) over 11 anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "115th boundary-distance min matches the decimal recomputation (%.2e)" % mind)
    print("[3] 115th published output regex-parsed: fit lines, cross-class line")
    print("    (worst |rel| + per-row margins), 12-cell matrix line and")
    print("    boundary-distance line all match the decimal recomputation")

    # ---------- [4] domain anchors under the decimal fit ----------
    t574 = third[574]
    pred = (aa + ab * D(t574).ln()) * t574
    arel = abs(D(gate[574]) / D(t574) - (aa + ab * D(t574).ln()))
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
        pt = (a_ + b_ * D(t).ln()) * t
        return pt - env_ * t <= gate[k] <= pt + env_ * t

    ins_hist = sum(1 for k in XC if inside(k, ha, hb, henv))
    check(ins_hist == 4, "cross-class rows 4/4 INSIDE under the decimal history refit")
    check("%.4f" % float(max(rels.values())) == "0.0109"
          and round(100 * float(max(rels.values())) / float(henv)) == 57,
          "worst |rel| 0.0109 = 57% of envelope_h under the decimal refit")
    print("[4] domain anchors under the decimal fit: transfer-anchored r574 re-score")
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
    n = len(hx)
    hs = [(hy[k] - hy[i]) / (hx[k] - hx[i])
          for i in range(n) for k in range(i + 1, n)]
    hb_ts = med(hs)
    ha_ts = med([y - hb_ts * x for x, y in zip(hx, hy)])
    per_i = [med([(hy[k] - hy[i]) / (hx[k] - hx[i])
                  for k in range(n) if k != i]) for i in range(n)]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(hx, hy)])
    ests = [("history", ha, hb, henv), ("anchored", aa, ab, aenv),
            ("weighted", wa, wb, henv), ("Theil-Sen", ha_ts, hb_ts, henv),
            ("Siegel RM", a_rm, b_rm, henv)]
    cells = [(nm, k, inside(k, a_, b_, e_)) for nm, a_, b_, e_ in ests for k in XC]
    n_in = sum(1 for _, _, v in cells if v)
    check(n_in == 20, "20-cell estimator-by-row verdict matrix: 20/20 INSIDE (got %d)" % n_in)

    def slack(k, a_, b_, env_):
        t = third[k]
        pt = (a_ + b_ * D(t).ln()) * t
        return min(gate[k] - (pt - env_ * t), (pt + env_ * t) - gate[k]) / (env_ * t)

    min_slack = min(slack(k, a_, b_, e_) for _, a_, b_, e_ in ests for k in XC)
    check(min_slack > 0, "minimum-slack audit: min normalized slack %.4f > 0" % float(min_slack))
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("[5] new layers: (a) 20-cell estimator-by-row verdict matrix (history /")
    print("    anchored / weighted / Theil-Sen / Siegel RM x r574/580/582/585, decimal")
    print("    interval containment): %d/20 INSIDE - the transfer verdicts do not" % n_in)
    print("    depend on the estimator; (b) minimum-slack audit: the closest cell to")
    print("    a verdict flip still retains %.4f of its half-width as slack; (c) boundary-"
          % float(min_slack))
    print("    distance audit: min %.2e over %d anchors" % (mind, len(anchors)))

    # ---------- [6] negative controls ----------
    t_tam = dict(third)
    t_tam[574] = third[574] * 2
    pt_tam = (ha + hb * D(t_tam[574]).ln()) * t_tam[574]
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
        mm = re.search(r"containment\): (\d+)/12 INSIDE", text)
        if not mm or int(mm.group(1)) != 12:
            errs.append("12-cell matrix count")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 115th text")
    tam_b = pubtext.replace("r574 0.57x", "r574 0.67x")
    check(tam_b != pubtext, "control B: per-row margin tamper applied (no-op replace guard)")
    check(len(reverify(tam_b)) > 0, "control B fires (115th r574 margin tamper detected)")
    tam_c = pubtext.replace("weighted refit 1.1452 -0.01802", "weighted refit 1.1452 -0.01902")
    check(tam_c != pubtext, "control C: weighted-refit slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (115th weighted slope tamper detected)")
    tam_d = pubtext.replace("12/12 INSIDE", "11/12 INSIDE")
    check(tam_d != pubtext, "control D: matrix-count tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (115th 12/12 matrix-count tamper detected)")
    print("[6] negative control A re-fired under the decimal variant; new published-text")
    print("    controls B (r574 margin 0.57x -> 0.67x), C (weighted slope -0.01802 ->")
    print("    -0.01902) and D (matrix 12/12 -> 11/12) all detected by this kit's own")
    print("    reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 115th kit 5 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("fourteenth structural variant (decimal core), and the 20-cell")
    print("estimator-by-row matrix (20/20 INSIDE) leaves the cross-class 4/4 transfer")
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
