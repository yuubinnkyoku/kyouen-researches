---
id: K1557
title: "G_split(6,q) の型別全称分解と N_V4A/N_V4B/N_V4M/N_C2s/N_C2n/N_C2u の閉形式（13 型目録の完結・A4/A5/V4N 全称除外・V4 フレーバー補題・C2-exact⟹2+2+2・吸収恒等式 E1–E6・定理T）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k6-subsets, finite-geometry]
aliases: [w84, k6-psl-split-types, k6-type-decomposition]
relations:
  - type: extends
    target: K1556
    note: "K1556 が次候補に挙げた『k=6 型別^PSL』の実行。k=5 が q mod 8 だけのトリコトミーに簡約されたのに対し、k=6 は偶数集合ゆえ V4/D12/S4 が現れ分岐は q mod 4/8/12・char・f のパリティに細分化されるが、ペア計数恒等式 E1–E6 を解くことで型別軌道数まで閉形式化できることを確定した。"
  - type: extends
    target: K1553
    note: "nExact_c（S3-regular 類別軌道数の全称閉形式）を E1/E2 の既知項として代入し、C2/V4 閉形式の残りを確定。q=19,23 で w73 表・K1553 公式・w84 census の 3 系統一致も確認。"
  - type: related
    target: K1546
    note: "w73 センサスの型表（T1/C2/V4/C5/S3/D12/S4/S5、素数 q ≤ 41）を素数冪体・char 2・char 3 まで拡張して 13 型に完結。K1546 が未完了としていた A4/A5/混成型の全称除外を本項で解決（補題L2: 1 点を固定する対合は高々 1 つ）。"
  - type: related
    target: K1542
    note: "N₆^PSL の Burnside divisor-sum との差 G_split(6,q) の型別分解。q=25 の既刊値 28/45/17 と一致。型和 = Burnside 差の最終恒等式は 9700 体機械照合（全称証明でない旨を本項で明記）。"
  - type: related
    target: K1543
    note: "定理1（PGL 軌道は Stab ⊆ PSL のとき 2 分裂）が分裂則と定理T の根拠。"
  - type: related
    target: K1549
    note: "吸収目録（位数 5/6 元類の吸収先・subfield 小軌道除外）。E5/E6sp/E6ns と型目録で使用。"
  - type: related
    target: K1552
    note: "吸収目録（S5 (char≠5) 除外・補題4）。型目録の S5 = [char5] と E6 の S5 補正 [char5][6|q∓1]（char 5 では PGL(2,5) の位数 6 元は f 偶で split・f 奇で nonsplit）で使用。"
  - type: related
    target: K1559
    note: "後続の w86/K1559 が本項の残課題を解決: N_T1 の独立閉形式（twisted Burnside、N_T1 = G_split − Σ_{X≠T1,split}N_X）により、定理T の最終恒等式（型和 = Burnside 差）が全称定理に格上げされ、N_T1 ≥ 0 も全称化。本項の 9700 体機械照合は実装検証の位置づけになった。"
  - type: related
    target: K1558
    note: "同日並走レーン w85（E0: subset-partition 恒等式）による N_T1 の独立閉形式の独立導出と定理F1/F2 による最終恒等式の全称化。w86/K1559（twisted Burnside）と2経路で相互補強。"
artifacts:
  - path: research/experiments/w84-k6-psl-split-types-20261203/proof.md
    role: proof
    note: "§0 型目録 13 種 + A4/A5/V4N 全称除外（軌道分割全ケース + 補題L2）・§1 V4 フレーバー補題（projective 交換 λ=±1、(t1t2)² = λ⁻¹λ1λ2I）・§2 C2-exact⟹2+2+2（x↦ab/x 論法）・§3 E1/E2/E3A/B/M/E1c2/E5/E6sp/ns・§4 吸収定数表（全称証明と構造導出+機械検証を区別）・§5 閉形式・§6 定理T（型和 = Burnside 差は 9700 体機械照合で全称証明でない旨を明記・N_T1 残差）・§7 q=23 の 3 系統一致・§8 検証系統。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/README.md
    role: summary
    note: "実行記録（levelA/census/witness）・数値表（q ≤ 47 全 19 体の NPGL→NPSL 型別）・実装（GF(p^n) 修正点）・限界開示。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/w84.js
    role: verifier
    note: "levelA / census / witness / types の 4 モード。BigInt 有理数 Frac による閉形式計算 + 全 assert、GF(p^n)（n≥4 二次因子・n≥6 三次因子の既約性チェック・零因子検査・SQ 平方元表 ALOG[(2k) mod (q−1)]）、census は C(q+1,6) 全数 BFS・per-orbit stab 全採集・未知型 loud fail、witness は構成型生成・propEq/normKey による projective 等価。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/outputs/w84_levelA.txt
    role: data
    note: "全素数冪 q ≤ 100000（9700 体）PASS ログ。整数性・非負性・G_split 型和 = Burnside 差・E5/E6sp/E6ns・補対称性 N_6 = N_{q−5}。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/outputs/w84_census.json
    role: data
    note: "19 体（q = 5..47）の全軌道・型別・分裂・E 恒等式記録。q=47 で C(48,6) = 12,271,512 集合まで全数。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/outputs/w84_witness.json
    role: data
    note: "19 体（53 ≤ q ≤ 127）517 検査。構成型生成・s/n/v4 ヒストグラム・自由 S3 個数（D12=1/S4=4/S5=10）・split 対合の V4 partner 分布（(q−1)/2+(q−1)/2、すべて x↦c/x 型）・V4N 全軌道サイズ 4。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/d12ns.js
    role: verifier
    note: "第2成果（D12ns 鏡映定数の初等全称証明）の独立マイクロ検証器。F_{q²} = F_q(√d) の明示モデル（w84.js とは独立のコード経路）で N(ζ) 平方類・λ(ρ_k) = N(ζ)^k（N(c₀)=1）・split 判定両方向・s/n/v4 定数・鏡映類 {[ζ^j c₀]}・12 元の非比例性・r の反転を検査。6|q+1 の全素数冪 q ≤ 20000 の 1141 体（12|q+1 は 568 体・char 5 を含む）全検査 PASS。"
  - path: research/experiments/w84-k6-psl-split-types-20261203/outputs/d12ns_check.txt
    role: data
    note: "1141 体 PASS サマリ"
  - path: research/experiments/w84-k6-psl-split-types-20261203/outputs/d12ns_check.json
    role: data
    note: "1141 体の q 別 s/n/v4M/v4B 記録"
  - path: research/log/2026-12-03-w84-k6-psl-split-types.md
    role: log
