# parabola-q3-resultant-0410z-20261213

2026-12-13 0410z 高速レーンセッション（compaction 4回・環境リセット後の再構築版）。
budget-1 境界盤の q=3 hybrid チェック（moment 拘束下の正確勘定）を
**b-終結式消去**で O(1) 代数に帰着させる新手法のキット。
適用対象: K2235/K2236 の19番目 moment-survivor k=115,965,452
（(10⁸,10⁹] 窓・唯一の生存盤・K2236 が2実装で q=3 kill 済み）の
**第3・第4系統**としての独立検証、および将来の巨大生存盤の高速 kill。

## 1. 手法（出版アルゴリズムとの差分）

出版 hybrid_q3.mjs（K2230/K2231 系統）は moment クラス内の c0 を
全走査し tri[0] の二次式を毎回解く O(k)/盤。k=1.16×10⁸ で約 3.9×10⁷
重い反復。本キットは系を c0 の一変数多項式に消去し、その整数根を
厳密に発見する（Sturm / modular-CRT の2独立アルゴリズム・交叉 assert）。

moment 候補 (S, Q)（cong_solver.py が二次合同式 2A·S² ≡ −N (mod D)
を厳密求解・K2231 と同一の数学）、su = S·k·(k−3)/2 mod 3 に対して、
正確勘定系（K2227 補題・(a,b) = (c0,c1), c2 = k−a−b）:

- E1: tri[0](a,b) = B[0] − a + [su=0]（b について厳密二次式・b³ 相殺）
- E2: tri[1](a,b) = B[2] − c2 + [su=1]（b について三次式）
- （s=2 の式は従属: budget-1 では e0+e1+e2 = 0 が恒等式）

多項式形（Z[a] 係数・300 乱数点で直接組合せ勘定と一致 assert）:

```
E1_6 = 6·E1 = p2(a)·b² + p1(a)·b + p0(a)
  p2 = 3(k − 3a − 2)
  p1 = −9a² + (12k−6)a + (−3k²+6k)
  p0 = (3k−6)a² + (−3k²+6k+6)a + (k³−3k²+2k−6B[0]−6[su=0])
E2m = −2·E2 = b³ + q2·b² + q1(a)·b + q0(a)  （monic）
  q2 = −(k+1)
  q1 = −3a² + (2k−1)a + (k+2)
  q0 = −a³ + (2k−1)a² + (−k²+k+2)a + (2B[2]−2k+2[su=1])
```

還元恒等式（b について係数ごとに証明・数値 assert）:

```
p2²·E2m − (L(a)·b + M(a)) = E1_6 · (p2(a)·b + p2(a)·q2 − p1(a))
  L = p1² − p0·p2 − q2·p1·p2 + q1·p2²
  M = p1·p0 − q2·p0·p2 + q0·p2²
```

帰結（候補生成の完全性）:

- p2(a) ≠ 0 なら (a,b) 解は E1_6 と (Lb+M) の共通根を持つので
  R_A(a) = Res_b(E1_6, Lb+M) = p0·L² − p1·L·M + p2·M² = 0。
- p2(a) = 0（a = (k−2)/3・整数 ⟺ k ≡ 2 mod 3）でも恒等式より
  L = p1², M = p1·p0 が強制され R_A(a) = 0。
- よって**すべての整数解が R_A(a) = 0 を満たす**（R_A は a の次数 11）。

系 B（独立な代数・還元恒等式に依存しない）:
R_B(a) = det(Sylvester_5(E1_6, E2m))（Laplace 展開・5×5）。
終結式の性質より共通根存在には det = 0 が無条件に必要
（p2 = 0 の退化レイアウトは縮小 Sylvester 行列式に帰着し直接確認済み）。
R_B は次数 9。機械検証恒等式（毎 run assert）: **R_A = p2² · R_B**
（R_A は spurious な p2 根の二重因子を運ぶ・比は厳密に p2²）。

整数根発見後は各 a について b を厳密に解き（二次式・退化線形/定数
ケース処理・定数ケースは三次式の Sturm にフォールバック）、
完全必要条件チェーン（容量 c_r ≤ B[r]・第一モーメント b+2c2 ≡ S
(mod 3)・第二モーメント b+c2 ≡ Q (mod 3)・直接組合せ勘定
tri[s] = ext[−s] + [s=su]）で検証する。brute モード（小 k）は
全 (c0,c1) 分布の列挙による第三チェック。

## 2. 結果

