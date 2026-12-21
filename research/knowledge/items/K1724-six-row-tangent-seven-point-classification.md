---
id: K1724
title: "6×m 盤の接線 7 点円の完全分類: 接線行基準の標準化で 60 構成を 20 設定に束ね、18 設定は法障害（M ∈ {7,8,9,16}）で全称死滅、{1,4,5} は因数分解 (u₁−v)(u₁+v)=3 で全称死滅、{1,2,5} は Pell 交叉 u₂²=2(u₁²−1)∧u₅²=5(u₁²−4) に帰着し u₁≤10⁴⁰ の完全探索で唯一解 H=10 (u=(3,4,5))。帰結: 11 ≤ m ≤ 4×10⁴⁰ で 6×m の接線 7 点円はちょうど 2(m−10) 個（半径 5・中心行 k+5・k∈{0,5}）。K1723 の 6 行プローブの search-dead 32 構成を全称証明に昇格、残課題 {2,4,5} を mod 8 で解決。H=10 一意性は予想（未証明）"
kind: proposition
date: 2026-12-06
experiment: research/experiments/six-row-tangent-seven-point-classification-20261206/
topics: [geometry, rectangles, verification]
aliases:
- complete classification of tangent seven-point circles on six-row strips
- twenty standardized six-row tangent settings: eighteen killed by modular obstructions mod 7/8/9/16
- setting 1-4-5 killed by factoring (u1-v)(u1+v)=3
- setting 1-2-5 reduced to a Pell intersection with unique solution H=10 up to u1<=1e40
- tangent seven-point circles on 6xm boards number exactly 2(m-10) for 11<=m<=4e40
relations:
- type: extends
  target: K1723
  note: "K1723 の 6 行探索プローブ（60 設定・26 は L1/L2 証明済み・生存 2・残り 32 は探索内解なし=計算事実）を全称分類に昇格。K1723 残課題「6 行接線設定 {2,4,5} の Pell 交差系の非解証明または解の発見」を mod 8 法障害で解決。プローブが観測した生存解 u=(3,4,5), H=10 が Pell 交叉の唯一解（u₁≤10⁴⁰）であることを特定"
- type: verifies
  target: K1723
  note: "60 構成 → 20 設定への写像（mapping.js）で K1723 プローブの L1/L2 26・search-dead 32・alive 2 の全構成が本項の分類と整合（inconsistent 空・reduced_six.json verdict と完全一致）"
- type: related
  target: K1722
  note: "6×m q7 カタログの接線成分の閉形式化。K1722 の 5 行補正カタログ（クリップ円・満点円）に対し 6 行では接線 7 点円が m≥11 で存在するという対照的な構造。6 行の非接線 7 点円（行パターン 1222/2221）の分類は残課題"
- type: related
  target: K1721
  note: "K1721/K1723 と同じ接線行パラメータ化 (x−x₀)²=j(H−j)・u_j²=j(H−j)>0 を 6 行（|j|≤5）に拡張したもの。法障害・因数分解・Pell 交叉の 3 つの全称死滅ルートは 4 行の L1/L2 とは独立の手法"
artifacts:
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/README.md
  role: proof
  note: "20 設定標準化・18 設定の法障害（設定×M 対応表・{2,4,5} の手証明）・{1,4,5} 因数分解・{1,2,5} Pell 交叉・帰結 2(m−10)・5 系統検証スタックと検証器バグ 2 件の正直記録・範囲と限界"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/modcert.js
  role: verifier
  note: "法障害証明書: 設定ごとに M∈{7..16} を探索し『すべての h mod M で少なくとも一つの j(h−j) が非平方』を検証"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/classify.js
  role: verifier
  note: "V1 Pell 交叉 52 項（BigInt・u₁≤10⁴⁰）・V3 {1,4,5} 全探索・V4 法証明書・V5 幾何直接列挙（m=11..16,18,20,24・接線/非接線別集計・接線数=2(m−10) 完全一致）"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/independent.py
  role: verifier
  note: "独立第 2 実装（Python/Fraction）: 証明書 18 件再検証・{1,4,5} 全探索・Pell 52 項（math.isqrt）・幾何列挙・負の対照（偽証明書拒否・{1,2,5} は単一法 M≤121 で死滅せず）"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/mapping.js
  role: verifier
  note: "60 構成 → 20 設定の写像と K1723 プローブ verdict（reduced_six.json）との整合検査"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/output/modcert.json
  role: data
  note: "18 設定の法障害証明書（M∈{7,8,9,16}・各設定の M と h ごとの非平方 witness）"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/output/classify.json
  role: data
  note: "V1 Pell 唯一解 H=10・V3 {1,4,5} 唯一候補（退化）・V4 証明書再検証・V5 幾何列挙結果"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/output/independent.json
  role: data
  note: "独立実装 V1..V5 全 PASS・Node 交差照合一致"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/output/mapping.json
  role: data
  note: "20 設定×60 構成の写像・L1L2 26/search-dead 32/alive 2 の整合・inconsistent 空"
