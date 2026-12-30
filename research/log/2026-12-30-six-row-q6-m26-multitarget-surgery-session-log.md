# 2026-12-30 (6,6) 6x26 マルチターゲット two-edit surgery — session log (高速レーン)

単一オーナー宣言: [2026-12-30-six-row-q6-m26-multitarget-surgery-declaration](2026-12-30-six-row-q6-m26-multitarget-surgery-declaration.md)
（宣言時 HEAD `99568197`・宣言 commit `0b2252a0`）。実験キット:
[six-row-q6-m26-multitarget-surgery-20261230](../experiments/six-row-q6-m26-multitarget-surgery-20261230/)
（commit `68cfc321`）。K item: K8193。

## 経緯

1. compaction 再開セッション。当初計画は K1217 残作業「6x26 の分解掃引」のうち
   single-target two-edit surgery（種 = 6x25 class{2} witness・T=(25,2)）だった。
2. **重複防止確認で 2026-11-27 出版済み**を発見
   （`six-row-q6-m26-two-edit-surgery-20261127`・836,890/0/0・宣言・kit・csv note は完備）。
   ただし **K item への昇格が未実施**（K1217 の残作業記述も stale）。
   → 本セッションは (a) 別系統実装（7行 m=31 エンジン系統の移植）による独立再現、
   (b) ターゲット固定なし（マルチターゲット）への方法拡張、を新規作業とした。
3. (a) 移植エンジン `surgery_engine.py` は出版 7x31 m=31 記録を完全再現
   （2,140,633/1/1・R={(19,2),(25,4)}→A={(27,2),(29,4)}）し、6x26 single-target も
   出版どおり 836,890/0/0（T-curve c4=3 c3=3）。
4. (b) マルチターゲット engine `surgery_multi.py`: 出版 single-target 手術の完全遮断
   場合分けを任意個の未遮断セルに一般化。出版 witness 全4種 × 6x25/6x26 両盤 = 8走査
   25,218,864 最終状態、**0 safe-maximal**（局所的負・不在主張でない）。
   観測: 移植 witness の未遮断セルは「追加列ごと1個・欠損行」、m=25 witness は自盤でも
   2編集 isolated。
5. 検証電池: r=1 fast/naive 全数交差・1/2石移動損傷からの再発見陽性対照（各1件・正しいR/A）・
   決定性 8/8 byte 同一・method-disjoint 独立検証器 1,915/1,915 棄却再確認 + U census 8/8・
   tamper fail-loud（78,992 spurious）。
6. 出版: 宣言 →（公式記録 run 再実行）→ kit 67ファイル + MANIFEST → K8193 + K1217
   更新履歴 + csv (6,6) 行 note + 本ログ。

## 正直な開示

- 宣言前予備実行（器材・較正・予備列挙・対照）は宣言文に開示済み。公式記録 run
  （較正・8主走査・決定性・spotcheck・tamper・unit・陽性対照）はすべて宣言 commit
  `0b2252a0` の後に実行（2026-12-30T20:16-20:21Z）。
- 11-27 出版の single-target 結果は本キットが代替しない（`surgery-m26.json` は独立再現）。
- 11-27 結果の K item 昇格ギャップは、K8193 が同結果を併録（relations + 本文 +
  別系統再現）し、K1217 更新履歴が 11-27 kit を明示参照することで埋めた。
- verdict 不消費。11x11 空盤・二石 root・第三手・S2・closure class は全時点 UNKNOWN。
  check.py/build.py 未実行（PC 到達不可・標準開示）。

## 次の実行可能課題

1. 6x26 の 3編集 surgery（c=2 曲線の k=3 場合分けが必要・候補 ~10^8 で純 Python では重い。
   bitset/naive チャンク分割か 6x26 側の構造的枝刈りが先）。
2. 6x26 SAT レーン（class{1}・minpos-REST・multidef・deep-deficiency）は各宣言所有者
   セッション停滞中。takeover は単一オーナー規約に従い別セッションで判断。
3. (6,7) 6x23 前線: 12-29 SA kit の次課題（E=1 壁の未遮断セル分布・pruned r=3 surgery）。