scope: "全素数冪 q。PGL(2,q) の P¹(F_q) 6 点部分集合軌道の PSL(2,q) 分裂の安定化群型別分解と型別軌道数の閉形式。levelA は q ≤ 100000 の全素数冪 9700 体、census は q ≤ 47 の 19 体全数、witness は 53 ≤ q ≤ 127 の 19 体"
evidence: "全称証明（型目録 13 種・A4/A5/V4N 除外・V4 フレーバー補題・C2-exact⟹2+2+2・E 恒等式の導出・分裂則・吸収定数の全エントリ: D12sp/S4/S5 は §4、D12ns 鏡映定数 s = 3+3[12|q+1] と v4M/v4B 分割は §4b で初等全称証明）+ levelA 9700 体 BigInt 機械照合（型和 = Burnside 差の最終恒等式は出版時点では機械照合であり全称証明でなかった・N_T1 は残差で独立閉形式未解決だったが、いずれも後続 K1558/K1559 で全称解決済み）+ census 19 体全数（C(q+1,6) 全 subset・PGL/PSL 両 BFS・逐軌道 stab・未知型 loud fail 不発火）+ witness 19 体 517 検査 + d12ns 独立マイクロ検証 1141 体（6|q+1 の全素数冪 q ≤ 20000・F_{q²} 明示モデル）"
---

# G_split(6,q) の型別分解と型別軌道数の閉形式（定理T）

## 命題

q を素数冪、Γ = PGL(2,q)、Γ⁺ = PSL(2,q)、G = P¹(F_q)（|G| = q+1）。
6 点部分集合の Γ 軌道の Γ⁺ 分裂（K1543 定理1: 分裂 ⟺ Stab(S) ⊆ Γ⁺）を
安定化群の型ごとに分解する。

1. **型目録（全称、完結）**: 6 集合の exact 安定化群は 13 型のみ:
   T1 / C2s / C2n（split/nonsplit 対合、q 奇）/ C2u（unipotent、char 2）/
   C5 / S3(c3,c2)（regular、類 c は K1553）/ V4A / V4B / V4M（4+2）/
   D12sp / D12ns / S4（八面体）/ S5（char 5）。
   本項で **A4・A5 を全称除外**（軌道分割全ケースの安定化群位数解析 +
   補題L2「1 点を固定する対合は高々 1 つ」）、**V4N を全称除外**
   （3 対合すべて nonsplit は不動点を持たず全軌道サイズ 4 で 6 集合を
   安定化しない）。既刊の C4/D4（→S4、K1546 定理3）・C3（→S3、K1551）・
   C6（K1550）・S5 char≠5（K1552 補題4）・subfield（K1549 系）と合わせて
   目録が閉じる。
2. **V4 フレーバー補題（全称）**: projectively 交換な対合
   t1t2 = λt2t1（λ = ±1）に対し (t1t2)² = λ⁻¹λ1λ2I。
   V4A（3 split）/V4B（1+2）/V4M（2+1）は q≡1 (4)、V4M/V4N は
   q≡3 (4) にロックされる（−1 の平方性）。軌道構造から各 V4 の
   不変 6 集合数は V4A: 3(q−5)/4+1、V4B: (q−1)/4、V4M: (q−3)/2、
   V4N: 0。
3. **C2-exact ⟹ part 2+2+2（全称）**: 固定点対 {P,Q} を含む
   τ 不変 6 集合は x↦ab/x 型の第 2 対合を常に含み V4 に拡大する。
   ゆえに C2-exact は 3 ペア型に限る。
