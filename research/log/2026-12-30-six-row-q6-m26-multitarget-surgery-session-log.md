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

## 追加セッション（自己盤スキャン・同日 20:26Z 以降）

7. 成果1出版後、m=25 isolation の普遍性を検証するため残り3種（6x23 anchor・6x24
   class{1}/{2}）の自盤 two-edit スキャンを実行したところ **witness を発見**
   （6x23: 6件・6x24 c1: 4件・6x24 c2: 1件・計11件・全29石行欠損）。
8. 新規性判定: 11件は pairwise 非合同（canon4/D4）。K0815 `w66_23.json` 8件・
   K0815 `extended.json` 4件（6x19/6x21/6x22 拡張 witness）・出版4 seed の
   合計16石リストと0一致（fetch して機械照合）。K0815 第6弾の第9合同類
   （6x23・rows 4,5,5,5,5,5・石リスト未出版）は欠損行軌道 {0,5} vs {1,4}/{2,3}
   で合同排除。K0808-K0811 歴史 witness（m=8..21）は石リスト未取得で未照合（開示）。
9. 正直性のため親宣言（全4種×6x25/6x26）の範囲外の自盤3構成について追加宣言
   `c7e48a84`（HEAD 1808c37b 時点）を出版し、予備走査の witness 発見を開示した上で
   公式 run を再実行（3構成×2走・全て予備走査と byte 同一・run1/run2 byte 同一）。
10. 公式検証電池: from-scratch 検証器 `verify_witness_fromscratch.py`
    （method-disjoint・Fraction・全三点組 census）で 17/17 — 11 witness PASS
    （safe maxCurve=5・maximal・29石・行欠損）+ 出版4 seed 陽性対照 PASS +
    陰性対照（1石除去→非極大 11未遮断・1石追加→非安全 6石曲線）FAIL-as-expected。
    合同照合 `congruence_check.py` を公式実行（congruence-selfboard.json）。
11. 出版: kit へ30ファイル追加（自己盤 output 6+11+2・ref 2・scripts 2・logs 7）+
    README/MANIFEST 更新（96ファイル）→ K8193 更新（観測2修正・自己盤節・更新履歴）+
    csv (6,6) note 追記 + 本ログ追記。境界不変（M_{6,6} ∈ [26,495]・前線 6x26）。
    witness census は 6x23 ≥16 合同類・6x24 ≥7 合同類に増加。
    構造観察: 自盤 two-edit witness 密度は前線へ単調希薄化（6/4/1/0）。

## 追加セッション2（新11 witness の 6x25/6x26 レイヤー・同日 20:34Z 以降）

12. 新11 witness を種として 6x26 前線の two-edit レイヤーを走査（予備: 11走査・
    3,304,086 候補/走査・計 36,344,946 状態）→ **完全負・safe-maximal 0**。6x25 も同様
    （11走査・計 33,006,930 状態）。6x26 witness 不発（M_{6,6} ≥ 27 ならず）。
13. 追加宣言2 `98588e55`（HEAD 4ae84fd3 時点）を出版（予備全負を開示）後、公式 run
    22構成×2走（決定性 byte 同一・予備と byte 同一・候補数閉形式一致・safe 0・witness 0）。
14. 検証: method-disjoint spotcheck（U census 22/22 MATCH・棄却サンプル 1,903/1,903
    再確認・0見逃し・rate 4e-5・サンプリングが主 JSON に非影響を byte 同一で確認）。
15. 出版: kit output/layer2 66ファイル + logs/layer2 44 + spotcheck-layer2.log →
    README 節追加・MANIFEST 207ファイル → K8193（帰結強化・レイヤー節・更新履歴）+
    csv (6,6) note 追記 + 本ログ。
    **既知15種の two-edit 層は両盤で閉鎖**（30走査・94,570,740 状態・局所的負）。
