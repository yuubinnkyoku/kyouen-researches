---
id: K3192
title: "RHO-PATH: RHO-TRANSFER の χ(κ₁(a)) 因子は P に依存しない行分離符号であり、T3 レベルの積（T3-UW 積・長方形条件）でキャンセルする——UW (K3179) へのルート（RHO-TRANSFER + T3-RANK1）は κ₁ 値公式（K3187 §10-4）を必要とせず、残る未証明要素は単一行チャート rank-1 恒等式（1100z §8-4）のみ。正確値版の転送（E の ρ 行の値再構成）に限り §10-4 が依存になる。K3187 以降の「κ₁ 値公式 + rank-1 恒等式が RHO-TRANSFER の残要素」という記述は正確値版と構造ルートの混同だった（K3181 自身の (i)〜(iii) 分解は最初から正しく κ₁ 値公式を含まない）"
kind: proposition
status: proved (χ(κ₁(a)) の P 独立性は K3181 転送式の構造から、キャンセルは初等代数 ((±1)² = 1、行スケーリングの rank-1 不変性) から。「UW ルートは κ₁ 値公式不要」はこの2つから直ちに従う。いずれも C2-EXIST フレーム（F1/F2 census 仮定）の前提込み。検証は出版済み 1100z キットの C4（435 エントリ 0 失敗、χ(κ₁(a)) の P 独立性を値レベルで裏付け）と C5/C8 に依存し、新規計算なし) + observed (「RHO-TRANSFER 導出に未証明原料なし（見込み）」は書き下ろし完了まで留保)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, rank-one, uw
aliases: [RHO-PATH]
relations:
  - type: depends_on
    target: K3181
    note: "RHO-TRANSFER 導出式 E[ρa][P] = χ(−1)(−1)^{m+isB+flip}χ(κ₁(a))v̂_a(ê)u[P]^{ε₂} の構造（P 依存が m, isB, flip, ê, ε₂, u[P] のみ）と T3-RANK1/T3-UW の定義を前提として使用。C4/C5/C8 の検証データが因子分解を値レベルで裏付け"
  - type: related
    target: K3181
    note: "K3181 の証明負担分解 (i) ANCHOR-SWAP+C2b【両方 proved: K3187/K3189】、(ii) T1c【proved: K3183】、(iii) 単一行チャート rank-1 分解【open】がそのまま UW への critical path であることを確認。κ₁ 値公式は (i)〜(iii) のいずれにも現れない——K3181 の分解は最初から正しかった"
  - type: related
    target: K3187
    note: "残課題 §10-4 の位置づけを訂正: 「RHO-TRANSFER 最後の代数要素」から「正確値版の転送のみが要求する追加情報」に格下げ。構造ルート（UW 証明）には不要。K3190/K3191 の行内スカラー分解と負探索は §10-4 の理解としてそのまま価値を保つ"
  - type: related
    target: K3190
    note: "κ₁ の行内スカラー分解（KAP-SCALE）により χ(κ₁) が行ごとに確定する量であることが明示されていたことが本観察の前提。正確値版の転送が要求するのはまさにこの χ(κ₁(a)) の値"
  - type: related
    target: K3191
    note: "χ レベル閉形式が2つの独立した負探索で見つからない（K3190 18因子≤3、K3191 33因子≤4）ため、正確値版の値再構成は K レベル（模型）演算を伴うものとして扱うのが実情に合う、という評価を本項目が採用"
  - type: related
    target: K3179
    note: "UW への証明ルートの残存未証明要素が「単一行チャート rank-1 恒等式（1100z §8-4）」1つに確定した。R(a,P) = χ(−1)(−1)^{m+isB+flip}E[a][sP]v̂_a(ê)u[P]^{ε₂} の rank-1 分解が次の最有望課題"
  - type: related
    target: K3193
    note: "本項目が特定した「唯一の残存未証明要素 = 単一行チャート rank-1 恒等式（§8-4）」の明示的形式が K3193 T3-CF として特定された: R(a,P) = f(a)g(P) は f = χ(κ₁)(−1)^{cls(Y_{σ(2)})+1}、g = γ_q^{ξ(P)}(−1)^P u[P]（435/435、q≤23 computed）。UW ルートの残内容は T3-CF + PAIR-UW の2本に確定"
