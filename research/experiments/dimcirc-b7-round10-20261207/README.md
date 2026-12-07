# dimcirc b=7 列 round10: 下界更新・拡張陰性・再開可能 decide v4 (2026-12-07)

date: 2026-12-07
lane: 高速レーン (dimcirc b=7 列の round9 (K1787) 続き・独立 experiment)
status: 下界 1 件は厳密 (catalog-free Fraction 検査済み)。拡張陰性は
base 固定の完全列挙。decide v4 は較正済みツール (主張なし)。
worklist T24_277 は継続中 (未完・complete ではない)。

## 成果

1. **K_circ(2,7,10) ≥ 26** (新規下界。round9 以来の下界は埋め込み 25)。
   greedy_2bm_T2.js (iterated greedy・seed 777・150k restarts・complete) の
   26 点 witness。全カタログ内部再検査 + witness_check.py による
   catalog-free Fraction 検査 (C(26,4)=14,950 組・禁止組 0・safe)。
   上界は予算定理の ≤29 (K1787) のまま。値の区間は {26,...,29}
   (m=b+3 等号予想値は 29)。
2. **greedy witness の極大性補題 (観察・証明つき)**: greedy_2bm_T.js /
   greedy_2bm_T2.js が生成する witness は常に極大 (どの未選択点も
   単独では追加不能)。greedy の停止条件は「各点が追加時に禁止組を完成
  させる (3 partner 既選択) か conflict>0 (既に禁止組の第 4 点候補)」
   なので、終状態の chosen 集合に対して未選択点はすべて
   「3 点既選択の禁止組を持つ」。よって addable==0 は構造的。
   系: greedy witness を base とする k 点拡張探索 (任意の k ≥ 1) は
   自明に陰性。extend_witness.js の round9 陰性のうち greedy base に
   対するものはこの補題で説明される (decide witness で K+1 拡張不能の
   ものは容量定義から自明)。
3. **extend_any.js による拡張陰性 (5 base・完全列挙)**: round9 出版の
   greedy witness 3 件 ((2,7,7) 23・(2,7,8) 24・(2,7,9) 25)、本 round の
   (2,7,10) 26、(2,6,9) 25 decide witness の (2,7,10) への id 映像 base
   のいずれも addable_points == 0 (k=1..3 は 0 witness・DFS 自身が
   trivially empty)。round9 の extend_witness.js (sub-box 埋め込み +
   exterior 点) と合わせ、b=7 witness 構成の既知ルートはすべて
   「b≤6 witness の小 perturbation」で閉じたことが強化された。
4. **decide_2bm_v4.js (再開可能チャンク実行)**: v3 と探索空間・補題・
   カウンタを完全に同一に保ちつつ (i) RESUME_FILE による yield 数
   スキップ再開 (arrangements() は純関数なので再列挙は無視できる
   コスト) と (ii) SAVE_INTERVAL_MS ごとの原子的 state 保存を追加。
   **較正: (2,6,6) T=20 を 3 チャンク (15s kill ×2 + 完走) で分割実行し、
   出版済み v3 レポート (cal_2_6_6_T20_v3.json) と全カウンタ・
   solutions_by_type・witness が完全一致**。round9 の「(2,7,9) T=28 が
   時間枠超過で中断」問題への対処ツール。sandbox の 300 秒制約と
   環境リセットで v3 を最後まで走らせられない高速レーン実行が、
   state を repo に置いてチャンク継続できるようになる。
5. **worklist: (2,7,7) T=24 チャインド完全決定 (継続中)**: K1787 は
   K_circ(2,7,7) ∈ {23, 24}。T=24 の完全決定が値を確定する
   (解なし → 23 (= 予算 25 − 2・例外帯予想の −1 を下回り予想反例) /
   解あり → 24 点 witness で = 24 (= 予想どおり))。v4 chunk 1 を
   285s 実行 (110/6699? arrangements・pair_checks 14,580・解 0)。
   state を output/worklist/ に保存。プロトコルは output/worklist/README.md。

## エピステミック状態 (過大主張の防止)

- 下界 26 は witness の Fraction 検査による厳密な主張。T=29 witness
  (m=b+3 等号) は未発見で、K_circ(2,7,10) = 29 は主張しない。
- 拡張陰性は「当該 base からの k 点追加では構成できない」の完全列挙で、
  b=7 witness の不存在は主張しない。
- v4 の較正は (2,6,6) T=20 の 1 ケース (チャンク分割 3 回)。
  v3 出版較正 3 例との整合は v4 が v3 と同一コードパスを持つことと
  合わせて十分と判断したが、(2,7,7) T=25 などでの v4 単発再現は未実施。
- worklist の T=24 探索は未完 (110 arrangements / 全タイプ数は未確定)。
  「T=24 の解なし」は現時点で主張しない。
- 本環境は 1 環境リセットに遭遇し作業ファイルを喪失した
  (スクリプト・カタログ・較正・witness を再生成して再現・再検証した。
  greedy は決定論 PRNG なので seed 777 の witness は bit 再現、
  v4 較正・Fraction 検査は再実行で同一結果)。経緯は log に記録。
- catalog は box_catalog.js でローカル再生成し既刊統計
  ((2,7,7) 98/20,952・(2,7,8) 112/30,716・(2,7,9) 126/42,279・
  (2,7,10) 140/56,225・(2,6,6) 72/8,596) と一致したが、
  repo 既刊カタログとのバイト照合は未実施。
- check.py / build.py は sandbox に repo がないため未実行 (慣例開示)。

## ファイル

`scripts/decide_2bm_v4.js`: v3 + resume/state チャンク実行 (較正済み)
`scripts/greedy_2bm_T2.js`: iterated greedy + flush + warm start
`scripts/extend_any.js`: base 固定 k 点拡張の完全列挙
`output/greedy_2_7_10_T29_s777.json`: (2,7,10) 26 点 witness (complete)
`output/wcheck_2_7_10_26.json`: 上記の catalog-free Fraction 検査 (safe)
`output/extend_round10_report.json`: 5 base の拡張陰性統合レポート
`output/cal_v4_2_6_6_T20_chunked.json`: v4 3 チャンク較正 (v3 出版値と完全一致)
`output/worklist/T24_277.state.json`: (2,7,7) T=24 チャンク 1 の state
`output/worklist/README.md`: チャインド再開プロトコル
- 依存: K1755 (予算定理)・K1759 (3 軸対和補題)・K1786 (v2)・K1787 (v3・b=7 列)

## 次課題 (worklist 継続)

1. T24_277 チャインドの完走 (毎回の実行で chunk を足して state を更新)。
   完了時: 0 解なら K_circ(2,7,7)=23 (予想反例)・解ありなら =24。
2. 同一プロトコルで (2,7,8) T=25・T=26、(2,7,9) T=26/T=27/T=28、
   (2,7,10) T=27..29 を段取りするかどうかの判断
   (T=26 (2,7,9) は最初の c0 列挙が重く、チャンク数が多い見込み)。
3. greedy_2bm_T2 は (2,7,7) T=24・(2,7,8) T=26・(2,7,9) T=27 に
   warm start で継続 hant 可能 (seed 多様化)。T=29 (2,7,10) の
   witness 級到達は decide チャインドが本命。
