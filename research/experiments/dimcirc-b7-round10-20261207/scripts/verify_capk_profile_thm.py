#!/usr/bin/env python3
# verify_capk_profile_thm.py — cap-k row-profile parametrization and count
# formula, independent machine verification (round30). Answers the open
# problem of K1870 consequence 3 / K1873 consequence 4: the general cap-k
# profile count.
#
# Necessary conditions (K1759/K1848/K1755): row profiles (n3,n2,n1,n0) with
#   3n3+2n2+n1 = T,  3n3+n2 <= U = 2m-3,  n3+n2+n1+n0 = 2b,  n_i >= 0.
# Sum2 slack s := U - (3n3+n2) >= 0.
#
# THEOREM (branch, T = 2b+2m-3-k, any m >= 2):
#   candidates = {(n3,s): n3 >= 0, s >= 0, n3+s <= k}  (triangle, count
#   (k+1)(k+2)/2), profile (n3, 2m-3-s-3n3, 2b-2m+3-k+3n3+2s, k-n3-s);
#   feasibility = n1 >= 0 and n2 >= 0 (n0 >= 0 automatic). Full triangle
#   attained iff ceil((3k+3)/2) <= m <= floor((2b+3-k)/2)  (nonempty iff b>=2k).
#
# THEOREM (linear, T = 3b+m-2-k, m >= b+2), with d := n3-(m-b-2):
#   candidates = {(d,s): -k <= d <= k+1, 0 <= s <= k+1-d, 3d+2s >= k+2}
#   (polygon P_k), profile (m-b-2+d, 2m-3-s-3n3, 3b-3m+4-k+3n3+2s, k+1-d-s);
#   feasibility = n3 >= 0 and n2 >= 0. Count |P_k| =
#     (k+1)(2k+3) - sum_{d=-k}^{floor((k+1)/3)} (floor((k+1-3d)/2)+1)
#   equivalently the quasi-polynomial (q = k//3, r = k%3)
#     count(k) = 2 + k(k+5)/2 + 3q(q-1)/2 + (r+1)q
#   with first differences diff(k) = k+2+floor(k/3); values for k=0..12:
#   2, 5, 9, 15, 22, 30, 40, 51, 63, 77, 92, 108, 126; asymptotic (2/3)k^2.
#   Full polygon attained iff b+2+k <= m <= 3b-3k  (nonempty iff b >= 2k+1).
#
# GLUING: linear cap-k at m=b+2 has T = 4b-k = branch cap-(k+1) value; the
# two candidate sets coincide there (verified k=0..5, b=1..15).
#
# Checks: (a) exact-set equality (enumeration vs parametrization) for
# k=0..6, b=1..15, m=2..3b+8, both regions + gluing; (b) count attainment at
# general-domain cells k=0..12 with triple formula agreement; (c) polygon /
# floor-sum / quasi-polynomial agreement k=0..200; (d) M(k)=k-floor(k/3)
# induction step M(k+6)=M(k)+4 and base, k=1..200; (e) diff formula k=1..200.
import json

def enum_profiles(b, m, T):
    R, U = 2*b, 2*m-3
    profs = []
    for n3 in range(0, R+1):
        for n2 in range(0, R+1-n3):
            if 3*n3+n2 > U: break
            n1 = T-3*n3-2*n2
            if n1 < 0: break
            n0 = R-n3-n2-n1
            if n0 < 0: continue
            profs.append((n3,n2,n1,n0))
    return sorted(profs)

def branch_cands(b, m, k):
    out=[]
    for n3 in range(0,k+1):
        for s in range(0,k-n3+1):
            n2=2*m-3-s-3*n3; n1=2*b-2*m+3-k+3*n3+2*s; n0=k-n3-s
            if n2>=0 and n1>=0: out.append((n3,n2,n1,n0))
    return sorted(out)