- **k = 115,965,452**（n_b = 129,958,478,442,598,773,954,675・
  S = ±10,614,118・Q%3 = 2・c0class = 0）:
  S = −10,614,118 (su=1) と S = +10,614,118 (su=2) の両方で
  R_B の [0,k] 整数根は**空**（→ 共通根が存在しない・整数解どころか
  実解候補なし）。R_A の唯一の整数根 a = 38,655,150 = (k−2)/3 は
  spurious な p2 = 0 点（退化ケース・b について解なし）。
  **KILLED at q=3**。実行時間: 数秒/盤（O(k) 走査の約 82 秒/S と対照的）。
- アンカー 9 盤（k = 4, 12, 16, 19, 28, 56, 22576, 25884, 2837612）:
  出版判定と完全一致（k=4 は 7 feasible・実在盤の正の対照・
  k=16 は c=(4,6,6)・k=19 は c=(5,7,7) が生存）。k ≤ 60 は
  全分布 brute とも完全一致。ALL ANCHORS PASS。
- System C（出版 O(k) 走査の Python bigint 完全移植）:
  同一盤で S 毎に全走査完了（約 82〜83 秒）・feasible = 0・KILLED。
  System A/B（終結式）と判定一致 → 本キットで q=3 kill は
  **3系統**（K2236 の hybrid_q3_big.mjs・q3_check.py と合わせると
  repo 全体で5実装系統）。

## 3. バグ開示（本セッションで発見・修正）

1. **Sturm 連鎖の符号規則**: s_{i+1} は剰余の**負スカラー倍**
   （`Fraction(−c)/abs(lc)`）でなければならない。正のスカラーで
   monic 化すると V(x) が非単調になり無限再帰に陥る。
2. **System C 移植バグ 2 件**:
   (a) 二項係数を C(0,·) で初期化していたが走査開始は
   c0class = (k−Q) mod 3（k=19 のクラス 2 で発覚）。
   (b) disc = 0 の重解を二重カウント（出版キットのバグ #2 の再発・
   `dict.fromkeys` で重複除去して修正）。
3. R_A と R_B の関係は当初 p2⁵ と誤推定 → 実測で **p2²** に確定
   （商が厳密に p2²・全係数比 1:1）。

## 4. エピステミクス

- kill は moment 拘束下の正確勘定による**無条件**結果
  （必要条件の不成立 = 飽和配置の不存在の証明）。
- 生存（feasible > 0）は必要条件の通過のみで**存在主張ではない**
  （counting-feasible）。
- R_A = p2²·R_B の恒等式は毎 run assert・還元恒等式は 300 乱数点
  assert・多項式形は直接組合せ勘定と 300 点一致。ただし恒等式の
  「証明」は係数ごとの手計算ベースで、形式的証明器による検証は
  今後の課題。p2 = 0 退化ケースの非存在は代数的に処理済み
  （上記）かつ System C の全走査が独立に裏付ける。
- 環境リセットにより旧セッションの b1 (10⁸,10⁹] 掃引状態と
  b2 (1001,10⁴] 掃引状態（スクリプト含む）は喪失。
  K2236（0400z 長期レーン）が (10⁸,10⁹] 窓を独立に完走・
  survivor の kill も実施したため、b1 側の喪失は影響なし。
  b2 側は K2234 の次回課題として残る。
- 11×11 空盤は UNKNOWN のまま（放物線盤の計数下界のみに影響）。
  K番号は仮番号。

## 5. 再現

```
python3 scripts/q3_resultant.py selftest        # 根発見器 2 系統の交叉
python3 scripts/q3_resultant.py anchors         # 9 盤アンカー（ALL PASS）
python3 scripts/q3_resultant.py 115965452      # 本命盤（kill・数秒）
python3 scripts/q3_resultant.py 19 brute       # brute 回帰
python3 scripts/q3_published_scan.py 115965452 # System C（約 166 秒）
```

依存: Python 3 標準ライブラリのみ（fractions・math・random）。
cong_solver.py は Miller-Rabin + Pollard-Brent + Tonelli-Shanks +
Hensel + CRT による二次合同式厳密求解（300 乱数剰余で全解一致
検証済み・k=115,965,452 の D = 2²·11·7001·43,656,053,933 因数分解
検証済み・S = ±10,614,118 再現）。

## 6. ファイル

- scripts/q3_resultant.py: 主検証器（System A/B・Sturm + Sylvester）
- scripts/cong_solver.py: 二次合同式ソルバ（moment 候補導出）
- scripts/q3_published_scan.py: System C（出版 O(k) 走査の移植）
- logs/anchors.log: 9 盤アンカー（124 行・ALL ANCHORS PASS）
- logs/q3_resultant_115965452.log: 本命盤の System A/B 結果
- logs/q3scan_115965452.log: System C 結果（feasible=0・両 S）
- logs/q3scan_state.log, q3scan_state_final.log: System C の
  チェックポイント進行記録（3×10⁶ 刻み・DONE 行で完了確認）
- MANIFEST-sha256: 上記全ファイルの SHA-256
