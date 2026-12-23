---
id: K1183
title: "3×m・q=4: witness band m=4..23・m=24..52 は witness-free（P(24..52)・P(46)..P(51) は第三者xcheck済み・P(52) は第3次セッション退避計数との一致つき再測定で確定） — M_{3,4} ∈ [24, 69]（不確定幅 53..68・53..59 は並走claim済み出版待ち）"
kind: proposition
status: computed
topics: [rectangles, maximal-safe, variants]
aliases: []
relations:
- type: depends_on
  target: K0024
  note: "十分長さ T_{3,4} = min(A,B) = 69 が上界 69 を与える（引用値）"
- type: depends_on
  target: K0318
  note: "packing 境界の q=4 での非改善 d1=C(2,3)=0・cross_cost=C(2,2)-1=0・U_{3,4}=69=old_T（正本スクリプトの独立実行で確認・引用値）"
- type: depends_on
  target: K1177
  note: "band-sweep 解釈規約・def-mode 符号化（sat.js md5 0cc6021a…, sat2.js md5 282ae832…・w 代入のみ）・witness 2/3系統検証プロトコル"
- type: generalizes
  target: K0071
  note: "3行固定幅 q≤5 家族（M_{3,5}=12, M_{3,6}=9）の q=4 メンバーの band 確立"
artifacts:
- path: research/experiments/three-row-q4-frontier-20261121/README.md
  role: proof
  note: "主張・band 表・row-split 部分問題の健全性・検証プロトコル・レジューム（単一オーナー宣言 72fdd106 レーン・2026-11-21）"
- path: research/experiments/three-row-q4-frontier-20261121/output/records.jsonl
  role: data
  note: "67レコード: 24 SAT (m=4..23 band〔m=23 は中央行系 wit_3x23_4 と外側行系 wit_3x23_outer_4 の両 witness・2系統検証 PASS〕+ 較正 sat3 kex=2 piece + m=23 (2,3,3) 外側 piece + V鏡像交差 (3,3,2)) + 35 UNSAT (m=24 行和63分割 16 piece〔決定打 (2,3,3) 2,671,271 conflicts〕+ m=23 外側分割 17 piece + 交差符号化 2件) + 8 INDET プローブ (m=23 plain/lexH/row0-lexH, m=24 plain/row1-lexH/row1-lexHV/row0-lexH, m=25 plain・cap下 conflicts 参考値)。全分割ピースは第二環境で conflicts bit-exact 再検証済み"
- path: research/experiments/three-row-q4-frontier-20261121/output/brute_3x4_4.json
  role: data
  note: "m=4..8 完全分類（brute_3x{4..8}_4.json・安全集合全列挙に基づく極大・欠損台帳・第三独立系）"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/verify34.py
  role: verifier
  note: "独立 witness 検証器（K0318 curve_key 幾何・安全/極大/欠損の計数意味論）"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/brute34.py
  role: verifier
  note: "安全集合枝刈り全列挙と極大分類（小盤 m<=8）"
- path: research/experiments/three-row-q4-frontier-20261121/output/partition_closure.json
  role: data
  note: "m=24 63-triple / m=23 外側 48-triple の完全被覆台帳（各 triple を殺す piece と conflicts・pending/uncovered 0・exactly-once）"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/sat3.js
  role: verifier
  note: "row-k 分割 piece 符号器（rowfixed-kex: 不足行の石数を厳密に固定・sat2.js 正本に依存）"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/sat4.js
  role: verifier
  note: "row-sum 分割 piece 符号器（rspec: 3行の石数完全指定・V不変性の機械検査つき）"
- path: research/experiments/three-row-q4-frontier-20261121/scripts/parity_lemmas.py
  role: verifier
  note: "S/X/Y 被覆円パリティ補題（有限剰余証明・machine-complete）+ witness 794円交差検査"
- path: research/experiments/three-row-q4-frontier-20261121/output/wit_3x23_outer_4.witness.json
  role: data
  note: "m=23 外側行欠損 witness (2,3,3)型 8石 rows [2,3,3]・両系統検証 PASS（part4/5 で出版済み・本項目は台帳完結のため再掲）"
- path: research/experiments/three-row-q4-m25-partition-20261128/README.md
  role: proof
  note: "P(25) SAT 行和分割独立確認の主張・台帳・leftmost-column 分割治具・開示（2026-11-28・単一オーナー宣言 02307f675）"
- path: research/experiments/three-row-q4-m25-partition-20261128/output/m25_partition_closure.json
  role: data
  note: "m=25 63-triple 完全被覆台帳（row-k 4 + row-sum 10 + 分割25片x2・decided 63 / pending 0 / uncovered 0・SAT 0）"
- path: research/experiments/three-row-q4-m25-partition-20261128/output/records_m25.jsonl
  role: data
  note: "全64ピース台帳（conflicts・CNF md5・分割片明細）・較正含む"
- path: research/experiments/three-row-q4-m25-partition-20261128/scripts/split_piece.py
  role: verifier
  note: "leftmost-column 分割治具（欠損行最左石の列で row-sum CNF を25片に完備分割）・m>=26 掃引でも再利用可"
- path: research/experiments/three-row-q4-m26-partition-20261128/README.md
  role: proof
  note: "P(26) SAT 行和分割独立確認の主張・台帳・m=25 kit との差分記述（2026-11-28・単一オーナー宣言 02307f675 継続実行）"
- path: research/experiments/three-row-q4-m26-partition-20261128/output/m26_partition_closure.json
  role: data
  note: "m=26 63-triple 完全被覆台帳（decided 63 / pending 0 / uncovered 0・SAT 0）・全ピース合計 6,538,493 conflicts"
- path: research/experiments/three-row-q4-m27-partition-20261128/README.md
  role: proof
  note: "P(27) SAT 行和分割独立確認の主張・台帳・m=26 kit との差分記述（2026-11-28・継続単一オーナー宣言 65e22558・出版は ddbe1392、2026-11-28 の8コミット修復で kit 全ファイル byte 検証済み）"
- path: research/experiments/three-row-q4-m27-partition-20261128/output/m27_partition_closure.json
  role: data
  note: "m=27 63-triple 完全被覆台帳（decided 63 / pending 0 / uncovered 0・SAT 0）・全ピース合計 7,236,053 conflicts"
- path: research/experiments/three-row-q4-m28-partition-20261128/README.md
  role: proof
  note: "P(28) SAT 行和分割独立確認の主張・台帳・m=26 との比較（2026-11-28・継続単一オーナー宣言 cfcdffde）"
- path: research/experiments/three-row-q4-m28-partition-20261128/output/m28_partition_closure.json
  role: data
  note: "m=28 63-triple 完全被覆台帳（decided 63 / pending 0 / uncovered 0・SAT 0）・全ピース合計 8,381,193 conflicts"
- path: research/experiments/three-row-q4-m28-partition-20261128/output/records_m28.jsonl
  role: data
  note: "m=28 台帳（row-k 4 + row-sum 10 + (3,2,3)/(2,3,3) leftmost-column 28分割x2・全 UNSAT）・決定性2件含む"
- path: research/experiments/three-row-q4-m29-partition-20261128/README.md
  role: proof
  note: "P(29) SAT 行和分割独立確認の主張・台帳・m=28 との比較（2026-11-28・継続単一オーナー宣言 400f7e86）"
