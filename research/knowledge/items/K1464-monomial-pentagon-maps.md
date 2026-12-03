---
id: K1464
title: "単項式超楕円 M_d の pentagon 写像 (char 2): 定理PM (4カテゴリ閉形式・全称 d)、補題DV (Δ-可除)、ミラー輸送 (Wp↔Wi)、定理CT (d=2^{h−1} の conic 軌跡 X²+YZ=nucleus INF) [PROVEN・全称+EXHAUSTIVE]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称 (全 d・形式指数 D による全称証明)] 定理PM: M_d={P(t)=(t^d,t,1)}∪{INF=(1,0,0),N=(0,1,0)} の 4 カテゴリ 5-subset の pentagon 点 (5 つの部分四角形の対角線 δ(Q_i) の共有点・5-arc なら K1454 定理P により C(S) の nucleus): par4+N → Wp=δ4(a,b,c,u)×δ3N(a,b,c)、par4+INF → Wi=δ4(a,b,c,u)×δ3I(a,b,c)、par3+INF+N → Wn=δ2(a,b)×δ3N(a,b,c)、par5 → U=δ4(a,b,c,u)×δ4(a,b,c,v) (δ4/δ3N/δ3I/δ2 は K1453 定理A′ の閉形式・× は cross product)。共点性は dot-product 恒等式 (例: Wp·δ3N(a,b,u)=Wp·δ3N(a,c,u)=Wp·δ3N(b,c,u)=0) として GF(2) 形式指数 (c1,c0)=c1·D+c0 で機械証明 → あらゆる d に特殊化して厳密。Wp/Wi 各座標 132 単項、Wn 12 単項 (明示展開は PROOF.md)、U 588 単項。"
- "[PROVEN・全称] 補題DV: Wp/Wi の全座標は各 d で Δ₄(a,b,c,u) で割り切れ、Wn は Δ₃(a,b,c)、U は Δ₅(a,b,c,u,v) で割り切れる (形式 substitution x_i:=x_j が零・核イデアル (x_i+x_j)・互いに素な一次形式の積)。pentagon 写像はパラメータ衝突で (0,0,0) に退化する唯一の多項式延長。商多項式の明示計算は未実施 (主張に影響なし)。"
- "[PROVEN・全称] D=2 帰着: Wp ∝ (σ₃,σ₂,σ₁)、Wi ∝ N、Wn ∝ (σ₂′,σ₁′,1)、U ∝ N — K1454 系H の正確な monomial 一般化。"
- "[PROVEN・全称 (共変性議論+機械確認)] ミラー輸送: τ(x,y,z)=(y,x,z) は collineation で τP_d(t)=P_{d'}(t^d) (d'=2^h/d)・τ(N)=INF ゆえ pentagon 共変性により τ(Wp^(d)(t1..t4)) = Wi^(d')(t1^d..t4^d)。K1453 定理B の点集合ミラーの pentagon 写像レベルへの昇格 (q≤128 全 有効 2べき d で確認)。"
- "[PROVEN・全称] 定理CT: d=2^{h−1} (i≡−1 mod h) のとき {P(t)}∪{N} は conic X²+YZ=0 上にあり (X²=t^{2^h}=t=Y)、nucleus は INF=(1,0,0)、全接線 (0,1,t) は INF を通る。よってこの集合内の hexagon {P(t1..t5),N} は conic 内接で、6 pentagon 点はすべて INF に一致 (K1455 定理D6c)。M_2 の {P(t)}∪{INF}⊂XZ+Y²=nucleus N の正確なミラー。K1458 N5b 標本の 'pentagon_coincident' 退化行の説明 (該当行は 6-arc/det6 主張から除外済み)。"
relations:
- type: extends
  target: K1454
  note: 系H (正則 hyperoval 5-subset の pentagon 閉形式) の monomial 一般化。K1454 scope の残務「LS/monomial hyperoval の pentagon」を閉鎖。D=2 帰着が 系H と正確に一致することを記号・数値の両面で検証。
- type: extends
  target: K1453
  note: 定理A′ の 4-subset δ 閉形式を pentagon (5-subset) 層へ合成。定理B ミラーの pentagon 写像版 (Wp↔Wi 輸送)。d=2^{h−1} の conic 軌跡は K1453 定理B の i≡−1 ミラー行の構造的説明を与える。
- type: extended_by
  target: K1468
  note: 定理CT の残り hexagon 型 ({6有限}・{5有限+N}・{5有限+INF}・{4有限+INF+N}) を K1468 が完全分類 (崩壊 ⟺ INF∉S・崩壊数 C(q+1,6)・INF は常に 6 pentagon 点のうち 1 点)。d=2 ミラー・q=4 境界・補題BS (conic 大切片は d∈{2,2^{h−1}} のみ) も同項で確定。
- type: related
  target: K1458
  note: 'K1458 残務 (a) (monomial hexagon の 6×6 Veronese 行列式 det6 の閉形式) への入力供給: hexagon {P(t1..t5),N} の 6 pentagon 点は定理PM により {5 個の Wp, U} と閉形式で書ける。det6≠0 (相異なるパラメータ・d≠2^{h−1}) の全称閉形式は本項では未解決のまま。N5b の pentagon_coincident 行は定理CT で説明済み。'
