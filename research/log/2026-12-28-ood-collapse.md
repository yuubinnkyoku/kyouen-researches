# 2026-12-28 — Out-of-domain collapse session (1100z fast lane)

## Start state

- Main tip: 541cce3b (11x11 lane takeover8). 最終の高速レーン成果は
  K3633 (3d068dea, 1030z lane)。K3634以降は未出版を確認済み。
- K3633 NEXT 1「R > s(X) 境界構造」に着手。K3632の域外TSI失敗観測
  (有限) の全称構造が未解決だった。

## Work done

1. **域外の値の探査** (sweep_od.py, seq_od.py): 初期予想
   「d >= 2 で安定」は反例 X=[3], z=3, d=2 (値2) で崩壊 (991違反
   @ s<=12)。安定値 σ = s mod 2 (z非依存, 0違反) を確認。
2. **安定化長の特定** (dstar.py): d*(X,z) <= max(1, n+z-1) を
   census で特定 (d* <= n+z からの精密化)。単一トークン X=[k] は
   d*(z)=min(z,k)、X=[k,1] は d*(z)=z+1 で bound に一致 (787等号例
   @ s<=16)。
3. **Theorem STAB の証明**: 子のbound不変量 n+z-1 の保存
   (A: (n,z) 保存, B: (n-1,z+1), C: (n,z-1)) により安定層再帰が
   S={u(X)} 単一値で閉じる。二重帰納 (s主・d内側)。単一トークン
   top line f_x = x mod 2 (Lemma F1) が繊細ケースを閉じる。
   PROOF.md Section 2 に完全証明。
4. **Theorem TSI-W**: TSI は R >= s+max(1,n+z-1) (z>=2) で成立。
   K3632の域外TSI失敗は有限窓 s+1..s+max(1,n+z-1)-1 に完全局在
   (窓内失敗13,633件・窓外0件 @ s<=16, z<=12)。
5. **Theorem G**: 在庫なし極限 lim H = s mod 2、在庫なしmex関数
   G(X) も同値 (一行帰納)。
6. **Lemma CB (条件付き)**: C鎖値=p(X) なら v_d(X,z)=p(X)。
   スロット一致論法。
7. **BND-OD (K3635)**: 全平面 H <= 2 の有限検証 (s<=16, z<=12,
   d<=24, ヒストグラム{0,1,2}のみ) と L-CU・L-NSA への完全帰着
   (8,285偏差状態で0違反)。d=1 の根が域内 top line (f_s, h_{s-1})
   に接続する観察。
8. **検証 (5層)**: audit_stab.py (T1 STAB 171,615照合, T3 TSI窓
   135,173照合, T2/T4/T5, すべてBAD=0), audit_lemmas.py
   (8,285状態, 0違反), JS xcheck (pinned engine.js git-blob
   563e361f vs Python独立実装, 29,268状態, チェックサム一致),
   タンパー5種すべて値検出 (t1/t2/t6 はSTABを破らない頑健性
   観察), engine.js 正典 sha256 一致。

## Outcome

- **K3634** (STAB/TSI-W/G/CB, 定理級) と **K3635** (BND-OD,
  verified claim + 帰着) を出版。kit:
  `research/experiments/ood-collapse-stab-1100z-20261228/`。
- K3632の「域外でTSI失敗」は有限窓への局在として解決。
  K3633の域内定理群と合わせ、H(R,X,z) の全平面構造のうち
  安定値・安定化長・TSI・極限が確定した。
- 残課題: L-CU (c=2) と L-NSA の証明 (K3635を定理に昇格)、
  d*(X,z) の精密法則、域内 top line (f_s, h_{s-1}) の法則化。
- 11x11 空盤 UNKNOWN・verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権。check.py / build.py 未実行 (PC到達不可・
  scheduled task)。