- path: research/experiments/three-row-q4-m29-partition-20261128/output/m29_partition_closure.json
  role: data
  note: "m=29 63-triple 完全被覆台帳（decided 63 / pending 0 / uncovered 0・SAT 0）・全ピース合計 8,915,494 conflicts"
- path: research/experiments/three-row-q4-m29-partition-20261128/output/records_m29.jsonl
  role: data
  note: "m=29 台帳（row-k 4 + row-sum 10 + (3,2,3)/(2,3,3) leftmost-column 29分割x2・全 UNSAT）・決定性2件含む"
- path: research/experiments/three-row-q4-m26-partition-20261128/scripts/partition_closure_3row.py
  role: verifier
  note: "閉包検査の一般化版（board_tag 引数化・m25 台帳で等価再生成を確認）"
- path: research/log/2026-11-21-three-row-q4-frontier.md
  role: log
  note: "セッション log（census 交差検証・band 構成・row-split による m=23 判定・境界 INDET・verify34.py 初版バグと修正）"
- path: research/experiments/three-row-q4-enumeration-20261121/README.md
  role: proof
  note: "独立第二方法（列挙閉包・SAT 非依存）: 63プロファイル完全分割（family 9 / fast 13 / lemma 41）の主張表・検証チェーン・再現手順（単一オーナー宣言 7b5bdfec レーン・2026-11-21）"
- path: research/experiments/three-row-q4-enumeration-20261121/output/crossval_summary.json
  role: data
  note: "列挙閉包検証チェーン総括 (overall PASS): dx34 direct ≡ brute m=4..8 全プロファイル一致・fast ≡ direct m=4..12 mismatch 0・wsearch ≡ brute family 15実行一致・m=23 witness 陽性対照（先行出版 wit_3x23_outer_4 と byte-exact 再発見・2系統検証 PASS）・補題キル ↔ 全数列挙 矛盾 0"
- path: research/experiments/three-row-q4-enumeration-20261121/output/family_sweep_23_27.jsonl
  role: data
  note: "family (3,3,a) 9プロファイル構造完全探索: m=23 陽性対照（witness 再発見）・m=24..27 × Y∈{0,1,2} 全 0 witness"
- path: research/experiments/three-row-q4-enumeration-20261121/output/dx_sweep_24_27.jsonl
  role: data
  note: "fast 13プロファイル（(3,a,b) 置換 + (2,2,2)）: m=24..27 全 count 0（52/52）"
- path: research/experiments/three-row-q4-enumeration-20261121/output/closure_check_13_27.jsonl
  role: data
  note: "crossing-supply 補題による lemma 41プロファイル算術キル台帳（D(m)=Σ(m−rᵢ) > 2·nDef·C(k,3)・m≥22 で41/41・m=4..12 で全数列挙と矛盾 0 を validate）"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/family_sweep_28_31.jsonl
  role: data
  note: "ext28plus 拡張: m=28..31 family (m,Y) 集計12行（chunk ia 区間リスト・configs/safe/deep 和・a0/a1/a2 全0）"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/dx_sweep_28_31.jsonl
  role: data
  note: "ext28plus 拡張: fast 13プロファイル × m=28..31 全 count 0（52行）"
- path: research/experiments/three-row-q4-enumeration-20261121/output/ext28plus/crossval_summary_ext28_31.json
  role: data
  note: "ext28plus 検証総括: 分割完全性（ia 区間 exactly-once・configs 和 C(m,3)²）・family/fast 全0・閉包 41/41・m=23 陽性対照一致の全検査 PASS（同一 dir の agg_chunks.py が生成）"
- path: research/log/2026-11-21-three-row-q4-enumeration-m28-single-owner-note.md
  role: log
  note: "m≥28 拡張の単一オーナー宣言（2026-11-21T08:38Z・宣言時 HEAD f57060f8・出版 commit e9c3cd86・受入条件5項目）"
- path: research/log/2026-11-21-three-row-q4-m28ext-session-log.md
  role: log
  note: "ext28plus セッション log（掃引実行記録・chunk 集計・運用教訓・次課題 m≥32 治具拡張）"
- path: research/experiments/three-row-q4-enumeration-20261121/scripts/wsearch34.js
  role: verifier
  note: "family (3,3,a) 円表構造完全探索器（md5 526cf1c3・最終正本 commit 01ac240c）"
- path: research/experiments/three-row-q4-enumeration-20261121/scripts/dx34.js
  role: verifier
  note: "def-mode 列挙器 direct/fast（md5 b02235a9・fast は family・(3,a,b)・(2,2,2) を circle-class 表で厳密処理・selftest m=4..12 で direct == fast）"
- path: research/experiments/three-row-q4-m32plus-20261213/README.md
  role: proof
  note: "P(32) 列挙閉包の主張・治具（pinned 最小パッチ wsearch34p.js + 2語マスク移植 wsearch34x.js）・較正チェーン・限界の開示（2026-12-13・単一オーナー宣言 61e64f14・0625z fast lane）"
- path: research/experiments/three-row-q4-m32plus-20261213/output/agg_32.json
  role: data
  note: "m=32 集計: family 9/9 zero（各チャンク configs 24,601,600・safe 20,128,710・分割 exactly-once OK）・fast 13/13 zero（pinned==xword 交叉一致）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/experiments/three-row-q4-m32plus-20261213/scripts/wsearch34x.js
  role: verifier
  note: "2語 (lo,hi) int32 マスク移植版（m≤63）・fast222 t7 テーブルはオンザフライ化（値は同一）・m≥33 掃引の治具"
- path: research/experiments/three-row-q4-m33plus-20261215/README.md
  role: proof
  note: "P(33) 列挙閉包の主張・治具（2語エンジン単独・m≥33 適応版集計器 agg_m33plus.py）・較正・環境リセット2回の開示（2026-12-15・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m33plus-20261215/output/agg_33.json
  role: data
  note: "m=33 集計: family 9/9 zero（各チャンク configs 3,720,992・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/experiments/three-row-q4-m33plus-20261215/scripts/agg_m33plus.py
  role: verifier
  note: "m≥33 適応版集計器（fast 13 を 2語エンジン単独で検証・pinned 交叉は m≤32 較正系譜で担保と開示）"
- path: research/log/2026-12-15-three-row-q4-m33plus-session-log.md
  role: log
  note: "m=33 セッション log（環境リセット2回からの再構築・再掃引・較正・出版記録・残課題 m=34..68）"
- path: research/experiments/three-row-q4-m34plus-20261215/README.md
  role: proof
  note: "P(34) 列挙閉包の主張・治具（m33plus 出版版と byte-identical・agg_m33plus.py は引数34でそのまま動作）・較正・実行記録（2026-12-15・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m34plus-20261215/output/agg_34.json
  role: data
  note: "m=34 集計: family 9/9 zero（各チャンク configs 4,476,032 = 748·5984・safe 29,669,840/(m,Y)・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-15-three-row-q4-m34plus-session-log.md
  role: log
  note: "m=34 セッション log（再構築・掃引・較正・出版記録・残課題 m=35..68）"
- path: research/experiments/three-row-q4-m35plus-20261215/README.md
  role: proof
  note: "P(35) 列挙閉包の主張・治具（m34plus 出版版と byte-identical・agg_m33plus.py は引数35でそのまま動作）・較正・実行記録と実行時間/deep 計数の観察（2026-12-15・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m35plus-20261215/output/agg_35.json
  role: data
  note: "m=35 集計: family 9/9 zero（各(m,Y) configs 42,837,025 = 6545²・safe 35,697,926・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-15-three-row-q4-m35plus-session-log.md
  role: log
  note: "m=35 セッション log（m=34 出版に引き続き同一セッション・掃引・観察・出版記録・残課題 m=36..68）"
