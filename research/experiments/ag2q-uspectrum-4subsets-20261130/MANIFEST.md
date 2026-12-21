# MANIFEST — ag2q-uspectrum-4subsets-20261130 (K1444)

日付: 2026-11-30 / レーン: 高速レーン（共円 AG(2,q) 基礎理論）

## 内容

正規形 hyperoval H = {P(t)=(t²,t,1)}∪{INF,N} のチャート（external / tangent /
conic-secant）における 4 点部分集合の決定方向数 u のスペクトル。

- 定理 A [PROVEN・全称]: tangent: u ∈ {3,6}。
- 定理 B [PROVEN・全称]: conic-secant: u ∈ {3,5,6}（u=4 構造的不在）。
- 定理 C [PROVEN・全称]: max_u(4) = tangent q−2（全 h）、secant q−2（h 偶数）/
  q−4（h 奇数 q≥8、u=5 構成で昇格）。
- 補題 L [PROVEN・全称]: external 方向ラベル λ のスカラー簡約。
- 観察 D [EXHAUSTIVE q≤64 + CONJECTURE]: external も u=4 不在;
  external h 奇数 max_u(4)=q−2 は PROVEN（K1442 経由）。

## ハッシュ（出版時点）

```
6a7aae2ed9b804f999108f1ba5449c19040c63c4c6593e58cfb9f1b8af1b0050  probe_k1444.js
78c378db91ca84ab4c76fafca6f0f9249886047646359f9fefae432ba6c1b26e  verify_k1444.py
5f8126b2bada8d902314c91931acd070ba24316bf8d3e74a76cb7a0d21f36212  PROOF.md
4ed9001c08c0fe738852b1c4b96dd0663be30995154c6daf1304ae968fbfa349  README.md
1e05f5703f9e5c6f46aa7b4a1c43690410bc0ccff053d87f95cd9c40eff92399  fresh_run.sh
86aaada3b40e0d2f753113cf6d7eda09c4be5493a2f3801983d221538c34713c  out/probe_k1444.json
4eb2bd538f76cc510b50d9523fd32a3134fa64396bda99a38dab47f2bb8d65c7  out/verify_k1444.json
```

## 検証プロトコル

- probe: 決定的（SEED 73006 記録・未使用）、2 走 byte 同一を確認済み。
- verifier: 独立実装（桁ごと多項式環 GF、行簡約交点、別 brute、
  probe 出力 cell-by-cell 突合）。ALL_OK、2 走 byte 同一。
- fresh_run.sh: クリーン環境での再実行手順（両方の ALL_OK と FRESH-RUN OK）。

## 実行範囲の明確化（過大主張回避）

- 全称定理は A・B・C・L のみ。証明は PROOF.md（手証明 + 方向公式 D1–D4 の
  K1443 機械照合に依存）。
- external の u=4 不在は有限（q≤64、うち全 chart は q≤16）+ CONJECTURE。
  保証された言明は観察として PROOF.md §4 に明示。
- max_u(4)（K1441 記法）= q+1 − min u(S)。標準 11×11 空盤の
  verdict は全時点 UNKNOWN・本項で不消費。
