---
id: K3068
title: "奇数 q ノルム模型の完全 census の q = 19 拡張と点側崩壊系による相互検証: int パック MITM で q = 19 の両側全 m census を計算し、点側は C(10, m/2) (m 偶数)、線側は m ∈ {0,1,10,19,20} で個数 1,1,36,1,1 という K1822 閉形式と完全一致 (両側 MATCH、新規セル)。q = 19 で構造 B1-B5 (d=17、双璧 9 対・非対称 10 対)、線側予想 C (36 解・18 シグネチャ・forced rest 一意)、CC0-CC3 も ALL PASS。さらに点側クラス崩壊系 (K3067) による独立再導出 (クラスレベル {0,1,2} MITM + 符号計数) が直接 MITM と q = 3,5,7,11,13,17,19 の全 m で完全一致、y-体系構造 T1-T6 (t 族 = 3^h、同次系核 = t 部分空間、Gram rank = h、z-rank = h) も q ≤ 19 で ALL PASS"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- q = 19 complete sigma-invariant census of the odd-q norm model, both sides, all m in {0..q+1}: point side 1,0,10,0,45,0,120,0,210,0,252,0,210,0,120,0,45,0,10,0,1 = C(10, m/2), line side m in {0,1,10,19,20} with counts 1,1,36,1,1 (36 = 2(q-1)); both MATCH the K1822 closed form, extending the K3051 finite verification range (q <= 17) by one prime
- q = 19 structure re-verification: d = class(tau^2) = 17, 9 twin M-pairs, 10 asymmetric M-pairs, B1-B5 PASS; line-side Conjecture C at m = 10 PASS (36 solutions, 18 signatures, forced rest unique); class-collapse CC0-CC3 PASS; (par(s), t) -> (F, FA) forced-rest table, twin supports and asym profiles saved for pattern analysis (no closed form proposed)
- cross-validation of the point-side class collapse (K3067): the collapsed census (y-MITM over {0,1,2} halves + sign counting per mixed y) equals the direct orbit-level 0/1 MITM census at every m at q in {3,5,7,11,13,17,19}; at q = 19: 59049 valid y = 3^10, 58025 mixed y all contributing 0 sign patterns, z-matrix rank 10/10
- y-system structure T1-T6 at q in {3,5,7,11,13,17,19}: profile pairing (2-ovoid form) PASS, all valid y S-symmetric, homogeneous kernel (variables y_0..y_q, m) equals the t-subspace (T4), Gram diag = 4(q-1) with offdiag exactly +-4 and rank (q+1)/2 (T5), z-matrix full row rank (T6)
relations:
- type: extends
  target: K3051
  note: "K3051 の census 有限検証 (q = 3,5,7,11,13,17) を q = 19 に拡張。両側とも閉形式と完全一致。MITM は 8 bit/エントリの int パッキングと GF4._pow の log 表パッチで Python のまま q = 19 に到達"
- type: verifies
  target: K3051
  note: "q = 19 での両側 census 完全一致 (K1822 閉形式)・構造 (d = 17、quadric 類分割)"
- type: verifies
  target: K3052
  note: "q = 19 で B1-B5 (線軌道の M-対分類: 双璧 9 対・非対称 10 対) と線側予想 C (m = 10 で 36 解・18 シグネチャ・forced rest 一意) を検証"
- type: verifies
  target: K3053
  note: "q = 19 で CC0-CC3 (拡散列パリティ指示・双璧同一列・類内寄与均等・類方程式) と forced rest 一意性を検証"
- type: supports
  target: K3067
  note: "点側クラス崩壊系の独立再導出による相互検証 (崩壊 census = 直接 census、全 m、q ≤ 19) と y-体系構造 T1-T6 の検証データ。(Span)・予想 C' の q = 19 までの証拠"
artifacts:
- path: research/experiments/oddq19-pointside-1537z-20261223/scripts/oddq_census_q19.py
  role: code
  note: "q = 19 census 本体 (int パック MITM、構造 B1-B5、予想 C、CC0-CC3、_pow 高速パッチ)"
- path: research/experiments/oddq19-pointside-1537z-20261223/outputs/census_q19.json
  role: data
  note: "q = 19 census・構造・予想 C 表 (forced_rest_table・twin_supports・asym_profiles 含む)"
- path: research/experiments/oddq19-pointside-1537z-20261223/outputs/run_q19.log
  role: log
  note: "q = 19 実行ログ (ALL PASS)"
- path: research/experiments/oddq19-pointside-1537z-20261223/outputs/pointside_collapse.json
  role: data
  note: "崩壊 census vs 直接 census (q = 17, 19、MATCH)、z-rank、mixed y 計数"
- path: research/experiments/oddq19-pointside-1537z-20261223/outputs/y_structure.json
  role: data
  note: "T1-T6 結果 (q = 11,13,17,19; q = 3,5,7 は同一セッションで実行)"
- path: research/experiments/oddq19-pointside-1537z-20261223/outputs/MANIFEST-sha256
  role: manifest
  note: "キット全体の SHA-256"
---

# q = 19 census 拡張と点側崩壊の相互検証

## 内容 (status: computed、明示された有限範囲)

1. **q = 19 完全 census** (両側・全 m): 点側
   C(10, m/2)、線側 5 点 {0,1,10,19,20} 個数 {1,1,36,1,1}。
   K1822 閉形式と完全一致。幾何構築 102.5s、census 5.1+0.9s。
2. **q = 19 構造・予想**: B1-B5 PASS (d=17、双璧 9・非対称 10)、
   予想 C PASS (36 解・18 シグネチャ・forced rest 一意)、
   CC0-CC3 PASS。forced rest 表・twin supports・asym profiles は
   outputs/census_q19.json に保存 (閉形式の提唱はなし)。
3. **崩壊系との相互検証** (K3067): クラスレベル {0,1,2} MITM +
   符号計数による点側 census の独立再導出が、軌道レベル 0/1
   MITM と q = 3,5,7,11,13,17,19 の全 m で完全一致。
   q = 19: valid y = 59049 = 3^10、mixed y 58025 個は全て
   0 符号組 (z-kill)、z-行列 rank 10/10。
4. **y-体系構造 T1-T6** (q ≤ 19): 同次系 (変数 y_0..y_q, m) の
   有理核 = t 部分空間 (T4)、Gram diag = 4(q−1)・offdiag ±4・
   rank = h (T5)、z-rank = h (T6)、valid y = 3^h は全て
   S 対称 (T3)。

## 根拠

- 完全列挙 (計算): MITM は big-int パッキング (点側列和 ≤ q+1 で
  carry-free)、検証は全線軌道×全点軌道。基準値 (q ≤ 17) は
  1400z キットの census_pairing.json と一致済み。
- 相互検証: 2 つの独立アルゴリズム (軌道レベル vs クラスレベル)
  の全 m 一致。

## 限界・今後

- q = 19 は有限計算。奇数 q ≥ 23 は MITM メモリ制限で
  Python 不可 (C 実装か代数的補題が必要)。
- (Span)・予想 C' (K3067) は q ≤ 19 の証拠のみで、全称証明は
  open。点側 census 完全性の全奇数 q 昇格はそれらに依存
  (K3067 Cor 17.1)。
- (par(s), t) → (F, FA) の閉形式 (K3053 残課題) には
  q = 19 表を追加したがパターンは発見できず。
