---
id: K1558
title: "N_T1 の独立閉形式（E0: subset-partition 恒等式）と k=6 計数系の全称完結（定理F1/F2・quasipolynomiality 定理Q・非分裂の全称性 定理P1: 0 < G_split(6,q) < N6PGL が全奇素数冪 q≥9）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k6-subsets, quasipolynomial, finite-geometry]
aliases: [w85, k6-nt1-closure, e0-subset-partition, k6-no-full-split-class]
relations:
  - type: extends
    target: K1557
    note: "K1557 が限界として残した2件を解決: (1) N_T1 の独立閉形式（残差定義を経由しない E0 による導出）、(2) 型和 = Burnside 差・G_split 明示 = N6PSL−N6PGL の最終恒等式を機械照合から全称定理へ昇格（定理F1/F2）。K1557 の 13 型目録・分裂則・E 恒等式・吸収定数表をそのまま使用。"
  - type: extends
    target: K1553
    note: "nExact_c（S3-regular 類別軌道数の全称閉形式）を E0 の右辺と G_split 明示式に代入。"
  - type: related
    target: K1556
    note: "k=5 との構造的対比の確定: k=5 は q≡1(8) で全分裂（定理W(a)・本項で独立実装により全素数冪 q≤10⁶ の 78,734 体 + 既刊 census 15 体を再検証）だが、k=6 は全分裂・全不分裂の剰余類が存在しない（定理P1）。"
  - type: related
    target: K1555
    note: "k=7 との構造的対比: k=7 は q≡1(4) で全分裂（N₇^PSL = 2N₇）だが k=6 にはそのような類がない（定理P1）。偶数 k では V4/D12/S4 型の分裂条件が q mod 4/8/12 で割れるため。k=7 側の全分裂則は本項 k7 モード（独立類和実装・全素数冪 78,734 体）で再検証済み。あわせて w82 census の q=127 PGL 値の転写誤り（46165→正しくは 46479）を三方照合（levelA JSON・類和・全要素列挙 bf_k7.js）で発見・訂正。"
  - type: related
    target: K1554
    note: "E0 の k=7 適用（本項第3成果）: K1554 の型別閉形式（proved）から N_T1(7) = C(q+1,7)/|PGL| − Σ N_c/|K_c| の独立閉形式を導出し、k7types モードで K1554 の型和・K1555 の型別分裂条件を全素数冪 78,734 体で独立検証。"
  - type: related
    target: K1559
    note: "同日並走セッション（w86）による同じ定理の独立導出（twisted Burnside・lemma TB）。両レーンが互いを知らないまま同じ K1558 番号を取得したため番号重複が発生（本項は d7f174ba が先に push、w86 は d3ddc8a0）。N_T1 閉形式が E0（subset-partition）と twisted Burnside の2経路で独立に導出されたことは相互補強。番号整理は w87 で実施済み: AGENTS.md 規約（main に先に存在する番号は変更しない）により本項が K1558 を保持し、w86 側は K1559 に再採番された（旧 K1558-t1-closed-form.md は削除）。"
  - type: related
    target: K1543
    note: "定理1（Stab ⊆ PSL ⟺ 2 分裂）が定理F2 の軌道細分の根拠。"
  - type: related
    target: K1542
    note: "N6PSL − N6PGL = 分裂軌道数の解釈と q=25/49 の既刊値との照合。"
