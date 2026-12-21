---
id: K1577
title: "f=2 パターン死の構造: dead-forcing 符号規則（命題 R・証明つき十分条件: ns-on 座標 d が 4|d〔GSPLIT は d 偶数〕または p≡3 (mod 4) 素因子を持てば繊維は QR(M) を含まない）は必要条件ではなく、starvation 死（off-condition 合流で on-coset 内の平方元が全滅・最小例 k=4 NPGL pattern 010・繊維 {5}）が 1187/2432 を占める。予想 L（素局所性）: 死んだパターンには必ず witness 素数 p | M（繊維全類が p 部分で非平方）が存在する — k=4..36 両側 2432/2432 で成立・0 件の選択衝突死。K1581 (w102 定理 LDC・D) により全称証明・解決"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w100, f2-death-structure, prime-locality-conjecture]
relations:
  - type: depends_on
    target: K1576
    note: "QR-fiber 規準（定理 Q）の枠組みで死ぬパターン（繊維が QR(M) と交わらない f=1 パターン）を定義し、その構造を解析する。"
  - type: related
    target: K1575
    note: "f=3 cube-fiber では死ぬパターンの全列挙で減少量と過不足なく一致した（K1575）。f=2 では死亡機構が forcing（符号による自明死）と starvation（off-condition 合流）の 2 種に分かれ、後者が予想 L の対象。"
  - type: related
    target: K1581
    note: "予想 L (素局所性) は K1581 (定理 LDC・定理 D) により全称証明・解決された。"
artifacts:
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/proof.md
    role: proof
    note: "§2 命題 R の証明と starvation 反例（k=4 NPGL 010・on-coset {1,5} の平方元 1 が off-condition A₃ で除外）・§3 予想 L の定式化・witness 分布・per-k 内訳。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_qrfiber.txt
    role: data
    note: "死んだパターン 2432 個（k=4..36 両側）の全列挙: forcing 1245 + starvation 1187・prime-locality 2432/2432・alive 例外 0・starvation 死の witness 素数つき全リスト。per-k 内訳: k=29 は forcing 0（ns 類 {29}・29≡1 (mod 4) で forcing 不可）で 30/54 死が全 starvation・k=36 NPGL は 48/48 全 forcing（ns 類が 3≡3 (mod 4) を含む）。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/w100.js
    role: verifier
    note: "qrfiber モード: 繊維ごとの QR 交わり判定・dead-forcing 判定・witness 素数（Euler 規準・2-adic 平方判定 r≡1 (mod 2^m)）・prime-locality 集計。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/proof.md
    role: proof
    note: "§6 定理 L (素局所性) の全称証明 (定理 LDC・定理 D 経由)。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/outputs/w102_ldc_4_100.txt
    role: data
    note: "k=4..100 両側の LDC 検証 (非 forcing 9,729 で LDC と QR ground truth 完全一致)・飢餓 witness 分布 2:4092・3:3324・5:974。"
---

## 命題

1. **命題 R（dead-forcing 符号規則・証明つき十分条件・全称）**: f=1 パターン P の ns-on 座標 d
   （NPGL: 繊維内の全 r で r ≡ −1 (mod d)、GSPLIT: r ≡ −1 (mod 2d)）が
   [NPGL: 4 | d] または [d の奇素因子に p ≡ 3 (mod 4) がある]、
   [GSPLIT: d 偶数] または [同じ奇素条件] を満たすなら、P の繊維は QR(M) を含まない（f=2 死）。
   証明: r ≡ −1 (mod 4) は (Z/M)* の平方元（≡ 1 (mod 4)）と排他、
   r ≡ −1 (mod p)（p ≡ 3 mod 4）は Euler 規準で非平方（実験 proof.md §2）。
   機械確認: alive なパターンで dead-forcing 座標を持つものは k=4..36 両側で 0 件（規則の健全性）。
2. **規則は必要条件ではない（反例の系統的列挙）**: 死んだパターン 2432 個のうち 1187 個は
   dead-forcing 座標を持たない（**starvation 死**: on-coset 内の平方元が off-condition の合流で全滅）。
   最小例: k=4 NPGL pattern 010・繊維 = {5} mod 12（on-coset {1,5} の平方元 1 が off-condition A₃ で除外）。
   witness 分布（starvation 死）: 2 単独 450・3 単独 341・{2,3} 246・5 単独 54・{2,5} 41・{3,5} 31・{2,3,5} 24。
3. **定理 L（素局所性・K1581 で全称証明）**: 繊維が QR(M) を含まないなら、ある単一素数 p | M が存在して
   繊維の全類が p 部分で非平方（witness 素数）。対偶: 各素数ごとに「p 部分で平方な繊維要素」があれば
   大域的平方元が繊維内に存在する。k=4..36 両側 2432/2432 で成立（0 件の選択衝突死）。
   全称証明は K1581 (w102) で完了: 死 ⟺ forcing ∨ tw3 ∨ tw2 ∨ tw5 (定理 D) と命題 W より全ての死は witness を持つ。

## 根拠

実験 `research/experiments/w100-f2-outofsample-k2936-20261203/`（qrfiber モード・全列挙）。
命題 R は全称証明つき。予想 L は K1581 (w102) で全称証明・解決された（有限検証 k=4..36 でも成立）。
一般の CSP 的設定では選択衝突死があり得るが、パターン繊維構造 (補題 U・B・C の標準局所選択) がそれを排除する。

## 限界・次の課題

- 予想 L は K1581 (w102 定理 LDC・定理 D) で全称証明・解決。f=2 崩壊数の計算は
  平方列挙なしのパターン条件判定 (forcing ∨ tw3 ∨ tw2 ∨ tw5) に帰着した。
- starvation 死の構造化も K1581 で完了: 非 forcing 死 ⟺ キラー円筒 ∨ 5 衝突 (定理 LDC)。
  残る空白は witness-5 ∧ 5 ∤ k (K1581 定理 C (iii)・k ≤ 160 で発生 0)。
