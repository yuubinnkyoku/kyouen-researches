---
id: K2151
title: "(a,b)箱の列満杯飽和閾値 m_sat: パリティ障害定理（ab ≡ 3 mod 4 ⟹ m_sat ≥ (3ab+5)/2・全称・紙証明）で予算タイト性の一般反例を確定（最小例 (3,5)=25）+ 8箱の m_sat 確定（(2,4)=14・(2,5)=17・(2,6)=20・(3,4)=20・(4,4)=26 は予算タイト・(2,7)∈{23,24}）+ slack-1 パリティ（u ≡ (3ab+1)(3ab+2)/2 mod 2）+ 組分類補題（2+2 ⟺ ペア和一致・2+1+1 は ±(z2−z1)Δ 因数分解で足元共線必須・1+1+1+1 は線形共面条件）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, column-full, saturation-threshold, pair-sum-budget, parity-obstruction, quad-classification, explicit-witness, ab-box]
aliases: [parity obstruction, m_sat ab box, column-full saturation, quad classification lemma, slack-1 parity, budget tightness counterexample]
relations:
- type: depends_on
  target: K2150
  note: 下限は K2150 定理A・系A1（ペア和予算補題）の上にパリティ障害を重ねたもの。証人検証は K2150 と同じ全文3D・2述語（Number Ptolemy + BigInt 有理数外心）構成
- type: related
  target: K1928
  note: (2,2) の m_sat=8 を本キットの証人・検証器で再現（較正）
- type: related
  target: K1744
  note: (2,3) の m_sat=11 を同様に再現（較正）
- type: related
  target: K1936
  note: 幾何述語の系譜（Ptolemy 等号・有理数外心の2述語一致）。組分類補題の機械検証でも両述語を使用
artifacts:
- path: research/experiments/ab-saturation-parity-20261212/scripts/ablib.js
  role: code
  note: 共有ライブラリ（2述語・格子線・壁組・4列線形共面組の生成）
- path: research/experiments/ab-saturation-parity-20261212/scripts/absearch.js
  role: code
  note: 列満杯探索器（P1+増分hot-quad+列0高さ反転対称性+シードシャッフル）
- path: research/experiments/ab-saturation-parity-20261212/scripts/verify_ab.js
  role: code
  note: 証人検証器（全 C(3ab,4) 組×2述語・ペア和単射・未使用和抽出）
- path: research/experiments/ab-saturation-parity-20261212/scripts/check_structural_lemmas.js
  role: code
  note: 組分類補題の機械網羅検査（L1: 5292例・L2: 114000例・L3: 17640例・違反0）
- path: research/experiments/ab-saturation-parity-20261212/output/witnesses/
  role: data
  note: 10証人（(2,2)@8・(2,3)@11・(3,3)@15・(2,4)@14・(2,5)@17・(2,6)@20・(3,4)@20・(4,4)@26・(3,5)@25・(2,7)@24）。全て全文3D両述語で違反0
- path: research/experiments/ab-saturation-parity-20261212/output/verification_*.json
  role: data
  note: 10証人+較正別証人の検査結果（badPtolemy=0・badRational=0・disagree=0・sumsDistinct=true・未使用和リスト）
- path: research/experiments/ab-saturation-parity-20261212/output/search_log.json
  role: data
  note: 較正2件（(2,2)@7 463ノード完走UNSAT・(2,3)@10 完走UNSAT）+(3,3)@15 SAT+未解決ケースのタイムアウト記録（非証拠と明示）
- path: research/experiments/ab-saturation-parity-20261212/README.md
  role: doc
  note: 主結果表・定理1/2・組分類補題の証明・較正・再現手順・証明と有限計算の区別・MANIFEST sha256
scope: >-
  曲線4点ゲーム（q=4）の3D箱 B(a,b,m) における列満杯飽和閾値 m_sat(a,b)
  （各列3石・合計3ab点の安全配置の最小m）の一般化。
  (1) パリティ障害定理（全称・紙証明）: ab ≡ 3 (mod 4) ⟹ m_sat ≥ (3ab+5)/2。
  予算完全一致（ab 奇・m=(3ab+3)/2）は全ペア和和 3ab(3ab+1)/2 が偶数であることを要求するが、
  ab ≡ 3 (mod 4) で奇数になり矛盾。予算タイト性の最初の一般反例。
  (2) slack-1 パリティ（全称）: ab 偶の予算タイト m では未使用和 u の奇偶が決まる。
  (3) 8箱の m_sat 確定: (2,4)=14・(2,5)=17・(2,6)=20・(3,4)=20・(4,4)=26 は予算タイト、
  (3,5)=25 はパリティ障害+証人、(2,7)∈{23,24}（23は未解決）。
  (4) 組分類補題（全称・紙証明+機械網羅検査）: 2+2 はペア和一致 ⟺ 共円（P1で完全排除）、
  2+1+1 は ±(z2−z1)Δ 因数分解により足元共線が必須（壁内のみ）、1+1+1+1 は線形共面条件。
  11×11 空盤・verdicts には影響しない。
