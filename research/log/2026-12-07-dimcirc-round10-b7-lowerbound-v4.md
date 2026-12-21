# 2026-12-07 dimcirc round10: b=7 下界 26・greedy 極大性補題・再開可能 decide v4・T24 チャインド開始

高速レーン実行 (並走 dimcrc レーンと namespace 分離のため独立 experiment
`research/experiments/dimcirc-b7-round10-20261207/` に格納)。

## 経緯 (発見順)

1. round9 (K1787) の残課題を確認: b=7 列は上界側 (2,7,7) ≤ 24・
   (2,7,8) ≤ 26 が確定済みで、下界 witness 23/24/25、(2,7,10) は
   埋め込み下界 25・予算上界 29、(2,7,9) T=28 は中断済み。
2. ローカルで v3 (decide_2bm_v3.js・repo と同一) を (2,6,6) T=21 で
   再現較正 (全カウンタ一致)。しかし (2,7,9) T=26・(2,7,8) T=25 は
   sandbox の 290 秒制約で最初の 12-twos 型アレンジメントの c0 列挙
   すら終わらない (T=26 は最初の型が 2^12+2·0・T=25 は t3=0,t2=12,t1=1
   で p0=[2^7] の c0 列挙が支配的)。単発実行で witness 級 decide を
   完走させるのは本環境では不可能と判断。
3. **greedy 側**: greedy_2bm_T2.js (iterated greedy + best-so-far flush +
   warm start) を実装。(2,5,8) T=21 で best 20 (published greedy と同水準
   の較正) の後、(2,7,10) T=29 seed 777 で **26 点 witness を発見**
   (26 は restart 53,392 で出現・150k restarts 完走)。(2,7,7) T=24・
   (2,7,8) T=26・(2,7,9) T=27 は既刊 greedy 値 (23/24/25) を超えず。
4. **26 点 witness は新規下界** (埋め込み 25 を +1)。witness_check.py
   (catalog-free Fraction) で C(26,4)=14,950 組 0 違反・safe。
5. **extend_any.js**: base 固定の k 点拡張を完全列挙するツールを
   実装。round9 出版 greedy witness 3 件 + 新 26 点 + (2,6,9) decide
   witness の (2,7,10) 映像 base のいずれも addable_points == 0。
   ここから **greedy witness 極大性補題**を定式化 (greedy 停止条件は
   「全未選択点が 3-partner-既選択の禁止組か conflict>0 を持つ」なので
   終状態が常に極大。証明は experiment README §2)。round9 の
   extend_witness 陰性の greedy-base 分はこの補題で構造的に説明され、
   b=7 witness の非存在は主張しない。
6. **decide_2bm_v4.js**: v3 に resume/state 機構を追加 (カウンタ・
   探索空間は v3 と同一)。(2,6,6) T=20 を 3 チャンク分割実行して
   published v3 レポートと全カウンタ・by_type・witness 完全一致
   (較正 PASS)。これが round9 の「中断で失う」問題の直接的対処。
7. **T24_277 チャインド開始**: (2,7,7) T=24 を v4 chunk 1 (285s) で
   110 arrangements 進行 (pair_checks 14,580・解 0)。state を worklist
   に保存し、プロトコルを worklist/README.md に明記。
8. **環境リセット 1 回**: v4 chunk 2 の実行直後にリモート環境が
   リセットされ /home/user/work を喪失。スクリプト・カタログ・較正・
   26 点 witness をすべて再生成 (greedy は決定論 PRNG で bit 再現、
   v4 較正・Fraction 検査・extend 陰性は再実行で同一結果)。
   統計照合: (2,7,7) 98/20,952・(2,7,8) 112/30,716・(2,7,9) 126/42,279・
   (2,7,10) 140/56,225 (いずれも既刊値と一致)。
9. push 直前に最新 main を再取得してから反映 (並走 dimcirc レーンの
   K1787/README には触れず、新規 K1788 と新規 experiment dir のみ)。

## 主張と根拠

- K_circ(2,7,10) ≥ 26: witness + catalog-free Fraction 検査 (厳密)。
- greedy 極大性補題: 証明つき (実験 README)。全称 (ツールの構成に
  よる) だが、依存は greedy の停止条件のみ。
- 拡張陰性 5 base: 完全列挙 (base 固定)。
- v4 較正: (2,6,6) T=20 3 チャンク vs published v3 (完全一致)。
- T24_277: 未完 (chunk 1 のみ)。解 0 は現時点で「ここまで調べた
  110 arrangements の範囲」であり完全決定の主張ではない。

## K1788 との対応

本 log の内容は K1788 (仮番号・統合時に要再採番チェック) に昇格。
_relations: extends K1787, depends_on K1755/K1759/K1786 (決定法系統)。_
