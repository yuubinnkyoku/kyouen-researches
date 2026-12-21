# 2026-12-10 s11 高速レーン: e14 修正原始判定 (form-principal ⟺ 原始 hit) — e13CF バグ発見・修正と SKIP 6類の解決

lane: 高速レーン (s11)
kit: research/experiments/e14-primitive-criterion-20261210/
item: K2038 (仮番号)
前回: e13 (K2037, e81466d)

## 経緯

e13 が残した「SKIP 6 類 (firstPrimHit=-1, cap 400000 超過)」の正体確定から開始。
probe1 で周期代数 (転送行列 v_{p+kλ}=W_p·T^k·v_r mod ℓ) により 6 類が
never-primitive (合成周期全体で原始 hit が一度も発火しない) と判定され、
probe2 では修正センサス (realized 1,037 / neither-orbit 上界 20,423) まで
算出された。**しかし kit 化した検証セクション (直接 modular walk +
BigInt 構成) がこの仮説を反証した。**

## 発見: e13CF 遠方原始判定のイベント行列アライメントバグ

- e13CF (出版済み・pin) の pass-2 は evW[0] = I (位置 r の W) を
  **無条件に** push するが、evP[0] = r は Q_r = ±1 のときしか起こらない。
- Q_r ≠ ±1 のクラスでは evW が evP から 1 つずれ、イベント p の遠方原始性が
  (W_p·T^k·v_r)_A でなく (I·T^k·v_r)_A = q_{r+kλ−1} (誤った位置の q) で
  判定されていた。
- 決定的反例 (ground truth): neg(377,197) g=1 z=3257762105。
  e13CF は firstPrimHit=-1 (出版 SKIP「cap 400000 超過」) だが、
  convergent 4,081 の BigInt 構成は α²−Δ′γ²=N を満たし gcd(α,γ)=1。
  mod-2 不動点 v_r=[0,1] に W_p=I を掛けた偽の「全発火 q 偶数」障害が
  never-primitive 23 類 (probe2) の正体。
- probe1/probe2 の never-primitive 仮説と修正センサス (1,037 / 20,423) は
  **すべて撤回**。probe2 の machine 列 (hit あり) の e12 全列一致は
  W_p 不使用のため引き続き有効。

## 修正機械 (e14Exact) の成果 (2 実行 byte-identical, E14_TOTAL_BAD=0)

1. **never-primitive 0 類**: hits>0 の全 1,729 類 (live 1,060 + DEAD 580 +
   nolock 89) がすべて原始 hit を持つ。machine-principal = form-principal
   が in-scope 57 分岐 36,920 クラスで成立。センサス
   (1,060 = 301/301/46/412, unrealized 11,912, hardness 154/288/412) と
   neither-orbit 上界 20,432 は不変 (form-principal 裏付けつきで確認)。
2. **e13 SKIP 6 類の解決** (S14d 正誤表): 出版 50 構成点はすべて最小値の
   まま (非最小 0 件)、sweep 構成数 570/434 も不変。正誤表は SKIP 6 類のみ:
   firstPrimHit = 3,057 / 3,399 / 3,407 / 3,739 / 4,081 / 4,729 / 5,065 / 5,415
   のうち 6 類 (neg(377,197) の g,z = (1,3257762105)=4081, (7,74284305)=3739,
   (7,42449527)=3057, (41,1240439)=4729, (41,1543447)=5415, (287,28407)=5065)。
   全 6 類に構成的ゲーム点を補完 (EQ+GCD+CONG+E+GCDX+ZC+CLS 全検証)。
   **全 56 目標類が明示点を持つことが確定。**
3. **遠方 firstPrimHit 35 類の完全検証** (S14c): walk 範囲外に最初の原始
   hit を持つ form-principal-live 類は 35 類 (idx 205〜281,659、すべて
   cap 400,000 内)。全 35 類を転送行列不使用の直接 modular walk で独立
   検証 (firstPrimHit 以前の発火はすべて非原始・当該発火は原始 = 最小性
   の直接証明)。最小 6 類は BigInt 構成による全点検証つき。

## 検証設計の教訓

- 仮説 (probe) と機械検証 (kit) は独立実装で突き合わせるべき: 今回は
  e14ModWalk (state 0 からの O(idx) 直接歩行、行列代数不使用) と BigInt
  構成が行列経路 (e13CF と e14Exact が同じ構造を共有していたため
  両者一致でも無意味) を裁定した。
- T^π = I は v_r が cyclic vector のときしか成り立たない (軌道周期 ≠
  行列位数)。検証基準は T^π v_r = v_r。probe3 では誤った基準で 189 件の
  偽 BAD を出した (これがきっかけでバグが発覚した)。
- shared-bug リスク: e14Exact は e13CF の pass-2 を踏襲して実装したため
  同一バグを共有していた。「e13CF との相互照合 6/6 MATCH」(probe3) は
  無意味な一致だった。

## e13 への正誤表 (要約)

| 項目 | 出版値 | 修正後 |
|---|---|---|
| SKIP 6 類 | firstPrimHit=-1「cap 400000 超過」 | 3,057〜5,415 に存在 (構成点 6/6 検証済み) |
| 構成点 50/56 | 50 類 | 56/56 (50 不変 + 6 補完) |
| センサス・上界 | 1,060 / 301/301/46/412 / 20,432 | 不変 (確認済み) |
| sweep 構成数 | 570/434 | 不変 |

K2037 の「SKIP 6 類は cap 超過を意味するのみ」および「残 1 類は cap 内で
原始 hit なし」の記述は本項で訂正される。

## エピステミック状態

- never-primitive 0 は in-scope (4Δ′<2^53) の有限完全判定であり、全 Δ′
  への全称主張ではない。類レベルの実現は K1975 系T5 の引用により軌道
  レベルと読める。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
- K2038 は仮番号。