---

## 主結果

**m_sat(a,b)**（列満杯3ab点の安全配置が存在する最小m）:

| 箱 | ab | 予算下限 | パリティ障害 | m_sat | 根拠 |
|---|---|---|---|---|---|
| (2,2) | 4 | 8 | – | **8** | K2150系A1 + 証人（K1928一致） |
| (2,3) | 6 | 11 | – | **11** | K2150系A1 + 証人（K1744一致） |
| (2,4) | 8 | 14 | – | **14** | K2150系A1 + 新証人 |
| (2,5) | 10 | 17 | – | **17** | 同上 |
| (2,6) | 12 | 20 | – | **20** | 同上 |
| (2,7) | 14 | 23 | – | **∈{23,24}** | 証人@24・23は未解決 |
| (3,3) | 9 | 15 | – | **15** | K2150 + 証人 |
| (3,4) | 12 | 20 | – | **20** | K2150系A1 + 新証人 |
| (3,5) | 15 | 24 | **≥25** | **25** | **定理1** + 新証人 |
| (4,4) | 16 | 26 | – | **26** | K2150系A1 + 新証人 |

**並走キットによる独立確認**: 同レーンの並走実行が research/experiments/ab-budget-tightness-20261212/
（別実装・別証人）で同じ4箱 m_sat(2,4)=14・(2,5)=17・(3,4)=20・(2,6)=20 を独立に確定済み。
並走の飽和証人4件を本キットの検証器で再検査し、全て違反0・ペア和単射成立・slack-1 未使用和の
奇偶も定理2と整合（(2,4) u=25 奇・(2,5) u=24 偶・(3,4) u=33 奇・(2,6) u=29 奇・
verification_parallel_*.json）。2実装×2証人集合で4閾値が二重確定。
並走キットは容量曲線 capacity(2,4,m)・(2,5,m) の全レベル確定と (3,4)/(2,6) 曲線
（ギャップ開示）も出版しており、本項目と相補的。

## 定理1（パリティ障害・全称・紙証明）

**ab ≡ 3 (mod 4) ⟹ m_sat(a,b) ≥ (3ab+5)/2。**

各列 {z₁<z₂<z₃} のペア和の総和は 2(z₁+z₂+z₃)（偶数）。ab 奇の予算タイト
m=(3ab+3)/2 では 2m−3=3ab なので、K2150定理Aの単射性より 3ab 個のペア和は
[1,3ab] をちょうど使い切る。その総和 3ab(3ab+1)/2 は ab ≡ 3 (mod 4) のとき奇数
（N=3ab 奇のとき N(N+1)/2 ≡ (N+1)/2 ≡ 奇 ⟺ N ≡ 1 mod 4 ⟺ ab ≡ 3 mod 4）で、
偶数であるべき総和と矛盾。∎

最小例 (3,5)（ab=15）: m_sat(3,5)=25（下限は定理1・上限は検証済み証人）。
予算閾値24での探索失敗（前セッション・8シード・~3.3B trials）は本定理で説明される。

## 定理2（slack-1 パリティ・全称・紙証明）

ab 偶・予算タイト m=(3ab+4)/2 では、ペア和は [1, 2m−3]=[1, 3ab+1] に収まり
（最大ペア和は (m−2)+(m−1)=2m−3）、3ab 個使用してちょうど1個の未使用和
u ∈ [1, 3ab+1] が残り、**u ≡ (3ab+1)(3ab+2)/2 (mod 2)**。
7箱（(2,2) u=9 奇・(2,3) u=18 偶・(2,4) u=23 奇・(2,5) u=30 偶・(2,6) u=21 奇・
(3,4) u=17 奇・(4,4) u=13 奇）すべてで整合（検証器出力で機械確認）。

## 組分類補題（全称・紙証明+機械網羅検査）

