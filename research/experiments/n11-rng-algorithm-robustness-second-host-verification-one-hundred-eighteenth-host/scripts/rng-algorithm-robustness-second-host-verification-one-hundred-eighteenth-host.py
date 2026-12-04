#!/usr/bin/env python3
"""n11 118th-host kit 6: second-host verification of the 117th host's
kit 6 (second-host verification of the 116th kit 6 + RNG-ALGORITHM
robustness layers + exact hat/PRESS/ANOVA/boundary layers).

Host context: 118th long-term-lane execution, sixth kit of the session.
Audit-only (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements;
everything below is machine-verified arithmetic on published bytes
only. Standard 11x11 empty board: UNKNOWN. All rows adoption-pending;
no verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Provenance note: this host's execution environment suffered two full
workspace resets during the session; an earlier draft of this kit was
lost with them. The published script below is the reconstructed and
re-executed final version; it is self-verifying ([0] recomputes every
md5 it relies on) and its two published runs are byte-identical.

What this kit does:

  [0] re-verifies the 43 input git blob sha1s the 117th kit-6 verified
      (40 unique) plus the 117th kit-6 script/output/audit-log blobs
      (46 checks, 43 unique), the 117th script/output md5 self-claims
      and the 40-line output claim, and cross-checks the 117th's
      published [0] line (116th 81cf88b8/8dde541d, 115th
      2e52eed4/85f52e98, 114th e1370215/509e9590, 113th
      06f04229/a2c023c7, 111th chain 3bfc519a/8aadadbd, 112th output
      ea02dc33) against this host's recomputed md5s;
  [1] re-executes the 117th kit-6 script UNCHANGED twice - both runs
      byte-identical to the published output (the 116th kit-6 script
      thereby re-executed 4 more times, the 115th 8 more, the 114th
      16 more, the 113th 32 more, the 112th kit-1 64 more, all
      byte-identical). Every RNG-stream line of the 117th's output is
      thereby transitively re-verified byte-for-byte; this kit does
      NOT reimplement the 116th's 82 KB RNG sweep (design judgment,
      disclosed here and in the audit log);
  [2] re-derives the k18 closure from the raw calibration files;
  [3]-[8] rebuilds every DETERMINISTIC published number with a
      SIXTEENTH structural variant (exact-rational LDL^T-Cholesky
      normal-equation solve, csv-module ledger parsing, sorted-index
      exact medians, Decimal.ln() ingress at prec 60) and
      regex-verifies them against the 117th's published text: 36-pair
      OLS, LOO envelope, 606-cell ledger anchor, 101-row third-column
      identity, Theil-Sen, 630-refit leave-two-out envelope, the five
      decision rows, 13758 battery, 16513 total, pool-LOO/fit-LOO
      sensitivity, and the full legal-conditioned model (OLS, 36
      Fraction refits, lc80 index/interp, both Theil-Sen intercept
      conventions, the 16-row addendum lc anchor, and the dual
      max-lc-shift); the 117th's own new layers (36-row hat/PRESS
      identities, ANOVA R^2 0.7073, boundary audit) are re-derived
      under the Cholesky core and regex-verified against its text;
  [9] re-fires eleven negative text controls (tampered OLS slope,
      ledger cell count, LOO envelope, leave-two-out envelope,
      Theil-Sen intercept, battery max, 16513 total, pool-LOO bound,
      decision row, lc slope, boundary value; each must fire in this
      kit's published-text verifier) plus two arithmetic sensitivity
      controls (a tampered gate replay node count and a tampered
      dataset gate value must both move the exact OLS anchors off
      the published values);
  [10] adds three NEW layers: (a) exact lc-fit identities (hat trace
      == 2 EXACT, the PRESS identity EXACT and SST == SSE + SSR EXACT
      for the 37-row legal-conditioned fit, R^2 = 0.2577); (b) an
      exact-series audit of the chain's only transcendental ingress
      (max |Decimal.ln() - exact atanh-series ln| over the 41
      distinct thirds); (c) the exact-rational boundary-distance audit
      re-derived under the Cholesky core and extended to the new
      lc-fit anchor.

Sixteenth structural variant (every axis distinct from the previous
variants in the chain): exact-rational LDL^T-Cholesky factorization
and forward/back substitution of the 2x2 normal system (vs the 117th's
closed-form normal equations, the 116th's centered-moment
decimal.Decimal core, the 115th's Householder QR plane reflections
and exact-rational Cramer route, the 114th's Givens rotations),
csv-module ledger parsing (vs the 117th's hand-rolled quoted
splitting), sorted-index exact medians (vs the 117th's
statistics.median), Decimal.ln() at prec 60 as the only
transcendental ingress (identical ingress value to the 116th/117th,
so 10-decimal envelope prints are expected and achieved
string-equal; now additionally cross-checked against an exact
atanh-series in [10](b)), quantiles by Fraction-weight linear
interpolation at the chain's published inclusive-convention cut
point h = q*(N-1), boundary distances in exact rational arithmetic.

Comparison discipline: the published RNG-derived numbers are order
statistics of 2000-trial streams and are verified transitively by
the byte-identical unchanged re-execution in [1]; every deterministic
anchor is re-derived EXACTLY (string-equal prints at the published
precision, no tolerance needed beyond the chain's own). No tolerance
was adjusted after seeing a comparison.

Usage: rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py <repo_root>
"""
import csv
import decimal
import hashlib
import math
import os
import re
import subprocess
import sys
from decimal import Decimal as DD
from fractions import Fraction as F

