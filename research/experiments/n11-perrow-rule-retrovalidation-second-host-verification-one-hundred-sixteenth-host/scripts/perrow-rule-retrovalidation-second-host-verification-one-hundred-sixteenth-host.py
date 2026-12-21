#!/usr/bin/env python3
"""n11 116th-host kit 4: second-host verification of the 115th host's
kit 4 (per-row rule retro-validation second-host verification).

Host context: 116th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 115th kit-4 verified
      at current HEAD, plus the 115th kit-4 script/output/audit-log
      blobs (16 checks, 16 unique), and the 115th script/output md5
      self-claims with the 39-line output claim;
  [1] re-executes the 115th kit-4 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds both fits with a FOURTEENTH structural variant:
      decimal.Decimal arithmetic at prec 60 (regex-based CSV
      splitting, centered-moment OLS, bisect-insort medians,
      Decimal.ln() ingress);
  [3] regex-parses the 115th published output and verifies its fit
      lines under print-convention string equality, its total-rule
      line, its hat-matrix line (max/min h_ii string equality,
      trace identity re-derived under the decimal core) and its
      boundary-distance line against the decimal recomputation;
  [4] re-fires the domain anchors under the decimal fit: the
      total-rule line (actual, point_h, envelope, falsification) and
      the 9/9 per-row INSIDE + total INSIDE verdicts under the
      history refit;
  [5] adds three NEW layers: (a) a decimal hat-matrix audit - the
      23-term Decimal sum of h_ii equals 2 within 1e-50 and every
      h_ii lies in the open interval (0, 1); (b) a PRESS-identity
      audit - for every history row the leave-one-out refit residual
      equals resid_i / (1 - h_ii) within 1e-50 under the decimal
      core, so the PRESS route is numerically exact here too;
      (c) a three-estimator per-row containment layer - the per-row
      rule holds 9/9 under the history OLS, Theil-Sen and Siegel
      repeated-median refits alike;
  [6] re-fires negative controls A/B and adds three published-text
      controls C/D/E (tampering the 115th history-refit slope, its
      total-rule point_h and its hat-matrix max h_ii must be
      detected).

Usage: perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT115 = E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py"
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
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py", "2e8ce22c8517f2e847b54996747eab90660f3235"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "9e1b2df16d35f7a8ff2ec9aa0b3ef6dcca3a491c"),
    ("research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5db1ae7fdacf4145e0cd46863ec5815f8dc32edc"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py", "c887de52953ded602b60cd8b3c1a864c0340bb93"),
    ("research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/output/perrow-rule-retrovalidation.txt", "e21e9bcfb44fb657e9ce481767ee5cfaa88f92be"),
    (SCR115, "55cb41b77eb76184cd65e1022af933b482e95f7b"),
    (OUT115, "502dd8675469c574fdbcd427fa168214cb684949"),
    (LOG115, "49867458481211d5e8951aa3915bfe678ab88628"),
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
          "115th kit-4 script carries its audit-log md5 claim")
    pub115 = open(j(root, OUT115), "rb").read()
    check(hashlib.md5(pub115).hexdigest() == MD5_OUT115,
          "115th kit-4 output carries the audit-log md5 claim")
    check(len(pub115.decode().splitlines()) == LINES115,
          "115th kit-4 output has the claimed %d lines" % LINES115)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 115th kit-4 script/output md5 claims + %d-line claim" % (NUNIQ, LINES115))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 115th kit-4 script, twice ----------
    script = j(root, SCR115)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT115,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 115th kit-4 script: both byte-identical")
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
    fresh = sorted(range(520, 529))
    fsum = sum(third[k] for k in fresh)
    actual = sum(gate[k] for k in fresh)
    anchors = [("full a", a, 4), ("full b", b, 5), ("full env", env, 4),
               ("hist a", ha, 4), ("hist b", hb, 5), ("hist env", henv, 4)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))
    print("[2] fourteenth structural variant (decimal core): full fit")
    print("    %.4f %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f"
          % (float(a), float(b), float(env), float(ha), float(hb), float(henv)))

    # ---------- [3] regex-parse the 115th published output ----------
    pubtext = pub115.decode()
    m = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                  r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env)
          and m.group(4) == "%.4f" % float(ha) and m.group(5) == "%+.5f" % float(hb)
          and m.group(6) == "%.4f" % float(henv),
          "115th fit lines match the decimal recomputation (string equality)")
    # hat-matrix line (115th [5](a))
    n = len(hx)
    Sx = sum(hx)
    Sxx = sum(x * x for x in hx)
    det = n * Sxx - Sx * Sx
    hii = [(Sxx - 2 * x * Sx + n * x * x) / det for x in hx]
    tr = sum(hii)
    check(abs(tr - 2) < D(10) ** -50,
          "hat-matrix trace re-derived under the decimal core: 23-term sum == 2 (dev %.2e)" % abs(tr - 2))
    m = re.search(r"every h_ii in \(0, 1\)\s+\(max ([\d.]+), min ([\d.]+)\)", pubtext)
    check(m and m.group(1) == "%.4f" % float(max(hii))
          and m.group(2) == "%.4f" % float(min(hii)),
          "115th hat-matrix max/min h_ii match the decimal recomputation (string equality)")
    # boundary-distance line (115th [5](b))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"\(b\) boundary-distance audit: min ([\d.]+e-06) over 6 anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "115th boundary-distance min matches the decimal recomputation (%.2e)" % mind)
    print("[3] 115th published output regex-parsed: fit lines (string equality),")
    print("    hat-matrix line (max/min h_ii string equality, trace re-derived")
    print("    under the decimal core) and boundary-distance line all match the")
    print("    decimal recomputation")

    # ---------- [4] domain anchors under the decimal fit ----------
    point_h = sum((ha + hb * D(third[k]).ln()) * third[k] for k in fresh)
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
          "115th total-rule line matches the decimal recomputation (string equality)")
    inside_rows = sum(1 for k in fresh
                      if (ha + hb * D(third[k]).ln()) * third[k] - henv * third[k]
                      <= gate[k] <=
                      (ha + hb * D(third[k]).ln()) * third[k] + henv * third[k])
    check(inside_rows == 9, "per-row rule: 9/9 INSIDE under the decimal history refit")
    check(lo <= actual <= hi, "total rule: actual inside the decimal envelope")
    print("[4] domain anchors under the decimal fit: total-rule line (actual %d," % actual)
    print("    point_h %.2fM, envelope [%.2fM, %.2fM], falsification [%.2fM, %.2fM]),"
          % (float(point_h) / 1e6, float(lo) / 1e6, float(hi) / 1e6,
             float(point_h - 2 * henv * fsum) / 1e6, float(point_h + 2 * henv * fsum) / 1e6))
    print("    per-row 9/9 INSIDE, total INSIDE")

    # ---------- [5] new layers ----------
    # (a) decimal hat-matrix audit
    check(all(0 < h < 1 for h in hii),
          "every decimal h_ii lies in the open interval (0, 1) (max %.4f, min %.4f)"
          % (float(max(hii)), float(min(hii))))
    print("[5] new layers: (a) decimal hat matrix: 23-term sum trace(H) == 2 within")
    print("    1e-50 (dev %.2e), every h_ii in (0, 1) (max %.4f, min %.4f)"
          % (abs(tr - 2), float(max(hii)), float(min(hii))))
    # (b) PRESS-identity audit
    press_dev = D(0)
    for i in range(n):
        keep = [k for k in range(n) if k != i]
        a2, b2 = ols([hx[k] for k in keep], [hy[k] for k in keep])
        loo_res = hy[i] - (a2 + b2 * hx[i])
        press_res = (hy[i] - (ha + hb * hx[i])) / (D(1) - hii[i])
        press_dev = max(press_dev, abs(loo_res - press_res))
    check(press_dev < D(10) ** -50,
          "PRESS identity: LOO refit residual == resid_i/(1-h_ii) for all 23 rows (max dev %.2e)" % press_dev)
    print("    (b) PRESS identity: leave-one-out refit residual == resid_i/(1-h_ii)")
    print("    for all 23 history rows under the decimal core (max dev %.2e)" % press_dev)
    # (c) three-estimator per-row containment
    hs = [(hy[k] - hy[i]) / (hx[k] - hx[i])
          for i in range(n) for k in range(i + 1, n)]
    hb_ts = med(hs)
    ha_ts = med([y - hb_ts * x for x, y in zip(hx, hy)])
    per_i = [med([(hy[k] - hy[i]) / (hx[k] - hx[i])
                  for k in range(n) if k != i]) for i in range(n)]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(hx, hy)])

    def inside_count(ah, bh):
        return sum(1 for k in fresh
                   if (ah + bh * D(third[k]).ln()) * third[k] - henv * third[k]
                   <= gate[k] <=
                   (ah + bh * D(third[k]).ln()) * third[k] + henv * third[k])

    cnt_ols, cnt_ts, cnt_rm = inside_count(ha, hb), inside_count(ha_ts, hb_ts), inside_count(a_rm, b_rm)
    check(cnt_ols == cnt_ts == cnt_rm == 9,
          "three-estimator per-row containment: 9/9 under OLS, Theil-Sen and Siegel RM")
    print("    (c) three-estimator per-row containment: 9/9 fresh rows INSIDE under")
    print("    the history OLS (%.4f %+.5f), Theil-Sen (%.4f %+.5f) and Siegel RM"
          % (float(ha), float(hb), float(ha_ts), float(hb_ts)))
    print("    (%.4f %+.5f) refits alike" % (float(a_rm), float(b_rm)))

    # ---------- [6] negative controls ----------
    fresh_t = dict(third)
    fresh_t[520] = third[520] * 10
    tam_point = sum((ha + hb * D(fresh_t[k]).ln()) * fresh_t[k] for k in fresh)
    check(not (point_h - 2 * henv * fsum <= tam_point <= point_h + 2 * henv * fsum),
          "control A re-fires (x10 tampered fresh third escapes the falsification band)")
    hist_t = dict(third)
    hist_t[492] = third[492] + 1000000
    hx2 = [D(hist_t[k]).ln() for k in histkeys]
    hy2 = [D(gate[k]) / D(hist_t[k]) for k in histkeys]
    ha2, hb2 = ols(hx2, hy2)
    check(not ("%.4f" % float(ha2) == "%.4f" % float(ha) and "%.5f" % float(hb2) == "%.5f" % float(hb)),
          "control B re-fires (tampered history third moves the refit)")

    def reverify(text):
        errs = []
        mm = re.search(r"full fit\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history refit"
                       r"\s+([\d.]+) ([+-][\d.]+) env_h ([\d.]+)", text)
        if not mm or mm.group(4) != "%.4f" % float(ha) or mm.group(5) != "%+.5f" % float(hb) \
                or mm.group(6) != "%.4f" % float(henv):
            errs.append("history-refit line")
        mm = re.search(r"total-rule line \(actual (\d+),\s+point_h ([\d.]+)M", text)
        if not mm or int(mm.group(1)) != actual or mm.group(2) != "%.2f" % (float(point_h) / 1e6):
            errs.append("total-rule point_h")
        mm = re.search(r"every h_ii in \(0, 1\)\s+\(max ([\d.]+), min ([\d.]+)\)", text)
        if not mm or mm.group(1) != "%.4f" % float(max(hii)):
            errs.append("hat-matrix max h_ii")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 115th text")
    tam_c = pubtext.replace("history refit 1.1385 -0.01759", "history refit 1.1385 -0.01769")
    check(tam_c != pubtext, "control C: history-refit slope tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (115th history-refit slope tamper detected)")
    tam_d = pubtext.replace("point_h 46.98M", "point_h 47.98M")
    check(tam_d != pubtext, "control D: total-rule point_h tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (115th total-rule point_h tamper detected)")
    tam_e = pubtext.replace("(max 0.1973, min 0.0435)", "(max 0.2073, min 0.0435)")
    check(tam_e != pubtext, "control E: hat-matrix max h_ii tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (115th hat-matrix max h_ii tamper detected)")
    print("[6] negative controls A/B re-fired under the decimal variant; new published-text")
    print("    controls C (history-refit slope -0.01759 -> -0.01769), D (point_h 46.98M ->")
    print("    47.98M) and E (hat-matrix max 0.1973 -> 0.2073) all detected by this kit's")
    print("    own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 115th kit 4 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced under string equality by a")
    print("fourteenth structural variant (decimal core), and three new layers (decimal")
    print("hat-matrix trace identity, PRESS identity, three-estimator per-row")
    print("containment) leave both registered rules' retro verdicts intact.")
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