kᵢ≤3 の配置の4点組: 4+0 は存在しない（縦共線禁止）。3+1 は禁止組になり得ない。
**2+2 は常に共面で、共円 ⟺ a₁+a₂ = b₁+b₂（列内ペア和一致）**——和一致なら
AB・CD の垂直二等分線が一致して中心を常に取れる、不一致なら C,D と等距離の
中心が垂直二等分線上に存在しない。ゆえ P1 が 2+2 を完全排除（長方形も含む。
差一致ケースは平行な辺の誤ペアリングに注意——機械検査 L1 で5292例確認）。
**2+1+1 の共面行列式は ±(z₂−z₁)·Δ に因数分解**され、z₂≠z₁ ゆえ足元共線が必須
（壁内のみ・L2 で114000例確認）。**1+1+1+1 の共面性は線形条件
z₁K₁+z₂K₂+z₃K₃+z₄K₄=0**（Kᵢ=他3足の行列式）で格子線に限定されない
（壁列挙とは別扱いが必要——本キット実装の初期バグの正体）。

## 実験的予想（主張せず・次課題）

m_sat(a,b) = ceil((3ab+3)/2)（ab ≢ 3 mod 4）/ (3ab+5)/2（ab ≡ 3 mod 4）。
10箱中8箱で支持。検証対象: (2,7)@23（4シード×250s超で未発見・未解決）・
(2,8)@26（2シード×265s未発見・未解決）・(3,9)@43・(5,7)@55（障害側の証人構成）。

## 証明と有限計算の区別

- 定理1・定理2・組分類補題: 紙証明（全称）。補題は機械網羅検査付き
  （check_structural_lemmas.js・両述語一致・違反0）。
- m_sat の下限: 紙証明（K2150定理A・系A1・定理1）。上限: 明示証人の
  有限全検査（全 C(3ab,4) 組・2述語・違反0）。
- 探索の失敗・タイムアウトは主張に使わない（search_log.json で非証拠と明示）。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。
- check.py/build.py 未実行（repo checkout なし・scheduled task 実行でパソコン到達不可）。

## エンジン増補（2026-12-12・ab-search-engine-fix-20261212 キット）

本項目の探索器 `absearch.js` に健全性バグ2件が発見され、修正版
`absearch2.js`/`absearch3.js`（R-enum 高速化）として出版された
（`research/experiments/ab-search-engine-fix-20261212/`）。

1. **pairs 配列の再帰跨ぎ破壊**: hot-quad ペアマスク配列がモジュールレベル変数で、
   子再帰後に親のオプションループが別深さのリストで検査を続ける。
   腐敗計装で (3,3)@15 の 12.4% trials が stale 検査と実測。偽受理・偽拒絶の
   両方向の危険。修正は dfs ローカル変数化。
2. **tripleToOpt のシャッフル前構築**: seed>0 モードで lastColumnOptions が
   無効索引を返し LAST 列候補が壊れる（seed モードの完全性欠落）。
   修正はシャッフル後に索引を構築。

**本項目の出版済み結論はすべて不変**（下限=紙証明、上限=証人の独立全文検査、
探索器の挙動に依存しない）。影響は本キット README の較正数値のみ:
(2,2)@7 raw 完走 UNSAT 463 nodes（原典と同値・このインスタンスでは腐敗は
ノード数中立）、(3,3)@15 修正版 376,869 nodes。
新規の前方刈り: budget exit（K2150 定理A1・0ノード）・column-parity 構造検査
（本項目定理1機構の前方化・(3,5)@24 が 0ノード UNSAT）・sum-coverage 完成刈り
（葉+LAST−1 lookahead）。(2,7)@23 の 23 側の hunt は修正済みエンジンで
継続中（未発見・タイムアウトは証拠として使わない）。

## 追記（2026-12-12・ab-unused-sum-census-20261212 キット）

1. **定理2（slack-1 パリティ）は (2,2)@8 で鋭くない**: 列満杯証人の完全
   列挙（ラベル付きでちょうど 128 個・還元列挙 + 2 実装の FORCE-U 探索で
   三方一致）により、この箱の未使用和は u ≡ 1 mod 4（u ∈ {1,5,9,13}）に
   剛的。定理2が強制するのは奇偶のみで、mod 4 剛性が真の制約。
   u 別計数 24/40/40/24。詳細・還元補題・(2,2)@9/@10 の slack 構造完全
   列挙は **K2157** に出版。
2. **定理2の一般 slack 拡張**: slack s の列満杯証人では未使用和の総和が
   Σuᵢ ≡ W(W+1)/2 (mod 2)（W=2m−3・全称・紙証明）。slack-1 に特殊化すると
   定理2と一致。K2157 定理A。
3. (2,7)@23 の hunt は修正済みエンジンで継続中（seed 301..320・401..420・
   各 300s・本追記時点で未発見。タイムアウトは非証拠）。