artifacts:
  - path: research/experiments/w85-k6-nt1-closure-20261203/proof.md
    role: proof
    note: "§1 E0 と N_T1 独立閉形式（全称）・§2 定理F1/F2（最終恒等式の全称証明）・§3 補題Q1/Q2 と定理Q（quasipolynomiality・k=6 で周期 60/120 を機械確定）・§4 定理P1（38 クラスの臨界点解析による全称証明・k=5/k=7 との対比）・§5 k=5 再検証・§5bis k=7 再検証と w82 誤植訂正・§5ter E0-k7（N_T1(7) 独立閉形式・型別検証）・§6 検証系統・§7 根拠と限界。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/README.md
    role: summary
    note: "実行記録（levelA/census/fits/positivity/k5/k7）・数値表（q=49 の型別内訳・代表値）・実装・限界開示。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/w85.js
    role: verifier
    note: "8 モード。BigInt 有理数 Frac による全閉形式再実装 + E0 + G_split 明示式、類和 Burnside（独立実装・BFS 不使用・k=5/k=6 両対応）、厳密有理数 3 次フィット、certifyPositive（整数平方根による √ の有理括弧と p(q2) ≥ p(R) − p′(R)w 認証下界による臨界点解析）。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_levelA.txt
    role: data
    note: "全素数冪 q ≤ 100000（9700 体）PASS。N_T1(E0)=残差・型和=N6PGL・G_split 明示=Burnside 差。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_census.txt
    role: data
    note: "全数 census 20 体（w84 19 体 + w74/w75 q=49）174 検査 PASS。q=49 は軌道レベル集計 + 分裂計 139 による型値固定と一致。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_fits.txt
    role: data
    note: "78,785 体・類別 3 次フィット 314,268+200 評価 0 不一致。N6PGL/N_T1 周期 60・G_split/N6PSL 周期ちょうど 120。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_positivity.txt
    role: data
    note: "定理P1 の認証記録。38 クラス（mod 120 既約 32 + char3 f mod 4 は 4 + char5 f mod 2 は 2）全て G_split は cubic-monotone・h=N6PGL−G_split は quadratic-monotone。類点再照合 157,186 件 0 不一致。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_k5.txt
    role: data
    note: "K1556 再検証 78,734 体 + 既刊 15 体 0 不一致。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_k7.txt
    role: data
    note: "K1555 再検証 78,734 体 PASS（全分裂 39,373・部分分裂 39,342・census 27 体一致・127 は訂正値 46479）。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/bf_k7.js
    role: verifier
    note: "PGL(2,q) 正規化行列代表の全列挙による独立ブルートフォース（PSL 判定は det 平方・類式不使用）。q=13: 5→10・q=43: 519→974 で正当化、q=127: 46479→92327 で w82 誤植確定。"
  - path: research/experiments/w85-k6-nt1-closure-20261203/outputs/w85_k7types.txt
    role: data
    note: "E0(k=7) N_T1(7) 独立閉形式の全素数冪検証 78,734 体 PASS（零は q∈{2,3,4,5,7,8,9,11,13} の 9 体）+ K1554 型別式・K1555 分裂条件の独立照合 + census 14 体全型一致。"
  - path: research/log/2026-12-03-w85-k6-nt1-closure.md
    role: log
scope: "全素数冪 q。PGL(2,q) の 6 点部分集合軌道系の全称完結: N_T1 の独立閉形式、最終恒等式の全称証明、quasipolynomiality、非分裂の全称性。走査は levelA q≤10⁵・fits q≤10⁶・census q≤49 全数"
evidence: "全称証明（E0・定理F1/F2・補題Q1/Q2・定理Q・定理P1 は K1557/K1553/K1549/K1552/K1550/K1543/K1541/K1542 すべて proved の上に構成）+ 8 モード機械検証（levelA 9700 体・census 20 体全数・fits 78,785 体 314,468 評価・positivity 38 クラス臨界点解析 157,186 再照合・k5 78,734 体・k7 78,734 体・k7types 78,734 体 + bf_k7.js 全要素列挙）"
---

# N_T1 の独立閉形式（E0）と k=6 計数系の全称完結

## 命題

q を素数冪、Γ = PGL(2,q)、Γ⁺ = PSL(2,q)。K1557 の 13 型目録・
分裂則・全型閉形式（c≠T1）・K1553 の nExact_c を土台に:

1. **E0（subset-partition 恒等式、全称）**:
   C(q+1,6) = |Γ|·(N_T1 + Σ_{c≠T1} N_c/|K_c|)。6 部分集合の軌道分割と
   軌道安定化群定理から即時。よって **N_T1 = (q−2)(q−3)(q−4)/720 −
   Σ_{c≠T1} N_c/|K_c|**（|K| = T1:1, C2:2, C5:5, S3:6, V4:4, D12:12,
   S4:24, S5:120）が残差を経由しない独立の全称閉形式になる。
   K1557 の残課題「N_T1 の独立閉形式」を解決。
