---
id: K1451
title: "正則 hyperoval 4 点部分集合の対角線 δ(S) の直線別ヒストグラム: 補題V (S∩δ(S)=∅) [EXHAUSTIVE q≤64・par2はPROVEN]、par2 δ-公式・像の全単射 [PROVEN・全称]、カテゴリ別像と1直線閉形式 [EXHAUSTIVE q≤64]、クラス別総計一様性=チャートN3のクラス一様化 [EXHAUSTIVE q≤64]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称・par2カテゴリ] δ-公式: δ(P(s),P(t),INF,N)=(1, s+t, s²+st+t²)。像は external [h奇] / chords [h偶] に全単射 (Tr(st/(s+t)²)=Tr(y²+y)=0・Tr(1)=h mod 2 による)。#external=#chords=C(q,2) と整合。"
- "[EXHAUSTIVE q≤64・全4-subset・par2は手証明済] 補題V: 任意の4点部分集合 S⊂H について S∩δ(S)=∅。par2 カテゴリは §1 の手証明で全称成立、par3/par4 は全称証明未着手 (残務a)。"
- "[EXHAUSTIVE q≤64・閉形式は全qで厳密照合] カテゴリ別δ-像と1直線あたり値: par3+N → external [h奇] (q−2)/3本 / chords (q−4)/3・INFlines (q−4)/3+1 [h偶]; par3+INF → tangent family∖{Z=0} 各(q−1)(q−2)/6 (Z=0は0); par4 → tangent family 全体、非Z=0各(q−1)(q−2)(q−4)/24・Z=0はq(q−1)(q−2)/24。q≤4は縮退セルあり。"
- "[EXHAUSTIVE q≤64] クラス別総計一様性: δ-count(ℓ)=N3(ℓ) が全直線でクラス一様。external 全C(q,2)本: (q+1)/3 [h奇]/0 [h偶] (=K1442値・K1450観察Eのq≤64拡大)。tangent family (Nを通る全q+1本・Z=0含む): 各q(q−1)(q−2)/24 (=K1449 tangentチャートN3のZ=0外への拡張)。その他secant (chords+INFlines 全C(q,2)+q本): (q−1)/3 [h偶]/0 [h奇] (新値)。総和=C(q+2,4) 恒等式。"
relations:
- type: related
  target: K1452
  note: 補題V (par3/par4 含む全カテゴリ)・カテゴリ別閉形式・クラス別一様性が K1452 で全称証明され、本項の EXHAUSTIVE q≤64 主張は全称命題に昇格した。
- type: refines
  target: K1450
  note: 観察E (全external直線N3一定) を q≤16 から q≤64 に拡大。external N3=(q+1)/3 [h奇] の直線レベルの実体 (par2 δ-全単射+par3+N) を初めて記述。
- type: related
  target: K1442
  note: external 平行四辺形 N3=(q+1)/3 [h奇]/0 [h偶] が δ-count として par2 (各1) + par3+N ((q−2)/3 [h奇]) に内訳分解された。
- type: related
  target: K1449
  note: N3(ℓ∞)=#{S:δ(S)=ℓ∞} の定義から δ-count=N3 は恒等。tangent チャートの N3=q(q−1)(q−2)/24 が Z=0 以外の N 通過 secant 全体に一様に広がることを確認 (K1449 の場合分解は Z=0 チャートのみ計上)。
- type: related
  target: K1445
  note: #held∈{0,1,3}・対角点共線性 (定理D) が δ(S)=ℓ∞ ⟺ #held=3 の接続の基礎。
- type: related
  target: K1453
  note: 本項の EXHAUSTIVE 主張の ≥5 点方向 (五角形の対角線共点) が K1453 で全称証明された。par2 カテゴリ {P(s),P(t),INF,N} は par3+INF+N 五角形の部分四角形で、その δ は五角形の共有点 (σ₂′,σ₁′,1) を通る。