16. **〔訂正〕** engine の `safe` カウンタは `safe_and_max` 合格数（safe-maximal の数）で
    あり、safe だが非極大の配置は数えない。項15の「safe すら 0」「安全ゲートで全滅」は誤読 —
    純除去435候補/走査（a=0）は自明に safe で、移植盤（U ≠ ∅）では除去が U を遮断できず
    決して極大にならない。レイヤーの witness-free 性の内容は a ≥ 1 候補に集中する。
    主結果（両盤で safe-maximal 0・レイヤー閉鎖・境界不変）は影響なし。README・K8193・
    csv・本ログを同日訂正済み（追加宣言2 `98588e55` の文面は一次記録として保持）。
17. **〔追加宣言3: 歴史合同照合の閉鎖〕** 項16の訂正コミット（`47ee350b`）出版後、項15で開示した
    「K0808-K0811 歴史 witness 未照合」ギャップを閉鎖。出版座標のある歴史 (6,6) witness は10件
    （K0808 m=15・K0809 m=16・K0810 m=17/19・K0811 弾1 m=15/17/18/19/20・弾2 m=21・全29石）。
    新検証器（石ペア直線走査 + 3点円の 4x4 行列式→3x3 厳密整数判定・極大性は (q-1)石曲線の
    遮断判定）で10/10 from-scratch 再検証 PASS・新11件も三度目の独立検証 PASS。
    合同照合（translation+D4 正準形）: 新11件 vs 歴史10件 **0/110**・seed4件 vs 歴史 **0/40**・
    歴史 pairwise 10類・新 pairwise 11類。座標未出版の K0808 m=8..14 は span 境界で排除
    （m≤14 は span_x≤13・span_y≤5 < 17 ≤ 新11件の span_x）。**新11件の新規性が出版 (6,6)
    記録全体（K0808-K0811・K0815・前線 seed）に対して確定**。sd（D4×平行移動の最小対称差）は
    全対 26..32（≥13 石移動）。追加観察: 歴史記録の m=15/17/19 には各≥2つの非合同類があり、
    K0811 の制御「K0808 一致」は石数一致の意（座標同一ではなく、歴史記録に誤りなし）。
    決定性 2走 byte 同一・合同/検証の陽性陰性制御全 PASS。verdict 不消費・不在主張なし・
    境界不変（M_{6,6} ∈ [26,495]・前線 6x26）。kit `output/historical-congruence/` に
    スクリプト・入力（出所付き）・結果・ログを出版。
18. **〔追加宣言4 `ad6aedf5`: 2-hop census + 6x26 全配置レイヤー〕** 追加宣言3出版後、
    (a) 新11 witness の自盤 two-edit 近傍11走査（各 2,437,566/2,711,790 候補・8s/走査）で
    **289 witness 発見** → 合同類に集約し **6x23: 127類（既知7類全再発見 + 新120類）・
    6x24: 8類（6/7再発見 + 新2類）**。122新 witness は全件 from-scratch 検証 PASS（122/122）・
    参照34正準形（K0815 12+歴史10+既知15）と衝突 0・span 17..21/21..22（m≤14 span 排除論も適用可）・
    欠損行は 6x23 全120件が行1。(b) 既知15種の 6x26 全 minx 配置（出版 shift-0 を除く85構成・
    鏡映は盤対称性で冗長）の two-edit 近傍は **85/85 完全負**（safe-maximal 0・witness 0・
    280,847,310 状態・U census パターン違反 0・U サイズ 1..7）。出版15走査と合わせ
    **全配置（対称性除き完全・100配置）で 6x26 witness-free**（330,408,600 状態）。
    6x23 witness census ≥ 16類 → **≥ 127類**、6x24 ≥ 7類 → **≥ 9類**（2-hop 到達圏内の下界・
    閉包ではない）。追加宣言1の「密度希薄化 6/4/1/0」は 1-hop 限定の観察だったと修正
    （m=25 の自盤 1-hop 隔離は不変）。宣言出版後に公式 run を実施し予備と **192/192 byte 同一**。
    verdict 不消費・不在主張なし・境界不変（M_{6,6} ∈ [26,495]・前線 6x26）。
    次回候補: 122新 witness の 6x26 移植走査（前線攻撃の自然な継続）・3-hop census。
