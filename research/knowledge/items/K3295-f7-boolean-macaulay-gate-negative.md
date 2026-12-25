---
id: K3295
title: "Q9.1 の F7 Boolean Macaulay 証明書経路は低次数ゲート負: q=7,m=3 では次数≤2 の 15,576×400 行列が F7 上 rank400 で 1 は列空間外（次数3は未実施）。較正の既知空 W(3,3),m=3 over F5 は次数≤4 でも証明書なし（D3≥5、d4 は明示双対ベクトルで厳密確認）。Singer Reynolds 不変単項式数は累積 1,17,3225,433097（DeepSeek の436321は+3224誤り）。Q9.1 は未決のまま"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- F7 Boolean Macaulay degree-2 test for Q9.1 is negative
- no degree <=4 Macaulay certificate for W(3,3) m=3 over F5
- minimal affine certificate degree D3 is at least 5
- Singer-invariant monomial counts corrected to 433097 at degree at most 3
- DeepSeek 436321 invariant count refuted
- F7 Boolean Nullstellensatz gate test for W(3,7) 3-ovoid
relations:
- type: related
  target: K1752
  note: "K1752 は整数可解性・mod-p 線形/SNF の盲目性を示したが、本項は x_p^2-x_p=0 を陽に課す非線形 Boolean 多項式理想の次数付き membership を実際に計算する。次数≤2/4という低次数では Q9.1 と既知空 q=3 を排除できなかった"
- type: related
  target: K1658
  note: "modulus barrier は線形緩和・モーメントの盲目性。F7で line sum 0..8 の合同3が厳密3を強制し、Boolean root t^2-t が0,1のみになるため、この理想 membership は厳密な非存在証明書形式ではある。ただし低次数証明書は見つからず、Q9.1のopen statusを変えない"
- type: related
  target: K3290
  note: "同じroundの別研究。こちらは Q9.1 用の代数証明書ルートに対する負のゲート結果で、固定Y0の射影軌道とは独立"
artifacts:
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/report.md
  role: source
  note: "正確な理想設定、affine elimination の次数保存、q=7次数≤2、q=3次数≤4の双対証明、正の対照、Singer Reynolds数、DeepSeek数訂正、停止判断"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/macaulay.py
  role: solver
  note: "F7/F5 上の Möbius 単項式次数≤d、生成元倍のMacaulay行列構築、incremental/batch消去、双対ベクトル抽出"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/step2_membership.py
  role: solver
  note: "q7/m3 d2 と q3/m3 d2,d3,d4 等の membership 実行ランナー。d4 は5,440列・3,876行、rank3740、双対y"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/step4_singer_counts.py
  role: verifier
  note: "位数25 g_std の Sp性・桁・実 frame_data 上の16点/16直線軌道、次数≤3単項式固定数、Burnside不変量を独立計算"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/summarize.py
  role: verifier
  note: "q3/m3 d4 の双対ベクトルを再構築行列で A^T y=0（5440列）かつ y·e_const=1 と再検査し、results.jsonのd4_dual_independent_checkを生成"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/output/membership_q7_m3_p7_d2.json
  role: certificate
  note: "q7,m3,p7,d≤2: 15,576×400、rank400、target_in_span=false、rankN225、r175。9.1s消去"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/output/membership_q3_m3_p5_d4.json
  role: certificate
  note: "q3,m3,p5,d≤4: rank3740/5440、target_in_span=false、左零空間136、双対ベクトルを独立再確認"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/output/log_q3_m3_d4_dual.txt
  role: log
  note: "d4 双対ベクトル検証ログ"
- path: research/experiments/w37-f7-boolean-macaulay-gate-20261226/results.json
  role: data
  note: "全 membership 実行、Singer counts、positive controls、d4 dual independent check の集約（約34KB）"
