---
id: K3634
title: 域外崩壊定理 STAB・TSI窓・在庫なし極限 G（R > s(X) の構造）
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [out-of-domain collapse, STAB theorem, TSI window, stock-free limit]
relations:
- type: depends_on
  target: K3633
  note: 域内有界性 (Theorem B) と域内TSIを値計算とTSI-Wの基盤として使用する
- type: extends
  target: K3633
  note: K3633の域内定理群をR > s(X)の境外へ拡張する
- type: related
  target: K3632
  note: K3632の「R > s(X)でTSI失敗」観測を有限窓 s+1..s+max(1,n+z-1)-1 への限定に精密化する
artifacts:
- path: research/experiments/ood-collapse-stab-1100z-20261228/PROOF.md
  role: proof
  note: 依存順完全証明 (E0lem, F1, STAB, TSI-W, G, CB)・BND-OD帰着・値計算
- path: research/experiments/ood-collapse-stab-1100z-20261228/audit_stab.py
  role: verifier
  note: T1 STAB 171,615照合・T2有界性・T3 TSI窓 135,173照合・T4安定値・T5鋭性の監査器 (s<=16 z<=12 d<=24 すべてBAD=0)
- path: research/experiments/ood-collapse-stab-1100z-20261228/output/audit_stab_s16.txt
  role: data
  note: 監査出力・窓内TSI失敗census 13,633件はすべて d < bound
- path: research/experiments/ood-collapse-stab-1100z-20261228/xcheck_js.js
  role: verifier
  note: pinned engine.js (git-blob 563e361f) Hraw vs Python独立実装・29,268状態チェックサム4753363完全一致
- path: research/experiments/ood-collapse-stab-1100z-20261228/output/tamper.txt
  role: data
  note: 5変異すべて値検出・t1/t2/t6はSTABを破らない頑健性観察
- path: research/log/2026-12-28-ood-collapse.md
  role: log
  note: 予想→反例→定理の発見経路を含む実行記録
---

# K3634 — 域外崩壊: STAB・TSI-W・G（R > s(X) の完全な構造）

**Lane:** 1100z fast lane, 2026-12-28. **Kit:**
`research/experiments/ood-collapse-stab-1100z-20261228/` (PROOF.md
が主成果物). **Log:** `research/log/2026-12-28-ood-collapse.md`.
**Prior:** K3633 (域内定理群: JD/TSI/C-parity/有界性), K3632
(TSI CLAIM + 境界観測). 本項は K3633 NEXT 1 (R > s(X) 境界構造)
の回答。

## Result

**K3632/K3633の「R > s(X) で TSI は壊れる」領域の構造が完全に決定した。
域外は有限の明示的窓の後、単一のパリティ値に崩壊する。**
s = s(X), n = n(X), p(X) = s mod 2 とおく。定理級 (機械監査済み):

1. **Theorem STAB (域外崩壊).** すべての X, z >= 0, 
   d >= max(1, n + z - 1) に対して
   H(s + d, X, z) = s mod 2。
   すなわち真の安定化不足 d*(X, z) <= max(1, n(X)+z-1) かつ
   安定値は z 非依存の s mod 2。**鋭い**: 単一トークン X=[k] は
   d*(z) = min(z, k) (2 <= z <= k)、X=[k,1] は d*(z) = z+1
   (2 <= z <= k-1) で bound に一致 (s<=16 で787件の等号例)。
2. **Theorem TSI-W (TSI窓).** すべての X, z >= 2, 
   R >= s + max(1, n + z - 1) で H(R, X, z) = H(R-2, X, z-2)。
   K3632の域外TSI失敗は有限窓
   s+1 <= R <= s+max(1, n+z-1)-1 に完全に局在する
   (s<=16, z<=12 で窓内失敗13,633件・窓外0件)。
   域内 (R <= s, K3633定理) と合わせ、TSIの失敗はこの窓のみ。
3. **Theorem G (在庫なし極限).** lim_{R→∞} H(R, X, z) = s mod 2
   (z非依存)。在庫なしmex関数 G(X) = mex({G(Y): A/B子}) も
   同じ値 s mod 2 (一行帰納: すべての子は和 s-1 で値 (s-1) mod 2、
   mex({u}) = s mod 2)。
4. **Lemma CB (C安定ブロッキング; L-CUの下で証明済み).** 
   C鎖値が p(X) のとき v_d(X, z) = p(X)。スロット一致論法:
   子のU偏差は (L-CU帰納) 子のC鎖値を (w-1, d-1) で p(X) に強制し、
   このスロットはちょうどXの (z-1, d-1) 選択肢集合内の子の位置
   (A: (z-1,d-1), B: (z,d-1)) なので mex 自己排除と矛盾。

## 証明の核 (PROOF.md Section 2)

子のboundが3つとも同じ不変量 n+z-1 を保存する:
A子は (n, z) を保存、B子は (n, z) → (n-1, z+1)、C子は
(n, z) → (n, z-1)。よって d >= max(1, n+z-1) ですべての子が
ちょうど等号で自分のboundに達し、安定層再帰は
S = {u(X)} (単一値) で閉じ、mex({u}) = p。二重帰納
(s主・d内側・z=0基底) で循環なし。単一トークン top line
f_x = x mod 2 (F1) が (n=1, z=1, d=1) と (n=1, z=2, d=2) の
繊細なケースを閉じる。

## 発見経路 (予想 → 反例 → 定理)

初期予想「d >= 2 で十分」は反例 X=[3], z=3, d=2 (値2) で崩壊
(991違反 @ s<=12、output/sweep_od_initial.txt に反例記録)。
安定値探査で σ = s mod 2 (0違反・z非依存) を確認、閾値censusで
d* <= n+z (0違反)、鋭性例から max(1, n+z-1) を特定、証明で確定。

## 頑健性観察 (主張ではない)

タンパー t1 (C定数 1^→2^) と t2 (Bスロット z+1→z) は値を
変えるが STAB は破らない (t1_bad=0): 証明は C定数が p(X) と
異なる限り任意でよい。崩壊はトークン/パリティ現象であり
在庫機構の詳細に依存しない。t6 (C選択肢削除 = 純G計算) も
STAB監査パス。

## Claim status

定理級: STAB, TSI-W, G, CB (条件付き), F1, E0lem。
域外有界性 (H <= 2 全平面) は K3635 として分離 (verified claim +
完全帰着)。d*(X,z) の精密法則は未解決 (単一トークン・全1の
法則は既知、d*(z) は z について非単調)。11x11 空盤 UNKNOWN・
verdicts 不消費・WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC到達不可・scheduled task)。

## NEXT

1. L-CU (C=2ケース) + L-NSA の証明 → K3635 が定理に昇格
   (帰着は完了、残りはこの2補題; d=1 の根は域内 top line
   (f_s, h_{s-1}) に接続)。
2. d*(X, z) の精密法則。
3. 域内 top line (f_s, h_{s-1}) の法則化 (K3633 NEXT 3 と
   d=1 偏差根の二重の動機)。
4. 11x11 レーンへの転写: 予算超過状態 (R > s(X)) が探索に
   現れるかの確認。