- path: research/experiments/three-row-q4-m36plus-20261215/README.md
  role: proof
  note: "P(36) 列挙閉包の主張・治具（m35plus 出版版と byte-identical・agg_m33plus.py は引数36でそのまま動作）・環境リセット1回の開示・較正・実行記録（2026-12-15・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m36plus-20261215/output/agg_36.json
  role: data
  note: "m=36 集計: family 9/9 zero（各(m,Y) configs 50,979,600 = 7140²・safe 42,712,794・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-15-three-row-q4-m36plus-session-log.md
  role: log
  note: "m=36 セッション log（m=34/35 出版に引き続き同一セッション・環境リセット1回から再構築・再掃引・出版記録・残課題 m=37..68）"
- path: research/experiments/three-row-q4-m37plus-20261216/README.md
  role: proof
  note: "P(37) 列挙閉包の主張・治具（m36plus 出版版と byte-identical・agg_m33plus.py は引数37でそのまま動作）・fast 補完完了の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m37plus-20261216/output/agg_37.json
  role: data
  note: "m=37 集計: family 9/9 zero（各(m,Y) configs 60,372,900 = 7770²・safe 50,840,790・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m37plus-session-log.md
  role: log
  note: "m=37 セッション log（m=34/35/36 出版に引き続き同一セッション・fast 補完の開示・出版記録・残課題 m=38..68）"
- path: research/experiments/three-row-q4-m38plus-20261216/README.md
  role: proof
  note: "P(38) 列挙閉包の主張・治具（m37plus 出版版と byte-identical・agg_m33plus.py は引数38でそのまま動作）・fast 全13プロファイル手動分割実行の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m38plus-20261216/output/agg_38.json
  role: data
  note: "m=38 集計: family 9/9 zero（各(m,Y) configs 71,166,096 = 8436²・safe 60,217,638・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m38plus-session-log.md
  role: log
  note: "m=38 セッション log（m=34..37 出版に引き続き同一セッション・fast 分割実行の定型化・出版記録・残課題 m=39..68）"
- path: research/experiments/three-row-q4-m39plus-20261216/README.md
  role: proof
  note: "P(39) 列挙閉包の主張・治具（m38plus 出版版と byte-identical・agg_m33plus.py は引数39でそのまま動作）・fast 全13プロファイル手動分割実行と driver 内蔵 agg_m32plus 呼び出しエラーの手動補完の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行）"
- path: research/experiments/three-row-q4-m39plus-20261216/output/agg_39.json
  role: data
  note: "m=39 集計: family 9/9 zero（各(m,Y) configs 83,521,321 = 9139²・safe 70,993,626・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m39plus-session-log.md
  role: log
  note: "m=39 セッション log（m=38 出版後の新セッションでワークディレクトリを GitHub 出版版から再構築・fast 分割実行の定型継続・出版記録・残課題 m=40..68）"
- path: research/experiments/three-row-q4-m40plus-20261216/README.md
  role: proof
  note: "P(40) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数40でそのまま動作）・fast 全13プロファイル手動分割実行（重量プロファイルの300秒上限超過に伴うバックグラウンド2並列実行+検証後追記の拡張）と driver 内蔵 agg_m32plus 呼び出しの正常実行の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit ffc7b655）"
- path: research/experiments/three-row-q4-m40plus-20261216/output/agg_40.json
  role: data
  note: "m=40 集計: family 9/9 zero（各(m,Y) configs 97,614,400 = 9880²・safe 83,329,554・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m40plus-session-log.md
  role: log
  note: "m=40 セッション log（m=39 出版後の新セッションでワークディレクトリを GitHub 出版版から再構築・先行claim・fast 分割実行のバックグラウンド拡張・出版記録・残課題 m=41..68）"
- path: research/experiments/three-row-q4-m41plus-20261216/README.md
  role: proof
  note: "P(41) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数41でそのまま動作）・fast 全13プロファイル手動分割実行（重量3プロファイルは300秒上限内に復帰）と driver 3回呼び出しの resume 形状の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit b585bbc1）"
- path: research/experiments/three-row-q4-m41plus-20261216/output/agg_41.json
  role: data
  note: "m=41 集計: family 9/9 zero（各(m,Y) configs 113,635,600 = 10660²・safe 97,402,500・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m41plus-session-log.md
  role: log
  note: "m=41 セッション log（m=40 出版後の新セッションでワークディレクトリを GitHub 出版版から再構築・先行claim・fast 分割実行・出版記録・残課題 m=42..68〔m=42 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m42plus-20261216/README.md
  role: proof
  note: "P(42) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数42でそのまま動作）・fast 全13プロファイル手動分割実行（重量2プロファイルの300秒上限超過に伴うバックグラウンド2並列実行+テンポラリ検証後の追記）と driver 内蔵 agg_m32plus 呼び出しの正常実行・環境リセット1回と運用事故2件の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit c5e25532）"
- path: research/experiments/three-row-q4-m42plus-20261216/output/agg_42.json
  role: data
  note: "m=42 集計: family 9/9 zero（各(m,Y) configs 131,790,400 = 11480²・safe 113,401,246・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m42plus-session-log.md
  role: log
  note: "m=42 セッション log（P(40) 出版の0055z継続セッション・先行claim・fast 分割実行のバックグラウンド定型・ターン境界での環境リセットと運用事故2件の開示・出版記録・残課題 m=43..68〔m=43 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m43plus-20261216/README.md
  role: proof
  note: "P(43) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数43でそのまま動作）・driver 内蔵 fast ループ完走と第1イテレーション外部死の手動補完・冗長バックグラウンド実行の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit aefdbdb4）"
- path: research/experiments/three-row-q4-m43plus-20261216/output/agg_43.json
  role: data
  note: "m=43 集計: family 9/9 zero（各(m,Y) configs 152,300,281 = 12341²・safe 131,532,674・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m43plus-session-log.md
  role: log
  note: "m=43 セッション log（m=41 出版の0115z継続セッション・先行claim・driver 内蔵ループ完走とプロセス管理の失敗/回復の開示・出版記録・残課題 m=44..68〔m=44 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m44plus-20261216/README.md
  role: proof
  note: "P(44) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数44でそのまま動作）・fast 全13プロファイル手動分割実行（重量3プロファイルの setsid 背景3並列実行+テンポラリ検証後の組立）と driver resume 形状・バックグラウンド生存制約の特定と回避の開示・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit a426ace5）"
- path: research/experiments/three-row-q4-m44plus-20261216/output/agg_44.json
  role: data
  note: "m=44 集計: family 9/9 zero（各(m,Y) configs 175,403,536 = 13244²・safe 152,016,620・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m44plus-session-log.md
  role: log
  note: "m=44 セッション log（P(42) 出版の0055z継続セッションの第2継続・先行claim・バックグラウンド kill 制約の特定と setsid 回避・出版記録・残課題 m=45..68〔m=45 は並走claim済み・m=46 は本セッションclaim済み〕）"
- path: research/experiments/three-row-q4-m45plus-20261216/README.md
  role: proof
  note: "P(45) 列挙閉包の主張・治具（m39plus 出版版と byte-identical・agg_m33plus.py は引数45でそのまま動作）・環境リセット後のワークディレクトリ再構築と較正やり直し・driver setsid 起動による内蔵 fast ループ単独完走・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit c4090dea）"
