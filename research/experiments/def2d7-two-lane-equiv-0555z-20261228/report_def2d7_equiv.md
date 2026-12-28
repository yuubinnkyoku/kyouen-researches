# DEF2-D7 二重抽出等価検証 (K3610) — 0536z vs 0545z two-lane

0536z lane (本 lane) と 0545z lane (K3609, commit f75f82b4) が
独立に抽出した DEF2-D7 法則 (H(s-2,X,s-9), s>=9, kappa=1) の
二重抽出等価検証。K3607 (DEF3-D9 二重抽出等価) と同じ枠組み。

## 1. 経緯

- 0536z lane: DEF4-D10 の r∈{0,1,2} 圧縮困難を受け DEF2-D7 に
  ピボット、census s=9..24 (7,271) から法則抽出、claims_def2d7.js
  実装、census+OOS+far-OOS 66,206 族 bad=0・TAMPER 28/28・
  Py xcheck 三重検証・V10 電池 28,490 まで完了した時点で出版前
  チェックを実施したところ、0545z lane が同一の DEF2-D7 法則を
  K3609 として出版済み (05:40:04Z) であることを検出。
- 重複出版を避け、K3607 前例に従い本 lane の成果は等価検証として
  出版する。

## 2. 等価検証の内容

2 実装はテキストとしては異なる (diff 104 行):
- m1: 0536z は m=3→1 を全 r で適用、0545z は r>=3 ブランチ内で
  Y[0]===3→1 (in-domain では同一: m=3 の in-domain r>=6)。
- mu2 r=0 j=1: 0536z は mn=3→parp(s)、0545z は (mn=3 ∧ sig 奇)→2
  (j=1 では s%2=sig%2 なので同一)。

機能等価を全 in-domain で検証した (equiv_check.js / equiv_chunk.js):

- census s=9..24: 7,271 族 — claimDisagree=0・badMine=0・badTheirs=0
- OOS s=25..30: 21,291 族 — 同上
- far-OOS s=31..34: 37,644 族 (23 chunk) — 同上
- 計 66,206 族で 2 実装が互いに一致し、かつ両方が engine
  (pinned sha256 865b2f7168e31179…) と一致。

## 3. 交叉検証 (各レーンの独立検証の一致)

- 検証規模: 両レーンとも census 7,271 + OOS 21,291 +
  far-OOS 37,644 = 66,206 族 engine bad=0 (envelope s<=34)。
- TAMPER: 0536z 28/28・0545z 34/34 (突然変異集合は異なるが
  両方全分岐棄却)。
- 独立 Python xcheck: 両レーンとも 7,271 族三重検証 bad=0。
- V10/V8-FULL 電池: 両レーンとも def2d9 = mex{def2d8claim (K3601),
  def2d7claim, 1^def3d9claim (K3606)} が s=11..30 (28,490) で
  engine・def2d9claim (K3602) 両方と一致 → DEF2-D9 縦還元が
  完全 claim-only であることを独立に確認。

## 4. 結論 (観察)

DEF2-D7 法則は 2 レーンの独立抽出・独立実装・独立検証で
同一の分岐表に収束した。K3609 の法則の信頼性は
「異なる抽出経路からの同一構造 + 66,206 族での実装間完全一致」
によって強化される。テキスト差は in-domain 外のセルと
構文スタイルのみで、法則の内容には影響しない。

## 5. ファイル

- claims_def2d7_mine.js: 0536z lane の実装 (正本は本 kit)。
- claims_def2d7_k3609.js: 0545z lane の実装 (K3609 kit からの
  verbatim copy・冒頭に出自コメント追記)。
- equiv_check.js / equiv_chunk.js: 等価検証器。
- engine.js: pinned。
- output/equiv_census_oos.out: census+OOS 等価 (28,562 族)。
- output/equiv_far_all.out: far-OOS 等価 (23 chunk, 37,644 族)。
- MANIFEST-sha256。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。本成果は CLAIM (empirical law) の
等価検証であり全称定理ではない。envelope s<=34。
