---
id: K3086
title: "**自然 W(E6)-集合間の incidence operators の rank と整数 singular spectrum**: 11 個の W(E6)-同変 incidence/overlap 行列 M について A=M^TM の全スペクトルを trace powers (Newton) で厳密検証。rank21 maps は (L→P: 15¹,6²⁰), (L→DS: 192¹,12²⁰), (S→P overlap: 1440¹,36²⁰), (P→DS overlap: 2880¹,72²⁰), (F135→P: 75¹,30²⁰), (SF432→P: 240¹,96²⁰) で **image = trivial ⊕ χ20(row11)**、kernel は既約分解の補空間。S→L は 96¹,36⁶,6²⁰ (full rank27)。scalar maps: I135→P 3⁴⁵, F135→L 5²⁷, SF432→L 16²⁷, SF432→S 6⁷²。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "incidence operators between 10 natural W(E6)-sets: ranks and integer spectra of M^T M"
- "lines->planes incidence rank 21 with spectrum 15^1, 6^20; image trivial + chi20; kernel chi6"
- "sixers->planes overlap spectrum 1440^1, 36^20; planes->double sixes overlap 2880^1, 72^20"
- "flag/incidence maps to planes: F135->P spectrum 75^1,30^20; SF432->P 240^1,96^20"
- "scalar incidence maps: intersecting pairs->planes 3^45; flags->lines 5^27; sixer-line->lines 16^27; sixer-line->sixers 6^72"
relations:
- type: extends
  target: K3069
  note: "10 集合の π_S 分解を incidence map の image/kernel 既約分解に使用"
- type: related
  target: K3070
  note: "W-equivariant operators の Haar 内積 (cross moments) と関係; 本項目は行列の rank/spectrum"
- type: related
  target: K3064
  note: "36 DS = partner sixer pairs; 72 sixers = roots の同定を使用"
- type: related
  target: K3062
  note: "45 planes = tritangent planes の 3-line 構造を使用"
- type: related
  target: K3085
  note: "10 集合の分布/統計とは別の incidence algebra 方向"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/incidence_operators.py
  role: solver
  note: "11 incidence/overlap maps (M rows=domain, cols=target), A=M^TM の spectrum を trace powers で検証; rank/image/kernel char; scalar maps は A=cI 直接確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_operators.json
  role: data
  note: "results 11 (domain/target/rank/spectrum/rowsum), character_interprets (image/kernel_source/kernel_target), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_operators.log
  role: log
  note: "実行ログ: 11 行の rank/spectrum と checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "INCID/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_incidence_operators.py
  role: verifier
  note: "DSH subagent incidence-verifier の独立再計算 script (Bareiss rank, exact nullity, exact traces/Newton)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_incidence_verify_results.json
  role: verifier
  note: "incidence-verifier の独立検証: PASS, 0 discrepancies; object 17/17, all 33 JSON checks, equivariance all 11 maps"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_incidence_verify_report.md
  role: verifier
  note: "incidence-verifier 最終レポート: PASS; exact integer arithmetic; 14/14 structural cross-checks (A_F135->P=5 A_L->P etc.)"
---

## 設定

自然 W(E6)-集合の置換加群の間の W-同変 **incidence / overlap 演算子** M を考える。
行 = domain の対象、列 = target の対象; M は 0/1 incidence または交わりの大きさ。
A=M^T M の非零スペクトル (= 非零特異値の 2 乗) を、**trace powers tr(A^k), k=1..n**
が提案スペクトルの power sum と全一致することで厳密に検証 (Newton:
n 個の power sum が一致すれば characteristic polynomial が一致)。
rank = 非零固有値の重複度和; 像が trivial を含むかは行和が定数であることから。
image/kernel の既約分解は K3069 の π_S 分解から計算。

## 結果 (incidence_operators.py)

### 1. rank 21 の maps (image = 1 ⊕ χ20(row11)、dim 21)