- type: depends_on
  target: K1455
  note: 定理CT の hexagon 一致の帰結 (conic 内接 ⟺ 6 pentagon 一致) に K1455 定理D6c を使用 (直接の接線計算でも証明可能)。
- type: depends_on
  target: K1453
  note: δ4/δ3N/δ3I/δ2 の閉形式 (定理A′) と ミラー変換 τ (定理B) が構成部品。
artifacts:
- path: research/experiments/ag2q-monomial-pentagon-maps-20261130/PROOF.md
  role: proof
  note: 定理PM・補題DV・ミラー系・定理CT の証明、Wn 明示 12 項展開、開発バグ 5 件の開示、限界 (K1458 残務 (a) は未解決のまま)
- path: research/experiments/ag2q-monomial-pentagon-maps-20261130/probe_k1464.py
  role: verification
  note: 主実装 (形式指数 D 記号エンジン + 第一既約多項式 GF + RREF/polar-kernel nucleus 機構)。13 checks PASS・2 走 byte 同一 (out sha256 0d4b97e0…)。約 31s。
- path: research/experiments/ag2q-monomial-pentagon-maps-20261130/verify_k1464.py
  role: verification
  note: 独立実装 (実行時探索の第二既約多項式+原始元、直線を点三重積の cross product で構成、共点を 3 直線係数行列式で判定、conic を 5×5 小行列式 (adjugate) で nucleus を接線交点で計算)。7 checks ALL_OK・2 走 byte 同一 (out sha256 a167e2e7…)。約 10s。
- path: research/experiments/ag2q-monomial-pentagon-maps-20261130/out/probe_k1464.json
  role: output
  note: 'probe 実行ログ (13 checks: S1-S8 記号、N1/N1b 全列挙 q=8 d=4,6・q=16 d=8、N2 標本 q=32/64/128、N3 ミラー、N4 hexagon)'
- path: research/experiments/ag2q-monomial-pentagon-maps-20261130/out/verify_k1464.json
  role: output
  note: 'verify 実行ログ (7 checks: V2 は GF(8)^5 完全 32768+4096+512 タプルの共点判定、V6 は d=2^(h−1) の conic 軌跡)'
- path: research/log/2026-11-30-k1464-monomial-pentagon-maps.md
  role: completion
  note: 経緯 (N4 ペアリング不一致が定理CT の発見に直結)・検証・レジューム
scope: PG(2,q) 標数2。記号主張は形式指数 D により全 d (偶数 d 全般・2^i・Segre d を含む) に全称。数値層は q≤128 (全列挙は q=8 d=4,6・q=16 d=8・GF(8)^5 のみ)。定理CT の conic 帰属は手証明+機械確認で全称。Wp/Wi/U の σ-型簡約表現・補題DV の商多項式の明示・det6 閉形式 (K1458 残務 (a)) は本項の対象外。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1464: 単項式超楕円 M_d の pentagon 写像

## 主張

M_d の 4 カテゴリ 5-subset の pentagon 点が K1453 定理A′ の δ 閉形式の
cross product として閉形式で書ける (定理PM)。共点性は GF(2) 形式指数
(c1,c0)=c1·D+c0 の記号エンジンで機械証明され、全 d に厳密。

- par4+N: Wp = δ4(a,b,c,u) × δ3N(a,b,c)
- par4+INF: Wi = δ4(a,b,c,u) × δ3I(a,b,c)
- par3+INF+N: Wn = δ2(a,b) × δ3N(a,b,c) (12 項明示展開つき)
- par5: U = δ4(a,b,c,u) × δ4(a,b,c,v)

D=2 で K1454 系H に正確に帰着。全座標がパラメータ判別式 Δ で可除
(補題DV)。τ-ミラーで Wp^(d) ↔ Wi^(d') (d'=2^h/d) が輸送される。

## 定理CT (conic 軌跡)

d=2^{h−1} のとき {P(t)}∪{N} ⊂ X²+YZ=0 (nucleus INF)。ゆえに
hexagon {P(t1..t5),N} は全て conic 内接で 6 pentagon 点が INF に一致
(K1455 定理D6c)。K1458 N5b の pentagon_coincident 退化行の説明。

K1468 が本項の残務「定理CT の残り hexagon 型」を閉鎖: M_{2^{h−1}} の
全 6-subset 型について崩壊三区分 (6 pentagon 一致 at INF ⟺ INF∉S・
崩壊数 C(q+1,6))・補題BS (conic 大切片は d∈{2,2^{h−1}} のみ)・
q=4 境界を確定した。

## 検証

probe 13/13 (記号 S1-S8・数値 N1-N4、全列挙 q=8 d=4,6 / q=16 d=8、
標本 q≤128、hexagon 検査で d=2^{h−1} 行のみ conic_coincident_INF=checked)。
verify 7/7 (第二既約多項式・接線交点 nucleus・GF(8)^5 完全共点判定)。
両方 2 走 byte 同一。詳細は PROOF.md。
