# K1442 declaration — 正規形外部チャート平行四辺形の完全分類（publish-then-execute）

日付: 2026-11-30
HEAD pin: 7ff06deb (main, push 時点で再取得・確認)
レーン: 高速レーン（AGENTS.md 規約・publish-then-execute 方式に従う）

## 事前登録する成果

K1441 残務「予想D（regular external chart の平行四辺形存在 ⟺ h 奇数）」を
完全解決する以下の定理・計数を登録する（target: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/）。

**定理（分類）**: 正規形 H={(t²,t,1)}∪{(1,0,0),(0,1,0)}、external chart
ℓ∞: Y=X+cZ (Tr(c)=1) において、chart-parallelogram は次の 2 型のみ:
- 型A: {P(b), P(b+1), INF, N}、条件 b²+b=c+1（1 個、Tr(c+1)=0 のとき）
- 型B: {P(y), P(ψy), P(ψ²y), N}、ψ_c(y)=(by+c)/(y+b+1)（ψ_c の有限 3-軌道ごとに 1 個）
有限 4 点・有限 3 点 + INF はいずれも不可能。

**系（計数・予想D の解決）**: h 奇数なら計 (q+1)/3 個（型A 1 + 型B (q−2)/3）、
h 偶数なら 0 個。よって存在 ⟺ h 奇数 [PROVED]。

**副産物（max_u(4) 記録値）**: q=64: 60、q=128: 126=q−2（有限実測、bookkeeping）。

## 事前登録表（検証前に確定させる値）

| q | h | 外部チャート c（代表） | 平行四辺形総数 | 型A | 型B |
|---|---|---|---|---|---|
| 2 | 1 | 1 | 1 | 1 | 0 |
| 4 | 2 | 2 | 0 | 0 | 0 |
| 8 | 3 | 1 | 3 | 1 | 2 |
| 16 | 4 | 8 | 0 | 0 | 0 |
| 32 | 5 | 1 | 11 | 1 | 10 |
| 64 | 6 | 32 | 0 | 0 | 0 |
| 128 | 7 | 1 | 43 | 1 | 42 |
| 256 | 8 | 32 | 0 | 0 | 0 |
| 512 | 9 | 1 | 171 | 1 | 170 |
| 1024 | 10 | 128 | 0 | 0 | 0 |
| 2048 | 11 | 1 | 683 | 1 | 682 |

(q≤32 は全 external chart で同値、64/128 は 2 chart 検査。ψ 軌道数と σ 全列挙は q≤2048。)

## 検証方法（事前登録）

1. probe_k1442.js（決定的、SEED=73006 未使用）: P1 ブルートフォース 4-subset
   完全列挙（直接 PG 幾何、q≤128）、P2 ψ 軌道検証（order 3・不動点なし・軌道数、q≤2048）、
   P3 σ 全数列挙（q≤2048）、P4 max_u(4)。出力 out/probe_k1442.json。
2. verify_k1442.py（独立検証器、probe と一切コードを共有しない: GF は桁ごと
   多項式演算、幾何は辞書ベース、軌道は置換合成、恒等式は GF(2)[x,b] 辞書多項式）:
   V1 ブルートフォース再計算、V2/V3 軌道・σ、V4 ρ(ψ(x))=ρ(x) 恒等式、
   V5 Frobenius 判定式、V6 不動点、V7 対称式条件 (I)(II)、V8 型A、
   V9 max_u(4)、V10 probe JSON 十字検査。全チェック OK かつ 2 走 byte 同一を要求。
3. PROOF.md: 型分類（K4 1-因子分解）、(I)(II) の導出、ψ³=id（Cayley–Hamilton）、
   h 偶奇の trace 論法、限界と開示を記載。

## 開示

- 本宣言の前に draft（draft_probe.js / draft_probe2.js / identity_test.js）と
  probe・verifier の実装・実行を済ませた（宣言前実行の開示）。すべて決定的で、
  上記の値は宣言前実行に一致する。並走セッションの重複を避けるため、
  宣言時点で K1442 item・同名 log・同名 experiment kit が main に存在しないことを確認済み。
- 開発中に代数誤り 2 件（x² 項と x³ 係数の混同、σ の算術誤り）が混入したが、
  独立検証で検出・修正済み。詳細は kit の PROOF.md §6 に開示する。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費・nodes/wall は bookkeeping。