- path: research/experiments/three-row-q4-m45plus-20261216/output/agg_45.json
  role: data
  note: "m=45 集計: family 9/9 zero（各(m,Y) configs 201,356,100 = 14190²・safe 175,092,932・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m45plus-session-log.md
  role: log
  note: "m=45 セッション log（m=41/m=43 出版の0115z継続セッション・先行claim・環境リセットとプロセス消失からの setsid 回復・出版記録・残課題 m=46..68〔m=46 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m50plus-20261216/README.md
  role: proof
  note: "P(50) 列挙閉包の主張・治具（m45plus 出版版と byte-identical・agg_m33plus.py は引数50でそのまま動作）・driver setsid 起動による内蔵 fast ループ単独完走（重量3プロファイルは各 ms≈640,274-651,205 で300秒bash上限超過の開示）・deep 計数ゼロ到達の観察・較正・実行記録（2026-12-16・0625z fast lane 継続実行・先行claim commit 989fce41）"
- path: research/experiments/three-row-q4-m50plus-20261216/output/agg_50.json
  role: data
  note: "m=50 集計: family 9/9 zero（各(m,Y) configs 384,160,000 = 19600²・safe 338,964,984・deep 0・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m50plus-session-log.md
  role: log
  note: "m=50 セッション log（0455z fast lane・先行claim 989fce41・m=46..49 は並走claim済みのため重複回避し m=50 のみ対象・出版記録・残課題 m=46..49・51..68〔46..49・51 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m46plus-20261216/README.md
  role: proof
  note: "P(46) 列挙閉包の主張・治具（m50plus 出版版と byte-identical・agg_m33plus.py は引数46でそのまま動作）・orphan reclaim の開示（先行claim f07db183 02:32:44Z が3時間43分沈黙・b13 precedent・reclaim claim 141255d9・claim-before-measure）・driver setsid 起動による内蔵 fast ループ単独完走（重量3プロファイルは各 ms=341,588-349,357 で300秒bash上限超過の開示）・deep 計数 Y0/Y2 ゼロ到達・Y1=80 の観察・較正・実行記録（2026-12-16・0615z fast lane）"
- path: research/experiments/three-row-q4-m46plus-20261216/output/agg_46.json
  role: data
  note: "m=46 集計: family 9/9 zero（各(m,Y) configs 230,432,400 = 15180²・safe 201,015,738・deep Y0=0/Y1=80/Y2=0・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m46plus-session-log.md
  role: log
  note: "m=46 セッション log（0615z fast lane・orphan reclaim claim 141255d9〔先行claim f07db183 の3時間43分沈黙に対する b13 precedent・claim時刻と沈黙時間の開示〕・出版記録・残課題 m=47..49・52..68〔47..49 と 52..54 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m48plus-20261216/README.md
  role: proof
  note: "P(48) 列挙閉包の主張・治具（m50plus/m46plus 出版版と byte-identical・agg_m33plus.py は引数48でそのまま動作）・orphan reclaim の開示（先行claim 2d3c2a1e 04:01:17Z が沈黙・claim文書の沈黙記載3時間06分は実時計20分過大誤りとして訂正開示〔reclaim 時点の実測2時間47分〕・b13 precedent・reclaim claim af45d36a・claim-before-measure）・第1実行は07:18Z環境リセットで消失し sha256 検証済みローカルコピーから再構築・較正からやり直した開示・driver setsid 起動による内蔵 fast ループ単独完走（重量3プロファイルは各 ms=470,691-478,774 で300秒bash上限超過の開示）・deep 計数 全Y ゼロ（m=46 の Y1 残存 80 が m=48 で消滅）の観察・較正・実行記録（2026-12-16・0615z fast lane）"
- path: research/experiments/three-row-q4-m48plus-20261216/output/agg_48.json
  role: data
  note: "m=48 集計: family 9/9 zero（各(m,Y) configs 299,151,616 = 17296²・safe 262,521,064・deep 全Y=0・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m48plus-session-log.md
  role: log
  note: "m=48 セッション log（0615z fast lane・orphan reclaim claim af45d36a〔先行claim 2d3c2a1e の沈黙に対する b13 precedent・claim時刻と沈黙時間の開示・claim文書の沈黙記載誤りの訂正開示〕・第1実行の環境リセット消失と再構築の記録・出版記録・残課題 m=47・49・52..68〔47 と 49 と 52..54 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m49plus-20261216/README.md
  role: proof
  note: "P(49) 列挙閉包の主張・治具（m51plus 出版版と byte-identical・agg_m33plus.py は引数49でそのまま動作）・orphan reclaim の開示（先行claim 843d615b 04:04:22Z が3時間42分沈黙・b13 precedent・reclaim claim d2d68633・claim-before-measure）・2ワーカープール+setsid 完走（本環境は cgroup 1コアクォータのため wall ms は単独換算の約2倍の開示・重量3プロファイルは各 ≈653-676s CPU）・deep 計数 Y1 もゼロ到達の観察・較正・実行記録（2026-12-16・0738z fast lane）"
- path: research/experiments/three-row-q4-m49plus-20261216/output/agg_49.json
  role: data
  note: "m=49 集計: family 9/9 zero（各(m,Y) configs 339,443,776 = 18424²・safe 298,711,320・deep 全Y=0・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・verdict WITNESS-FREE (P(49) established)・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-16-three-row-q4-m49plus-session-log.md
  role: log
  note: "m=49 セッション log（0738z fast lane・orphan reclaim claim d2d68633〔先行claim 843d615b の3時間42分沈黙に対する b13 precedent・claim時刻と沈黙時間の開示〕・出版記録・残課題 m=47・52..68〔47 と 52..54 は並走claim済み〕）"
- path: research/experiments/three-row-q4-m52plus-20261218/README.md
  role: proof
  note: "P(52) 列挙閉包の主張・治具（m51plus 出版系譜と byte-identical・agg_m33plus.py は引数52でそのまま動作）・第4次 orphan reclaim の開示（原claim a6a7f26f 05:51:46Z→reclaim1 8769796→reclaim2 2ae3917f→reclaim3 9432bbd7〔2026-12-18 0640z・掃引2回実行後に125時間沈黙・fast 3プロファイルと family 24チャンクのみ退避〕に対する b13 precedent reclaim claim 5a92a4d3・claim-before-measure）・本セッション内の環境リセット1回（~14:16Z・進捗push済みrawからのresumable復旧・較正再実施）の開示・2ワーカープール+setsid 完走（重量3プロファイルは wall ms=1,489,983-1,973,625・cgroup 1コアクォータ）・較正・実行記録（2026-12-23・1303z fast lane）"
- path: research/experiments/three-row-q4-m52plus-20261218/output/agg_52.json
  role: data
  note: "m=52 集計: family 9/9 zero（各(m,Y) configs 488,410,000 = 22100²・safe 433,118,600・deep 0・分割 exactly-once OK）・fast 13/13 zero（2語エンジン単独）・closure 41/41 killed・verdict WITNESS-FREE (P(52) established)・MANIFEST-sha256 で全ファイル pin"
- path: research/log/2026-12-23-three-row-q4-m52-reclaim4-session-log-1303z.md
  role: log
  note: "m=52 第4次 reclaim セッション log（1303z fast lane・claim chain 4世代の各時刻と沈黙時間の開示・第3次部分結果との計数一致・環境リセット復旧記録・出版記録・残課題 m=53..68〔53..59 は並走claim済み〕）"
