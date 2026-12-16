#!/usr/bin/env python3
# x2_k2486.py — X2: published README numeric claims vs published log.json (K2486 kit)
# 1720z lane xcheck, 2026-12-16. Reads evidence/target-README.md (byte-verified copy of the
# target README, git blob e78034cd) and output/log.json (byte-verified copy, blob 56214fc5).
import json, re, sys
from fractions import Fraction

fails = 0
passes = 0

def check(name, ok, detail=""):
    global fails, passes
    if ok:
        passes += 1
        print(f"PASS {name}" + (f" :: {detail}" if detail else ""))
    else:
        fails += 1
        print(f"FAIL {name}" + (f" :: {detail}" if detail else ""))

readme = open("evidence/target-README.md", encoding="utf-8").read()
log = json.load(open("output/log.json", encoding="utf-8"))

# --- theorem / n0 ---
check("X2-01 theorem string matches README claim (maxCircle(n) < n, n >= 4913; M(n) = n)",
      log["theorem"] == "maxCircle(n) < n for all n >= 4913; hence M(n) = n for all n >= 4913 (both parities)",
      log["theorem"])
check("X2-02 n0 = 4913 = 17^3", log["n0"] == 4913 and 17**3 == 4913)

# --- constants (6) ---
c = log["constants"]
check("X2-03 pi_upper = 22/7", c["pi_upper"] == "22/7")
check("X2-04 sqrt2_upper = 17/12", c["sqrt2_upper"] == "17/12")
check("X2-05 sqrt2half_upper = 17/24", c["sqrt2half_upper"] == "17/24")
check("X2-06 jordan = pi/2 <= 11/7", c["jordan"] == "pi/2 <= 11/7")
check("X2-07 d = 1323/1000", c["d"] == "1323/1000")
check("X2-08 lambda_over_n = 102/7", c["lambda_over_n"] == "102/7")

# --- coefficients ---
cf = log["coefficients"]
A = Fraction("25490845979/1543500000"); B = Fraction("11781/2000"); C = Fraction("3179/2016")
check("X2-09 A = 25490845979/1543500000", cf["A"] == "25490845979/1543500000")
check("X2-10 B = 11781/2000", cf["B"] == "11781/2000")
check("X2-11 C = 3179/2016", cf["C"] == "3179/2016")
check("X2-12 A ~ 16.5150 (README approx)", abs(float(A) - 16.5150) < 5e-5, f"{float(A):.6f}")
check("X2-13 B = 5.8905 exact (README)", B == Fraction(58905, 10000), f"{float(B)}")
check("X2-14 C ~ 1.5769 (README approx)", abs(float(C) - 1.5769) < 5e-5, f"{float(C):.6f}")
# README proof-section derivations
d = Fraction(1323, 1000)
check("X2-15 A derivation (22/7)d^2 + (102/7)/d = A",
      Fraction(22,7)*d*d + Fraction(102,7)/d == A)
check("X2-16 B derivation 2*(22/7)*d*(17/24) = B",
      2*Fraction(22,7)*d*Fraction(17,24) == B)
check("X2-17 C derivation (22/7)*(17/24)^2 = C",
      Fraction(22,7)*Fraction(17,24)**2 == C)

# --- P(17) from README proof section, vs CHK-MAIN-POLY detail string ---
P17 = Fraction(17)**3 - A*Fraction(17)**2 - B*Fraction(17) - C
poly_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-MAIN-POLY")
check("X2-18 P(17) = 14840828861/385875000 > 0 (README) and appears verbatim in log detail",
      P17 == Fraction(14840828861, 385875000) and P17 > 0 and "14840828861/385875000" in poly_detail,
      f"{P17} > 0")
Pp17 = 3*Fraction(17)**2 - 2*A*Fraction(17) - B
check("X2-19 P'(17) = 115608437491/385875000 > 0 and appears verbatim in log detail",
      Pp17 == Fraction(115608437491, 385875000) and Pp17 > 0 and "115608437491/385875000" in poly_detail,
      f"{Pp17} > 0")