artifacts:
- path: research/experiments/ag2q-delta-line-histogram-20261130/PROOF.md
  role: proof
  note: 補題V (par2手証明)・par2 δ-公式と全単射のTr計算・カテゴリ別閉形式表・クラス一様性とN3の接続・開発バグ4件の開示
- path: research/experiments/ag2q-delta-line-histogram-20261130/probe_delta.py
  role: verification
  note: 決定的 probe。66 checks PASS (D1–D7)、2走 byte 同一 sha256 402d17e8…
- path: research/experiments/ag2q-delta-line-histogram-20261130/verify_delta.py
  role: verification
  note: 独立実装 (逆既約多項式・原始元探索log表)。25 checks ALL_OK、2走 byte 同一 sha256 275b104f…
- path: research/log/2026-11-30-k1451-delta-line-histogram-declaration.md
  role: declaration
  note: 事前登録表 (publish-then-execute・事前実行の開示形式)
- path: research/log/2026-11-30-k1451-delta-line-histogram-completion.md
  role: completion
  note: 偏差ゼロ・全チェック PASS・残務一覧
scope: par2 δ-公式・像の全単射・補題V の par2 部分は任意 q=2^h の全称主張 (正則 hyperoval 正規形)。補題V の par3/par4、カテゴリ別閉形式、クラス一様性は EXHAUSTIVE q≤64 (全称主張しない)。LS・monomial hyperoval への拡張は残務。≥5 点部分集合への拡張の五角形方向は K1453 で証明済み (任意 5-arc の 5 つの部分四角形の対角線は S が決定する conic の nucleus で共点)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
---

# K1451: 対角線 δ(S) の直線別ヒストグラム

## 主張

1. **par2 δ-公式・全単射 [PROVEN・全称]**:
   δ(P(s),P(t),INF,N)=(1, s+t, s²+st+t²)。像は h 奇数で external
   全 C(q,2) 本、h 偶数で chords 全 C(q,2) 本へ全単射
   (Tr(st/(s+t)²)=Tr(y²+y)=0、Tr(1)=h mod 2 による)。
2. **補題V [EXHAUSTIVE q≤64・par2は全称手証明]**:
   任意の 4 点部分集合 S⊂H で S∩δ(S)=∅。
3. **カテゴリ別像と閉形式 [EXHAUSTIVE q≤64]**: §3 表 (本文)。
   tangent family の par3+INF と par4 の和は Z=0 の par4 値と等しく、
   N を通る全 q+1 本が同一総計 q(q−1)(q−2)/24 を持つ。
4. **クラス別総計一様性 [EXHAUSTIVE q≤64]**:
   δ-count(ℓ)=N3(ℓ) が external・tangent family・その他 secant
   の各クラス内で一様。K1450 観察E の q≤64 拡大と K1449 tangent
   N3 の Z=0 外拡張を含む。総和恒等式 C(q+2,4)。

## 背景

K1449/K1450 は u-ヒストグラム集計 (N3/N5/N6) を閉形式化したが、
N3(ℓ)=#{S:δ(S)=ℓ} の直線 ℓ に関する分布は「Z=0 チャートと
external の Tr(c)=1 族」しか見ていなかった。本項は δ(S) の全直線に
わたるヒストグラムを取り、(i) par2 カテゴリの明示公式と全単射、
(ii) 補題V、(iii) カテゴリ×直線クラスの完全な閉形式、
(iv) N3 のクラス一様性 (K1442/K1449/K1450 の値の統一説明) を得た。

## 更新 (2026-11-30)

K1452 により、本項の主張 2 (補題V)・3 (カテゴリ別閉形式)・4 (クラス別
一様性) が任意 q=2^h の全称証明に昇格した (残務 a/b/c 閉鎖)。par2 の
δ-公式・全単射 (主張 1) は引き続き本項の証明が原本。

K1453 により ≥5 点部分集合 (五角形) への拡張が証明された:
任意 5-arc の部分四角形の δ は conic nucleus で共点し、
内接四角形の δ は conic の接線 (= nucleus を通る pencil) であることが
本項の tangent family 観察の構造的説明を与える。