scope: "'有限機械検証: (SAT 側・kissat 4.0.4 linux-amd64 md5 3a5eba830aa6008a604fcc9bbe99a325) 3×m q=4 幅 4..23 の def-mode SAT 判定と witness、幅 4..8 の全数分類、9幅の census 2実装一致、m=24 の行和63分割全滅による witness-free 判定（較正1件含む35分割ピースは第二環境 bit-exact 再検証）。(列挙閉包側・SAT 非依存) 63プロファイル完全分割（family 9: wsearch34.js 構造完全探索 / fast 13: dx34.js circle-class 列挙 / lemma 41: crossing-supply 算術キル）で m=24..27 を掃引し全て witness-free: P(25), P(26), P(27) はこちらの方法のみで確定・P(24) は両方法で一致。ext28plus 拡張（同一 pin scripts・m=30/31 は A-side chunk 分割・集計器 agg_chunks.py が区間の exactly-once 分割〔configs 和 = C(m,3)²〕を機械検査）で m=28..31 も掃引し全て witness-free: P(28), P(29), P(30), P(31) は列挙閉包のみで確定。m=32 は 2026-12-13 に列挙閉包（three-row-q4-m32plus-20261213・pinned 最小パッチ版 wsearch34p と 2語マスク移植版 wsearch34x の交叉一致・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(32)）。m=33 は 2026-12-15 に列挙閉包（three-row-q4-m33plus-20261215・2語エンジン単独〔pinned は m≥33 で原理的に実行不能〕・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(33)）。m=34 は 2026-12-15 に列挙閉包（three-row-q4-m34plus-20261215・2語エンジン単独〔pinned は m≥33 で原理的に実行不能〕・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(34)）。m=35 は 2026-12-15 に列挙閉包（three-row-q4-m35plus-20261215・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(35)）。m=36 は 2026-12-15 に列挙閉包（three-row-q4-m36plus-20261215・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(36)）。m=37 は 2026-12-16 に列挙閉包（three-row-q4-m37plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(37)）。m=38 は 2026-12-16 に列挙閉包（three-row-q4-m38plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(38)）。m=39 は 2026-12-16 に列挙閉包（three-row-q4-m39plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(39)）。m=40 は 2026-12-16 に列挙閉包（three-row-q4-m40plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(40)）。m=41 は 2026-12-16 に列挙閉包（three-row-q4-m41plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(41)）。m=42 は 2026-12-16 に列挙閉包（three-row-q4-m42plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(42)）。m=43 は 2026-12-16 に列挙閉包（three-row-q4-m43plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(43)）。m=44 は 2026-12-16 に列挙閉包（three-row-q4-m44plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(44)）。m=45 は 2026-12-16 に列挙閉包（three-row-q4-m45plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(45)）。m=50 は 2026-12-16 に列挙閉包（three-row-q4-m50plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(50)）。m=46 は 2026-12-16 に列挙閉包（three-row-q4-m46plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査・orphan reclaim: 先行claim f07db183 の3時間43分沈黙に対する b13 precedent reclaim 141255d9）で掃引され witness-free（P(46)）。m=48 は 2026-12-16 に列挙閉包（three-row-q4-m48plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査・orphan reclaim: 先行claim 2d3c2a1e の沈黙〔claim文書の沈黙記載3時間06分は実時計20分過大誤りとして訂正開示〕に対する b13 precedent reclaim af45d36a）で掃引され witness-free（P(48)・追記22）。m=49 は 2026-12-16 に列挙閉包（three-row-q4-m49plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査・orphan reclaim: 先行claim 843d615b の3時間42分沈黙に対する b13 precedent reclaim d2d68633）で掃引され witness-free（P(49)・追記23）。m=51 は 2026-12-16 に列挙閉包（three-row-q4-m51plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査）で掃引され witness-free（P(51)・追記20）。m=47 は 2026-12-16 に列挙閉包（three-row-q4-m47plus-20261216・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査・第3次 orphan reclaim: 原claim 17483c42→reclaim1 ac94178d→reclaim2 b3fac54 の沈黙に対する b13 precedent reclaim 717659bc）で掃引され witness-free（P(47)・追記26・第三者xcheckは追記27）。m=52 は 2026-12-23 に列挙閉包（three-row-q4-m52plus-20261218・2語エンジン単独・family 9/9・fast 13/13・lemma 41/41 全 zero/killed・分割完全性機械検査・第4次 orphan reclaim: 原claim a6a7f26f→reclaim1 8769796→reclaim2 2ae3917f→reclaim3 9432bbd7〔125時間沈黙・部分退避のみ〕に対する b13 precedent reclaim 5a92a4d3）で掃引され witness-free（P(52)・追記29）。m=53..68 は未掃引であり一切主張しない（53..58 は並走 claim 済み・出版待ち）。上界 69 は K0024 引用。標準 11×11 空盤等には無関係。P(25) は 2026-11-28 に SAT 行和分割（m25-partition kit・row-k 4 + row-sum 12〔うち (3,2,3)/(2,3,3) は leftmost-column 25分割〕で全63 triple UNSAT・closure pending/uncovered 0・較正 bit-exact）で独立再確認され 2方法一致。P(26) も 2026-11-28 に同一の SAT 行和分割（m26-partition kit・(3,2,3)/(2,3,3) は leftmost-column 26分割・全63 triple UNSAT・closure pending/uncovered 0）で独立再確認され 2方法一致。P(28) も 2026-11-28 に同一の SAT 行和分割（m28-partition kit・(3,2,3)/(2,3,3) は leftmost-column 28分割・全63 triple UNSAT・closure pending/uncovered 0・決定性代表2件 bit-exact）で独立再確認され 2方法一致。P(27) も 2026-11-28 に同一の SAT 行和分割（m27-partition kit・(3,2,3)/(2,3,3) は leftmost-column 27分割・全63 triple UNSAT・closure pending/uncovered 0）で独立再確認され 2方法一致。P(24..28) の5幅はすべて両方法一致。'"
evidence: "'SAT 側: 各幅の判定は決定論的 kissat run・witness は 2系統独立検証 (sat.js verifyConfig + verify34.py・21/21 PASS〔中央行系20+外側行系1・witness 794円の独立交差検査は parity_lemmas.py で機械確認〕)・m=4..8 では独立全数列挙 (brute34.py) が欠損極大の存在件数まで一致。m=23 は中央行系 row-split と外側行系行和分割の両面で判定。census は JS/Python 2実装で 9幅 byte-identical。UNSAT 側: m=24 の行和63分割 ({0..3}^3 ∖ (3,3,3)) は row-k piece (sat3) 4件 + row-sum piece (sat4) 12件の計16件で exactly-once 被覆 (partition_closure.py 機械検査・pending/uncovered 0) し全 UNSAT・決定打は (2,3,3) rs=2,671,271 conflicts。全35分割ピース+較正1件は第二環境で CNF 再生成・kissat 再実行され conflicts が出版台帳と bit-exact 一致・交差符号化 (m=24 lexH-only 再判定 x2 UNSAT・m=23 V鏡像 rspec (3,3,2) 交差で同一 witness 型再現) で verdict 一致。S/X/Y パリティ補題は有限剰余列挙で機械完証明・被覆円家族 identity は exact-rational 2,124 checks 0 mismatch。列挙閉包側: m=24..27 で fast 52/52 count 0・family 12掃引 0 witness・lemma 41/41 算術キル(m≥22)。検証チェーン (crossval_summary.json overall PASS): dx34 direct ≡ brute34.py m=4..8 全プロファイル一致（def totals 182/674/1724/4607/11542）・fast ≡ direct m=4..12（selftest・mismatch 0）・wsearch34 ≡ brute family 15実行一致・m=23 陽性対照 witness は sat.js verifyConfig + witness_check.py (整数行列式) の2系統 PASS かつ先行出版 wit_3x23_outer_4 と石集合 byte-exact 再発見・補題キル台帳は m=4..12 全数列挙と矛盾 0。ext28plus: family 12掃引（m=28/29 は全域1実行・m=30 は2chunk・m=31 は3chunk・a 計数 0・分割完全性は crossval_summary_ext28_31.json が全検査 PASS）・fast 52/52 count 0・閉包台帳 m=28..31 は41/41 closed・m=23 陽性対照は拡張環境でも同一 witness 2件（configs 3136441）を再発見して較正。m32plus: family 9/9 zero（3Y×3チャンク・configs 総和 221,414,400 = 9·C(32,3)²・agg_m32plus.py が exactly-once と pinned==xword fast 交叉を機械検査）・fast 13/13 zero・closure 41/41 closed・較正は m=23 対照・m=28 published 一致・selftest m=8/12・fast m=11/12 非零カウント一致。m33plus: family 9/9 zero（3Y×8チャンク・configs 総和 89,303,808 = 3·C(33,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独）・closure 41/41 closed・較正は m=23 陽性対照（witness 石集合含め published と一致）・selftest m=8。m34plus: family 9/9 zero（3Y×8チャンク・configs 総和 107,424,768 = 3·C(34,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独）・closure 41/41 closed・較正は m=23 陽性対照（witness 石集合含め published と一致）・selftest m=8。m35plus: family 9/9 zero（3Y×8チャンク・configs 総和 128,511,075 = 3·C(35,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m36plus: family 9/9 zero（3Y×8チャンク・configs 総和 152,938,800 = 3·C(36,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独）・closure 41/41 closed・較正は環境リセット後再実施の m=23 陽性対照・selftest m=8。m37plus: family 9/9 zero（3Y×8チャンク・configs 総和 181,118,700 = 3·C(37,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・第13プロファイル(2,2,2)は300秒上限による12/13完了後に単独補完・exactly-once は jq 確認）・closure 41/41 closed・較正は同一セッション（リセット後再実施）の m=23 陽性対照・selftest m=8。m38plus: family 9/9 zero（3Y×8チャンク・configs 総和 213,498,288 = 3·C(38,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔driver 内蔵ループと同一コマンド〕・exactly-once は行数13と profiles13.txt 対応で確認）・closure 41/41 closed・較正は同一セッション（リセット後再実施）の m=23 陽性対照・selftest m=8。m39plus: family 9/9 zero（3Y×8チャンク・configs 総和 250,563,963 = 3·C(39,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔driver 内蔵ループと同一コマンド〕・exactly-once は行数13と profiles13.txt 対応で確認）・closure 41/41 closed・較正は同一セッション（ワークディレクトリ再構築後再実施）の m=23 陽性対照・selftest m=8。m40plus: family 9/9 zero（3Y×8チャンク・configs 総和 292,843,200 = 3·C(40,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔重量プロファイルは300秒bash上限超過のためバックグラウンド2並列実行+テンポラリ検証後の追記〕・exactly-once は行数13と profiles13.txt diff 一致で確認）・closure 41/41 closed・較正は同一セッション（ワークディレクトリ再構築後再実施）の m=23 陽性対照・selftest m=8・並走0100z実行との独立交叉検証成立（fe757a40・全計数一致）。m41plus: family 9/9 zero（3Y×8チャンク・configs 総和 340,906,800 = 3·C(41,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔重量3プロファイルは300秒上限内に復帰し1プロファイル/呼び出し〕・exactly-once は行数13と profiles13.txt 対応で確認）・closure 41/41 closed・較正は同一セッション（ワークディレクトリ再構築後再実施）の m=23 陽性対照・selftest m=8。m42plus: family 9/9 zero（3Y×8チャンク・configs 総和 395,371,200 = 3·C(42,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔重量2プロファイルは300秒bash上限超過のためバックグラウンド2並列実行+テンポラリ検証後の追記〕・exactly-once は行数13と profiles13.txt diff 一致で確認）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m43plus: family 9/9 zero（3Y×8チャンク・configs 総和 456,900,843 = 3·C(43,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・driver 内蔵ループ完走〔第1イテレーション(3,2,2)は外部死し同一プロファイルの並行手動実行の完全行で補完・最終13行は profiles13.txt と同一順序で機械検査〕）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m44plus: family 9/9 zero（3Y×8チャンク・configs 総和 526,210,608 = 3·C(44,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・全13プロファイル手動分割実行〔重量3プロファイルは bash 呼び出し境界でバックグラウンドが kill される本環境制約を setsid で回避し3並列背景実行+テンポラリ検証後に profiles13.txt と同一順序で組立〕・exactly-once は行数13と profiles13.txt diff 一致で確認）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m45plus: family 9/9 zero（3Y×8チャンク・configs 総和 604,068,300 = 3·C(45,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・driver 内蔵ループ完走〔setsid 起動・13プロファイル無中断〕・exactly-once は行数13と profiles13.txt との対応で確認）・closure 41/41 closed・較正は同一セッション（環境リセット後再実施）の m=23 陽性対照・selftest m=8。m50plus: family 9/9 zero（3Y×8チャンク・configs 総和 1,152,480,000 = 3·C(50,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・driver 内蔵ループ完走〔setsid 起動・13プロファイル無中断・重量3プロファイルは各 ms≈640,274-651,205 で300秒bash上限超過〕・exactly-once は行数13と profiles13.txt との対応で確認）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m46plus: family 9/9 zero（3Y×8チャンク・configs 総和 691,297,200 = 3·C(46,3)²・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・driver 内蔵ループ完走〔setsid 起動・13プロファイル無中断・重量3プロファイルは各 ms=341,588-349,357 で300秒bash上限超過〕・exactly-once は行数13と profiles13.txt との対応で確認）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m48plus: family 9/9 zero（3Y×8チャンク〔各2162・C(48,3)=17296〕・configs 総和 897,454,848 = 3·C(48,3)²・agg_m33plus.py が exactly-once を機械検査・deep 計数は全24チャンクで 0）・fast 13/13 zero（2語エンジン単独・driver 内蔵ループ完走〔setsid 起動・13プロファイル無中断・重量3プロファイルは各 ms=470,691-478,774 で300秒bash上限超過〕・exactly-once は行数13と profiles13.txt との対応で確認）・closure 41/41 closed・較正は同一セッション（第1実行は環境リセットで消失し再構築後に再実施）の m=23 陽性対照・selftest m=8。m49plus: family 9/9 zero（3Y×8チャンク〔各2303・C(49,3)=18424〕・configs 総和 1,018,331,328 = 3·C(49,3)²・agg_m33plus.py が exactly-once を機械検査・deep 計数は全24チャンクで 0〔Y1 残存の消滅を m=48 に続き確認〕）・fast 13/13 zero（2語エンジン単独・2ワーカープール+setsid 完走〔本環境は cgroup 1コアクォータ・重量3プロファイルは各 ≈653-676s CPU で wall ms は約2倍〕・exactly-once は行数13と profiles13.txt との対応で確認）・closure 41/41 closed・較正は同一セッションの m=23 陽性対照・selftest m=8。m52plus: family 9/9 zero（3Y×8チャンク・各(m,Y) configs 488,410,000 = 22100²・safe 433,118,600 が3Y同一〔行鏡映対称性〕・deep 全24チャンク 0・agg_m33plus.py が exactly-once を機械検査）・fast 13/13 zero（2語エンジン単独・sweep52.sh 2ワーカープール+setsid・重量3プロファイルは wall ms=1,489,983-1,973,625〔cgroup 1コアクォータ・300秒bash上限超過〕・exactly-once は行数13と profiles13.txt 同一順序で確認）・closure 41/41 closed（lemma_killed_at_m=41）・較正は環境リセット前後で2回実施の m=23 陽性対照（witness 石集合含め出版 control と一致）・selftest m=8・独立交叉検査 xcheck_m52.py ALL PASS（agg とは別経路: X1 タイリング exactly-once・configs 和・witness 計数・3Y safe 同一性 / X2 fast 13行順序 / X4 temp 13点個別検証 / X3 closure ledger）・family 24チャンクは第3次セッション（0640z・2026-12-18）の退避rawと全計数フィールド一致（第3の独立実行による決定性確認）・fast 重量3プロファイル（3,2,2/2,2,3/3,2,1）は第3次の退避値と count=0 一致・第3次が未完だった 2,3,2・軽量9プロファイル・closure・agg は本セッションが初完走。'"
---

