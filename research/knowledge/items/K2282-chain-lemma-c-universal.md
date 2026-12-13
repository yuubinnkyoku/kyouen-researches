---
id: K2282
title: "s0放物線モーメント曲線 Lemma C: G/G2/H 全族 witness への全称構成チェーン（右階段＋左exit抜け＋穴カスケード、長さ G:x+p+q / G2:x₁+x₂+p+q / H:p+x₁）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, witness-chain]
aliases: [lemma-c, universal-chain-lemma, constructive-chain-lemma]
relations:
  - type: depends_on
    target: K2281
    note: "G/G2/H 族の定義（remove/add 集合・inc 恒等式・有効条件）と census手順を土台に使用"
  - type: generalizes
    target: K2277
    note: "定理W′（F(p,q) 構成チェーン）は Lemma C の x=1 特殊例 F(p,q)=G(p,q,1) として包含（チェーンレベル一致を確認）"
  - type: related
    target: K2278
    note: "census BFS の単位交換規則（ブロック底 x→x−1・頂 y→y+1・和保存・norm単調増）がチェーン合法性の基準"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-chain-lemma-1615z-20261213
    role: experiment-kit
    note: "Lemma C 機械検証 V0..V6・J/K/L/M/N 族検査・μ₃₆延伸のスクリプト11本とログ4本・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-chain-lemma-1615z-20261213/scripts/chain_universal_check.py
    role: verifier
    note: "V0 構造296レジスタ / V1 全有効パラメータ16524 / V2 96861 / V3 3000 / V4 絶対座標×repo canonical一致 / V5 BFS一致 / V6 増分分解"
---

# Lemma C: 全称構成チェーン補題

## 1. 主張（proved・全称）

d=2m 中間レジスタ（s₀ = m mod 4m）、W = candidate(2m, m)（相対座標
A = 0、hole H = k = m、B = 4m = 2d）。単位交換 = ブロック底 x → x−1
またはブロック頂 y → y+1（和保存・norm 厳密増加）。このとき:

**G(p,q,x)**（p ≠ q ≥ 1, x ≥ 1, 2x+p+q < k, s = x+p+q）の witness
remove {A, A+x, H−s} → add {A−p, A−q, H} には長さ s の合法チェーンがある:

1. exit 0 → −q（q 手: 0→−1→…→−q、毎回底抜け）
2. exit 1 → −p（1+p 手: 1→0→−1→…→−p、浅抜け）
3. 穴カスケード（x−1 手: 2→1, 3→2, …, x→x−1）で穴 {0,1} → {0,x}
4. 右階段（s 手: k−1→k, k−2→k−1, …, k−s→k−s+1）

**G2(p,q;x₁,x₂)**（1 ≤ x₁ < x₂, x₁+x₂+p+q+x₂ < k, s = x₁+x₂+p+q）:
同様に exit 0 → −q、exit 1 → −p、二重穴カスケード
（x₂−1 手で 2..x₂ を1下げ、x₁ 手で 1..x₁ を1下げ、穴 {0,1} → {x₁,x₂}）、
右階段 s 手。長さ s。

**H(p;x₁)**（p ≥ 1, x₁ ≥ 0, 2x₁+p ≤ k, p+x₁ ≥ 2, L = p+x₁）:
exit 0 → −p（p 手）、穴カスケード（x₁ 手、穴 {0} → {x₁}）、
右階段 L−1 手 + B → B+1（1 手）。長さ L。

各ステップは合法な単位交換で、部分和は s₀ 保存、norm は厳密に増加する
（各ステップ増分は正）。チェーン長は 1530z の BFS 観測長
（G: x+p+q / G2: x₁+x₂+p+q / H: p+x₁）と一致する。

**系**: 定理W′（K2277）の F(p,q) チェーンは x=1 特殊例
（穴カスケードが空）で、Lemma C に包含される。

## 2. 証明の構造

構成的証明: 各ステップの操作対象（ブロック底/頂の位置）はパラメータの
みの陽函数であり、合法性（ブロック構造の保存・和保存・norm 増分 > 0）は
各族の inc 恒等式（K2281 A1・A-自由）のステップ分割として陽に計算できる。
増分の総和が族 inc と一致することは V6（ステップ増分分解）で機械確認。

## 3. 機械検証（ALL PASS・`chain_universal_check.py`）

- **V0**: 構造検査、296レジスタ（m = 5..300）。
- **V1**: 全有効パラメータでのチェーン合法性・増分総和一致、
  16524チェーン（m = 5..30、相対座標）。
- **V2**: 深域 box、96861チェーン（m = 31..120, params ≤ 8）。
- **V3**: 大 m ランダム有効パラメータ、3000チェーン（m = 121..300）。
- **V4**: 絶対座標変換（A = min(W)）後の witness が repo canonical_witness
  （`s0_minnorm_theorem.py` candidate）と一致、224チェーン×16標本点。
- **V5**: BFS（cap 16m, m=58）の親ポインタから復元したチェーンと
  Lemma C 構成チェーンが一致、8/8（G(1,2,2), G(1,2,3), G2(1,2;1,2),
  G(1,3,2), H(1;2), H(2;1), H(3;0), G(2,3,2)）。
- **V6**: ステップ増分分解（m=58, 13族員）: 全ステップ正増分・
  総和 = 族 inc。

## 4. 限界と今後

- Lemma C は「witness への到達可能性」を構成で示す。census の
  「cap 以下に他値なし」（完全性）は別問題で K2281/K2283 の
  有限列挙・非干渉に依存する。
- J/K/L/M/N 族（K2283）にも同様の構成チェーンが存在する
  （VJ3/VL3 box 検証）が、本項では G/G2/H のみを主張する。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane慣例。generated 領域には触れていない）。