- path: research/experiments/six-row-tangent-seven-point-classification-20261206/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本（自ファイルを除く 9 ファイル）"
status: proved
---

# K1724: 6 行ストリップ接線 7 点円の完全分類

## 主張

6×m の接線 7 点円（接点が盤上格子点・ちょうど 7 つの盤上点・水平行への接線を 1 つ持つ）
の個数は **11 ≤ m ≤ 4×10⁴⁰ の範囲でちょうど 2(m−10) 個**（m ≤ 10 では 0 個）。
ここで {1,2,5} 型 Pell 交叉に H=10 以外の解が u₁ > 10⁴⁰ に存在すれば個数は増えうるが、
そのような解は u₅ > 2u₁ > 2×10⁴⁰、ゆえに盤幅 m > 4×10⁴⁰ を要する（補題 L3・下記）。
主張はこの補題込みで全称証明であり、「H=10 が Pell 交叉の唯一解」という予想を置かない。

## 証明の構造

接線行を k とすると円と水平行の交点は ≤2 なので 7 = 1 + 2+2+2 とちょうど
1 つの接線行と 3 つの 2 点行に分解される（接線行が 2 つなら点数は偶数）。
符号付き距離 j = y−k（≠0, |j| ≤ 5）と H := 2(h−k) ∈ ℤ（h は中心の行座標・半整数可）
で 2 点行は u_j² = j(H−j) > 0（正の平方数）。60 の (k, 3 行) 構成は符号反転
(j, H) → (−j, −H)（全等）で **20 の標準設定**に束ねられる。

1. **18 設定は法障害で全称死滅**（M ∈ {7,8,9,16}・機械検証証明書・独立実装で再検証）。
   代表（K1723 残課題の設定 {2,4,5}・標準形 −5,−4,−2）: j=2 → u₂² = 2(H−2) は
   H 偶数を強制（H 奇数なら ≡2 mod 4）、H=2h・u₂=2t・h=t²+1。
   j=4 → u₄² = 8(h−2) = 8(t²−1) が平方 ⟺ t 奇数。
   j=5 → u₅² = 5(2h−5) = 5(2t²−3) ≡ 3 (mod 8)・平方数は {0,1,4} mod 8 で矛盾。
2. **{1,4,5}（標準形 −5,−4,−1）は因数分解で全称死滅**: j=1 → H = u₁²+1、
   j=4 → u₄² = 4(u₁²−3)、u₄=2v として v² = u₁²−3、すなわち (u₁−v)(u₁+v) = 3。
   正整数解は u₁=2, v=1 のみ → H=5 → u₅² = 5(H−5) = 0 で 2 点行不可。
3. **{1,2,5}（標準形 −5,−2,−1）は Pell 交叉**: H = u₁²+1・u₂² = 2(u₁²−1)・u₅² = 5(u₁²−4)。
   u₂ = 2v として u₁² − 2v² = 1 の正整数解はすべて u₁+v√2 = (3+2√2)^n なので、
   交叉の完全探索は Pell 列の各項について u₅² 条件を検査すればよい。
   **u₁ ≤ 10⁴⁰（52 項・BigInt）で唯一の解は n=1: u₁=3, H=10, u=(3,4,5)**。
   **予想（未証明）**: H=10 が唯一（Thue 型）。
4. **補題 L3**: {1,2,5} の解では u₅² = 5(u₁²−4) > (2u₁−1)² ⟺ 5u₁²−20 > 4u₁²−4u₁+1
   ⟺ u₁²+4u₁−21 > 0 ⟺ u₁ ≥ 3 で成立。ゆえに u₁ > 10⁴⁰ の追加解は
   u₅ > 2u₁ > 2×10⁴⁰ を満たし、その円を含む 6×m 盤は m ≥ 2u₅+1 > 4×10⁴⁰。
