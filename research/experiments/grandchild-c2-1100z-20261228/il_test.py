#!/usr/bin/env python3
"""il_test.py - test the in-domain lemma IL: f_t(X) = 2  =>  h_{t-1}(X) = 2,
plus the gap configuration census for C2 at d=1 (s even, anchor (0,z-1)=2, H(s-1,X,z-2)=0).

f_t = H(t, X, 0), h_t = H(t+1, X, 1)  (in-domain: t+1 <= s means R <= s... note h_t uses R = t+1).
IL context needed: anchor (0, z-1) = H(s, X, z-1) = 2 with s even, z-1 = 2m even:
  = f_{s-2m} = 2, and we need H(s-1, X, z-2) = h_{s-2m-1} = 2.
So IL in the needed form: f_t = 2 (t = s-2m odd by E0) => h_{t-1} = 2.

Also test the general pair-descent laws:
  IL1: f_t = 2 => h_{t-1} = 2
  IL2: h_t = 2 => f_t... (pair (0,2) by JD) ; h_t = 2 => h_{t-1} = ? f_{t-1} = ?
  IL3: f_t = 2 => f_{t-1} = 0 ?
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14

il1_bad = []; il1_ok = 0
il3_bad = []; il3_ok = 0
h2_desc = {}   # h_t = 2 => (h_{t-1}, f_{t-1}) census
f2_pair = {}   # f_t = 2 => (h_{t-1}, f_{t-1}) census
gap_cases = []
for s_ in range(1, S_MAX + 1):
    for X in partitions(s_):
        # in-domain lines: f_t = H(t, X, 0) for 1<=t<=s; h_t = H(t+1, X, 1) for 0<=t<=s-1
        f = {t: H(t, X, 0) for t in range(0, s_ + 1)}
        h = {t: H(t + 1, X, 1) for t in range(0, s_)}  # h[t] = H(t+1, X, 1), t<=s-1
        for t in range(1, s_ + 1):
            if f[t] == 2:
                il1_ok += 1
                if t - 1 >= 0 and (t - 1) in h:
                    f2_pair[(h[t-1], f[t-1])] = f2_pair.get((h[t-1], f[t-1]), 0) + 1
                    if h[t-1] != 2:
                        il1_bad.append((X, t, f[t], h[t-1]))
                if f[t-1] != 0:
                    il3_bad.append((X, t, f[t-1]))
        for t in range(0, s_):
            if h[t] == 2:
                key = (h[t-1], f[t-1]) if t >= 1 else None
                h2_desc[key] = h2_desc.get(key, 0) + 1
        # gap census: s even, exists z>=2 with H(s,X,z-1)=2 and H(s-1,X,z-2)=0
        if s_ % 2 == 0:
            for zm1 in range(2, min(s_ + 2, 14), 2):  # z-1 even >= 2
                if H(s_, X, zm1) == 2:
                    below = H(s_ - 1, X, zm1 - 1)
                    if below == 0:
                        gap_cases.append((X, zm1, below))

print(f"S_MAX={S_MAX}")
print(f"IL1 f_t=2 => h_(t-1)=2: {il1_ok} instances, violations: {len(il1_bad)}", il1_bad[:10])
print(f"IL3 f_t=2 => f_(t-1)=0: violations: {len(il3_bad)}", il3_bad[:10])
print("f_t=2 => (h_(t-1), f_(t-1)) census:", f2_pair)
print("h_t=2 => (h_(t-1), f_(t-1)) census:", h2_desc)
print("gap cases (s even, anchor2, below=0):", len(gap_cases), gap_cases[:10])
