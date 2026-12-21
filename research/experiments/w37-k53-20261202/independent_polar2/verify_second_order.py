"""Verify the second-order and third-order identities on explicit m-ovoids,
and measure whether the order-4 moment is set-dependent.

Run:  python verify_second_order.py
Output: verify_second_order.json  (stdout log in verify_stdout.txt)
"""
from __future__ import annotations

import json
import os
import sys

from board import Board, extract_pointsets, _binom

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

CAND = [
    "research/experiments/w37-k53-20261202/independent_theory4/m2_q3.json",
    "research/experiments/w37-k53-20261202/independent_segre/w35_m2_q3.json",
    "research/experiments/w37-k53-20261202/independent_theory4/m3_q5.json",
    "research/experiments/w37-k53-20261202/independent_ladder37/calib_q5_m2.json",
    "research/experiments/w37-k53-20261202/independent_m3_partitions/partition_2ovoids.json",
    "research/experiments/w37-k53-20261202/independent_m4_construct/four_ovoids.json",
    "research/experiments/w37-k53-20261202/independent_k3_push/wit_2ovoid_found.json",
    "research/experiments/w37-k53-20261202/two_double_planes_q5.json",
    "research/experiments/w37-k53-20261202/two_double_planes_q7.json",
    "research/experiments/w37-k53-20261202/m4_from_2ovoids.json",
    "research/experiments/w37-k53-20261202/independent_m3/ctl_m2.json",
    "research/experiments/w37-k53-20261202/independent_m3/ctl_m4.json",
    "research/experiments/w37-k53-20261202/independent_m3/m4_41.json",
    "research/experiments/w37-k53-20261202/independent_m3/m4_42.json",
    "research/experiments/w37-k53-20261202/independent_m3/m2_32.json",
    "research/experiments/w37-k53-20261202/independent_ladder37/witnesses.json",
    "research/experiments/w37-k53-20261202/independent_census55/class_c.json",
]

boards = {}
results = []
notes = []