def ceil_half(x):  # ceil(x/2)
    return -((-x)//2)

def linear_cands(b, m, k):
    out=[]
    for d in range(-k, k+2):
        slo = max(0, ceil_half(k+2-3*d))
        for s in range(slo, k+2-d):
            n3=m-b-2+d; n2=2*m-3-s-3*n3; n1=3*b-3*m+4-k+3*n3+2*s; n0=k+1-d-s
            if n3>=0 and n2>=0 and n1>=0 and n0>=0: out.append((n3,n2,n1,n0))
    return sorted(set(out))

def poly_count(k):
    return sum(1 for d in range(-k,k+2) for s in range(max(0,ceil_half(k+2-3*d)), k+2-d))

def floorsum_count(k):
    S = sum(((k+1-3*d)//2 if (k+1-3*d)>=0 else -((-(k+1-3*d))//2)) + 1
            for d in range(-k, (k+1)//3 + 1))
    return (k+1)*(2*k+3) - S

def quasi_count(k):
    q, r = divmod(k, 3)
    return 2 + k*(k+5)//2 + 3*q*(q-1)//2 + (r+1)*q

def M(k):
    return sum(1 for d in range(-k+1, (k+1)//3 + 1) if (d-k) % 2 != 0)

def main():
    res = {"tool":"verify_capk_profile_thm.py","mismatches":[], "checks":{}}
    # (a) exact-set equality, k=0..6, b=1..15, m=2..3b+8
    n=0
    for k in range(0,7):
        for b in range(1,16):
            for m in range(2, 3*b+9):
                Tb = 2*b+2*m-3-k
                if Tb >= 0:
                    n+=1
                    if enum_profiles(b,m,Tb) != branch_cands(b,m,k):
                        res["mismatches"].append({"k":k,"box":[2,b,m],"kind":"branch"})
                if m >= b+2:
                    Tl = 3*b+m-2-k
                    n+=1
                    if enum_profiles(b,m,Tl) != linear_cands(b,m,k):
                        res["mismatches"].append({"k":k,"box":[2,b,m],"kind":"linear"})
                    if m == b+2 and k <= 5:
                        Tbr = 2*b+2*m-3-(k+1)
                        n+=1
                        if not (Tl == Tbr and enum_profiles(b,m,Tl)==enum_profiles(b,m,Tbr)):
                            res["mismatches"].append({"k":k,"box":[2,b,m],"kind":"glue"})
    res["checks"]["exact_set_cells"] = n
    # (b) count attainment k=0..12 at general-domain cells + triple formula agreement
    att=[]
    for k in range(0,13):
        tri=(k+1)*(k+2)//2
        bb=2*k+4; mb=(3*k+4)//2+1
        nb=len(enum_profiles(bb,mb,2*bb+2*mb-3-k))
        bl=2*k+6; ml=bl+2+k
        pc=poly_count(k); fs=floorsum_count(k); qc=quasi_count(k)
        nl=len(enum_profiles(bl,ml,3*bl+ml-2-k))
        att.append({"k":k,"branch_formula":tri,"branch_attained":nb,"linear_poly":pc,
                    "linear_floorsum":fs,"linear_quasi":qc,"linear_attained":nl,
                    "ok": nb==tri and nl==pc==fs==qc})
    res["checks"]["count_attainment_k0_12"] = att
    # (c) quasi vs floorsum vs polygon for k=0..200
    c_ok = all(poly_count(k)==floorsum_count(k)==quasi_count(k) for k in range(0,201))
    res["checks"]["formula_agreement_k0_200"] = c_ok
    # (d) M(k) induction base + step, k=1..200
    m_ok = all(M(k) == k - k//3 for k in range(1, 201)) and all(M(k+6) == M(k)+4 for k in range(1, 195))
    res["checks"]["M_induction_k1_200"] = m_ok
    # (e) diff formula
    d_ok = all(poly_count(k)-poly_count(k-1) == k+2+k//3 for k in range(1,201))
    res["checks"]["diff_formula_k1_200"] = d_ok
    res["linear_counts_k0_12"] = [poly_count(k) for k in range(0,13)]
    res["all_match"] = len(res["mismatches"])==0 and c_ok and m_ok and d_ok and all(a["ok"] for a in att)
    res["verdict"] = "PASS" if res["all_match"] else "FAIL"
    print(json.dumps(res, indent=1))

main()