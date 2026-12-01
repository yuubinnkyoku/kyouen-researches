# 2026-12-01 K1493 — translation 軌道の BigInt 厳密検証 (h=5..40) と double 精度バグ

## 経緯

K1491 kit の帰属スクリプト整備中に、六変換閉包の素朴な double 実装
`a*b % n` の精度限界を特定した。

## 発見 1: double 精度バグ (h >= 27)

- 積 a*b が 2^53 を超える n >= 2^26.5 から `a*b % n` は丸め誤差。
- 実測: double 版が h=28 で orbit(2)「サイズ 5」・orbit(2^5)「サイズ 8」を
  報告 (S3 軌道は高々 6 なので artifact)・具体例 x=268435453 の (x−1)/x が
  2 でなく 4 を返す。
- K1486 検証節の「h<=30 は 2^h < 2^53 で double 正確」は根拠として誤り
  (積が問題) → K1486 item に erratum 追記。

## 発見 2: BigInt 再検証で K1486 出版値は無事

BigInt 全面書き直し (初版は自作 gcd を誤実装し全 FAIL したため廃棄・
正しい Euclid 法で再実装) の結果:

- **h=5..40 全偶奇で軌道構造 4 主張 (merge・disjoint・サイズ 3/6・union 公式)
  ALL_OK**。
- h=28 → 33・h=30 → 21 は K1486 出版値と精確一致 → 値の erratum 不要。
- double 版は h=5..27 で BigInt 版と完全一致 (境界 n < 2^26.5 を実測)。

## 発見 3: N(h) 公式は奇数 h にも成立 (h=5..39 計算確認)

K1486 の N(h) = 3+6(φ(h)/2−1) が奇数 h でも同一構造で成立
(K1491 の h=13→33・h=15→21 translation センサスとも整合)。
有限検証であり全称主張ではない (K1493 item に区別明記)。

## 出版

- K1493 item 新設。K1486 item に拡張節・erratum 追記。
- K1491 kit に bigint_translation_check.js と out/bigint_translation_check.txt
  (正確版) を収録。double 版 oddh_translation_check.js とその出力は
  精度限界の実測証拠として併録。

## 運用 lesson (共通)

- n > 2^26 の整数論計算は今後 BigInt 必須 (double は不可)。
- sandbox の nohup 系バックグラウンド実行は foreground コマンド実行中以外
  CPU が進まず idle 区間で kill される (前回実測) → 長時間実行は foreground
  300 秒分割 1 本道。K29 完全国勢調査は長期レーンへ。

## 標準 11×11 の状況 (verdict 不消費)

標準 11×11 空盤 (19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class) は本作業では未着手・全時点 UNKNOWN。