# 3×m・q=4 行欠損極大 witness band — M_{3,4} ∈ [24, 69]

## 主張

安定化長は M_{w,q} = least m0 such that P(m) for all m >= m0、
P(m) ⟺「3×m の全極大安全配置がちょうど (q−1)·3 = 9 石」（K1177 と同一の定式化）。

1. **witness band m ∈ {4,...,23}**: 各幅で行欠損（ある行 ≤ 2 石）かつ極大な安全配置が
   存在する（def-mode SAT・全幅決着・INDET 0）。witness 石数は m=4: 5・m=5: 6・
   m ≥ 6: 8（= 満容量−1・行型 (3,3,2) の置換）。**M_{3,4} ≥ 24。**
   m=4..22 は plain 符号化の定理的 CNF、**m=23 は不足行固定の row-split 部分問題**
   （--rowY=1・中央行欠損 + --lex=H・行を保存する列鏡映対称性との併用は健全・
   SAT 471,357 conflicts@106.83s）で判定。抽出 witness（8石・rows [3,2,3]）は
   plain board 上で sat.js verifyConfig (ok) + verify34.py (pass) を直接通るため、
   band 主張は witness 自身に立脚し部分問題の意味論には依存しない。
   m=23 の外側行系（行0欠損・(2,3,3)型 8石 rows [2,3,3]・wit_3x23_outer_4）も
   行和分割 sat4 (2,3,3) piece SAT（1,004,683 conflicts）で判定し、witness は
   両系統検証 PASS。**両行系とも m=23 まで witness が存在する。**