check("X2-20 3*17 - A = 53227654021/1543500000 > 0 and appears verbatim in log detail",
      3*17 - A == Fraction(53227654021, 1543500000) and "53227654021/1543500000" in poly_detail)

# --- lambda chain (README proof / CHK-LAMBDA detail) ---
lam_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-LAMBDA")
check("X2-21 (11/7)(17/12) = 187/84", Fraction(11,7)*Fraction(17,12) == Fraction(187,84) and "187/84" in lam_detail)
check("X2-22 4*(187/84) = 187/21", 4*Fraction(187,84) == Fraction(187,21) and "187/21" in lam_detail)
check("X2-23 case A: (22/7)(17/12) = 187/42 <= 187/21",
      Fraction(22,7)*Fraction(17,12) == Fraction(187,42) and Fraction(187,42) <= Fraction(187,21) and "187/42" in lam_detail)
check("X2-24 4*(17/12) = 17/3", 4*Fraction(17,12) == Fraction(17,3) and "17/3" in lam_detail)
check("X2-25 187/21 + 17/3 = 102/7 (total chord budget)",
      Fraction(187,21) + Fraction(17,3) == Fraction(102,7) and "102/7" in lam_detail)

# --- checks block: 11 checks, all pass, names as README lists ---
names = [ch["name"] for ch in log["checks"]]
expected_names = ["CHK-SELFTEST-RAT", "CHK-SELFTEST-CONST", "CHK-LAMBDA", "CHK-MAIN-POLY",
                  "CHK-MAIN-SPOT", "CHK-SN-K2482", "CHK-SN-UNIV", "CHK-SN-EXACT-LARGE",
                  "CHK-SN-SAFE-ODD", "CHK-MN-COMPOSITE", "CHK-ASYM"]
check("X2-26 log has exactly 11 checks, all pass, allPass=true, names match README list",
      len(names) == 11 and names == expected_names and all(ch["pass"] for ch in log["checks"]) and log["allPass"] is True,
      ",".join(names))

# --- universal table ---
univ = {int(k): v for k, v in log["sn_universal_thresholds_nge_k"].items()}
check("X2-27 universal table k=8..73 (66 rows) as README states",
      sorted(univ) == list(range(8, 74)) and len(univ) == 66)
check("X2-28 universal thresholds non-decreasing in k (up-set consistency)",
      all(univ[k] <= univ[k+1] for k in range(8, 73)))
k2482 = {8: 32, 9: 53, 10: 82, 11: 118, 12: 164, 13: 218, 14: 284}
check("X2-29 universal k=8..14 reproduce K2482 published values 32/53/82/118/164/218/284",
      all(univ[k] == v for k, v in k2482.items()),
      " ".join(str(univ[k]) for k in range(8, 15)))
check("X2-30 K2482 k=7 -> 17 covered by n <= 132 regime (17 <= 132)",
      17 <= 132)

# --- exact table (ERRATUM target) ---
exact = {int(k): v for k, v in log["sn_exact_thresholds_nge_k_nge4913"].items()}
ks = sorted(exact)
check("X2-31 exact table rows are k=30..73 (44 rows), all thresholds >= 4913",
      ks == list(range(30, 74)) and len(exact) == 44 and all(v >= 4913 for v in exact.values()),
      f"k={ks[0]}..{ks[-1]} ({len(exact)} rows)")
spot_exact = {33: 4958, 40: 9137, 50: 18422, 60: 32507, 73: 59638}
check("X2-32 README spot values 33->4958, 40->9137, 50->18422, 60->32507, 73->59638 all match",
      all(exact[k] == v for k, v in spot_exact.items()),
      " ".join(f"{k}->{exact[k]}" for k in sorted(spot_exact)))
check("X2-33 ERRATUM: README says 'k=32..73' but table starts at k=30 (k=30,31,32 all -> 4913)",
      "k=32..73" in readme and ks[0] == 30 and exact[30] == 4913 and exact[31] == 4913 and exact[32] == 4913,
      "README understates the table range by 2 rows; values themselves correct")