2. **定理F1（型和恒等式、全称）**: N_T1(E0) + Σ_{c≠T1} N_c = N6PGL。
   E0 と二重計数 Σ_{g≠1}fix(g) = Σ_O |Γ|(|K_O|−1)/|K_O|
   （Burnside 証明の標準補題）から従う。
3. **定理F2（G_split 恒等式、全称）**: G_split 明示式
   （N_T1 + N_C5 + [q≡1(4)](N_C2s+N_V4A) + [q≡3(4)]N_C2n
   + Σ_{split類}nExact_c + [12|q−1][char∉{2,3,5}] + [8|q−1][char∉{2,5}]
   + [char5][f偶]）= N6PSL − N6PGL。K1557 で機械照合のみだった
   最終恒等式が全称定理になった。
4. **定理Q（quasipolynomiality、一般 k ≥ 5・char p > k）**:
   位数 > k の元は k 部分集合を固定しないので、N_k^PGL は
   q mod lcm(2..k) ごとの次数 k−3・首項 1/k! の多項式
   （PSL 側は周期 2 倍）。k=6 で機械確定: **N6PGL・N_T1 の周期は
   60 を割る、G_split・N6PSL の周期はちょうど 120**
   （32 既約剰余類の明示 3 次式の厳密比較。有限回の比較なので
   走査範囲に依存しない定理）。char 3 は f mod 4、char 5 は
   f mod 2 で全条件が決まる。
5. **定理P1（全称）**: すべての奇素数冪 q ≥ 9 で
   **0 < G_split(6,q) < N6PGL(6,q)**。38 クラスの類別 3 次式を
   臨界点解析（判別式 b²−3ac ≤ 0 → 単調増加、p(Q0) 厳密評価、
   一般には √ の有理括弧 + 認証下界）で全て認証。
   **k=6 には全分裂も全不分裂の剰余類も存在しない**
   （k=5 は q≡1(8) で全分裂〔K1556 定理W(a)〕、k=7 は q≡1(4) で
   全分裂〔K1555〕との構造的対比。偶数 k では V4/D12/S4 の
   分裂条件が割れるため）。

## 数値

- N_T1 例: q≡1 (120): 1/720 q³ − 1/30 q² + 67/240 q − 449/360、
  q≡119 (120): 定数項のみ相違（−247/360）。N_T1(121) = 2005。
- q=49（w74 全数 census と型別まで一致）: NPGL=185, NPSL=324,
  split=139、T1=96, C2s=35, C2n=36, V4A=4, V4B=6, D12sp=1, S4=1,
  S3(2,2)=2, S3(2,0)=4。
- levelA 範囲内最大 N_T1: 1,388,180,677,215。

## 現在の根拠と限界

- proof.md に E0・F1/F2・Q1/Q2/Q・P1 の証明と検証設計を記載。
  すべて K1557/K1553/K1549/K1552/K1550/K1543/K1541/K1542（proved）
  の上の全称証明で、走査範囲に依存しない。
- 検証 7 モード: levelA 9700 体（271ms・恒等式群）、census 20 体
  全数（w84 19 体 + q=49・T1 を E0 経由で含む全型一致 174 検査）、
  fits 78,785 体（類別 3 次フィット 314,268+200 評価 0 不一致・
  周期 60/120 確定）、positivity（38 クラス臨界点解析・157,186
  再照合）、k5（K1556 独立再検証 78,734 体 + 既刊 15 体）、
  k7（K1555 独立再検証 78,734 体 + census 27 体・w82 誤植発見）、k7types（E0-k7・N_T1(7) 独立閉形式 78,734 体）、
  bf_k7.js（PGL(2,q) 全要素直接列挙・q=13/43/127）。
- 限界: census 全数は q ≤ 49、fits 走査は q ≤ 10⁶（類別 3 次式の
  妥当性は定理Q が全称保証し、走査は独立検証）。char 2 は
  G_split ≡ 0 で定理P1 の定義域外。q=5,7 は q < 9 で G_split = 0。
  k=7 との対比は K1555 の全称証明を k7 モードで独立再検証済み
  （k=7 の型別閉形式 N_T1(7) 等は K1555 依存のまま）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。