4. **閉形式（E 恒等式を解いて全称導出）**: ペア計数恒等式
   E1（split 対合×6 集合）・E2（nonsplit）・E3A/B/M（V4 フレーバー別）・
   E1c2（char 2）・E5（位数 5 元類の吸収: 4[5|q−1][char≠5]+[char5] =
   4N_C5+N_S5）・E6sp/ns（位数 6 元類: [6|q∓1][char∉{2,3}] =
   N_D12sp/ns+[char5][6|q∓1]）を線形系として解き、
   **N_V4A/N_V4B/N_V4M/N_C2s/N_C2n/N_C2u の閉形式**を得る
   （nExact_c は K1553 を代入）。N_D12sp/ns・N_S4・N_S5・N_C5 は
   吸収恒等式から各 q 高々 1。N_T1 は残差（出版時点では独立閉形式は未解決、
   非負性は 9700 体で検証。後続 K1558/K1559 で独立閉形式化・全称化済み）。
5. **分裂則（全称）**: T1・C5 は常に分裂。C2s ⟺ q≡1 (4)・
   C2n ⟺ q≡3 (4)・V4A ⟺ q≡1 (4)・V4B/V4M/D12ns は不分裂・
   D12sp ⟺ 12|q−1・S4 ⟺ 8|q−1・S5 ⟺ f 偶（K1550 定理X）・
   S3 類は (c3,c2) と q mod 4（char 3 類 (1,2) ⟺ q≡1 (4)）・
   char 2 では PGL = PSL で分裂なし。
6. **定理T**: 分裂則で重み付けした型和が G_split(6,q) に一致。
   **型和 = Burnside 差（N^PSL − N^PGL）という最終恒等式は
   全素数冪 q ≤ 100000（9700 体）の BigInt 機械照合であり、
   全称証明ではない**（N_T1 残差のため）。有限全数 census 19 体・
   構成 witness 19 体が独立に支える。
   **追記（K1558/K1559）**: 後続の w85（K1558・E0: subset-partition 恒等式）と
   w86（K1559・twisted Burnside）が互いに独立に N_T1 の独立閉形式を導出し、
   この最終恒等式を全称定理に格上げした。

## 数値（census 19 体、q ≤ 47）

NPGL → NPSL（分裂）: 5: 1→1 (0), 7: 1→1 (0), 8: 1→1 (0),
9: 2→3 (1), 11: 4→6 (2), 13: 5→7 (2), 16: 8→8 (0),
17: 10→15 (5), 19: 13→19 (6), 23: 22→34 (12), 25: 28→45 (17),
27: 34→54 (20), 29: 42→68 (26), 31: 51→83 (32), 32: 53→53 (0),
37: 83→140 (57), 41: 112→192 (80), 43: 127→217 (90),
47: 164→284 (120)。q=25 は K1542 既刊値と一致。
q=23 の S3 類別は w73 表・K1553 公式・w84 census の 3 系統で
(0,2)×1, (0,0)×2 と完全一致（w73 表のラベル逆転の疑いは誤報と確定）。

## 現在の根拠と限界

- proof.md に型目録・除外・フレーバー補題・C2-exact・E 恒等式・
  吸収定数表（全称証明と機械検証を明示的に区別）・閉形式・定理T
  を記載。**吸収定数は全エントリが全称証明**（D12ns 鏡映定数は
  §4b: F_{q²} = F_q(√d) モデルで N(ζ) の平方類が 12|q+1 と同値・
  安定化群の鏡映は c₀ = x^{1−q}（N(c₀) = 1）型と特徴づけられ
  λ(ρ_k) = N(ζ)^k から s/v4 定数が閉じる）。
- 検証 4 系統: levelA 9700 体（757ms・整数性・非負性・型和 = Burnside
  差・E5/E6sp/E6ns・補対称性 N_6 = N_{q−5}）、census 19 体全数
  （C(q+1,6) 全 BFS・per-orbit stab 全採集・未知型 loud fail が
  一度も発火せず・PSL-BFS 直接分裂照合・q=47 で 164 軌道）、
  witness 19 体 517 検査（構成型生成・s/n/v4・自由 S3 = D12:1/S4:4/
  S5:10・split 対合の partner は x↦c/x 型 (q−1)/2+(q−1)/2）、
  d12ns 独立マイクロ検証 1141 体（6|q+1 の全素数冪 q ≤ 20000・
  12|q+1 は 568 体・char 5 を含む・F_{q²} 明示モデルで
  N(ζ)/λ(ρ_k)/split 両方向/s/n/v4/鏡映類/12 元を全検査 PASS）。
- 限界: 型和 = Burnside 差は機械照合で全称証明でない
  （N_T1 残差）。N_T1 の独立閉形式は未解決。census は q ≤ 47、
  witness は 53 ≤ q ≤ 127、d12ns は q ≤ 20000。
  （型和 = Burnside 差の全称化と N_T1 の独立閉形式は後続 K1558/K1559 で解決済み。）
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。
