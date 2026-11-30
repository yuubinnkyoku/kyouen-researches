# K1442 完了 — 正規形外部チャート平行四辺形の完全分類（宣言 56e37a8e の実行結果）

日付: 2026-11-30
対応宣言: research/log/2026-11-30-ag2q-external-parallelogram-K1442-declaration.md (commit 56e37a8e, HEAD pin 7ff06deb)
kit commit: 9fb312dd (research/experiments/ag2q-regular-external-parallelogram-classification-20261130/)

## 結果

事前登録表との偏差: **ゼロ**（全 q・全セルで一致）。

- 定理（分類）: 型A {P(b),P(b+1),INF,N} (b²+b=c+1) と型B ψ_c 3-軌道
  {P(y),P(ψy),P(ψ²y),N} (ψ_c(y)=(by+c)/(y+b+1)) のみ。有限4点・有限3点+INF は不可。
- 計数: h 奇数 (q+1)/3（型A 1 + 型B (q−2)/3）、h 偶数 0。**K1441 予想D 解決 [PROVED]**。
- ブルートフォース全列挙 q≤128（q≤32 は全 external chart、64/128 は 2 chart ずつ）:
  q=2:1, 4:0, 8:3, 16:0, 32:11, 64:0, 128:43。witness の型A/B 内訳も 1+(q−2)/3 で一致。
- ψ 軌道 census・σ 全数列挙 q≤2048: 512:171, 1024:0, 2048:683。
  ψ_c は order 3・fixed-point-free（全 q で orderOK=true, fixedPts=0）。
- max_u(4) 記録: q=64: 60、q=128: 126=q−2（bookkeeping、全称主張なし）。

## 検証

- probe_k1442.js: 6 checks 全 true（allBruteMatchesPsi, allSigmaMatchPsi,
  allPsiOrder3, allPsiFixedFree, evenHAllZero, oddHSigmaFormula）、2 走 byte 同一
  （out/probe_k1442.json sha256 92efdea406d060562af921c15d4a70049487763858db2e8ec7526f841953810a）。
- verify_k1442.py（独立実装: 桁ごと GF・辞書幾何・置換軌道・GF(2)[x,b] 恒等式）:
  V1..V10 計 56 checks ALL OK、0 FAIL、2 走出力 byte 同一
  （sha256 360bd49a2e5573d62481dcd2c3ea43ea745c647cffd6a9d15a23bc64c5e859b7）。
  V4 ρ(ψ(x))=ρ(x)・V5 Frobenius 判定式は GF(2)[x,b] 上の直接展開で確認。
- fresh_run.sh: probe 再実行で JSON byte 同一 + verifier ALL OK。

## 昇格・更新

- K1441 予想D → [PROVED]（K1441 item 更新: title・alias・relations・残務）。
- 新 item: research/knowledge/items/K1442-regular-external-parallelogram-classification.md
  （kind: theorem, status: proven）。
- 残務（次回候補）: 予想B (2t−3 則) の一般証明（h 偶数 t=4 の前提が強化された）、
  LS・monomial への型分類拡張、内部チャートの平行四辺形分類、
  max_u(4) q=64:60 の構造的位置づけ。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
全時点 UNKNOWN・verdict 不消費・nodes/wall は bookkeeping。