2. **m=24..40 は witness-free（P(24), …, P(40)）**: m=24 は行和分割（3行の石数 (a,b,c) ∈ {0..3}^3 ∖
   (3,3,3) の 63 triple を exactly-once に被覆）で掃引した。row-k piece（sat3・
   不足行の石数 k ∈ {0,1} を共有する 4 グループ ×(H,V鏡像)=4件〔rowY=1系2件+隣接
   行约束なしの対角鏡像2件〕…実際の構成は「いずれかの行が石数 ≤ 1」を殺す 4 piece
   ＋「各行 2..3 石かつ 3行和 ≠ 9」を rspec 完全指定で殺す 12 piece の 16 件で
   63 triple を exactly-once 被覆（partition_closure.py 台帳・pending/uncovered 0）。
   全 16 piece が UNSAT（決定打 (2,3,3) 2,671,271 conflicts@476s・V鏡像 (3,3,2)
   も同値）→ m=24 の 3×24 板に行欠損かつ極大な安全配置は存在しないことに加え、
   **SAT に依存しない独立の列挙閉包（第二方法）が m=24..27 全幅を確定した**
   〔three-row-q4-enumeration-20261121〕: 安全配置の各行各石数 ≤ 3（水平禁止曲線）より
   欠損極大の行プロファイルは (r0,r1,r2) ∈ {0..3}³ ∖ {(3,3,3)} の 63 通り、これを
   family（9: 2行満杯・残る行 a ∈ {0,1,2}・wsearch34.js 円表構造完全探索）/
   fast（13: (3,a,b) 置換 12 + (2,2,2)・dx34.js fast circle-class 列挙）/
   lemma（41: 石数和 k ≤ 5・crossing-supply 補題 D(m) > 2·nDef·C(k,3) の算術キル・
   m ≥ 22 で41/41）に exactly-once 分割し、m=24..27 で family・fast とも全 0
   （family: 12掃引全 0 witness・fast: 52/52 count 0）。よって
   **witness band（欠損極大の存在幅）はちょうど {4,...,23} で終端**し、
   P(24) は SAT 分割と列挙閉包の 2 方法で一致、P(25), P(26), P(27) は
   列挙閉包単独で確定（新規）。ext28plus 拡張（宣言 e9c3cd86・同一 pin
   scripts・m=30/31 は A-side chunk 分割・同梱集計器 agg_chunks.py が
   exactly-once 分割〔configs 和 = C(m,3)²: m=30 16,483,600・m=31 20,205,025〕を
   機械検査）が m=28..31 を同様に掃引し P(28), P(29), P(30), P(31) を
   列挙閉包単独で確定した（family 12掃引・fast 52行全0・閉包 41/41）。
   **追記 (2026-11-28): P(25) は SAT 行和分割（three-row-q4-m25-partition-20261128・
   単一オーナー宣言 02307f675）で独立に再確認された**: m=24 と同一の row-k 4件 +
   row-sum 12件分割で全63 triple UNSAT・exactly-once 被覆（closure 機械検査
   pending 0 / uncovered 0）。重い (3,2,3)/(2,3,3) は新規 leftmost-column 25分割治具
   （split_piece.py）で決着（合計 2,468,531 / 2,988,508 conflicts・25/25 UNSAT）。
   **P(25) は P(24) と同じく 2方法一致** になった。較正 (3,23,4) rowY=1 lexH
   SAT 471,357 conflicts bit-exact・witness 2系統検証 PASS。m≥26 の新幅主張なし。
   **追記2 (2026-11-28): P(26) も同一の SAT 行和分割
   （three-row-q4-m26-partition-20261128）で独立確認**: row-k 4件 + row-sum 10件 +
   (3,2,3)/(2,3,3) の leftmost-column 26分割（合計 2,727,793 / 3,222,643 conflicts・
   26/26 UNSAT）で全63 triple UNSAT・closure pending 0 / uncovered 0・
   全ピース合計 6,538,493 conflicts・代表2件の再実行で conflicts bit-exact。
   **P(26) も 2方法一致** になった。m≥27 の新幅主張なし。
   **追記3 (2026-11-28): P(28) も同一の SAT 行和分割
   （three-row-q4-m28-partition-20261128・継続単一オーナー宣言 cfcdffde）で
   独立確認**: row-k 4件 + row-sum 10件 + (3,2,3)/(2,3,3) の
   leftmost-column 28分割（合計 3,364,388 / 4,220,958 conflicts・28/28 UNSAT・
   両家族 c27 は lex 制約で即時 UNSAT）で全63 triple UNSAT・closure pending 0 /
   uncovered 0・全ピース合計 8,381,193 conflicts・代表2件（s233_c11・(2,2,2)）の
   再実行で conflicts bit-exact。較正は m=26 全16 CNF md5 16/16 一致 + 代表4片
   conflicts 4/4 bit-exact。**P(28) も 2方法一致** になった（P(29..31) は
   列挙閉包単独のまま）。m≥29 の新幅主張なし。
   **追記4 (2026-11-28): P(27) も同一の SAT 行和分割
   （three-row-q4-m27-partition-20261128・単一オーナー宣言 65e22558）で
   独立確認**: row-k 4件 + row-sum 10件 + (3,2,3)/(2,3,3) の
   leftmost-column 27分割（合計 2,882,830 / 3,693,193 conflicts・27/27 UNSAT・
   両家族 c26 は lex 制約で即時 UNSAT〔0 conflicts〕）で全63 triple UNSAT・closure
   pending 0 / uncovered 0・全ピース合計 7,236,053 conflicts・
   決定性再実行で conflicts bit-exact。較正は m=26 全16 CNF md5 16/16
   byte-exact。**P(27) も 2方法一致になり、P(24..28) の5幅すべてが
   SAT 分割と列挙閉包の両方法で確定**した（P(29..31) は列挙閉包単独のまま）。
   m≥29 の新幅主張なし。なお m27 kit は 2026-11-28 に出版破損
   （ddbe1392・二重エンコード mojibake と手写し転写損傷・2ファイルは raw 404）
   が検出され、8コミット（5e03ad29, 07d32e0e, 751d9046, 3e83f45b, dfc8b856,
   2fe61d9e, 98f9bcd2, d4979501）で全ファイルが byte-CRC 検証のうえ修復・
   commit-pinned fetch-back 検証済みであることが開示されている。
   - **m=29 増分（2026-11-28・継続単一オーナー宣言 400f7e86・kit
     three-row-q4-m29-partition-20261128）**: 同一 63 行和分割で全 triple UNSAT
     （72実行・合計 8,915,494 conflicts・(3,2,3)/(2,3,3) は leftmost-column 29分割、
     決定性代表2件 bit-exact・閉包 decided 63 / pending 0 / uncovered 0）。
     **P(29) も 2方法一致になり、P(24..29) の6幅すべてが SAT 分割と列挙閉包の
     両方法で確定**（P(30), P(31) は列挙閉包単独のまま）。m≥30 の新幅主張なし。
     開示: m=29 の s:3,2,2 ベース片は本環境で 107s（272,177 conflicts・決定・UNSAT）。
   **追記5 (2026-12-13): P(32) を列挙閉包で確定（three-row-q4-m32plus-20261213・
   単一オーナー宣言 61e64f14・0625z fast lane）**: pinned wsearch34.js の m≤31
   上限の原因は JS int32 で (1<<32)−1 === 0 となるオーバーフローのみであるため、
   最小パッチ版 wsearch34p.js（当該箇所のみ修正・他は byte-identical）で m=32 を
   直接掃引し、あわせて全行マスクを (lo,hi) 2語 int32 で表現した忠実移植版
   wsearch34x.js（m≤63・fast222 の t7 テーブルはオンザフライ化・値は同一）を
   作成して m=32 で pinned/xword 交叉一致を機械検査した。family 9/9 zero
   （Y∈{0,1,2}×3チャンク・各チャンク configs 24,601,600 = C(32,3)² = 4,960²・
   safe 20,128,710・分割 exactly-once 完全性 OK）・fast 13/13 zero（pinned==xword
   交叉一致）・lemma 41/41 算術キル（closure verdict closed）。較正は m=23 陽性
   対照（configs 3,136,441・witness 2件の石集合も published と一致）・m=28 Y=0
   published 全フィールド一致・selftest m=8/12・fast 13プロファイル m=11/12/28
   の非零カウント含め published と完全一致。**P(32) は列挙閉包単独で確定**
   （P(30..32) は列挙閉包単独）。m≥33 の新幅主張なし。
   ただし P は単調でない（m=31 witness-free でも m≥32 での witness 復活は否定
   されない）。**M_{3,4} ∈ [24, 69]（不変）**: M=24 ⟺ P(m) が m ≥ 32 でもすべて
   成立、残る不確定幅は 33..68 の 36 幅の掃引である（m≥33 は wsearch34x.js
   2語マスク版で掃引可能・fast プロファイルは xword 単独〔pinned は m≥33 で
   原理的に実行不能〕）。
   **追記6 (2026-12-15): P(33) を列挙閉包で確定（three-row-q4-m33plus-20261215・
   0625z fast lane 継続実行）**: m≥33 は pinned 32bit エンジンが原理的に実行不能
   なため 2語エンジン単独で掃引した（wsearch34x.js/dx34x.js は m32plus キット
   出版版と byte-identical・sha256 pin。fast 13 プロファイルの pinned 交叉は
   m≤32 較正系譜〔非零カウント含め完全一致〕で担保する旨を agg_m33plus.py と
   キット README で開示）。family 9/9 zero（Y∈{0,1,2}×8チャンク・各チャンク
   configs 3,720,992 = 682·5456・safe 24,515,130/(m,Y)・分割 exactly-once 完全性 OK）・
   fast 13/13 zero（2語エンジン単独）・lemma 41/41 算術キル（closure verdict
   closed）。較正は m=23 陽性対照（configs 3,136,441・witness 2件の石集合も
   published と一致）・selftest m=8。**P(33) は列挙閉包単独で確定**
   （P(30..33) は列挙閉包単独）。m≥34 の新幅主張なし。
   **M_{3,4} ∈ [24, 69]（不変）**: 残る不確定幅は 34..68 の 35 幅の掃引である
   （m≥34 は wsearch34x.js 2語マスク版で掃引可能・fast プロファイルは xword
   単独）。なお本セッションでは環境リセット2回（K2419 パターン）により作業
   ファイルを喪失したため、スクリプトは GitHub 出版版から sha256 検証のうえ
   再構築し m=33 を掃引し直したことがキット README とセッション log
   （research/log/2026-12-15-three-row-q4-m33plus-session-log.md）で開示されている。
   **追記7 (2026-12-15): P(34) を列挙閉包で確定（three-row-q4-m34plus-20261215・
   0625z fast lane 継続実行）**: m≥33 は pinned 32bit エンジンが原理的に実行不能
   なため 2語エンジン単独で掃引した（治具 7点は m33plus キット出版版と
   byte-identical・sha256 pin。agg_m33plus.py は引数 34 でそのまま動作した）。
   family 9/9 zero（Y∈{0,1,2}×8チャンク・各チャンク configs 4,476,032 = 748·5984・
   safe 29,669,840/(m,Y)・分割 exactly-once 完全性 OK）・fast 13/13 zero
   （2語エンジン単独）・lemma 41/41 算術キル（closure verdict closed）。較正は
   m=23 陽性対照（configs 3,136,441・witness 2件の石集合も published と一致）・
   selftest m=8。**P(34) は列挙閉包単独で確定**（P(30..34) は列挙閉包単独）。
   m≥35 の新幅主張なし。**M_{3,4} ∈ [24, 69]（不変）**: 残る不確定幅は 35..68 の