scope: "W(3,7) point-side m=3 の F7 Boolean 理想 I=<Σ_{p∈L}x_p−3 (400), x_p^2−x_p (400)> に対して、affine消去後の Macaulay 行列の次数≤2 membership を厳密計算。q=7次数3以上は未実行で否定しない。較正 W(3,3),m=3 over F5 は次数≤4まで厳密計算し D3≥5（5以上は未実行）。Singer Reynolds 不変単項式数も計算。Q9.1の存在・非存在は決めない。"
evidence: |
  **(1) 厳密な理想設定と affine 消去**
  W(3,7): incidence N は400×400、行和・列和8。`Nx=3·1` を Boolean x∈{0,1}^400 で解く。
  0/1 の行和は整数0..8なので F7 上 `Σx_p≡3` は厳密に3（3+7=10>8）。
  `t^2−t` の根は任意の標数7拡張で0,1のみ。よって
  `I=<Σ_{p∈L}x_p−3, x_p^2−x_p>` に対し `1∈I ⟺ Q9.1 が偽`。
  `rank_F7 N=225`、nullity175。`x=3·1+Kz`（N·3·1=24·1=3·1）と置くと
  400個の二次式 `q_p(z)=(u_p+3)(u_p+2)`, u=Kz になる。
  affine消去は次数保存（ker(F7[x]→F7[z])=I_lin）なので x次数とz次数の最小証明書次数は一致。
  正の対照: q7,m2 (100点), q7,m4 (200点), q5,m3 (78点,2種), q3,m2 (20点) を
  0/1・行荷重から再検証し、affine zで全400（または全直線）の二次式が0になることを確認。

  **(2) q=7,m=3,p=7: 次数≤2 は厳密に不可能**
  次数≤2単項式は C(175+2,2)=15,576。生成元は定数倍のみで400列。
  F7 上の消去で **rank=400=full column rank**、kernel0。定数単項式ベクトル e_const は
  列空間に含まれず、augmented rank=401。`1∉span(q_p)`。9.1秒。
  正の対照 q7,m2,m4 も同じ rank400/not-in-span（SATなので予想通り）。
  q5,m1 over F7（奇数qにovoidなし、既知UNSAT）も次数≤2で rank156 full・negative であり、
  次数2が既知空の隣接例にも盲目であることを確認。
  注意: q7,m1 over F7 は行和8≡1となり all-ones の自明解があるため空の対照にならない。
  **次数3は今回計算していない。次数≤3で不可能とは主張しない。**

  **(3) 較正 W(3,3),m=3 over F5: D3≥5**
  直線長4、行和整数0..4なので mod5 の3は厳密3。rank N=25、nullity15（affine変数15個）。
  ```
    d  単項式数  生成元倍の列数  rank   1∈span?  時間
    2      136          40        40    no     0.005s
    3      816         640       625    no     1.2s
    4    3,876       5,440     3,740    no     237-279s
  ```
  d3 rank625は2実装で一致。d4は列空間次元3740、左零空間136。
  明示的双対ベクトル y∈F5^3876 が全5,440列で `A^T y=0`、`y·e_const=1` を満たし、
  summarize.py が再構築行列で独立再確認。よって次数≤4で証明書なし、最小次数 D3≥5。
  d5は未実行。15変数の小さな空例が次数5以上を要するため、175変数q=7で次数3証明書を
  期待する根拠がない。Reynolds不変次数3システムは構築・求解せず。

  **(4) Singer Reynolds 不変単項式数（DeepSeek round2 の誤りを訂正）**
  `g_std=[[0,0,0,6],[1,0,0,5],[0,1,5,3],[0,0,1,0]]` が J0 を保ち位数25。
  frame_data 上で16点軌道・16直線軌道（各長さ25）。非自明べきの巡回長は5または25。
  400変数 x の単項式で非自明元に固定される非定数単項式は次数≤3では0。
  Burnside の正確な次数別軌道数:
  ```
    degree  全単項式     G-不変次元
      0          1            1
      1        400           16
      2     80,200        3,208
      3 10,746,800      429,872
  ```
  累積不変次元は 1,17,3,225,433,097。DeepSeek の436,321は+3,224過大で、
  差は `dim R_≤2^G−1=17+3,208`、下次数の二重計数に一致。
  Reynoldsは |G|=25 がF7可逆なので厳密。仮に次数≤3を回すと生成元側未知数は
  `16·3,225+16·17=51,872`、ambient不変行433,097。ただし未実行であり、
  dense int16でも約45GB、較正は次数3成功を支持しない。**この安価な経路は停止判断**。

  **限界** Q9.1 は未決。証明した負は q7次数≤2の不可能と q3較正のD3≥5のみ。
  q7次数3は未実施、D3の正確な値も未決定。Boolean Macaulayの一般の到達可能性を
  否定するものではなく、低次数・安価な証明書がないという有限ゲート結果。
---
+
+## 要約
+
+DeepSeek が round2 に提案した「F7 上で Boolean 二次式も含む理想の低次数証明書」を
+実際にゲート検査した。`q=7,m=3` では次数≤2の Macaulay 行列が full column rank
+なので `1` は入らず、これだけでは Q9.1 を排除できない。既知に空な最小例
+`W(3,3),m=3 over F5` でも次数≤4で証明書がなく、明示双対ベクトルにより D3≥5。
+したがって低次数の安価な Q9.1 証明書経路としては停止する。次数3の q7 計算は
+未実行であり、Q9.1 の status は open のまま。DeepSeek の Reynolds 不変数
+436,321も433,097に訂正した。
+
+詳細・双対証明書・再現は
+[実験 report](../experiments/w37-f7-boolean-macaulay-gate-20261226/report.md)。
*** End Patch