| map | domain→target | rank | nonzero spectrum of M^T M | row sum | kernel_source / cokernel |
|---|---|---:|---|---:|---|
| L→P (line∈plane) | 27→45 | 21 | **15¹, 6²⁰** | 5 | χ6 / χ24 |
| L→DS (line∈DS) | 27→36 | 21 | **192¹, 12²⁰** | 16 | χ6 / χ15' |
| S→P (|S∩P|) | 72→45 | 21 | **1440¹, 36²⁰** | 30 | χ6+χ15'+χ30 / χ24 |
| P→DS (|P∩D|) | 45→36 | 21 | **2880¹, 72²⁰** | 48 | χ24 / χ15' |
| F135→P (flag(l,P), [l∈Q]) | 135→45 | 21 | **75¹, 30²⁰** | 5 | dim114 (=π_flags−(1+20)) / χ24 |
| SF432→P ((S,l), [l∈Q]) | 432→45 | 21 | **240¹, 96²⁰** | 5 | dim411 / χ24 |

- 行和が定数 (5,16,30,48,5,5) ⇒ 定数ベクトル (trivial) は像に含まれる。
  target の分解は planes=1+χ20+χ24, DS=1+χ15'+χ20 なので、rank21 の像は
  **1 ⊕ χ20** に限る。kernel_source/cokernel は K3069 の分解の差として一致。
- 例: L→P の kernel は χ6 (dim6) — 27 lines の reflection rep; image は
  1+χ20 (dim21); cokernel χ24 (dim24)。
- L→DS も kernel χ6、cokernel χ15'。
- **同じ target 45 でも**: F135→P は rank21 だが、I135→P は rank45 (下記)。
- 同じ target 45 でも SF432→P, F135→P は rank21; **incidence の源が違うと
  image が 1+χ20 に落ちる**。

### 2. full-rank maps

- **S→L** (sixer→line incidence), 72→27: rank **27**, spectrum
  **96¹, 36⁶, 6²⁰**; image = π_lines = 1+χ6+χ20 (dim27); kernel = π_sixers − π_lines
  = χ15'+χ30 (dim45)。
- **F135→L** (flag→its line), 135→27: rank27, spectrum 5²⁷ (A=5I).
- **SF432→L** ((S,l)→l), 432→27: rank27, spectrum 16²⁷ (A=16I).
- **SF432→S** ((S,l)→S), 432→72: rank72, spectrum 6⁷² (A=6I).
- **I135→P** (intersecting pair ⊂ plane), 135→45: rank45, spectrum 3⁴⁵ (A=3I);
  image = π_planes (full 1+χ20+χ24); kernel dim90 = π_int135−π_planes
  = χ6+χ20+χ64。
- scalar maps は A=cI を直接確認 (c=5,16,6,3)。

## 検証

- ゲート `INCID/*` (run.py)、テスト `IncidenceOperatorsTests`。
- 全 11 maps で trace powers (非 scalar) / A=cI (scalar) による spectrum 検証;
  row sums constant; image/kernel 次元の一致 — checks all True。
- **独立 DSH subagent incidence-verifier が再計算** (`verify_incidence_operators.py`,
  `output/subagent_incidence_verify_results.json`,
  `output/subagent_incidence_verify_report.md`): **PASS — no discrepancies**。
  - 27 lines, 45 planes (exhaustive C(27,6) scan), 72 sixers, 36 DS, 135 pairs,
    135 flags, 432 incidences を独立再構成 (17/17 object checks)。
  - 11 matrices を明示的に構成し、Bareiss rank・nullity(A−λI)・exact traces
    tr(A^k) k=1..n・Newton charpoly が全一致; scalar maps A=cI を entrywise 確認。
  - 全 11 maps の W(E6)-equivariance を 6 生成元で確認; JSON checks 33/33。
  - 6 rank21 maps の image=1+χ20 を target 分解から再確認; **14/14 structural
    cross-checks** (例 A_F135→P = 5·A_L→P, A_SF432→P = 16·A_L→P,
    A_S→L = 16I + 5·skew adjacency) と negative controls。
  - 注意: JSON の spectrum_MtM は非零固有値のみ; 零の重複度は target_dim−rank。

## 限界

- 11 maps のみ (全 W-同変 map ではない); 大きな domain 432 の非 scalar map は
  SF432→P のみ (P target 45 に落とすため).
- スペクトルは整数 (A=M^T M の固有値) として提案し trace powers で完全検証;
  固有値の重複度の同定は characteristic polynomial 一致による。
- image=1+χ20 の結論は target の既約分解 + rank21 + trivial 含有による。
- incidence maps の全リスト・Hecke 代数全体の構造は未着手。