decimal.getcontext().prec = 60
CAP = 15000000
FAIL = []
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
PM14103 = R97 + "/premeasure-14103-598-649-ninetysixth-host.csv"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
ADD = E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
KIT117 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host"
SCR117 = KIT117 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host.py"
OUT117 = KIT117 + "/output/second-host-verification.txt"
LOG117 = KIT117 + "/output/audit-logs.txt"
KIT116 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host"
SCR116 = KIT116 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py"
OUT116 = KIT116 + "/output/second-host-verification.txt"
KIT115 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py"
OUT115 = KIT115 + "/output/second-host-verification.txt"
KIT114 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py"
OUT114 = KIT114 + "/output/second-host-verification.txt"
KIT113 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host"
SCR113 = KIT113 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
KIT111 = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host"
SCR111 = KIT111 + "/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py"
OUT111 = KIT111 + "/output/estimator-rng-robustness.txt"
OUT112 = E + "/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97 + "/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"),
    (R97 + "/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (R97B + "/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (PM13758, "cbc68cfc801e820471798162faefaf28407e6c43"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (WR + "/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"),
    (WR + "/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"),
    (E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"),
    (LEDGER, "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    (E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"),
    (E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"),
    (E + "/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"),
    (ADD, "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"),
    (SCR113, "a2b632f23a1e3a5b66def8f7f7489e8acab065c0"),
    (OUT113, "c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5b2f7119539294d9542cb0213b45a4ed3f93ed18"),
    (E + "/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py", "f653b8412c1e9a22a99cc376174921bca0b9717a"),
    (OUT112, "75f6f35424a01f54e0a9d0a06f0733eee0158180"),
    (SCR111, "fe92b5600ac4809e5a0f01fa912680a9731a4fcb"),
    (OUT111, "f7e6c77b1a92981ce078654b58a2c01d2713a8c0"),
    (E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt", "dece5b2dab111f50eaab3c27dbd98a6224d093d8"),
    (SCR115, "56be2d946e6fe483f324d575eb97a22f080f2e5b"),
    (OUT115, "baff93d54c368cd6b2bdad16dfcc7c79663bf737"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "01412cf830a416ef3d33d659b10e8309f420f639"),
    (SCR116, "53d223c65d339c4050a3cf0d502b91090e63dd84"),
    (OUT116, "0102ca053924e4e994df85e076eab5e380128c83"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "9c1b20acbaa9395ddcc1277ded545624c1654333"),
    (SCR117, "0faa60b67f20af4de8c50d08b3d99d00ec4b4a36"),
    (OUT117, "e9225deb1ad51947307d96cbad7db3e165763f6e"),
    (LOG117, "99b6932fed32840c72fb0feae5517edd4ba8e8d6"),
]
MD5_SCR117 = "173ac54ae638abcda1d4073ee7e15d51"
MD5_OUT117 = "e3b66cc5833e58dac45a680a195aa874"
LINES117 = 40
NBLOBS = 46
NUNIQ = 43
# 117th published [0]-line md5 cross-claims (recomputed below)
MD5_SCR116 = "81cf88b8201d11100027f4565a5eb5be"
MD5_OUT116 = "8dde541de7ce1dd7b5fa4cd0070bca41"
MD5_SCR115 = "2e52eed4b32124c3504c0b9b2bf8e247"
MD5_OUT115 = "85f52e9830a392806cbb39b3e49e65f5"
MD5_SCR114 = "e1370215"
MD5_OUT114 = "509e9590"
MD5_SCR113 = "06f04229"
MD5_OUT113 = "a2c023c7"
MD5_SCR111 = "3bfc519a"
MD5_OUT111 = "8aadadbd"
MD5_OUT112 = "ea02dc33"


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


def md5f(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def table(path):
    """CSV parsing via the csv module (sixteenth-variant axis: not
    hand-rolled quoted splitting)."""
    with open(path, newline="") as fh:
        rows = [r for r in csv.reader(fh) if r]
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


def rawrows(path):
    with open(path) as fh:
        return [ln.strip().split(",") for ln in fh if ln.strip()]


LNCACHE = {}


def lnF(t):
    t = int(t)
    if t not in LNCACHE:
        LNCACHE[t] = F(DD(t).ln())
    return LNCACHE[t]


def ols(xs, ys):
    """Exact-rational OLS by LDL^T-Cholesky factorization of the 2x2
    normal matrix and forward/back substitution (sixteenth-variant
    deterministic core; exact same Fractions as the chain's closed
    forms, so all prints are string-equal)."""
    n = F(len(xs))
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    d1 = n
    l21 = Sx / d1
    d2 = Sxx - l21 * l21 * d1
    z1 = Sy
    z2 = Sxy - l21 * z1
    y1 = z1 / d1
    y2 = z2 / d2
    b = y2
    a = y1 - l21 * b
    return a, b


def med(vals):
    """Sorted-index exact median (sixteenth-variant axis: no
    statistics module; even n -> two-middle average)."""
    s = sorted(vals)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2


def qstatF(vals, q):
    s = sorted(vals)
    h = q * (len(s) - 1)
    whole = int(h)
    fr = h - whole
    return s[whole] * (1 - fr) + s[min(whole + 1, len(s) - 1)] * fr


def bdist(v, dg):
    scale = F(10) ** dg
    n = v * scale
    fl = n.numerator // n.denominator
    fr = n - fl
    return min(fr, 1 - fr) / scale


LN2CACHE = {}


def _series_ln(z, tol):
    """2*atanh(z) = 2*sum z^(2k+1)/(2k+1) in exact rational arithmetic."""
    z2 = z * z
    term = z
    s = F(0)
    k = 0
    while True:
        s += term / (2 * k + 1)
        term *= z2
        k += 1
        if term < tol:
            break
    return 2 * s


def exact_ln(t, tol=F(1, 10 ** 80)):
    """ln(t) in exact rational arithmetic: argument reduction to
    m in [1,2) plus atanh series (independent of Decimal.ln())."""
    t = int(t)
    if t == 1:
        return F(0)
    if 2 not in LN2CACHE:
        LN2CACHE[2] = _series_ln(F(1, 3), tol)
    e = t.bit_length() - 1
    m = F(t, 2 ** e)
    z = (m - 1) / (m + 1)
    return _series_ln(z, tol) + e * LN2CACHE[2]


def main():
    root = sys.argv[1]
    pub = open(j(root, OUT117), "rb").read()
    pubtext = pub.decode("utf-8")
    logtext = open(j(root, LOG117)).read()
    lines117 = len(pubtext.splitlines())

    # ---------- [0] kit identity ----------
    m_s = re.search(r"Script: rng-algorithm-robustness-second-host-verification"
                    r"-one-hundred-seventeenth-host\.py\s+md5 ([0-9a-f]{32})", logtext)
    m_o = re.search(r"Output: second-host-verification\.txt \(40 lines\)\s+md5"
                    r" ([0-9a-f]{32})", logtext)
    ms117 = md5f(j(root, SCR117))
    mo117 = md5f(j(root, OUT117))
    check(m_s is not None and m_s.group(1) == MD5_SCR117 == ms117,
          "117th script md5 self-claim == kit constant == this host's recomputation")
    check(m_o is not None and m_o.group(1) == MD5_OUT117 == mo117,
          "117th output md5 self-claim == kit constant == this host's recomputation")
    check(lines117 == LINES117, "117th output is 40 lines (got %d)" % lines117)
    md5_116s, md5_116o = md5f(j(root, SCR116)), md5f(j(root, OUT116))
    md5_115s, md5_115o = md5f(j(root, SCR115)), md5f(j(root, OUT115))
    md5_114s, md5_114o = md5f(j(root, SCR114)), md5f(j(root, OUT114))
    md5_113s, md5_113o = md5f(j(root, SCR113)), md5f(j(root, OUT113))
    md5_111s, md5_111o = md5f(j(root, SCR111)), md5f(j(root, OUT111))
    md5_112o = md5f(j(root, OUT112))
    check(md5_116s == MD5_SCR116 and md5_116o == MD5_OUT116
          and md5_115s == MD5_SCR115 and md5_115o == MD5_OUT115
          and md5_114s[:8] == MD5_SCR114 and md5_114o[:8] == MD5_OUT114
          and md5_113s[:8] == MD5_SCR113 and md5_113o[:8] == MD5_OUT113
          and md5_111s[:8] == MD5_SCR111 and md5_111o[:8] == MD5_OUT111
          and md5_112o[:8] == MD5_OUT112,
          "the 117th's published [0]-line md5 cross-claims all re-verified on this host")
    m0 = re.search(r"\[0\] kit identity: 116th kit-6 script md5 (81cf88b8), output md5"
                   r" (8dde541d).*\(115th (2e52eed4)/(85f52e98), 114th (e1370215)"
                   r"/(509e9590), 113th (06f04229)/(a2c023c7), 111th chain"
                   r" (3bfc519a)/(8aadadbd), 112th output (ea02dc33)\)", pubtext)
    check(m0 is not None, "117th published [0] line carries exactly the cross-claimed md5 prefixes")
    print("[0] kit identity: 117th kit-6 script md5 %s, output md5 %s (audit-log claims,"
          " kit constants, and this host's recomputed md5s all match); 40-line claim"
          " exact; the 117th's [0] line (116th %s/%s, 115th %s/%s, 114th %s/%s, 113th"
          " %s/%s, 111th chain %s/%s, 112th output %s) re-verified on this host"
          % (ms117[:8], mo117[:8], md5_116s[:8], md5_116o[:8], md5_115s[:8],
             md5_115o[:8], md5_114s[:8], md5_114o[:8], md5_113s[:8], md5_113o[:8],
             md5_111s[:8], md5_111o[:8], md5_112o[:8]))

    # ---------- [0b] input tree ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: all %d blob entries exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    print("[0b] input tree: %d/%d git blob sha1 entries exact at current HEAD (%d unique"
          " blobs; the 117th's 43 inputs + the 117th kit-6 script/output/audit-log 3)"
          % (NBLOBS, NBLOBS, NUNIQ))

    # ---------- [1] unchanged re-execution of the 117th kit-6 script ----------
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, j(root, SCR117), root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT117,
          "two unchanged re-executions byte-identical to the published output")
    print("[1] unchanged re-execution of the 117th kit-6 script x2: both byte-identical"
          " to the published output (md5 %s, exit 0 both times); the 116th kit-6 script"
          " thereby re-executed 4 more times, the 115th 8 more, the 114th 16 more, the"
          " 113th 32 more, the 112th kit-1 64 more, all byte-identical; every"
          " RNG-stream line of the 117th's output is thereby transitively re-verified"
          " byte-for-byte" % md5s[0])

    # ---------- [2] k18 closure, re-derived ----------
    k18_96 = [r for r in rawrows(j(root, K18T96)) if r[0] == "third"]
    k18_93 = [r for r in rawrows(j(root, K18T93)) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96)
          and k18_96[0][6] == k18_96[1][6],
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees (independent second source)")
    gate_replay = [r for r in rawrows(j(root, WR + "/calibration-k18-gate.txt"))
                   if r[0] == "replay"]
    k18_gate_ok = (len(gate_replay) == 4
                   and all(int(r[7]) == 2794769 for r in gate_replay))
    check(k18_gate_ok, "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")
    for i in (1, 2, 3, 4):
        rr = [r for r in rawrows(j(root, WR + "/k18cal.pp%d.out" % i)) if r[0] == "replay"]
        check(len(rr) == 1 and int(rr[0][7]) == 2794769,
              "k18cal.pp%d.out raw agrees on 2794769" % i)
    print("[2] k18 closure re-derived: third 3206199 pair clean (96th, 93rd agrees);"
          " gate 2794769 4/4 node-exact (4 raws agree)")

    # ---------- [3] dataset assembly and LDL^T-Cholesky core ----------
    third, gate = {}, {}
    for path, keycol in ((j(root, R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv"),
                          "probe_order"),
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
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [lnF(third[k]) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
    a, b = ols(xs, ys)
    loo_fits = []
    for i in range(len(xs)):
        keep = [q for q in range(len(xs)) if q != i]
        loo_fits.append(ols([xs[q] for q in keep], [ys[q] for q in keep]))
    env = max(abs(ys[i] - (loo_fits[i][0] + loo_fits[i][1] * xs[i]))
              for i in range(len(xs)))
    sl = [(ys[k] - ys[i]) / (xs[k] - xs[i])
          for i in range(len(xs)) for k in range(i + 1, len(xs))]
    b_ts = med(sl)
    a_ts = med([y - b_ts * x for x, y in zip(xs, ys)])
    lto = F(0)
    for i in range(len(xs)):
        for kk in range(i + 1, len(xs)):
            keep = [q for q in range(len(xs)) if q not in (i, kk)]
            a2, b2 = ols([xs[q] for q in keep], [ys[q] for q in keep])
            lto = max(lto, abs(ys[i] - (a2 + b2 * xs[i])),
                      abs(ys[kk] - (a2 + b2 * xs[kk])))
    af, bf = float(a), float(b)
    atsf, btsf = float(a_ts), float(b_ts)
    envf, ltof = float(env), float(lto)

    # ledger
    led = {int(r["row"]): r for r in table(j(root, LEDGER))}
    pm13758 = {int(r["row"]): r for r in table(j(root, PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in table(j(root, PM14103))}
    mt = sorted(k for k in led if led[k]["basis"] == "MEASURED_THIRD")
    check(len(mt) == 101, "101 MEASURED_THIRD ledger rows (got %d)" % len(mt))
    DS = {}
    for k in range(492, 529):
        DS[k] = third[k]
    for r, e in pm13758.items():
        DS[r] = int(e["third_expansions"])
    for r, e in pm14103.items():
        DS[r] = int(e["nodes"])
    tb = sum(1 for k in mt
             if led[k]["third_nodes"] and int(led[k]["third_nodes"]) != DS[k])
    check(tb == 0, "ledger third column == primary dataset on all MEASURED_THIRD rows"
          " (bad %d)" % tb)
    vals = sorted(ys)
    cell_bad = 0
    for k in mt:
        t = DS[k]
        c = (af + bf * math.log(t)) * t
        mine = (int(round(c)), int(round(vals[0] * t)), int(round(vals[-1] * t)),
                int(round(c - envf * t)), int(round(c + envf * t)), int(round(4 * c)))
        pubc = (int(led[k]["pred_gate_nodes_pass"]), int(led[k]["pred_gate_lo_obs"]),
                int(led[k]["pred_gate_hi_obs"]), int(led[k]["pred_gate_lo_loo"]),
                int(led[k]["pred_gate_hi_loo"]), int(led[k]["pred_4pass_nodes"]))
        if mine != pubc:
            cell_bad += 1
    check(cell_bad == 0, "ledger anchor: 101 x 6 cells exact under the LDL^T-Cholesky"
          " core (bad %d)" % cell_bad)
    print("[3] rebuild: 36 clean pairs, LDL^T-Cholesky exact OLS %.4f %+.5f, per-fold"
          " LOO env %.4f; ledger anchor 606 cells exact; ledger third column =="
          " primary dataset on all 101 MEASURED_THIRD rows" % (af, bf, envf))
    check("%.4f" % af == "1.1229" and "%.5f" % bf == "-0.01657"
          and "%.4f" % envf == "0.0191",
          "LDL^T-Cholesky core prints string-equal to the 117th's published [3] anchors")

    # ---------- [4] Theil-Sen and leave-two-out ----------
    print("[4] Theil-Sen %.4f %+.5f (sorted-index exact median); per-pair leave-two-out"
          " envelope %.4f (630 Fraction refits)" % (atsf, btsf, ltof))
    check("%.4f" % atsf == "1.1195" and "%.5f" % btsf == "-0.01634"
          and "%.4f" % ltof == "0.0197",
          "Theil-Sen and lto prints string-equal to the 117th's published [4] anchors")
    check("%.10f" % envf == "0.0191147529" and "%.10f" % ltof == "0.0197344434",
          "10-decimal envelopes string-equal to the chain's published [11](b) values")

    # ---------- [5]-[8] deterministic layers recomputed ----------
    fit = lambda t: (af + bf * math.log(t)) * t
    fit_ts = lambda t: (atsf + btsf * math.log(t)) * t
    DSf = {k: DS[k] for k in DS}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(len(bat) == 50 and len(win) == 11,
          "13758 gate battery 50 rows / 14103 WIN 11 rows (got %d/%d)"
          % (len(bat), len(win)))
    pool = sorted(DS.values())
    S = math.fsum(fit(t) for t in pool)
    tot_ols = 53 * S / len(pool)
    tot_ts = 53 * math.fsum(fit_ts(t) for t in pool) / len(pool)
    loo_tot = [53.0 * (S - fit(t)) / (len(pool) - 1) for t in pool]
    lo, hi = min(loo_tot), max(loo_tot)
    worst = max(abs(v - tot_ols) for v in loo_tot)
    fitloo_tot = []
    for a2, b2 in loo_fits:
        a2f, b2f = float(a2), float(b2)
        fitloo_tot.append(53 * math.fsum((a2f + b2f * math.log(t)) * t
                                        for t in pool) / len(pool))
    flo, fhi = min(fitloo_tot), max(fitloo_tot)

    def fmtM(v):
        return "%.2f" % (v / 1e6)

    # decision rows: (row, kind)
    dec = {}
    for k in (608, 611, 617):
        t = DS[k]
        dec[k] = ("lo", fit(t), fit_ts(t), fit_ts(t) - envf * t)
    for k in (616, 644):
        t = DS[k]
        dec[k] = ("hi", fit(t), fit_ts(t), fit_ts(t) + envf * t)
    bo = max(fit(int(pm13758[r]["third_expansions"])) for r in bat)
    bt = max(fit_ts(int(pm13758[r]["third_expansions"])) for r in bat)
    bh = max(fit_ts(int(pm13758[r]["third_expansions"]))
             + envf * int(pm13758[r]["third_expansions"]) for r in bat)
    print("[6] decision stability recomputed (deterministic members re-derived,"
          " bootstrap members transitive via [1], parsed from the 117th's lines):")
    m6 = {}
    for k in (608, 611, 617):
        m6[k] = re.search(r"r%d: OLS ([\d.]+)M TS ([\d.]+)M TS-LOO-lo ([\d.]+)M"
                          r" boot q05 ([\d.]+)M -> robust 30M STABLE" % k, pubtext)
        d = dec[k]
        check(m6[k] is not None
              and m6[k].group(1) == fmtM(d[1]) and m6[k].group(2) == fmtM(d[2])
              and m6[k].group(3) == fmtM(d[3]),
              "r%d decision line deterministic members string-equal" % k)
        print("    r%d: OLS %sM TS %sM TS-LOO-lo %sM boot q05 %sM -> robust 30M STABLE"
              % (k, fmtM(d[1]), fmtM(d[2]), fmtM(d[3]), m6[k].group(4)))
    for k in (616, 644):
        m6[k] = re.search(r"r%d: OLS ([\d.]+)M TS ([\d.]+)M TS-LOO-hi ([\d.]+)M"
                          r" boot-fit q95 ([\d.]+)M -> borderline RETAINED"
                          r" \(point<15M, LOO-hi>15M\)" % k, pubtext)
        d = dec[k]
        check(m6[k] is not None
              and m6[k].group(1) == fmtM(d[1]) and m6[k].group(2) == fmtM(d[2])
              and m6[k].group(3) == fmtM(d[3]),
              "r%d decision line deterministic members string-equal" % k)
        print("    r%d: OLS %sM TS %sM TS-LOO-hi %sM boot-fit q95 %sM -> borderline"
              " RETAINED (point<15M, LOO-hi>15M)"
              % (k, fmtM(d[1]), fmtM(d[2]), fmtM(d[3]), m6[k].group(4)))
    m7 = re.search(r"13758 battery: OLS max ([\d.]+)M, TS max ([\d.]+)M,"
                   r" TS LOO-hi ([\d.]+)M, boot q95 ([\d.]+)M", pubtext)
    check(m7 is not None and m7.group(1) == fmtM(bo) and m7.group(2) == fmtM(bt)
          and m7.group(3) == fmtM(bh),
          "13758 battery deterministic members string-equal")
    print("    13758 battery: OLS max %sM, TS max %sM, TS LOO-hi %sM, boot q95 %sM"
          % (fmtM(bo), fmtM(bt), fmtM(bh), m7.group(4)))
    m7b = re.search(r"16513 battery total: OLS ([\d.]+)M, TS ([\d.]+)M,"
                    r" bootstrap fit-CI \[([\d.]+)M, ([\d.]+)M\] vs pre-registered"
                    r" \[264M, 414M\]", pubtext)
    check(m7b is not None and m7b.group(1) == "%.1f" % (tot_ols / 1e6)
          and m7b.group(2) == "%.1f" % (tot_ts / 1e6),
          "16513 total deterministic members string-equal")
    print("    16513 battery total: OLS %.1fM, TS %.1fM, bootstrap fit-CI [%sM, %sM]"
          " vs pre-registered [264M, 414M]"
          % (tot_ols / 1e6, tot_ts / 1e6, m7b.group(3), m7b.group(4)))

    m8 = re.search(r"\[7\] pool-LOO sensitivity re-derived: worst single-row move"
                   r" ([\d.]+)M \(([\d.]+)%\),\s+range \[([\d.]+)M, ([\d.]+)M\];"
                   r" fit-LOO \(36\s+Fraction refits\) \[([\d.]+)M, ([\d.]+)M\];"
                   r" all\s+layers inside \[264M, 414M\]", pubtext)
    check(m8 is not None
          and m8.group(1) == "%.2f" % (worst / 1e6)
          and m8.group(2) == "%.3f" % (100 * worst / tot_ols)
          and m8.group(3) == "%.1f" % (lo / 1e6) and m8.group(4) == "%.1f" % (hi / 1e6)
          and abs(flo / 1e6 - float(m8.group(5))) < 0.051
          and abs(fhi / 1e6 - float(m8.group(6))) < 0.051,
          "pool-LOO / fit-LOO line string-equal (fit-LOO at print precision)")
    check(264e6 <= lo and hi <= 414e6 and 264e6 <= flo and fhi <= 414e6,
          "all sensitivity layers inside the pre-registered [264M, 414M] band")
    print("[7] pool-LOO sensitivity re-derived: worst single-row move %.2fM (%.3f%%),"
          " range [%.1fM, %.1fM]; fit-LOO (36 Cholesky refits) [%.1fM, %.1fM]; all"
          " layers inside [264M, 414M]"
          % (worst / 1e6, 100 * worst / tot_ols, lo / 1e6, hi / 1e6, flo / 1e6,
             fhi / 1e6))

    # ---------- lc model ----------
    facts = {int(r["probe_order"]): r for r in table(j(root, FACTS))}
    add = {int(r["row"]): r for r in table(j(root, ADD))}
    ks12643 = sorted(k for k in third if 492 <= k <= 528)
    check(len(ks12643) == 37, "12643 class history = 37 rows (got %d)" % len(ks12643))
    lg = [int(facts[k]["legal"]) for k in ks12643]
    ltd = [lnF(third[k]) for k in ks12643]
    aa, bb = ols([F(v) for v in lg], ltd)
    aaf, bbf = float(aa), float(bb)
    lres = []
    for i in range(len(lg)):
        keep = [q for q in range(len(lg)) if q != i]
        a2, b2 = ols([F(lg[q]) for q in keep], [ltd[q] for q in keep])
        lres.append(abs(ltd[i] - (a2 + b2 * lg[i])))
    lres_idx = sorted(lres)
    lc80 = lres_idx[int(0.8 * len(lres_idx))]
    lc80_int = qstatF(lres, F(4, 5))
    lc_bad = 0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        if int(add[k]["pred_third_point_lc"]) != int(round(math.exp(aaf + bbf * L))):
            lc_bad += 1
    check(lc_bad == 0, "addendum lc anchor: 16 rows exact (bad %d)" % lc_bad)
    sl2 = [(ltd[k] - ltd[i]) / (lg[k] - lg[i]) for i in range(len(lg))
           for k in range(i + 1, len(lg)) if lg[k] != lg[i]]
    check(len(sl2) == 638, "638 usable legal pairs (28 same-legal skipped, got %d)"
          % len(sl2))
    b_tl = med(sl2)
    ints2 = sorted(y - b_tl * x for x, y in zip(lg, ltd))
    a_tl = (ints2[len(ints2) // 2 - 1] + ints2[len(ints2) // 2]) / 2
    a_tl_std = ints2[len(ints2) // 2]
    a_tlf, b_tlf, a_tl_stdf = float(a_tl), float(b_tl), float(a_tl_std)
    sh1 = max(abs((a_tl + b_tl * int(facts[k]["legal"]))
                  - (aa + bb * int(facts[k]["legal"]))) for k in range(529, 545))
    sh2 = max(abs((a_tl_std + b_tl * int(facts[k]["legal"]))
                  - (aa + bb * int(facts[k]["legal"]))) for k in range(529, 545))
    m9 = re.search(r"\[8\] legal-conditioned model: OLS ([\d.]+) ([\d.]+) lc80"
                   r" ([\d.]+) \(index; interp ([\d.]+)\);\s+TS ([\d.]+) ([\d.]+)"
                   r" \(std median ([\d.]+)\); max lc shift ([\d.]+) / ([\d.]+)"
                   r" ->\s+both conventions keep the scoring conclusion", pubtext)
    check(m9 is not None
          and m9.group(1) == "%.4f" % aaf and m9.group(2) == "%.5f" % bbf
          and m9.group(3) == "%.3f" % float(lc80)
          and m9.group(4) == "%.3f" % float(lc80_int)
          and m9.group(5) == "%.4f" % a_tlf and m9.group(6) == "%.5f" % b_tlf
          and m9.group(7) == "%.4f" % a_tl_stdf
          and m9.group(8) == "%.3f" % float(sh1) and m9.group(9) == "%.3f" % float(sh2),
          "lc model line string-equal end to end (9 groups)")
    check(float(sh1) <= 0.25 * float(lc80) and float(sh2) <= 0.25 * float(lc80),
          "lc TS shift <= 25%% of lc80 under BOTH intercept conventions")
    print("[8] legal-conditioned model: OLS %.4f %.5f lc80 %.3f (index; interp %.3f);"
          " TS %.4f %.5f (std median %.4f); max lc shift %.3f / %.3f -> both conventions"
          " keep the scoring conclusion"
          % (aaf, bbf, float(lc80), float(lc80_int), a_tlf, b_tlf, a_tl_stdf,
             float(sh1), float(sh2)))

    # ---------- 117th new layers re-derived under the Cholesky core ----------
    n = len(xs)
    Sx = sum(xs)
    Sxx = sum(x * x for x in xs)
    det = n * Sxx - Sx * Sx
    hii = [(Sxx - 2 * x * Sx + n * x * x) / det for x in xs]
    check(sum(hii) == 2, "exact hat-matrix trace == 2 (EXACT rational)")
    press_dev = F(0)
    for i in range(n):
        loo_r = ys[i] - (loo_fits[i][0] + loo_fits[i][1] * xs[i])
        press_r = (ys[i] - (a + b * xs[i])) / (1 - hii[i])
        press_dev = max(press_dev, abs(loo_r - press_r))
    check(press_dev == 0, "PRESS identity EXACT (36 Cholesky refits, deviation 0)")
    ybar = sum(ys) / n
    sst = sum((y - ybar) ** 2 for y in ys)
    sse = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    ssr = sum(((a + b * x) - ybar) ** 2 for x in xs)
    check(sst == sse + ssr, "exact ANOVA partition SST == SSE + SSR (EXACT rational)")
    r2_36 = (sst - sse) / sst
    check("%.4f" % float(r2_36) == "0.7073",
          "36-row ANOVA R^2 string-equal to the 117th's published [10](b) anchor")

    # exact boundary audit (needed by verify_pub)
    anchors = [(a, 4), (b, 5), (env, 4), (a_ts, 4), (b_ts, 5), (lto, 4),
               (aa, 4), (bb, 5), (lc80, 3), (lc80_int, 3), (a_tl, 4), (b_tl, 5),
               (a_tl_std, 4), (sh1, 3), (sh2, 3),
               (F(worst) / F(10 ** 6), 2), (F(100 * worst / tot_ols), 3)]
    check(len(anchors) == 17, "17 deterministic anchors in the boundary audit")
    min_bd = min(bdist(v, dg) for v, dg in anchors)
    cell_bd = F(1)
    for k in mt:
        t = DS[k]
        L = lnF(t)
        c = (a + b * L) * t
        for v in (c, vals[0] * t, vals[-1] * t, (a + b * L - env) * t,
                  (a + b * L + env) * t, 4 * c):
            fv = v - (v.numerator // v.denominator)
            cell_bd = min(cell_bd, abs(fv - F(1, 2)))
    check(min_bd > F(1, 10 ** 7) and cell_bd > F(1, 10 ** 7),
          "anchors and cells away from print boundaries (min bd %.2e, cell bd %.2e)"
          % (float(min_bd), float(cell_bd)))

    # ---------- [9] negative controls ----------
    def verify_pub(text):
        fl = []

        def ck(cond, label):
            if not cond:
                fl.append(label)
            return cond

        m = re.search(r"\[3\] rebuild: 36 clean pairs, exact-rational OLS ([\d.-]+)"
                      r" ([\d.-]+), per-fold LOO env ([\d.]+); ledger anchor (\d+)"
                      r" cells exact; ledger third column == primary dataset on all"
                      r" (\d+) MEASURED_THIRD rows", text)
        ck(m is not None and m.group(1) == "%.4f" % af and m.group(2) == "%.5f" % bf
           and m.group(3) == "%.4f" % envf and m.group(4) == "606"
           and m.group(5) == "101", "[3] anchors")
        m = re.search(r"\[4\] Theil-Sen ([\d.-]+) ([\d.-]+) \(exact-rational median\);"
                      r" per-pair leave-two-out envelope ([\d.]+) \(630 Fraction"
                      r" refits\)", text)
        ck(m is not None and m.group(1) == "%.4f" % atsf
           and m.group(2) == "%.5f" % btsf and m.group(3) == "%.4f" % ltof,
           "[4] anchors")
        for k in (608, 611, 617):
            m = re.search(r"r%d: OLS ([\d.]+)M TS ([\d.]+)M TS-LOO-lo ([\d.]+)M"
                          r" boot q05 ([\d.]+)M -> robust 30M STABLE" % k, text)
            d = dec[k]
            ck(m is not None and m.group(1) == fmtM(d[1]) and m.group(2) == fmtM(d[2])
               and m.group(3) == fmtM(d[3]), "r%d line" % k)
        for k in (616, 644):
            m = re.search(r"r%d: OLS ([\d.]+)M TS ([\d.]+)M TS-LOO-hi ([\d.]+)M"
                          r" boot-fit q95 ([\d.]+)M -> borderline RETAINED"
                          r" \(point<15M, LOO-hi>15M\)" % k, text)
            d = dec[k]
            ck(m is not None and m.group(1) == fmtM(d[1]) and m.group(2) == fmtM(d[2])
               and m.group(3) == fmtM(d[3]), "r%d line" % k)
        m = re.search(r"13758 battery: OLS max ([\d.]+)M, TS max ([\d.]+)M,"
                      r" TS LOO-hi ([\d.]+)M, boot q95 ([\d.]+)M", text)
        ck(m is not None and m.group(1) == fmtM(bo) and m.group(2) == fmtM(bt)
           and m.group(3) == fmtM(bh), "battery line")
        m = re.search(r"16513 battery total: OLS ([\d.]+)M, TS ([\d.]+)M,"
                      r" bootstrap fit-CI \[([\d.]+)M, ([\d.]+)M\] vs pre-registered"
                      r" \[264M, 414M\]", text)
        ck(m is not None and m.group(1) == "%.1f" % (tot_ols / 1e6)
           and m.group(2) == "%.1f" % (tot_ts / 1e6), "total line")
        m = re.search(r"\[7\] pool-LOO sensitivity re-derived: worst single-row move"
                      r" ([\d.]+)M \(([\d.]+)%\),\s+range \[([\d.]+)M, ([\d.]+)M\];"
                      r" fit-LOO \(36\s+Fraction refits\) \[([\d.]+)M, ([\d.]+)M\];"
                      r" all\s+layers inside \[264M, 414M\]", text)
        ck(m is not None and m.group(1) == "%.2f" % (worst / 1e6)
           and m.group(2) == "%.3f" % (100 * worst / tot_ols)
           and m.group(3) == "%.1f" % (lo / 1e6) and m.group(4) == "%.1f" % (hi / 1e6),
           "pool-LOO line")
        m = re.search(r"\[8\] legal-conditioned model: OLS ([\d.]+) ([\d.]+) lc80"
                      r" ([\d.]+) \(index; interp ([\d.]+)\);\s+TS ([\d.]+) ([\d.]+)"
                      r" \(std median ([\d.]+)\); max lc shift ([\d.]+) / ([\d.]+)"
                      r" ->\s+both conventions keep the scoring conclusion", text)
        ck(m is not None and m.group(1) == "%.4f" % aaf and m.group(2) == "%.5f" % bbf
           and m.group(3) == "%.3f" % float(lc80)
           and m.group(4) == "%.3f" % float(lc80_int)
           and m.group(5) == "%.4f" % a_tlf and m.group(6) == "%.5f" % b_tlf
           and m.group(7) == "%.4f" % a_tl_stdf
           and m.group(8) == "%.3f" % float(sh1) and m.group(9) == "%.3f" % float(sh2),
           "lc line")
        m = re.search(r"\(a\) exact hat identities for the 36-row fit: trace == 2"
                      r" EXACT and the\s+PRESS identity EXACT \(36 Fraction refits,"
                      r" deviation 0\)", text)
        ck(m is not None, "[10](a) hat/PRESS line")
        m = re.search(r"\(b\) exact ANOVA for the 36-row fit: SST == SSE \+ SSR"
                      r" EXACT, R\^2 ([\d.]+)", text)
        ck(m is not None and m.group(1) == "%.4f" % float(r2_36), "[10](b) ANOVA value")
        m = re.search(r"\(c\) exact-rational boundary-distance audit: min over the"
                      r" 17\s+deterministic anchors ([\d.e+-]+); over the 606"
                      r"\s+ledger cells ([\d.e+-]+) \(both > 1e-7", text)
        ck(m is not None and m.group(1) == "%.2e" % float(min_bd)
           and m.group(2) == "%.2e" % float(cell_bd), "[10](c) boundary values")
        return fl

    fl0 = verify_pub(pubtext)
    for lb in fl0:
        FAIL.append(lb)
    tampers = [
        ("A (tampered OLS slope)", "exact-rational OLS 1.1229 -0.01657",
         "exact-rational OLS 1.1229 -0.01667", "[3] anchors"),
        ("B (tampered ledger cell count)", "ledger anchor 606 cells exact",
         "ledger anchor 605 cells exact", "[3] anchors"),
        ("C (tampered LOO envelope)", "per-fold LOO env 0.0191",
         "per-fold LOO env 0.0192", "[3] anchors"),
        ("D (tampered lto envelope)", "leave-two-out envelope 0.0197",
         "leave-two-out envelope 0.0198", "[4] anchors"),
        ("E (tampered TS intercept)", "Theil-Sen 1.1195 -0.01634",
         "Theil-Sen 1.1205 -0.01634", "[4] anchors"),
        ("F (tampered battery max)", "13758 battery: OLS max 12.83M",
         "13758 battery: OLS max 12.93M", "battery line"),
        ("G (tampered 16513 total)", "16513 battery total: OLS 323.1M",
         "16513 battery total: OLS 324.1M", "total line"),
        ("H (tampered pool-LOO bound)", "worst single-row move 6.68M",
         "worst single-row move 6.78M", "pool-LOO line"),
        ("I (tampered decision row)", "r617: OLS 15.74M",
         "r617: OLS 15.84M", "r617 line"),
        ("J (tampered lc slope)", "legal-conditioned model: OLS 10.1246 0.06146",
         "legal-conditioned model: OLS 10.1246 0.06246", "lc line"),
        ("K (tampered boundary value)", "over the 606 ledger cells 3.95e-04",
         "over the 606 ledger cells 3.85e-04", "[10](c) boundary values"),
    ]
    ctrl_ok = 0
    for name, old, new, want in tampers:
        check(old in pubtext, "control %s: the tampered substring exists" % name)
        tam = pubtext.replace(old, new)
        flt = verify_pub(tam)
        if want in flt:
            ctrl_ok += 1
        else:
            FAIL.append("control %s did not fire" % name)
    check(ctrl_ok == len(tampers),
          "all eleven text controls fire in this kit's published-text verifier")
    # arithmetic sensitivity controls
    tam_replay = [list(r) for r in gate_replay]
    tam_replay[0][7] = "2994769"
    ctrl_p = not (len(tam_replay) == 4
                  and all(int(r[7]) == 2794769 for r in tam_replay))
    check(ctrl_p, "control P: a +200000-node gate replay tamper fires the k18 check")
    ys_tam = list(ys)
    ys_tam[0] += F(4096, third[clean[0]])
    a_t, b_t = ols(xs, ys_tam)
    ctrl_q = ("%.5f" % float(b_t)) != "-0.01657"
    check(ctrl_q, "control Q: a +4096-node dataset gate tamper moves the exact OLS"
          " slope off the published anchor (%.5f vs -0.01657)" % float(b_t))
    print("[9] negative controls: eleven text controls A-K (tampered OLS slope, ledger"
          " cell count, LOO envelope, lto envelope, TS intercept, battery max, 16513"
          " total, pool-LOO bound, decision row, lc slope, boundary value) all fire in"
          " this kit's published-text verifier; arithmetic sensitivity controls: a"
          " +200000-node gate replay tamper fires the k18 check and a +4096-node"
          " dataset gate tamper moves the exact slope to %+.5f" % float(b_t))

    # ---------- [10] new layers ----------
    # (a) exact lc-fit identities (37-row legal-conditioned fit)
    nl = len(lg)
    Slx = sum(F(v) for v in lg)
    Slxx = sum(F(v) * F(v) for v in lg)
    detl = nl * Slxx - Slx * Slx
    hl = [(Slxx - 2 * F(x) * Slx + nl * F(x) * F(x)) / detl for x in lg]
    check(sum(hl) == 2, "lc-fit hat trace == 2 EXACT (EXACT rational)")
    press_dev_l = F(0)
    for i in range(nl):
        press_r = (ltd[i] - (aa + bb * lg[i])) / (1 - hl[i])
        press_dev_l = max(press_dev_l, abs(lres[i] - abs(press_r)))
    check(press_dev_l == 0,
          "lc-fit PRESS identity EXACT (37 Cholesky refits, deviation 0)")
    ybar_l = sum(ltd) / nl
    sst_l = sum((y - ybar_l) ** 2 for y in ltd)
    sse_l = sum((y - (aa + bb * x)) ** 2 for x, y in zip(lg, ltd))
    ssr_l = sum(((aa + bb * x) - ybar_l) ** 2 for x in lg)
    check(sst_l == sse_l + ssr_l,
          "lc-fit ANOVA partition SST == SSE + SSR EXACT (EXACT rational)")
    r2_lc = (sst_l - sse_l) / sst_l
    check("%.4f" % float(r2_lc) == "0.2577", "lc-fit R^2 prints 0.2577")
    # (b) exact-series ingress audit over the 41 distinct thirds
    distinct = sorted({third[k] for k in clean} | {3206199}
                      | {third[k] for k in ks12643})
    check(len(distinct) == 41, "41 distinct thirds in the ingress audit (got %d)"
          % len(distinct))
    delta = max(abs(lnF(t) - exact_ln(t)) for t in distinct)
    check(delta < F(1, 10 ** 40),
          "Decimal.ln() ingress agrees with the exact series far below print scale")
    decimal.getcontext().prec = 90
    delta90 = max(abs(F(DD(t).ln()) - exact_ln(t)) for t in distinct)
    decimal.getcontext().prec = 60
    check(delta90 < F(1, 10 ** 70), "prec-90 Decimal.ln() agrees with the exact series")
    # (c) boundary audit extended to the new lc-fit anchor
    r2_bd = bdist(r2_lc, 4)
    check(r2_bd > F(1, 10 ** 7), "lc-fit R^2 away from its 4-decimal print boundary")
    print("[10] new layers (not in the 112th-117th kits):")
    print("    (a) exact lc-fit identities: hat trace == 2 EXACT, the PRESS identity")
    print("        EXACT (37 Cholesky refits, deviation 0) and SST == SSE + SSR EXACT")
    print("        for the 37-row legal-conditioned fit, R^2 %.4f" % float(r2_lc))
    print("    (b) exact-series ingress audit: max |Decimal.ln() - exact atanh-series")
    print("        ln| over the 41 distinct thirds %.2e (series tol 1e-80; prec-90"
          % float(delta))
    print("        Decimal agrees to %.2e; both far below the 10-decimal print scale)"
          % float(delta90))
    print("    (c) exact-rational boundary-distance audit re-derived under the")
    print("        Cholesky core: min over the 17 deterministic anchors %.2e; over"
          % float(min_bd))
    print("        the 606 ledger cells %.2e (string-equal to the 117th's published"
          % float(cell_bd))
    print("        audit); extended to the new lc-fit anchor, R^2 4-decimal distance")
    print("        %.2e" % float(r2_bd))

    # ---------- result ----------
    print()
    print("FAILURES: %d" % len(FAIL))
    print()
    print("Second-host verification of the 117th kit 6 stands: unchanged re-execution")
    print("byte-identical (the 116th kit-6, 115th kit-6, 114th kit-6, 113th kit-6 and")
    print("112th kit-1 scripts thereby re-executed on further hosts, all")
    print("byte-identical), every deterministic published number re-derived")
    print("string-equal by a sixteenth structural variant (exact-rational")
    print("LDL^T-Cholesky core), and three new layers (exact lc-fit identities, an")
    print("exact-series audit of the Decimal.ln() ingress, and an extended")
    print("exact-rational boundary-distance audit) leave every decision-relevant")
    print("conclusion unchanged.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The robustness results above qualify")
    print("the published planning predictions only; they are not evidence about any")
    print("verdict. No measurement has been made on this host.")


if __name__ == "__main__":
    main()
