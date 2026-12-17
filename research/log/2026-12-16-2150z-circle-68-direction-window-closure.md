# 2026-12-16 2150z〜2305z 長期レーン: n=68 方向窓閉包（maxCircle(68) < 68）

## 概要

長期レーンの目標「maxCircle(68) < 68 の方向窓閉包」を完走した。
94 サブケース（k4:18・k3:32・k2:44）全列挙 29,690,122,434・閉 41,604,752・
**円循環 0**。AGGREGATE allPass=true・conclusion `maxCircle(68) < 68`。
P×CHOP 閾値 69 → 68・行転送必要域 [17,68] → [17,67]。
kit: `research/experiments/circle-68-direction-window-closure-2150z-20261216/`・
K2545。

## 2150z セッション（リセットで喪失）

- 2000z feasibility probe（`n68_complement_probe.js`）と 2105z xcheck
  （`n69_closure.py`）を材料に prefix 方式エンジンを構築。
- k4・k3 完了、k2 全サブケース（t1 除く）完了、k2 t1 を 7.7B/510 秒まで
  進めた時点で **sandbox リセット（22:33Z・当日 2 回目・1720z に続き）**。
  ローカル成果（results.jsonl 約 3,452 行）は全喪失。
- 教訓: 「再現不能なローカル状態だけに重要証拠を残さない」。
  2305z は早期 push を徹底した（commit 31ebd37d・cdb0f21b）。

## 2305z セッション（本セッション・再構築から完走まで）

1. repo 公刊材料からエンジンを再構築（設計は前セッションと同一・
   prefix 方式から whole + checkpoint-resume に変更）。全検証 PASS:
   LIST（定数・窓幅・Lmax・ドメイン 224・ギャップ 0・非空 t 構造
   17/31/43・ケース展開 197/432/856 の 2000z probe 出版値一致・
   有効割当 193/408/816）・N70 15/15・N69 34/34（2105z xcheck 出版
   22 サブケース期待値完全一致）・CONTROL 2/2。
2. RUNALL テスト（cap 6 秒）がそのまま実データを積んだため、
   テスト成果（86 レコード・k4 18/18・k3 31/32・k2 t1 1.93B）を本番
   ディレクトリへ移行（ckpt パス書き換え）。
3. **checkpoint-resume 等価性の機械検証**: k4 t1 を 5 セグメント分割で
   完走し 926,267,228/1,041,328/cyclic 0、2000z 出版 anchor と完全一致
   （約 28M 列挙/秒）。
4. 本番 grind: k3 t1 done 4,609,269,082/4,990,622/0（anchor 一致）→
   k2 t1（whale）21,633,731,990/22,579,526/0（累積 1,056 秒・約 20.5M/秒・
   セグメント分割実行）→ 残り 43 k2 サブケースを 1 回の呼び出しで完了。
5. AGGREGATE: coverageOk 94/94・anchorOk・cyclicOk・constsOk・allPass=true。

## 判断・教訓（実験事実）

- **bash 300 秒上限と budget/cap の相互作用**: RUNALL の budget チェックは
  サブケース間のみなので、最悪実行時間は budget + cap。cap 265 秒 +
  budget 270 秒で bash 打ち切り（1 回）。打ち切り自体は 30 秒毎の
  周期 ckpt（tmp + rename 原子化）で無害だったが、以後は
  budget < cap（例: budget 25・cap 280）で実 grind を最大化。
- 並列 `(cd A && cmd) & (cd B && cmd) & wait` は各サブシェルに cd 必須
  （前セッションの再確認・今回未使用）。
- 旧 prefix エンジンの未出版 k4 全体計数 975,200,560 は新出版値
   975,192,986 と 7,574 差。旧値は未出版・未検証で喪失。k4 t1
  （926M・全体の 95%）は anchor 完全一致、k3 全体は完全一致
  （4,969,355,088）しており、旧値のチャンク木分割境界での二重計上が
  疑われる。新値が正本。
- whale（k2 t1）は単一セグメント分割実行。再実行による内容一致検証は
  次回以降の候補（verify.jsonl への独立 append で計画）。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。本項は maxCircle 関数の閾値改善であり
  勝敗には言及しない。verdicts 不消費。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
- PC 到達不可（scheduled task）。

## 次の候補

- n=67 方向窓閉包（窓幅はさらに拡大・t サブケースと要素族が増大。
  whale 規模のサブケースがさらに増える可能性があり、事前の構造解析が
  有効）。
- k2 t1 再実行による内容一致検証（単一実行の補強）。