artifacts:
  - path: research/experiments/oddq-rhopath-1308z-20261224/notes/notes-1308z-rhopath.md
    role: proof
    note: "証明ノート: §1 χ(κ₁(a)) の P 独立性、§2 T3 積・長方形条件でのキャンセル、§3 帰結（UW critical path の確定、正確値版のみが §10-4 に依存、導出の未証明原料なし見込み）、§4 記録の訂正、§5 検証（新規計算なし、出版済み C4/C5/C8 と初等代数）、§6 エピステミック区分表、§7 次の一手"
  - path: research/experiments/oddq-rhopath-1308z-20261224/README.md
    role: source
  - path: research/experiments/oddq-rhopath-1308z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-rhopath-1308z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# RHO-PATH: §10-4 は UW の critical path から外れる

## 観察（proved, elementary）

RHO-TRANSFER (K3181) の導出式

  E[ρa][P] = χ(−1)·(−1)^{m+isB+flip}·χ(κ₁(a))·v̂_a(ê)·u[P]^{ε₂}

で、P 依存は m・isB・flip・ê・ε₂・u[P] のみが担い、
**χ(κ₁(a)) は P に依存しない行定数**である。よって

  T3(a,P) := E[a][sP]·E[ρa][P] = χ(κ₁(a))·R(a,P)、

R(a,P) := χ(−1)(−1)^{m+isB+flip}·E[a][sP]·v̂_a(ê)·u[P]^{ε₂}
は行 a のチャート量とペアデータのみからなる。

## キャンセル（proved, elementary）

- T3-UW 積: T3(a,P)·T3(a,sP) = χ(κ₁(a))²·R(a,P)R(a,sP)
  = R(a,P)R(a,sP)（(±1)² = 1）。
- T3-RANK1 長方形条件: 両辺に χ(κ₁(a))χ(κ₁(a')) が掛かる
  行スケーリングであり rank-1 性は不変。

## 帰結

1. **UW (K3179) へのルートは κ₁ 値公式（§10-4）を必要としない**。
   残る未証明要素は単一行チャート rank-1 恒等式（1100z §8-4）のみ
   （C2-EXIST フレームの前提込み）。
2. 正確値版の転送（E の ρ 行を値まで再構成）に限り χ(κ₁(a)) の
   値が必要——§10-4 が依存になるのはこの主張のみ。
3. C2b proved (K3189) 以降、記号的な転移恒等式の導出に未証明原料は
   残っていない見込み（残作業は書き下ろしの完了）。

## 記録の訂正

K3187 (1330z) 以降の「RHO-TRANSFER の未証明要素は κ₁ 値公式と
チャート rank-1 恒等式」は正確値版と構造ルートの混同。
K3181 自身の (i)〜(iii) 分解は最初から κ₁ 値公式を含まず正しかった。
§10-4 は「正確値版のみが要求する追加情報」に格下げされる。

## エピステミック区分

| 命題 | status |
|---|---|
| χ(κ₁(a)) の P 独立性 | **proved**（式構造; C4 が値レベルで裏付け） |
| T3 積・長方形条件でのキャンセル | **proved**（初等） |
| 「UW ルートは κ₁ 値公式不要」 | **proved**（上2つから直ちに、フレーム前提込み） |
| 「導出に未証明原料なし（見込み）」 | observed（書き下ろし完了まで留保） |
| 「正確値版のみが §10-4 に依存」 | **proved**（§1〜§3 の区別そのもの） |

## 次の一手

チャート rank-1 恒等式（1100z §8-4）: R(a,P) の rank-1 分解
（R(a,P) = f(a)g(P) 候補の特定、または長方形条件の代数証明）が
UW に向けた唯一の残存課題であり、高速レーンの最有望ターゲット。

**1500z 追補**: K3193 T3-CF がこの課題に直接回答した
（f・g の明示的形式、435/435 検証、CPP としての正確な定式化）。
残るは CPP の証明と PAIR-UW の SIG 場合分け。
