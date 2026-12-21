# 2026-12-01 K1494 — translation 軌道構造定理の全称証明 (h ≥ 3・偶奇無関係)

## 概要

K1493 の BigInt 検証で確認した構造を一般化し、K1486 の主張 1–5 および
K1493 の奇数 h 拡張を**全称定理として証明**した (有限実験 → 予想 → 全称証明
→ 独立機械検証、の高速レーン完結パターン)。

## 定理

h ≥ 3, n = 2^h − 1。translation 2^i (gcd(i,h)=1) の六変換 (S3) 軌道は
orbit(2) = {2, 1/2, −1} のみサイズ 3・他はサイズ 6・逆元類ごとに disjoint・
N(h) = 3 + 6(φ(h)/2 − 1)。偶奇無関係。

## 証明の鍵

- 補題 A (−1 ∉ ⟨2⟩): 2^r + 1 < 2^h − 1。位数 3 元の固定点 (x³ ≡ −1) が
  translation に現れないことを一括して排除。
- 補題 B (2^a + 2^b ≡ 1 ⟺ a=b=h−1) と補題 C (六変換値の 2 べき完全分類):
  m ∈ {−1,0,1} 場合分け + 2-adic 付値のみの初等論。
- 固定点解析: 位数 2 元の固定点は ±1, 1/2, 2 → i ∈ {1, h−1} のみ固定。
- 補題 C は軌道交差 g'^{−1}g(2^i) = 2^j にも適用でき disjointness が従う。

## 検証

proof_check.js (BigInt) が補題 A/B/C と定理帰結を h=3..40 で ALL_OK
(out/proof_check.txt)。証明自体は初等一般論で h に上限なし。

## 出版

- K1494 item 新設。K1486/K1493 item に昇格節追記。kit に
  proof_translation_orbit_theorem.md・proof_check.js・out/proof_check.txt
  を収録、README に追記。
- これにより K1486 の N(h) は「計算事実」から「定理」へ。予想E
  (census と translation の一致) は別主張として残存 (h=5..16 計算支持)。

## 標準 11×11 の状況 (verdict 不消費)

標準 11×11 空盤 (19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class) は本作業では未着手・全時点 UNKNOWN。