for rel in CAND:
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        notes.append(f"MISSING {rel}")
        continue
    try:
        cands = extract_pointsets(path)
    except Exception as e:                      # noqa: BLE001
        notes.append(f"PARSE-FAIL {rel}: {e}")
        continue
    if not cands:
        notes.append(f"NO-POINTSETS {rel}")
        continue
    for (q_hint, S, label) in cands:
        # infer q from the point range if not given
        if q_hint is None:
            mx = max(S)
            q_cand = [qq for qq in (2, 3, 5, 7, 11, 13) if (qq ** 3 + qq ** 2 + qq + 1) > mx]
            qq = q_cand[0] if q_cand else None
        else:
            qq = int(q_hint)
        if qq not in (3, 5, 7):
            notes.append(f"SKIP q={qq} {rel} {label}")
            continue
        if qq not in boards:
            boards[qq] = Board(qq)
        B = boards[qq]
        if max(S) >= B.np:
            notes.append(f"OUT_OF_RANGE {rel} {label} max={max(S)}")
            continue
        # identify m
        ms = {len(set(S) & set(L)) for L in B.lines}
        if len(ms) != 1:
            notes.append(f"NOT-MOVOID {rel} {label} line counts={sorted(ms)[:6]}")
            continue
        mm = ms.pop()
        nm = f"{rel}::{label}"

        h = B.nj(S)
        M1 = sum(j * c for j, c in h.items())
        M2 = sum(j * j * c for j, c in h.items())
        M3 = sum(j ** 3 * c for j, c in h.items())
        P2 = sum(_binom(j, 2) * c for j, c in h.items())
        T3 = sum(_binom(j, 3) * c for j, c in h.items())
        K4 = sum(_binom(j, 4) * c for j, c in h.items()) + (qq + 1) * (qq ** 2 + 1) * _binom(mm, 4)

        # --- predicted values (closed forms from symbolic_second_order.py) ---
        N = mm * (qq ** 2 + 1)
        v = (qq + 1) * (qq ** 2 + 1)
        a = (qq + 1) * mm - qq
        pred_col = mm * (mm - 1) * (qq - 1) * (qq ** 2 + 1) * (mm * qq - mm + qq + 2) // 6
        pred_T3 = mm * qq * (mm - 1) * (qq ** 2 + 1) * (mm * qq - 3 * mm + qq + 3) // 6
        pred_P2 = (N * (N - 1) - (qq + 1) * (qq ** 2 + 1) * mm * (mm - 1)) // 2
        pred_M1 = mm * qq ** 2 * (qq ** 2 + 1)
        pred_M2 = 2 * pred_P2 + pred_M1
        pred_M3 = mm * mm * qq * (qq ** 2 + 1) * (mm * qq - 3 * mm + 3 * qq + 3)
        sigma_in = qq * mm * (qq - 1) + qq ** 2 + qq
        sigma_out = mm * qq * (qq - 1)

        # --- L1 per point: sum over non-isotropic lines through p of |S cap L| ---
        cnt = {}
        for L in B.noniso_lines:
            c = len(set(S) & set(L))
            for p in L:
                cnt[p] = cnt.get(p, 0) + c
        l1_bad = [p for p in range(B.np) if cnt[p] != (sigma_in if p in S else sigma_out)]

        # --- planes ---
        Sset = set(S)
        tin = sum(1 for p in range(B.np) if p in Sset and (p in Sset))  # placeholder
        plane_ok = True
        pc3 = 0
        for p in range(B.np):
            t = len(Sset & B.perp[p])
            want = a if p in Sset else (qq + 1) * mm
            if t != want:
                plane_ok = False
            pc3 += _binom(t, 3)
        col_direct = sum(_binom(len(Sset & set(L)), 3) for L in B.all_lines)

        chk = dict(
            M1_ok=(M1 == pred_M1),
            M2_ok=(M2 == pred_M2),
            P2_ok=(P2 == pred_P2),
            M3_ok=(M3 == pred_M3),
            T3_ok=(T3 == pred_T3),
            Col_ok=(col_direct == pred_col),
            plane3_ok=(pc3 == (qq * pred_col + _binom(N, 3))),
            plane_ok=plane_ok,
            L1_ok=(not l1_bad),
            polar_sym_ok=all(h.get(j, 0) == h.get(2 * mm - j, 0) for j in range(0, 2 * mm + 1)),
        )
        row = dict(source=rel, label=label, q=qq, m=mm, size=len(S), nj={str(k): val for k, val in h.items()},
                   M1=M1, M2=M2, M3=M3, P2=P2, T3=T3, K4=K4, checks=chk)
        # order-4: D = C(N,4) + q K4 - Sum_pi C(t_pi,4); compute D directly when cheap
        pc4 = 0
        for p in range(B.np):
            t = len(Sset & B.perp[p])
            pc4 += _binom(t, 4)
        pred_D = _binom(N, 4) + qq * K4 - pc4
        row["plane_count4"] = pc4
        row["K4"] = K4
        row["D_from_relation"] = pred_D
        if _binom(N, 4) <= 3_000_000:
            row["D_direct"] = B.general_position4(S)
            row["D_relation_ok"] = (row["D_direct"] == pred_D)
        row["K4_free_window"] = [max(0, -((-(pc4 - _binom(N, 4))) // qq)), pc4 // qq]
        results.append(row)
        print(f"{nm:70s} q={qq} m={mm} |S|={len(S):4d} M3={M3:>9d} T3={T3:>8d} K4={K4:>8d} "
              f"all_ok={all(chk.values())}")

# also: D directly check for q=3 m=2 sets, and q=5
print()
by_group = {}
for r in results:
    by_group.setdefault((r["q"], r["m"]), []).append(r)
print("order-4 moment K4 by (q,m) group (set-dependence test):")
for key, rows in sorted(by_group.items()):
    k4s = sorted({r["K4"] for r in rows})
    print(f"  (q,m)={key}: {len(rows)} witness(es), K4 values = {k4s}"
          f"  {'SET-DEPENDENT' if len(k4s) > 1 else 'all equal so far'}")

# D direct checks
print()
print("direct general-position 4-subset check:")
for r in results:
    if "D_direct" in r:
        print(f"  {r['source']}::{r['label']}: D={r['D_direct']} vs relation {r['D_from_relation']} "
              f"-> {'OK' if r.get('D_relation_ok') else 'MISMATCH'}")

out = dict(results=results, notes=notes,
           K4_by_group={f"q{k[0]}m{k[1]}": sorted({r["K4"] for r in rr}) for k, rr in by_group.items()})
with open(os.path.join(HERE, "verify_second_order.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print()
print("notes:", notes)
print("wrote verify_second_order.json")