5. **帰結**: H=10 では j(H−j) が平方になる j ∈ {1..5} は j=1,2,5 のみ（j=3,4 は
   21,24 で非平方）→ 3 つの 2 点行は j=1,2,5 に固定。接線行が j=5 を含むには
   k ∈ {0,5} のみ、円は中心 (x₀, k+5)・半径 5・x₀ ∈ [5, m−6]。
   x₀ の選択ごとに 1 円・k 2 通りで **2(m−10) 個**（m ≤ 10 では x₀ が存在せず 0 個）。

## 検証

5 系統（法証明書 Node + 独立 Python/Fraction 二重検証・{1,4,5} 全探索・Pell 52 項・
幾何直接列挙 m=11..16,18,20,24 で個数公式完全一致・K1723 プローブ 60 構成との整合
〔inconsistent 空〕）。負の対照: 偽の法証明書は has_survivor 検査で拒否、
{1,2,5} は単一法 M ≤ 121 では死滅しない（H=10 の実在と整合）。
検証器バグ 2 件（接線行判定の誤判別・Python 円係数 B/C 転置）は開発中に発覚・修正。
数学的内容への影響なし（実験 README に正直記録）。

## 波及

- K1723 の 6 行プローブ（search-dead 32 構成のうち 30 個）を全称証明に昇格。
- 6×m q7 カタログの**接線成分**の閉形式化。非接線 7 点円（行パターン 1222/2221・
  クリップ型）の 6×m 分類は残課題（幾何列挙で m=24 に 20 個を観測）。
- 6×11 の (x−5)²+(y−5)²=25 型の円が K1723 が指摘した「q7 カタログ生成に必要な
  接線 7 点円」の実体であり、その個数が閉形式で確定した。

## 範囲と限界

- 設定死滅（主張 1・2）は全称証明。法の検査は有限で決定的。
- 主張 3 の一意性は u₁ ≤ 10⁴⁰ の完全有限探索に基づく。H=10 一意性は予想として
  記録し、証明しない。個数公式は補題 L3 込みで 11 ≤ m ≤ 4×10⁴⁰ で厳密。
- 接線 7 点円の定義は接点が盤上の点であるもの（K1721/K1723 と同一）。行の直線には
  接するが接点が盤外の円、および非接線 7 点円は対象外。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・全 closure class は
  全時点 UNKNOWN。verdict 不消費。

## 事後進展: K1725 による H=10 一意性予想の還元と L3 のエッジケース修正（2026-12-06）

K1725（survivor class 解析・M ∈ [2,300]・窓 10^15）により、{1,2,5} Pell 交叉の
追加解は **n > 10^15 かつ m > 10^15** に還元された。個数公式 2(m−10) の有効範囲は
**11 ≤ m ≤ 2·(3+2√2)^{10^15+1} ≈ 1.78×10^{765551370675727}** に拡大。
また K1725 は本項の補題 L3 の記述にエッジケースのスリップを特定した:
5(u₁²−4) − (2u₁−1)² = (u₁−3)(u₁+7) であり、厳密不等式の正しい条件は **u₁ > 3**
（u₁ = 3 では等号: u₅ = 5 = 2·3−1）。「u₁ ≥ 3 で成立」は u₁ = 3 については誤り。
本項は L3 を u₁ > 10⁴⁰ の追加解に対してのみ適用しており、定理・個数公式への
影響はない。H=10 一意性は依然として予想（UNKNOWN・還元先は n, m > 10^15）。
詳細: K1725 および research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/

## 事後進展: K1726 による非接線 7 点円の分類 (残課題の解決、2026-12-06)

K1724 が残課題として残した「6×m の非接線 7 点円 (行パターン 2221 型) の分類」は
K1726 により **11 ≤ m ≤ 12500** で解決された。非接線 7 点円は 96 個の (R, b) 有限族
(29 R 級) に完全分解され、各族の寄与は閉形式 c(m) = 2·min(w, m−m₀+1)
(m ≥ m₀)、NT(m) = Σ c_f(m)。本項の接線成分 2(m−10) と合わせ、6×m の 7 点円総数は
11 ≤ m ≤ 12500 で閉形式化された。m > 12500 は fam4 型 (K0317) 以降の新族が未処理で OPEN。
詳細: K1726 および research/experiments/six-row-nontangent-seven-point-classification-20261206/
