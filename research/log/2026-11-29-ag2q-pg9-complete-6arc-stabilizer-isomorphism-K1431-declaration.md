# 宣言: ag2q PG(2,9) 完全6-arc setwise安定化群の同型類型 (仮K1431)

- single-owner / publish-then-execute。本宣言の時点で main HEAD pin は `b74d313c6944729030e8f1a57b058325554d1bca` (K1430 addendum)。
- 主対象: K1430 addendum で確定済みの「PG(2,9) 完全6-arc 707,616個 = PGL(3,9) 単一軌道・setwise安定化群位数60」の、**群の同型類型** (K1430 item では未同定)。
- 基準witness: 標準frame F0 = {(1,0,0),(0,1,0),(0,0,1),(1,1,1)} を含む完全6-arc A0 = F0 + {u,v}。{u,v} は K1430 出版 `pg9_single_orbit.json` の `complete_arcs_through_F0` の最初の2点 (enc表現 `(1,3,5)`,`(1,5,4)`) とし、本キットの独立実装で再構成して較正する。
- 方法 (厳密・高速): S6 の各順列 σ (720個) に対し、A0 の最初の3点を σ像に写す projectivity は存在すれば (スカラー倍を除き) 一意。残り3点の像が一致するか検査し、一致する σ の集合 = setwise安定化群の A0 への作用の全列挙。群の公理は列挙の対合性で機械検証 (閉包・逆元・単位元を直接再検査)。
- 事前登録 (反証可能):
  1. |Stab(A0)| = 60 (K1430 addendum と同一値。再導出)。
  2. 元の位数census: ちょうど {1:1, 2:15, 3:20, 5:24}、位数≥6 の元はゼロ。
  3. 6点への作用は推移的、点安定化群位数10・非可換 (D5 予想)。
  4. 位位数censusと正規部分群の機械列挙により、固有な非自明正規部分群ゼロ → 位数60の単純群 → A5 (位数60の単純群はA5に同型、標準定理の引用) と結論する。censusがこれに合わなければ反例として記録する。
  5. 位数5の元の作用のcycle型は 5-cycle+不動点1個 (A5 の Sylow-5 作用と同型) と予想。
  6. F0 を含む6つの完全6-arc (K1430出版リスト) の全てで安定化群の位数・位数censusが一致 (共役)。
  7. orbit-stabilizer: 42,456,960 = 707,616 × 60 の整数除算で厳密一致。
  8. [副成果・反証可能] q=8: PG(2,8) の完全6-arc (stab 24, K1430) の位数censusは {1:1, 2:9, 3:8, 4:6} → S4 と予想。witness は F0 を含む完全6-arc の列挙で取得。
  9. 検証: 主実装 (出版 gfpg.py の表算術GF) と独立検証器 (桁ごと多項式環GF(3)[t]/(t²+1)・log/exp表なし・順列列挙順序も独立) の二重実装で全数値一致。K1430出版 `pg9_single_orbit.json` の 6 arc リストを本キットが再構成で一致 (較正)。
- 実験dir: `research/experiments/ag2q-pg9-complete-6arc-stabilizer-isomorphism-20261129/`。完了時に MANIFEST (sha256)・README・PROOF・完了log・K項目 (仮番号、統合時再採番可) を出版する。
- 偏差・開発バグは全て PROOF.md に開示する。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費 (本成果は有限幾何のbookkeepingのみ)。