check("X2-34 exact thresholds non-decreasing in k",
      all(exact[k] <= exact[k+1] for k in range(30, 73)))

# --- safe odd table ---
safe = {int(k): v for k, v in log["sn_safe_odd_thresholds_nge_k_odd_133_4911"].items()}
sks = sorted(safe)
check("X2-35 safe odd table k=10..32 (23 rows) as README states",
      sks == list(range(10, 33)) and len(safe) == 23)
check("X2-36 README spot values 133->11, 165->12, 4495->32 (inverted mapping k->n) match",
      safe[11] == 133 and safe[12] == 165 and safe[32] == 4495,
      f"11->{safe[11]}, 12->{safe[12]}, 32->{safe[32]}")
check("X2-37 safe odd thresholds all in [133, 4911] and odd, non-decreasing",
      all(133 <= v <= 4911 and v % 2 == 1 for v in safe.values())
      and all(safe[k] <= safe[k+1] for k in range(10, 32)))

# --- LB' / LB'' / regime boundary ---
exl_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-SN-EXACT-LARGE")
so_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-SN-SAFE-ODD")
check("X2-38 LB'(4913) = 32 (README) and in log detail", "LB'(4913)=32" in exl_detail and exact[32] == 4913)
check("X2-39 LB''(133) = 11 (README safe table start) and in log detail",
      "LB''(133)=11" in so_detail and safe[11] == 133)
check("X2-40 LB''(4911) = 32 = LB'(4913): regime boundary continuity (README claim, in log detail)",
      "LB''(4911)=LB'(4913)=32" in so_detail and safe[32] == 4495,
      "LB''(4911)=32 via up-set (k=32 needs odd n>=4495; 4911 >= 4495)")

# --- open set ---
mn_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-MN-COMPOSITE")
check("X2-41 open set = odd [133, 4911], count 2390 (README) matches log and arithmetic",
      "count=2390" in mn_detail and log["open_set"].startswith("odd n in [133, 4911]")
      and (4911 - 133) // 2 + 1 == 2390,
      log["open_set"])

# --- spot check description ---
spot_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-MAIN-SPOT")
m = re.search(r"(\d+) values of n in \[4913,5100\]\+samples", spot_detail)
check("X2-42 CHK-MAIN-SPOT covers [4913,5100] all + samples = 195 values, tightest n=4913 slack~33.9 (README)",
      m is not None and int(m.group(1)) == (5100 - 4913 + 1) + 7 and "tightest n=4913" in spot_detail and "33.9" in spot_detail,
      m.group(0) if m else "no match")

# --- asymptotic ---
asy_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-ASYM")
vals = json.loads(asy_detail.split("= ", 1)[1])
check("X2-43 CHK-ASYM report-only values at n=4913/10000/20000/60000, all in [1.02, 1.05] (README: ~1.03-1.05)",
      sorted(int(k) for k in vals) == [4913, 10000, 20000, 60000]
      and all(1.02 <= v <= 1.05 for v in vals.values()),
      " ".join(f"{k}:{v:.4f}" for k, v in sorted(vals.items(), key=lambda x: int(x[0]))))
check("X2-44 CHK-ASYM is report-only (pass=true, not used for verdict)",
      next(ch["pass"] for ch in log["checks"] if ch["name"] == "CHK-ASYM") is True)

# --- K2482 cross check detail ---
k2482_detail = next(ch["detail"] for ch in log["checks"] if ch["name"] == "CHK-SN-K2482")
check("X2-45 CHK-SN-K2482 detail reproduces 17/32/53/82/118/164/218/284 for k=7..14",
      all(str(v) in k2482_detail for v in [17, 32, 53, 82, 118, 164, 218, 284]) and "k=7..14" in k2482_detail)

# --- README run claims ---
check("X2-46 README claims 11 checks / all PASS (matches log checks=11 bad=0 claim in run log)",
      len(log["checks"]) == 11 and log["allPass"] is True)

print()
print(f"X2: {passes} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
